from django.conf import settings
from django.db import models


class IssueReport(models.Model):
    class Type(models.TextChoices):
        DAMAGE = "DAMAGE", "書籍損壞"
        OVERDUE = "OVERDUE", "逾期問題"
        DISPUTE = "DISPUTE", "借閱糾紛"
        OTHER = "OTHER", "其他"

    class Status(models.TextChoices):
        OPEN = "OPEN", "待處理"
        PROCESSING = "PROCESSING", "處理中"
        RESOLVED = "RESOLVED", "已完成"

    reporter = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="issue_reports")
    loan = models.ForeignKey("loans.Loan", on_delete=models.SET_NULL, null=True, blank=True, related_name="issue_reports")
    issue_type = models.CharField(max_length=10, choices=Type.choices)
    description = models.TextField()
    image = models.ImageField(upload_to="issue_reports/", blank=True)
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.OPEN)
    admin_note = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]
