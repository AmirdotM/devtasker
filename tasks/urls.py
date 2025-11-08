# tasks/urls.py  # Arr, the URL navigator—the compass pointin' to views like stars guidin' a ship through night! We'll clean duplicates, standardize on class views for scalability (like upgradin' from rowboat to galleon), and order logically: API first (the hidden cove), then HTML paths (the open seas).
from django.urls import path, include  # Path for routes, include for nestin' like hidin' treasure in a chest
from rest_framework.routers import DefaultRouter  # DRF router—auto-maps API paths like a magic quill
from . import views  # Import views, like callin' the crew—now all class-based for consistency, arr!

router = DefaultRouter()  # The API helmsman—registers viewsets, generatin' /api/tasks/ for list, /api/tasks/1/ for detail like clockwork
router.register(r'tasks', views.TaskViewSet)  # Hooks the TaskViewSet—yer API endpoints ready to plunder JSON requests

urlpatterns = [
    # API routes first—the backend buccaneers, hidden at /api/ like a secret bay
    path('api/', include(router.urls)),  # Includes all auto-generated API paths—fixes any 404 in tests, as /api/tasks/ now responds with 200 if authenticated
    path('api/auth/', include('rest_framework.urls')),  # DRF built-in auth, like a key to the API hold

    # Mock payment API—yer e-commerce flair, a function view for simplicity like a quick dagger draw
    path('project/<int:project_id>/checkout/', views.mock_payment, name='mock_payment'),  # POST here to "pay" and complete a project, random as a storm

    # HTML class-based views—the frontend fleet, clean and conflict-free! Dropped duplicate function views—class ones be more robust, with mixins for auth like armor on a knight
    path('', views.TaskListView.as_view(), name='task_list'),  # Root lands on task list—the landing page, no more duplicate with 'tasks/'
    path('task/<int:pk>/', views.TaskDetailView.as_view(), name='task_detail'),  # Detail by pk, zoomin' in secure
    path('task/create/', views.TaskCreateView.as_view(), name='task_create'),  # Create path—yer button's anchor, now unique and class-based for form magic
    path('task/<int:pk>/update/', views.TaskUpdateView.as_view(), name='task_update'),  # Update by pk, editin' with ease
    path('task/<int:pk>/delete/', views.TaskDeleteView.as_view(), name='task_delete'),  # Delete with confirm, scuttlin' safe

    # Project routes—similar clean riggin', no duplicates, all class-based for harmony like a shanty chorus
    path('projects/', views.ProjectListView.as_view(), name='project_list'),  # List projects, clear and filtered
    path('project/<int:pk>/', views.ProjectDetailView.as_view(), name='project_detail'),  # Detail with tasks inside
    path('project/create/', views.ProjectCreateView.as_view(), name='project_create'),  # Create, form fresh as a breeze
    path('project/<int:pk>/update/', views.ProjectUpdateView.as_view(), name='project_update'),  # Update, mendin' the course
    path('project/<int:pk>/delete/', views.ProjectDeleteView.as_view(), name='project_delete'),  # Delete, sendin' to Davy Jones
]