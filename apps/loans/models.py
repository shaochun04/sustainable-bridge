from datetime import timedelta

from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models, transaction
from django.db.models import Q
from django.utils import timezone

from apps.catalog.models import BookCopy


class Loan(models.Model):
    class Status(models.TextChoices):
        BORROWED = "BORROWED", "借閱中"
        RETURNED = "RETURNED", "已歸還"

    book_copy = models.ForeignKey(BookCopy, on_delete=models.PROTECT, related_name="loans")
    borrower = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="borrowed_loans")
    borrowed_at = models.DateTimeField(default=timezone.now)
    due_at = models.DateTimeField()
    returned_at = models.DateTimeField(null=True, blank=True)
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.BORROWED, db_index=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=["book_copy"], condition=Q(status="BORROWED"), name="one_active_loan_per_copy")]
        ordering = ["-borrowed_at"]

    @property
    def is_overdue(self):
        return self.status == self.Status.BORROWED and self.due_at < timezone.now()

    @classmethod
    def borrow(cls, book_copy_id, borrower):
        with transaction.atomic():
            copy = BookCopy.objects.select_for_update().get(pk=book_copy_id)
            if copy.owner_id == borrower.id:
                raise ValidationError("不能借閱自己上架的書籍。")
            if copy.status != BookCopy.Status.AVAILABLE:
                raise ValidationError("這本書目前無法借閱。")
            loan = cls.objects.create(book_copy=copy, borrower=borrower, due_at=timezone.now() + timedelta(days=14))
            copy.status = BookCopy.Status.BORROWED
            copy.save(update_fields=["status", "updated_at"])
            return loan

    def mark_returned(self):
        if self.status == self.Status.RETURNED:
            return
        with transaction.atomic():
            copy = BookCopy.objects.select_for_update().get(pk=self.book_copy_id)
            self.status = self.Status.RETURNED
            self.returned_at = timezone.now()
            self.save(update_fields=["status", "returned_at"])
            copy.status = BookCopy.Status.AVAILABLE
            copy.save(update_fields=["status", "updated_at"])
            profile = copy.owner.profile
            profile.sharing_points += 1
            profile.refresh_level()
            profile.save(update_fields=["sharing_points", "level"])

    def __str__(self):
        return f"{self.borrower} - {self.book_copy}"

