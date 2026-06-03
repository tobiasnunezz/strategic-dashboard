from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("objective/<int:pk>/", views.objective_detail, name="objective_detail"),
    path("objective/create/", views.objective_create, name="objective_create"),
    path("progress/<int:kr_pk>/", views.update_progress, name="update_progress"),
]
