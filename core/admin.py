from django.contrib import admin
from .models import Objective, KeyResult, ProgressLog, AuditLog


class KeyResultInline(admin.TabularInline):
    model = KeyResult
    extra = 1


@admin.register(Objective)
class ObjectiveAdmin(admin.ModelAdmin):
    list_display = ["title", "status", "owner", "target_date"]
    list_filter = ["status"]
    search_fields = ["title", "description"]
    inlines = [KeyResultInline]


@admin.register(KeyResult)
class KeyResultAdmin(admin.ModelAdmin):
    list_display = ["description", "objective", "get_progress_percentage", "weight"]
    list_filter = ["objective__status"]


@admin.register(ProgressLog)
class ProgressLogAdmin(admin.ModelAdmin):
    list_display = ["key_result", "user", "previous_value", "new_value", "created_at"]
    readonly_fields = ["created_at"]


@admin.register(AuditLog)
class AuditLogAdmin(admin.ModelAdmin):
    list_display = ["user", "action", "model_name", "created_at"]
    list_filter = ["action", "model_name"]
    readonly_fields = ["created_at"]
