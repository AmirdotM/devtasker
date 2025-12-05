"""URL routes for the `tasks` app.

This module registers API routes (DRF viewsets) and the HTML views (class-based views)
used by the web UI. API endpoints are mounted under `/api/` and HTML views are
registered at the app root for browser access.
"""

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views


router = DefaultRouter()
router.register(r'tasks', views.TaskViewSet)

urlpatterns = [
    # API routes (DRF router + auth)
    path('api/', include(router.urls)),
    path('api/auth/', include('rest_framework.urls')),

    # Mock payment endpoint (used for testing / demo purposes)
    path('project/<int:project_id>/checkout/', views.mock_payment, name='mock_payment'),

    # HTML views (class-based views)
    path('', views.TaskListView.as_view(), name='task_list'),
    path('task/<int:pk>/', views.TaskDetailView.as_view(), name='task_detail'),
    path('task/create/', views.TaskCreateView.as_view(), name='task_create'),
    path('task/<int:pk>/update/', views.TaskUpdateView.as_view(), name='task_update'),
    path('task/<int:pk>/delete/', views.TaskDeleteView.as_view(), name='task_delete'),

    # Project routes
    path('projects/', views.ProjectListView.as_view(), name='project_list'),
    path('project/<int:pk>/', views.ProjectDetailView.as_view(), name='project_detail'),
    path('project/create/', views.ProjectCreateView.as_view(), name='project_create'),
    path('project/<int:pk>/update/', views.ProjectUpdateView.as_view(), name='project_update'),
    path('project/<int:pk>/delete/', views.ProjectDeleteView.as_view(), name='project_delete'),
]