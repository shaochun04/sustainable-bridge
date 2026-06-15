from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.db.models import F, Q
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from apps.catalog.models import BookCopy
from apps.core.models import Notification

from .forms import ReplyForm, ThreadForm
from .models import DiscussionReply, DiscussionThread


def thread_list(request):
    q = request.GET.get("q", "").strip()
    threads = DiscussionThread.objects.filter(thread_type=DiscussionThread.Type.GENERAL).select_related("author")
    if q:
        threads = threads.filter(Q(title__icontains=q) | Q(content__icontains=q))
    return render(request, "discussions/thread_list.html", {"threads": threads, "q": q})


def thread_detail(request, pk):
    thread = get_object_or_404(DiscussionThread.objects.select_related("author", "book_copy__book").prefetch_related("replies__author"), pk=pk)
    DiscussionThread.objects.filter(pk=pk).update(view_count=F("view_count") + 1)
    thread.view_count += 1
    return render(request, "discussions/thread_detail.html", {"thread": thread, "reply_form": ReplyForm()})


@login_required
def thread_create(request):
    book_copy = get_object_or_404(BookCopy, pk=request.GET["book"]) if request.GET.get("book") else None
    form = ThreadForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        thread = form.save(commit=False)
        thread.author = request.user
        thread.book_copy = book_copy
        thread.thread_type = DiscussionThread.Type.BOOK if book_copy else DiscussionThread.Type.GENERAL
        thread.save()
        return redirect(thread)
    return render(request, "discussions/thread_form.html", {"form": form, "book_copy": book_copy, "title": "新增討論"})


def _author_or_staff(user, obj):
    if obj.author != user and not user.is_staff:
        raise PermissionDenied


@login_required
def thread_edit(request, pk):
    thread = get_object_or_404(DiscussionThread, pk=pk)
    _author_or_staff(request.user, thread)
    form = ThreadForm(request.POST or None, instance=thread)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect(thread)
    return render(request, "discussions/thread_form.html", {"form": form, "title": "編輯討論"})


@login_required
def thread_delete(request, pk):
    thread = get_object_or_404(DiscussionThread, pk=pk)
    _author_or_staff(request.user, thread)
    if request.method == "POST":
        target = ("catalog:detail", thread.book_copy_id) if thread.book_copy_id else ("discussions:list",)
        thread.delete()
        messages.success(request, "討論已刪除。")
        return redirect(*target)
    return render(request, "confirm_delete.html", {"object": thread})


@login_required
def reply_create(request, thread_id):
    thread = get_object_or_404(DiscussionThread, pk=thread_id)
    form = ReplyForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        reply = form.save(commit=False)
        reply.thread = thread
        reply.author = request.user
        reply.save()
        thread.latest_activity_at = timezone.now()
        thread.save(update_fields=["latest_activity_at"])
        if thread.author != request.user:
            Notification.objects.create(recipient=thread.author, message=f"{request.user} 回覆了「{thread.title}」。", url=thread.get_absolute_url())
    return redirect(thread)


@login_required
def reply_edit(request, pk):
    reply = get_object_or_404(DiscussionReply, pk=pk)
    _author_or_staff(request.user, reply)
    form = ReplyForm(request.POST or None, instance=reply)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect(reply.thread)
    return render(request, "discussions/reply_form.html", {"form": form})


@login_required
def reply_delete(request, pk):
    reply = get_object_or_404(DiscussionReply, pk=pk)
    _author_or_staff(request.user, reply)
    thread = reply.thread
    if request.method == "POST":
        reply.delete()
        return redirect(thread)
    return render(request, "confirm_delete.html", {"object": reply})


@login_required
def my_threads(request):
    return render(request, "discussions/my_threads.html", {"threads": request.user.discussion_threads.all(), "replies": request.user.discussion_replies.select_related("thread")})

