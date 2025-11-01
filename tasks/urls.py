from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'tasks', views.TaskViewSet)

urlpatterns = [
    path('', views.task_list, name='task_list'),
    path('task/<int:pk>/', views.task_detail, name='task_detail'),
    path('create/', views.task_create, name='task_create'),
    path('api/', include(router.urls)),  # API endpoints
    path('api/auth/', include('rest_framework.urls')),  # DRF login/logout
    path('project/<int:project_id>/checkout/', views.mock_payment, name='mock_payment'),
]