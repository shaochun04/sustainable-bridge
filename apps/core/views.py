from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from apps.catalog.models import BookCopy
from apps.discussions.models import DiscussionThread

from .models import Notification


def home(request):
    return render(request, "core/home.html", {
        "latest_books": BookCopy.objects.select_related("book", "owner").order_by("-created_at")[:6],
        "latest_threads": DiscussionThread.objects.filter(thread_type=DiscussionThread.Type.GENERAL).select_related("author")[:5],
    })


@login_required
def notification_list(request):
    notifications = request.user.notifications.all()
    notifications.update(is_read=True)
    return render(request, "core/notifications.html", {"notifications": notifications})


@login_required
def notification_open(request, pk):
    item = get_object_or_404(Notification, pk=pk, recipient=request.user)
    item.is_read = True
    item.save(update_fields=["is_read"])
    return redirect(item.url or "core:home")

