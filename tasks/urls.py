# tasks/urls.py  # Arr, this be the map room—defines URL patterns like ports on a chart, connectin’ requests to views!
from django.urls import path, include  # Include for nestin’ routers, like hidin’ a map inside another
from rest_framework.routers import DefaultRouter  # DRF router for API magic, auto-generatin’ paths like a spellbook
from . import views  # Import yer views—fetch the crew!

router = DefaultRouter()  # The router be a clever contraption, buildin’ API routes without manual labor
router.register(r'tasks', views.TaskViewSet, basename='task')  # Registers tasks—basename 'task' tells it how to name URLs, like labelin’ yer rum barrels

urlpatterns = [
    # API nest—include the router at /api/, like a hidden cove for JSON treasures
    path('api/', include(router.urls)),  # Now /api/tasks/ works for list, /api/tasks/1/ for detail—arr, this fixes the 404 in test_api_task_list (line 43), where the client gets /api/tasks/ and expects 200, but was hittin’ empty air!

    # Yer HTML view paths—keep 'em separate from API, like dividin’ the deck from the hold
    path('projects/', views.ProjectListView.as_view(), name='project_list'),
    path('project/<int:pk>/', views.ProjectDetailView.as_view(), name='project_detail'),
    path('project/create/', views.ProjectCreateView.as_view(), name='project_create'),
    path('project/<int:pk>/update/', views.ProjectUpdateView.as_view(), name='project_update'),
    path('project/<int:pk>/delete/', views.ProjectDeleteView.as_view(), name='project_delete'),
    path('project/<int:project_id>/checkout/', views.mock_payment, name='mock_payment'),

    path('', views.TaskListView.as_view(), name='task_list'),
    path('task/<int:pk>/', views.TaskDetailView.as_view(), name='task_detail'),
    path('task/create/', views.TaskCreateView.as_view(), name='task_create'),
    path('task/<int:pk>/update/', views.TaskUpdateView.as_view(), name='task_update'),
    path('task/<int:pk>/delete/', views.TaskDeleteView.as_view(), name='task_delete'),
]