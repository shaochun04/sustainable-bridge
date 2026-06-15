from django.contrib import admin

from .models import Loan


@admin.register(Loan)
class LoanAdmin(admin.ModelAdmin):
    list_display = ("book_copy", "borrower", "status", "borrowed_at", "due_at", "returned_at")
    list_filter = ("status",)
    search_fields = ("book_copy__book__title", "borrower__student_id")
