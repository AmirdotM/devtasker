# tasks/management/commands/create_site.py
from django.core.management.base import BaseCommand
from django.contrib.sites.models import Site
from django.conf import settings

class Command(BaseCommand):
    help = "Ensures the default Site object exists fixes allauth 500 forever"

    def handle(self, *args, **options):
        Site.objects.update_or_create(
            id=settings.SITE_ID,
            defaults={
                'domain': 'devtasker-s6cp.onrender.com',  # yer Render URL
                'name': 'DevTasker'
            }
        )
        self.stdout.write(self.style.SUCCESS('Site id=1 is alive and well, arr!'))