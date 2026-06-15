from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from .forms import IssueReportForm


@login_required
def report_list(request):
    return render(request, "support/report_list.html", {"reports": request.user.issue_reports.select_related("loan__book_copy__book")})


@login_required
def report_create(request):
    form = IssueReportForm(request.POST or None, request.FILES or None, user=request.user)
    if request.method == "POST" and form.is_valid():
        report = form.save(commit=False)
        report.reporter = request.user
        report.save()
        messages.success(request, "問題已送出。")
        return redirect("support:list")
    return render(request, "support/report_form.html", {"form": form})

