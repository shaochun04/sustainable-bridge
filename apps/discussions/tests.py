from django.test import TestCase
from django.urls import reverse

from apps.accounts.models import User
from apps.core.models import Notification

from .models import DiscussionReply, DiscussionThread


class DiscussionTests(TestCase):
    def setUp(self):
        self.author = User.objects.create_user(username="author", student_id="D001", email="author@example.edu", password="pass12345")
        self.other = User.objects.create_user(username="other", student_id="D002", email="other@example.edu", password="pass12345")
        self.thread = DiscussionThread.objects.create(author=self.author, title="教材交流", content="內容")

    def test_reply_notifies_thread_author(self):
        self.client.force_login(self.other)
        self.client.post(reverse("discussions:reply_create", args=[self.thread.pk]), {"content": "回覆內容"})
        self.assertTrue(DiscussionReply.objects.filter(thread=self.thread, author=self.other).exists())
        self.assertTrue(Notification.objects.filter(recipient=self.author).exists())

    def test_other_user_cannot_edit_thread(self):
        self.client.force_login(self.other)
        response = self.client.get(reverse("discussions:edit", args=[self.thread.pk]))
        self.assertEqual(response.status_code, 403)

    def test_deleting_thread_cascades_replies(self):
        DiscussionReply.objects.create(thread=self.thread, author=self.other, content="回覆")
        self.thread.delete()
        self.assertEqual(DiscussionReply.objects.count(), 0)

