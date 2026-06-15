from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from apps.discussions.forms import ReplyForm, ThreadForm
from apps.discussions.models import DiscussionThread

from .forms import BookCopyForm, ConditionPhotoForm
from .models import BookCopy, Category, SearchLog


def book_list(request):
    copies = BookCopy.objects.select_related("book", "book__category", "course", "owner")
    q = request.GET.get("q", "").strip()
    category = request.GET.get("category", "")
    status = request.GET.get("status", "")
    if q:
        copies = copies.filter(Q(book__title__icontains=q) | Q(book__isbn__icontains=q) | Q(course__name__icontains=q) | Q(course__department__name__icontains=q))
        SearchLog.objects.create(user=request.user if request.user.is_authenticated else None, keyword=q)
    if category:
        copies = copies.filter(book__category_id=category)
    if status:
        copies = copies.filter(status=status)
    return render(request, "catalog/book_list.html", {"copies": copies, "categories": Category.objects.all(), "q": q})


def book_detail(request, pk):
    copy = get_object_or_404(BookCopy.objects.select_related("book", "owner", "course"), pk=pk)
    threads = copy.discussion_threads.select_related("author").prefetch_related("replies")
    return render(request, "catalog/book_detail.html", {"copy": copy, "threads": threads, "thread_form": ThreadForm()})


@login_required
def book_create(request):
    form = BookCopyForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        copy = form.save(owner=request.user)
        messages.success(request, "書籍已上架。")
        return redirect("catalog:detail", pk=copy.pk)
    return render(request, "catalog/book_form.html", {"form": form, "title": "上架書籍"})


@login_required
def book_edit(request, pk):
    copy = get_object_or_404(BookCopy, pk=pk)
    if copy.owner != request.user:
        raise PermissionDenied
    form = BookCopyForm(request.POST or None, request.FILES or None, instance=copy)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "書籍資料已更新。")
        return redirect("catalog:detail", pk=copy.pk)
    return render(request, "catalog/book_form.html", {"form": form, "title": "編輯書籍"})


@login_required
def photo_add(request, pk):
    copy = get_object_or_404(BookCopy, pk=pk, owner=request.user)
    form = ConditionPhotoForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        photo = form.save(commit=False)
        photo.book_copy = copy
        photo.save()
        return redirect("catalog:detail", pk=pk)
    return render(request, "catalog/photo_form.html", {"form": form, "copy": copy})

