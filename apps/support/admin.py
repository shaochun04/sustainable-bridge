from django.contrib import admin

from .models import IssueReport


@admin.register(IssueReport)
class IssueReportAdmin(admin.ModelAdmin):
    list_display = ("reporter", "issue_type", "status", "created_at")
    list_filter = ("issue_type", "status")
