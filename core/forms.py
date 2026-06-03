from django import forms
from .models import Objective, KeyResult


class ObjectiveForm(forms.ModelForm):
    class Meta:
        model = Objective
        fields = ["title", "description", "status", "target_date"]
        widgets = {
            "target_date": forms.DateInput(attrs={"type": "date"}),
            "description": forms.Textarea(attrs={"rows": 3}),
        }


class KeyResultProgressForm(forms.Form):
    new_value = forms.FloatField(label="Current Value")
    note = forms.CharField(widget=forms.Textarea(attrs={"rows": 2}), required=False)
    evidence = forms.FileField(required=False)

    def __init__(self, *args, **kwargs):
        self.key_result = kwargs.pop("key_result", None)
        super().__init__(*args, **kwargs)
        if self.key_result:
            self.fields["new_value"].help_text = (
                f"Target: {self.key_result.target_value} | "
                f"Type: {self.key_result.get_result_type_display()}"
            )
