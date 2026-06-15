from django import forms

from .models import DiscussionReply, DiscussionThread


class ThreadForm(forms.ModelForm):
    class Meta:
        model = DiscussionThread
        fields = ("title", "content")


class ReplyForm(forms.ModelForm):
    class Meta:
        model = DiscussionReply
        fields = ("content",)

