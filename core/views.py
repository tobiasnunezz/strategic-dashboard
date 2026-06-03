from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.db.models import Sum, Q
from .models import Objective, KeyResult, ProgressLog, AuditLog
from .forms import KeyResultProgressForm, ObjectiveForm


def is_admin(user):
    return user.is_staff


@login_required
def dashboard(request):
    objectives = Objective.objects.select_related("owner").prefetch_related("key_results").all()
    stats = {
        "total": objectives.count(),
        "in_progress": objectives.filter(status="in_progress").count(),
        "completed": objectives.filter(status="completed").count(),
        "not_started": objectives.filter(status="not_started").count(),
    }
    return render(request, "core/dashboard.html", {"objectives": objectives, "stats": stats})


@login_required
def objective_detail(request, pk):
    objective = get_object_or_404(
        Objective.objects.prefetch_related("key_results__logs__user"), pk=pk
    )
    return render(request, "core/objective_detail.html", {"objective": objective})


@login_required
@user_passes_test(is_admin)
def objective_create(request):
    if request.method == "POST":
        form = ObjectiveForm(request.POST)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.owner = request.user
            obj.save()
            AuditLog.objects.create(
                user=request.user, action="create", model_name="Objective",
                object_id=obj.pk, details={"title": obj.title},
            )
            messages.success(request, "Objective created successfully.")
            return redirect("dashboard")
    else:
        form = ObjectiveForm()
    return render(request, "core/objective_form.html", {"form": form, "title": "New Objective"})


@login_required
def update_progress(request, kr_pk):
    key_result = get_object_or_404(KeyResult, pk=kr_pk)
    if request.method == "POST":
        form = KeyResultProgressForm(request.POST, request.FILES, key_result=key_result)
        if form.is_valid():
            new_value = form.cleaned_data["new_value"]
            ProgressLog.objects.create(
                key_result=key_result,
                user=request.user,
                previous_value=key_result.current_value,
                new_value=new_value,
                note=form.cleaned_data["note"],
                evidence_file=request.FILES.get("evidence"),
            )
            key_result.current_value = new_value
            key_result.save(update_fields=["current_value"])
            AuditLog.objects.create(
                user=request.user, action="update", model_name="KeyResult",
                object_id=key_result.pk,
                details={"previous": key_result.current_value, "new": new_value},
            )
            messages.success(request, "Progress updated.")
            return redirect("objective_detail", pk=key_result.objective_id)
    else:
        form = KeyResultProgressForm(key_result=key_result)
    return render(request, "core/update_progress.html", {
        "form": form, "key_result": key_result,
    })
