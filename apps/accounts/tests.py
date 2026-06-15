from django.db import IntegrityError, transaction
from django.test import TestCase

from .models import User


class AccountTests(TestCase):
    def test_user_gets_profile_and_unique_student_id(self):
        user = User.objects.create_user(username="one", student_id="D001", email="one@example.edu", password="pass12345")
        self.assertEqual(user.profile.credit_score, 100)
        with self.assertRaises(IntegrityError), transaction.atomic():
            User.objects.create_user(username="two", student_id="D001", email="two@example.edu", password="pass12345")

