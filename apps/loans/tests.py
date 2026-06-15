from django.core.exceptions import ValidationError
from django.test import TestCase

from apps.accounts.models import User
from apps.catalog.models import Book, BookCopy, Category

from .models import Loan


class LoanTests(TestCase):
    def setUp(self):
        self.owner = User.objects.create_user(username="owner", student_id="D001", email="owner@example.edu", password="pass12345")
        self.borrower = User.objects.create_user(username="borrower", student_id="D002", email="borrower@example.edu", password="pass12345")
        category = Category.objects.create(name="教材")
        book = Book.objects.create(isbn="9780000000002", title="測試書", author="作者", category=category)
        self.copy = BookCopy.objects.create(book=book, owner=self.owner, condition_description="良好")

    def test_owner_cannot_borrow_own_book(self):
        with self.assertRaises(ValidationError):
            Loan.borrow(self.copy.pk, self.owner)

    def test_borrow_and_return_keep_copy_status_consistent(self):
        loan = Loan.borrow(self.copy.pk, self.borrower)
        self.copy.refresh_from_db()
        self.assertEqual(self.copy.status, BookCopy.Status.BORROWED)
        with self.assertRaises(ValidationError):
            Loan.borrow(self.copy.pk, User.objects.create_user(username="third", student_id="D003", email="third@example.edu", password="pass12345"))
        loan.mark_returned()
        self.copy.refresh_from_db()
        self.assertEqual(self.copy.status, BookCopy.Status.AVAILABLE)
        self.assertEqual(loan.status, Loan.Status.RETURNED)

