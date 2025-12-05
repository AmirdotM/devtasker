"""Admin registration for `tasks` models."""

from django.contrib import admin
from .models import Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    """Admin settings for Task model: list display, filters and search."""
    list_display = ('title', 'due_date', 'is_completed')
    list_filter = ('is_completed',)
    search_fields = ('title', 'description')