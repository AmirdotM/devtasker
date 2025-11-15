#!/bin/bash

set -e  # Fail fast—like a captain who don't tolerate mutiny!

echo "Arr, startin’ the release script—hold fast, crew!"

# Full migrate first—catch everything
python manage.py migrate --no-input

# Force sites migration—guarantees the table exists, no matter what ghost state lurks
python manage.py migrate sites --no-input

# Single-line site creation—bulletproof, no heredoc issues on Render
python manage.py shell -c "from django.contrib.sites.models import Site; from django.conf import settings; Site.objects.update_or_create(id=settings.SITE_ID, defaults={'domain': 'devtasker-s6cp.onrender.com', 'name': 'DevTasker'}); print('Arr! Site id=1 created/updated – allauth be silenced forever!')"

# Collect static—keeps CSS/JS loadin' proper
python manage.py collectstatic --no-input --clear

# Superuser—safe, skips if exists
if [ -n "$DJANGO_SUPERUSER_USERNAME" ] && [ -n "$DJANGO_SUPERUSER_PASSWORD" ]; then
    python manage.py createsuperuser --no-input || echo "Superuser already exists – carry on!"
fi

echo "Release script complete—full speed ahead, Captain! The 500 be banished!"