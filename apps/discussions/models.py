from django.conf import settings
from django.db import models
from django.urls import reverse
from django.utils import timezone


class DiscussionThread(models.Model):
    class Type(models.TextChoices):
        GENERAL = "GENERAL", "全站討論"
        BOOK = "BOOK", "書籍留言"

    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="discussion_threads")
    title = models.CharField(max_length=150)
    content = models.TextField()
    thread_type = models.CharField(max_length=10, choices=Type.choices, default=Type.GENERAL, db_index=True)
    book_copy = models.ForeignKey("catalog.BookCopy", on_delete=models.CASCADE, null=True, blank=True, related_name="discussion_threads")
    view_count = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    latest_activity_at = models.DateTimeField(default=timezone.now, db_index=True)

    class Meta:
        ordering = ["-latest_activity_at"]

    def get_absolute_url(self):
        return reverse("discussions:detail", args=[self.pk])

    def __str__(self):
        return self.title


class DiscussionReply(models.Model):
    thread = models.ForeignKey(DiscussionThread, on_delete=models.CASCADE, related_name="replies")
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="discussion_replies")
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["created_at"]

