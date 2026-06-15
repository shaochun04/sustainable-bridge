from django.urls import path

from . import views

app_name = "catalog"
urlpatterns = [
    path("", views.book_list, name="list"),
    path("new/", views.book_create, name="create"),
    path("<int:pk>/", views.book_detail, name="detail"),
    path("<int:pk>/edit/", views.book_edit, name="edit"),
    path("<int:pk>/photos/new/", views.photo_add, name="photo_add"),
]

