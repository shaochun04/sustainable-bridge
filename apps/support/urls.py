from django.urls import path

from . import views

app_name = "support"
urlpatterns = [path("", views.report_list, name="list"), path("new/", views.report_create, name="create")]

