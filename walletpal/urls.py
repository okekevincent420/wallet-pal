from django.urls import path

from . import views

urlpatterns = [
    path("summary/", views.expense_summary, name="expense_summary"),
    path("login", views.login_view, name="login"),
    path("logout", views.logout_view, name="logout"),
    path("register", views.register, name="register"),
    path("expenses", views.expense_list, name="expense_list"),
    path("add", views.add_expense, name="add_expense"),
    path("<int:expense_id>/edit", views.edit_expense, name="edit_expense"),
    path("<int:expense_id>/delete", views.delete_expense, name="delete_expense"),
    path("", views.expense_summary, name="home"),
]
