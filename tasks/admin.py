# tasks/admin.py
from django.contrib import admin
from .models import Task

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    """
    Register model in admin—now ye can CRUD via /admin/.
    Customize list: show fields, filter, search.
    """
    list_display = ('title', 'due_date', 'is_completed')  # Columns in list view
    list_filter = ('is_completed',)  # Filters on sidebar
    search_fields = ('title', 'description')  # Search bar