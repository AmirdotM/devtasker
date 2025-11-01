from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Task, Project
from .forms import TaskForm
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .serializers import TaskSerializer
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from django.utils import timezone

@login_required
def task_list(request):
    """
    Only show tasks belongin’ to the logged-in user.
    Why? Permissions keep data private—security first!
    """
    tasks = Task.objects.filter(owner=request.user).order_by('due_date')
    return render(request, 'tasks/task_list.html', {'tasks': tasks})

@login_required
def task_detail(request, pk):
    task = get_object_or_404(Task, pk=pk, owner=request.user)
    return render(request, 'tasks/task_detail.html', {'task': task})

@login_required
def task_create(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.owner = request.user  # Set owner
            task.save()
            return redirect('task_list')
    else:
        form = TaskForm()
    return render(request, 'tasks/task_create.html', {'form': form})




class TaskViewSet(viewsets.ModelViewSet):
    """
    API endpoint for tasks—CRUD via REST.
    Why? ViewSets simplify API logic, auto-handlin’ list, detail, etc.
    """
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]
    queryset = Task.objects.all()

    def get_queryset(self):
        # Only return tasks for the authenticated user
        return Task.objects.filter(owner=self.request.user)
    
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def mock_payment(request, project_id):
    """
    Arr, a mock payment gateway for 'completing' a project—like checkout in e-commerce!
    Why? Simulates payment success/failure for testin’, no real connections—just random outcome.
    """
    project = get_object_or_404(Project, pk=project_id, owner=request.user)
    import random  # For mock randomness
    if random.choice([True, False]):  # 50% success rate for testin’
        project.is_completed = True
        project.completed_at = timezone.now()
        project.save()
        return Response({'status': 'success', 'message': 'Project completed—payment mocked, arr!'})
    else:
        return Response({'status': 'failure', 'message': 'Mock payment failed—try again, matey!'}, status=400)