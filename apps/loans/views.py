from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied, ValidationError
from django.shortcuts import get_object_or_404, redirect, render

from apps.core.models import Notification

from .models import Loan


@login_required
def borrow(request, book_copy_id):
    if request.method != "POST":
        raise PermissionDenied
    try:
        loan = Loan.borrow(book_copy_id, request.user)
        Notification.objects.create(recipient=loan.book_copy.owner, message=f"{request.user} 已借閱《{loan.book_copy.book.title}》。", url=f"/loans/{loan.pk}/")
        messages.success(request, "借閱成功，借期為 14 天。")
    except (ValidationError, Loan.book_copy.RelatedObjectDoesNotExist) as exc:
        messages.error(request, "; ".join(exc.messages) if hasattr(exc, "messages") else str(exc))
    return redirect("catalog:detail", pk=book_copy_id)


@login_required
def loan_list(request):
    borrowed = request.user.borrowed_loans.select_related("book_copy__book", "book_copy__owner")
    lent = Loan.objects.filter(book_copy__owner=request.user).select_related("book_copy__book", "borrower")
    return render(request, "loans/loan_list.html", {"borrowed": borrowed, "lent": lent})


@login_required
def loan_detail(request, pk):
    loan = get_object_or_404(Loan.objects.select_related("book_copy__book", "book_copy__owner", "borrower"), pk=pk)
    if request.user not in (loan.borrower, loan.book_copy.owner) and not request.user.is_staff:
        raise PermissionDenied
    return render(request, "loans/loan_detail.html", {"loan": loan})


@login_required
def return_loan(request, pk):
    loan = get_object_or_404(Loan, pk=pk, borrower=request.user)
    if request.method != "POST":
        raise PermissionDenied
    loan.mark_returned()
    Notification.objects.create(recipient=loan.book_copy.owner, message=f"《{loan.book_copy.book.title}》已標記歸還。", url=f"/loans/{loan.pk}/")
    messages.success(request, "書籍已歸還。")
    return redirect("loans:list")

