from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class Objective(models.Model):
    STATUS_CHOICES = [
        ("not_started", "Not Started"),
        ("in_progress", "In Progress"),
        ("completed", "Completed"),
        ("cancelled", "Cancelled"),
    ]

    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    owner = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="not_started")
    target_date = models.DateField(null=True, blank=True)
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["order", "created_at"]

    def __str__(self):
        return self.title


class KeyResult(models.Model):
    TYPE_CHOICES = [
        ("percentage", "Percentage (%)"),
        ("numeric", "Numeric Count"),
        ("binary", "Completed / Not Completed"),
    ]

    objective = models.ForeignKey(Objective, on_delete=models.CASCADE, related_name="key_results")
    description = models.CharField(max_length=255)
    result_type = models.CharField(max_length=20, choices=TYPE_CHOICES, default="percentage")
    target_value = models.FloatField()
    current_value = models.FloatField(default=0)
    weight = models.PositiveIntegerField(default=1, help_text="Relative importance (higher = more weight)")
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-weight", "id"]

    def __str__(self):
        return f"{self.description} ({self.get_progress_percentage():.0f}%)"

    def get_progress_percentage(self):
        if self.target_value == 0:
            return 0
        ratio = min(self.current_value / self.target_value, 1.0)
        if self.result_type == "binary":
            return 100 if self.current_value >= self.target_value else 0
        return ratio * 100


class ProgressLog(models.Model):
    key_result = models.ForeignKey(KeyResult, on_delete=models.CASCADE, related_name="logs")
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    previous_value = models.FloatField()
    new_value = models.FloatField()
    note = models.TextField(blank=True)
    evidence_file = models.FileField(upload_to="evidence/%Y/%m/", blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]


class AuditLog(models.Model):
    ACTION_CHOICES = [
        ("create", "Create"),
        ("update", "Update"),
        ("delete", "Delete"),
    ]

    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    action = models.CharField(max_length=20, choices=ACTION_CHOICES)
    model_name = models.CharField(max_length=100)
    object_id = models.PositiveIntegerField()
    details = models.JSONField(default=dict)
    ip_address = models.GenericIPAddressField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
