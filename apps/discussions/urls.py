from django.urls import path

from . import views

app_name = "discussions"
urlpatterns = [
    path("", views.thread_list, name="list"),
    path("new/", views.thread_create, name="create"),
    path("mine/", views.my_threads, name="mine"),
    path("<int:pk>/", views.thread_detail, name="detail"),
    path("<int:pk>/edit/", views.thread_edit, name="edit"),
    path("<int:pk>/delete/", views.thread_delete, name="delete"),
    path("<int:thread_id>/reply/", views.reply_create, name="reply_create"),
    path("reply/<int:pk>/edit/", views.reply_edit, name="reply_edit"),
    path("reply/<int:pk>/delete/", views.reply_delete, name="reply_delete"),
]

