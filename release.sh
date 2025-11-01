#!/bin/bash

# Arr, this script be the release phase—runs migrations and collects static files before the server sets sail!
# Why? Ensures the database be updated and static/media files be ready for production, like loadin’ cannons before battle.

# Run migrations—creates tables like django_site
python manage.py migrate

# Collect static files to STATIC_ROOT—optimizes for Render's file system
python manage.py collectstatic --noinput

# Optional: Create initial site if none exists (for allauth)
python manage.py shell -c "from django.contrib.sites.models import Site; Site.objects.get_or_create(id=1, defaults={'domain': '$RENDER_EXTERNAL_HOSTNAME', 'name': 'DevTasker'})"

# Optional: Create superuser if env vars are set
if [ -n "$DJANGO_SUPERUSER_USERNAME" ] && [ -n "$DJANGO_SUPERUSER_EMAIL" ] && [ -n "$DJANGO_SUPERUSER_PASSWORD" ]; then
  python manage.py createsuperuser --noinput
else
  echo "No superuser env vars set, skippin’ creation."
fi