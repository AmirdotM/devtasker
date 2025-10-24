# tasks/urls.py
from django.urls import path
from . import views  # Import views from the same app

urlpatterns = [
    path('', views.task_list, name='task_list'),  # Root URL: lists all tasks
    path('task/<int:pk>/', views.task_detail, name='task_detail'),  # Detail view with primary key (pk) arg
]