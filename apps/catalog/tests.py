from django.test import TestCase
from django.urls import reverse

from apps.accounts.models import User

from .models import Book, BookCopy, Category


class CatalogTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="owner", student_id="D001", email="owner@example.edu", password="pass12345")
        category = Category.objects.create(name="資料庫")
        book = Book.objects.create(isbn="9780000000001", title="資料庫系統", author="作者", category=category)
        self.copy = BookCopy.objects.create(book=book, owner=self.user, condition_description="良好")

    def test_search_by_title(self):
        response = self.client.get(reverse("catalog:list"), {"q": "資料庫"})
        self.assertContains(response, "資料庫系統")

    def test_anonymous_can_view_but_create_requires_login(self):
        self.assertEqual(self.client.get(reverse("catalog:detail", args=[self.copy.pk])).status_code, 200)
        self.assertEqual(self.client.get(reverse("catalog:create")).status_code, 302)

