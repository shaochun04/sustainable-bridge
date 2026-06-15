from django.urls import path

from . import views

app_name = "loans"
urlpatterns = [
    path("", views.loan_list, name="list"),
    path("borrow/<int:book_copy_id>/", views.borrow, name="borrow"),
    path("<int:pk>/", views.loan_detail, name="detail"),
    path("<int:pk>/return/", views.return_loan, name="return"),
]

