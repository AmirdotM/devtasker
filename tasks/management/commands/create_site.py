"""Management command to ensure the Django Site object is present.

This is useful for deployments where the Sites framework is required
by third-party apps such as allauth.
"""

from django.core.management.base import BaseCommand
from django.contrib.sites.models import Site
from django.conf import settings


class Command(BaseCommand):
    help = "Ensure the default Site object exists."

    def handle(self, *args, **options):
        Site.objects.update_or_create(
            id=settings.SITE_ID,
            defaults={
                'domain': 'devtasker-s6cp.onrender.com',  # deployment domain
                'name': 'DevTasker'
            }
        )
        self.stdout.write(self.style.SUCCESS('Site object ensured.'))