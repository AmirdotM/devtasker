#!/bin/bash
set -e

python manage.py migrate --no-input
python manage.py migrate sites --no-input
python manage.py create_site  # <-- this line is the kraken-slayer
python manage.py collectstatic --no-input --clear

if [ -n "$DJANGO_SUPERUSER_USERNAME" ] && [ -n "$DJANGO_SUPERUSER_PASSWORD" ]; then
    python manage.py createsuperuser --no-input || true
fi

echo "Release complete – the 500 is banished to the depths!"