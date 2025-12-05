"""Views for the `tasks` application.

This module implements class-based views for Project and Task CRUD operations
and provides a small DRF viewset for task APIs. It also contains a
mock payment endpoint used for testing/demo purposes.
"""

from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Project, Task, Priority
from .forms import ProjectForm, TaskForm
from .serializers import TaskSerializer
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
import random
from django.utils import timezone

class ProjectCreateView(CreateView):
    """Create a new Project.

    The view sets the current user as the project's owner before saving.
    """
    model = Project
    form_class = ProjectForm
    template_name = 'tasks/project_form.html'
    success_url = reverse_lazy('project_list')

    def form_valid(self, form):
        # Set the owner to the requesting user to avoid orphaned projects.
        form.instance.owner = self.request.user
        return super().form_valid(form)

class ProjectListView(LoginRequiredMixin, ListView):
    """List projects owned by the authenticated user.

    The queryset is filtered by `owner=self.request.user` and ordered by
    `-created_at` (newest first). Pagination is enabled.
    """
    model = Project
    template_name = 'tasks/project_list.html'
    context_object_name = 'projects'
    paginate_by = 10

    def get_queryset(self):
        return Project.objects.filter(owner=self.request.user).order_by('-created_at')

class ProjectDetailView(LoginRequiredMixin, DetailView):
    """Display details for a single project.

    The view restricts access to the project's owner and adds related tasks to
    the template context under the `tasks` key.
    """
    model = Project
    template_name = 'tasks/project_detail.html'
    context_object_name = 'project'

    def get_queryset(self):
        return Project.objects.filter(owner=self.request.user)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['tasks'] = self.object.tasks.all()
        return context

class ProjectUpdateView(LoginRequiredMixin, UpdateView):
    """Update an existing project and redirect to the project list on success."""
    model = Project
    form_class = ProjectForm
    template_name = 'tasks/project_form.html'
    success_url = reverse_lazy('project_list')

    def get_queryset(self):
        return Project.objects.filter(owner=self.request.user)

class ProjectDeleteView(LoginRequiredMixin, DeleteView):
    """Confirm and delete a project owned by the requesting user."""
    model = Project
    template_name = 'tasks/project_confirm_delete.html'
    success_url = reverse_lazy('project_list')

    def get_queryset(self):
        return Project.objects.filter(owner=self.request.user)

# Task views

class TaskListView(LoginRequiredMixin, ListView):
    """List tasks for the authenticated user, optionally filtered by project."""
    model = Task
    template_name = 'tasks/task_list.html'
    context_object_name = 'tasks'
    paginate_by = 10

    def get_queryset(self):
        return Task.objects.filter(owner=self.request.user).order_by('due_date')

class TaskDetailView(LoginRequiredMixin, DetailView):
    """Display detailed information for a single task owned by the user."""
    model = Task
    template_name = 'tasks/task_detail.html'
    context_object_name = 'task'

    def get_queryset(self):
        return Task.objects.filter(owner=self.request.user)

class TaskCreateView(LoginRequiredMixin, CreateView):
    """Create a new task and associate it with the requesting user."""
    model = Task
    form_class = TaskForm
    template_name = 'tasks/task_form.html'
    success_url = reverse_lazy('task_list')

    def form_valid(self, form):
        # Ensure the created task is assigned to the current user.
        form.instance.owner = self.request.user
        return super().form_valid(form)

    def get_form_kwargs(self):
        # Pass the requesting user to the form so fields (e.g. project choices)
        # can be limited to that user's related objects.
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user
        return kwargs

class TaskUpdateView(LoginRequiredMixin, UpdateView):
    """Update a task owned by the requesting user."""
    model = Task
    form_class = TaskForm
    template_name = 'tasks/task_form.html'
    success_url = reverse_lazy('task_list')

    def get_queryset(self):
        return Task.objects.filter(owner=self.request.user)

class TaskDeleteView(LoginRequiredMixin, DeleteView):
    """Confirm and delete a task owned by the requesting user."""
    model = Task
    template_name = 'tasks/task_confirm_delete.html'
    success_url = reverse_lazy('task_list')

    def get_queryset(self):
        return Task.objects.filter(owner=self.request.user)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def mock_payment(request, project_id):
    """A simple mock payment endpoint used for testing/demo.

    This endpoint randomly simulates success or failure and, on success,
    marks the specified project as completed. It verifies the requesting
    user is the owner of the project.
    """
    project = get_object_or_404(Project, pk=project_id, owner=request.user)
    if random.choice([True, False]):
        project.is_completed = True
        project.completed_at = timezone.now()
        project.save()
        return Response({'status': 'success', 'message': 'Project completed (mock).'})
    else:
        return Response({'status': 'failure', 'message': 'Mock payment failed.'}, status=400)


class TaskViewSet(viewsets.ModelViewSet):
    """DRF viewset providing CRUD operations for Task objects.

    Access is restricted to authenticated users. The queryset is filtered to
    return only tasks owned by the requesting user. On create, the owner is
    automatically set to the requesting user.
    """
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]
    queryset = Task.objects.all()

    def get_queryset(self):
        return Task.objects.filter(owner=self.request.user).order_by('due_date')

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)
