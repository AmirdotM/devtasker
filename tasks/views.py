# tasks/views.py
from django.shortcuts import render, get_object_or_404 , redirect  # Shortcuts for renderin' templates and fetchin' objects safely
from .models import Task  # Import our model
from .forms import TaskForm

def task_list(request):

    tasks = Task.objects.all().order_by('due_date')  # Basic QuerySet: all tasks, ordered by due date
    return render(request, 'tasks/task_list.html', {'tasks': tasks})  # Render template with context

def task_detail(request, pk):

    task = get_object_or_404(Task, pk=pk)  # Safe fetch with QuerySet under the hood
    return render(request, 'tasks/task_detail.html', {'task': task})

def task_create(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)  # Bind data from request
        if form.is_valid():  # Validate—Django checks field types, etc.
            form.save()  # Save to DB—magic!
            return redirect('task_list')  # Redirect to list
    else:
        form = TaskForm()  # Empty form for GET
    return render(request, 'tasks/task_create.html', {'form': form})