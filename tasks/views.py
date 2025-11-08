# tasks/views.py  # Arr, the heart of the ship—views be the captains callin’ the shots, handlin’ requests and renderin’ responses like directin’ a battle!
from django.contrib.auth.decorators import login_required  # For function views, but we'll use mixin for classes—like a guard at the gangplank
from django.contrib.auth.mixins import LoginRequiredMixin  # Mixin for class views, ensurin’ only logged-in swabs aboard
from django.shortcuts import render, get_object_or_404, redirect  # Shortcuts like a quick cutlass slash—fetch objects or redirect
from django.urls import reverse_lazy  # Lazy reverse for class views, like plottin’ a course without rushin’
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView  # Generic classes—the mighty fleet, handlin’ CRUD with grace
from rest_framework import viewsets  # If ye have APIs, keep 'em; else, ignore like old sea tales
from rest_framework.permissions import IsAuthenticated  # For API security, like a locked chest
from .models import Project, Task, Priority  # Import models—like summonin’ the cargo from the hold
from .forms import ProjectForm, TaskForm  # Assume TaskForm similar to ProjectForm; if not, craft it below
from .serializers import TaskSerializer  # For APIs, if ye be usin’ 'em
from rest_framework.decorators import api_view, permission_classes  # For the mock payment API
from rest_framework.response import Response  # For API responses, like sendin’ a message in a bottle
import random  # For mock payment randomness, like flippin’ a coin for fate
from django.utils import timezone  # For timestamps, like markin’ the log with the hour

class ProjectCreateView(CreateView):
    model = Project
    form_class = ProjectForm
    template_name = 'tasks/project_form.html'  # Create a simple form template similar to signup
    success_url = reverse_lazy('project_list')

    def form_valid(self, form):
        form.instance.owner = self.request.user  # Assign owner, like claimin’ a new island
        return super().form_valid(form)

class ProjectListView(LoginRequiredMixin, ListView):
    """
    Arr, lists projects for the logged-in user—like spyin’ yer treasure chests from the crow's nest!
    Why? Filters by owner to keep it private, uses ListView's magic to fetch and paginate like a well-organized manifest.
    """
    model = Project  # Ties to Project model, auto-fetchin’ all like haulin’ in the net
    template_name = 'tasks/project_list.html'  # Our fancy template, renderin’ the list with Bootstrap flair
    context_object_name = 'projects'  # Renames the queryset in template—'projects' instead of 'object_list', clearer like a labeled map
    paginate_by = 10  # Pages 'em 10 per view, like dividin’ the loot to avoid overload

    def get_queryset(self):
        # Arr, custom queryset—only yer own projects, filtered by user like a secret code
        return Project.objects.filter(owner=self.request.user).order_by('-created_at')  # Newest first, like fresh plunder on top

class ProjectDetailView(LoginRequiredMixin, DetailView):
    """
    Arr, details a single project—like openin’ a chest to count the gold!
    Why? DetailView auto-fetches by pk, ensures ownership to prevent spyin’, renders with context for tasks inside.
    """
    model = Project  # Links to Project, fetchin’ by pk like a key to a lock
    template_name = 'tasks/project_detail.html'  # Create this template similar to list, showin’ title, desc, and related tasks table
    context_object_name = 'project'  # Names the object in template, clear as a bell

    def get_queryset(self):
        # Security hook—only yer own, or 404 like a hidden cove
        return Project.objects.filter(owner=self.request.user)

    def get_context_data(self, **kwargs):
        # Arr, extra context—like addin’ tasks to the detail view, showin’ the cargo in the chest
        context = super().get_context_data(**kwargs)
        context['tasks'] = self.object.tasks.all()  # Related tasks via reverse relation, ordered perhaps by due_date
        return context

class ProjectUpdateView(LoginRequiredMixin, UpdateView):
    """
    Arr, updates a project—like mendin’ a sail after a storm!
    Why? UpdateView handles form renderin’ and savin’, auto-populates with instance data, ensures ownership.
    """
    model = Project
    form_class = ProjectForm  # Our form, validatin’ inputs like a strict bosun
    template_name = 'tasks/project_form.html'  # Reuse form template for create/update, with {% if object %}Edit{% else %}Create{% endif %} in title
    success_url = reverse_lazy('project_list')  # Redirect to list after save, like returnin’ to port

    def get_queryset(self):
        return Project.objects.filter(owner=self.request.user)  # Only yers to edit, arr!

class ProjectDeleteView(LoginRequiredMixin, DeleteView):
    """
    Arr, deletes a project—like scuttlin’ a leaky boat!
    Why? DeleteView handles confirmation and removal, ensures ownership to avoid foul play.
    """
    model = Project
    template_name = 'tasks/project_confirm_delete.html'  # Simple template with "Are ye sure?" and form POST for delete
    success_url = reverse_lazy('project_list')  # Back to list after the deed

    def get_queryset(self):
        return Project.objects.filter(owner=self.request.user)  # Only yers to delete, like burnin’ yer own map

# Task Views – The Product Pirates, Handlin’ Individual Tasks Like Items in a Cart
# (Similar structure, arr—consistency be key, like matchin’ yer crew's uniforms!)

class TaskListView(LoginRequiredMixin, ListView):
    """
    Arr, lists tasks for the logged-in user—like listin’ yer daily plunder!
    Why? Filters by owner, perhaps by project if filtered, uses ListView for pagin’ and simplicity.
    """
    model = Task
    template_name = 'tasks/task_list.html'
    context_object_name = 'tasks'
    paginate_by = 10

    def get_queryset(self):
        return Task.objects.filter(owner=self.request.user).order_by('due_date')  # Due soon first, like prioritizin’ raids

class TaskDetailView(LoginRequiredMixin, DetailView):
    """
    Arr, details a single task—like inspectin’ a shiny dubloon!
    Why? Shows all fields, ensures ownership.
    """
    model = Task
    template_name = 'tasks/task_detail.html'
    context_object_name = 'task'

    def get_queryset(self):
        return Task.objects.filter(owner=self.request.user)

# tasks/views.py  # ... existin' imports and other views ...

class TaskCreateView(LoginRequiredMixin, CreateView):
    """
    Arr, the view for craftin' a new task—like forgin' a quest in the captain's log!
    Why? CreateView auto-renders form on GET, saves on POST—mixin requires login, success_url redirects like a favorable wind.
    """
    model = Task  # The model we're buildin', like the ship's blueprint
    form_class = TaskForm  # Yer form, validatin' fields like a bosun inspectin' ropes
    template_name = 'tasks/task_form.html'  # The template with form.as_p—yer frontend canvas
    success_url = reverse_lazy('task_list')  # Back to list after save, like dockin' after a voyage

    def form_valid(self, form):
        """
        Arr, overrides to set owner—like signin' yer name on the manifest!
        Why? Ensures the task be tied to the user, avoidin' orphan entries driftin' in the DB like lost bottles.
        """
        form.instance.owner = self.request.user  # Claims it as yers, arr—fixes any null owner errors on submit
        return super().form_valid(form)  # Proceeds with save, smooth as a calm sea

    def get_form_kwargs(self):
        """
        Arr, optional override—passes extra context to form, like filterin' projects to user's own.
        Why? If TaskForm has project field, this limits choices to yer projects, like keepin' the map to yer treasures.
        """
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user  # Pass user to form for queryset filterin' (if ye customize TaskForm init)
        return kwargs

class TaskUpdateView(LoginRequiredMixin, UpdateView):
    """
    Arr, updates a task—like sharpenin’ an old blade!
    Why? Edits fields, ensures ownership.
    """
    model = Task
    form_class = TaskForm
    template_name = 'tasks/task_form.html'
    success_url = reverse_lazy('task_list')

    def get_queryset(self):
        return Task.objects.filter(owner=self.request.user)

class TaskDeleteView(LoginRequiredMixin, DeleteView):
    """
    Arr, deletes a task—like tossin’ a bad apple overboard!
    Why? Confirmation, removal, ownership check.
    """
    model = Task
    template_name = 'tasks/task_confirm_delete.html'
    success_url = reverse_lazy('task_list')

    def get_queryset(self):
        return Task.objects.filter(owner=self.request.user)

# Arr, the mock_payment view from before—keep it for the API checkout, testin’ completion like a e-commerce wager
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def mock_payment(request, project_id):
    """
    Arr, a mock payment gateway for 'completing' a project—like checkout in e-commerce!
    Why? Simulates payment success/failure for testin’, no real connections—just random outcome.
    """
    project = get_object_or_404(Project, pk=project_id, owner=request.user)
    import random  # For mock randomness, like flippin’ a coin
    if random.choice([True, False]):  # 50% success rate for testin’
        project.is_completed = True
        project.completed_at = timezone.now()
        project.save()
        return Response({'status': 'success', 'message': 'Project completed—payment mocked, arr!'})
    else:
        return Response({'status': 'failure', 'message': 'Mock payment failed—try again, matey!'}, status=400)
    


# Arr, the TaskViewSet—the DRF powerhouse for API CRUD on tasks, like a cannon battery firin’ on all cylinders!
class TaskViewSet(viewsets.ModelViewSet):
    """
    Arr, the API viewset for tasks—like a crow's nest overlookin’ the seas, handlin’ list/create/update/delete with DRF magic!
    Why? ModelViewSet auto-provides the full CRUD suite, serializes with TaskSerializer for JSON treasure, and filters by owner for security—preventin’ other pirates from spyin’ yer tasks.
    This fixes the AttributeError by givin’ the router what it be callin’ for, like deliverin’ the rum to a thirsty crew.
    """
    serializer_class = TaskSerializer  # The alchemist that turns Task models to JSON and back, handlin’ validation like a strict quartermaster
    permission_classes = [IsAuthenticated]  # Only authenticated users—arr, no anonymous swabs allowed aboard this API!
    queryset = Task.objects.all()  # Fetch all tasks, like a pirate's treasure map
    def get_queryset(self):
        """
        Arr, custom queryset—fetches only the logged-in user's tasks, ordered by due date like prioritizin’ raids.
        Why? Security first; without this, any rogue could list all tasks—bad as a hole in the hull!
        """
        return Task.objects.filter(owner=self.request.user).order_by('due_date')  # Yer tasks only, sorted for urgency, arr!

    def perform_create(self, serializer):
        """
        Arr, overrides create to auto-assign the owner—like stampin’ yer name on newly plundered gold.
        Why? Ensures every task be claimed by the user, preventin’ orphan tasks floatin’ in the database like derelict wrecks.
        """
        serializer.save(owner=self.request.user)  # Saves with owner set, smooth as a well-oiled winch
