from celery import shared_task
from django.core.mail import send_mail
from django.contrib.auth import get_user_model
from .models import Task
from django.utils import timezone
from datetime import timedelta

@shared_task
def send_due_task_reminders():
    """
    Arr, the nightly bosun—scans for tasks due tomorrow and sends reminders!
    """
    tomorrow = timezone.now().date() + timedelta(days=1)
    due_tasks = Task.objects.filter(due_date=tomorrow, is_completed=False, owner__isnull=False)
    
    for task in due_tasks.distinct():
        send_mail(
            subject=f"Arr! Task '{task.title}' be due tomorrow!",
            message=f"Ahoy {task.owner.username}!\n\nYer task '{task.title}' in project '{task.project}' be due on {task.due_date}.\nDon't let it walk the plank!\n\n—DevTasker Crew",
            from_email='noreply@devtasker.com',
            recipient_list=[task.owner.email],
        )

@shared_task
def send_weekly_report():
    """
    Arr, the Monday mornin' shanty—sends weekly summary to all active crew!
    """
    users = get_user_model().objects.filter(is_active=True)
    for user in users:
        completed = user.tasks.filter(is_completed=True, completed_at__gte=timezone.now() - timedelta(days=7)).count()
        pending = user.tasks.filter(is_completed=False).count()
        
        send_mail(
            subject="Weekly Task Report — Arr, how be yer progress?",
            message=f"Ahoy {user.username}!\n\nThis week ye completed {completed} tasks and have {pending} still awaitin'.\nKeep sailin' strong!\n\n—DevTasker",
            from_email='noreply@devtasker.com',
            recipient_list=[user.email],
        )