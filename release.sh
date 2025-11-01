#!/bin/bash

# Arr, this script be the release phase—runs migrations and collects static files before the server sets sail!
# Why? Ensures the database be updated and static/media files be ready for production, like loadin’ cannons before battle. Now with loggin’ to spy the progress, and error-handlin’ to sail through minor squalls.

echo "Arr, startin’ the release script—hold fast!"

# Run migrations—creates tables like django_site
echo "Runnin’ migrations, matey..."
python manage.py migrate || { echo "Migrations hit a reef! Continuin’ anyway..."; }

# Collect static files to STATIC_ROOT—optimizes for Render's file system
echo "Collectin’ static files, arr!"
python manage.py collectstatic --noinput || { echo "Static collect be fouled—check yer files!"; }

# Create initial site if none exists (for allauth)
echo "Creatin’ initial site if needed..."
python manage.py shell -c "from django.contrib.sites.models import Site; Site.objects.get_or_create(id=1, defaults={'domain': '$RENDER_EXTERNAL_HOSTNAME', 'name': 'DevTasker'})" || { echo "Site creation failed—perhaps it already exists?"; }

# Create superuser if env vars are set
if [ -n "$DJANGO_SUPERUSER_USERNAME" ] && [ -n "$DJANGO_SUPERUSER_EMAIL" ] && [ -n "$DJANGO_SUPERUSER_PASSWORD" ]; then
  echo "Creatin’ superuser, captain!"
  python manage.py createsuperuser --noinput || { echo "Superuser already exists or env vars be wrong—skippin’!"; }
else
  echo "No superuser env vars set, skippin’ creation."
fi

echo "Release script complete—ready to set sail!"