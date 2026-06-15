from django.contrib.auth.decorators import login_required
from django.db.models import Count
from django.shortcuts import render

from apps.accounts.models import User
from apps.catalog.models import BookCopy
from apps.loans.models import Loan


@login_required
def dashboard(request):
    completed = Loan.objects.filter(status=Loan.Status.RETURNED).count()
    context = {
        "completed_loans": completed,
        "active_loans": Loan.objects.filter(status=Loan.Status.BORROWED).count(),
        "available_books": BookCopy.objects.filter(status=BookCopy.Status.AVAILABLE).count(),
        "saved_books": completed,
        "carbon_saved": round(completed * 2.5, 1),
        "popular_books": BookCopy.objects.annotate(loan_count=Count("loans")).filter(loan_count__gt=0).select_related("book").order_by("-loan_count")[:10],
        "active_members": User.objects.annotate(activity_count=Count("borrowed_loans") + Count("owned_books")).order_by("-activity_count")[:10],
    }
    return render(request, "analytics/dashboard.html", context)

