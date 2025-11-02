from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import *
from . import views

router = DefaultRouter()
router.register(r'tasks', views.TaskViewSet , basename='task')

urlpatterns = [
# Project routes—like main harbors for yer e-commerce flair (projects as carts)
    path('projects/', ProjectListView.as_view(), name='project_list'),  # List view—spy all yer projects, filtered by user like a private ledger
    path('project/<int:pk>/', ProjectDetailView.as_view(), name='project_detail'),  # Detail—zoom in on one project, with pk as the key, like openin’ a chest
    path('project/create/', ProjectCreateView.as_view(), name='project_create'),  # Create—new project form, success redirects to list like returnin’ to port
    path('project/<int:pk>/update/', ProjectUpdateView.as_view(), name='project_update'),  # Update—edit form, pk ensures ye own it, security like a locked hold
    path('project/<int:pk>/delete/', ProjectDeleteView.as_view(), name='project_delete'),  # Delete—scuttle a project, with confirmation to avoid regrets
    path('project/<int:project_id>/checkout/', mock_payment, name='mock_payment'),  # Mock payment—POST here to "pay" and complete, testin’ without real gold

    # Task routes—similar to projects, for consistency like matchin’ sails on a fleet
    path('', TaskListView.as_view(), name='task_list'),  # Root URL for tasks, like the main deck
    path('task/<int:pk>/', TaskDetailView.as_view(), name='task_detail'),
    path('task/create/', TaskCreateView.as_view(), name='task_create'),
    path('task/<int:pk>/update/', TaskUpdateView.as_view(), name='task_update'),
    path('task/<int:pk>/delete/', TaskDeleteView.as_view(), name='task_delete'),
]