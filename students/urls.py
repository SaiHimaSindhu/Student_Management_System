"""URL routes for the students app."""
from django.urls import path
from . import api_views

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("login/", views.login_view, name="login"),
    path("signup/", views.signup_view, name="signup"),
    path("logout/", views.logout_view, name="logout"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("students/", views.view_students, name="view_students"),
    path("students/add/", views.add_student, name="add_student"),
    path("students/<int:pk>/edit/", views.edit_student, name="edit_student"),
    path("students/<int:pk>/delete/", views.delete_student, name="delete_student"),
    path("profile/", views.profile, name="profile"),
    path("api/students/", api_views.student_list_api, name="student_list_api"),
    path("api/students/create/",api_views.student_create_api,name="student_create_api"),
    path("api/students/<int:student_id>/update/",api_views.student_update_api,name="student_update_api"),
    path("api/students/<int:student_id>/delete/",api_views.student_delete_api,name="student_delete_api"),
]
