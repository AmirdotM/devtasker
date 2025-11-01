#!/bin/bash

# Arr, this script be the release phase—runs migrations and collects static files before the server sets sail!
# Why? Ensures the database be updated and static/media files be ready for production, like loadin’ cannons before battle.

# Run migrations—creates tables like django_site
python manage.py migrate

# Collect static files to STATIC_ROOT—optimizes for Render's file system
python manage.py collectstatic --noinput

# Optional: Create a superuser if none exists (for initial setup; comment out after first deploy)
if [ -z "$DJANGO_SUPERUSER_USERNAME" ]; then
  echo "No superuser env vars set, skippin’ creation."
else
  python manage.py createsuperuser --noinput
fi