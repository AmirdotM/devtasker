from celery import shared_task
from django.core.mail import send_mail
from django.contrib.auth import get_user_model
from .models import Task
from django.utils import timezone
from datetime import timedelta

@shared_task
def send_due_task_reminders():
    """Find tasks due tomorrow and send reminder emails to owners."""
    tomorrow = timezone.now().date() + timedelta(days=1)
    due_tasks = Task.objects.filter(due_date=tomorrow, is_completed=False, owner__isnull=False)

    for task in due_tasks.distinct():
        send_mail(
            subject=f"Task '{task.title}' is due tomorrow",
            message=f"Hello {task.owner.username},\n\nThe task '{task.title}' in project '{task.project}' is due on {task.due_date}.\n",
            from_email='noreply@devtasker.com',
            recipient_list=[task.owner.email],
        )

@shared_task
def send_weekly_report():
    """Send a weekly summary email to each active user with completed and pending task counts."""
    users = get_user_model().objects.filter(is_active=True)
    for user in users:
        completed = user.tasks.filter(is_completed=True, completed_at__gte=timezone.now() - timedelta(days=7)).count()
        pending = user.tasks.filter(is_completed=False).count()

        send_mail(
            subject="Weekly Task Report",
            message=f"Hello {user.username},\n\nThis week you completed {completed} tasks and have {pending} pending.\n",
            from_email='noreply@devtasker.com',
            recipient_list=[user.email],
        )