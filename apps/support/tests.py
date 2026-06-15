from django.test import TestCase
from django.urls import reverse

from apps.accounts.models import User

from .models import IssueReport


class SupportTests(TestCase):
    def test_logged_in_user_can_create_report(self):
        user = User.objects.create_user(username="user", student_id="D001", email="user@example.edu", password="pass12345")
        self.client.force_login(user)
        response = self.client.post(reverse("support:create"), {"issue_type": "OTHER", "description": "需要協助"})
        self.assertRedirects(response, reverse("support:list"))
        self.assertEqual(IssueReport.objects.filter(reporter=user).count(), 1)

