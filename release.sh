#!/bin/bash

set -e  # Arr, fail fast—if any command sinks, the whole ship stops!

echo "Arr, startin’ the release script—hold fast, crew!"

# 1. Full migrate – catch everything, no mercy
python manage.py migrate --no-input

# 2. Force the sites migration – this guarantees django_site table exists
python manage.py migrate sites --no-input

# 3. Create the default Site row with id=1 – this be the silver bullet that kills the 500 forever
python manage.py shell -c "
from django.contrib.sites.models import Site
Site.objects.get_or_create(
    id=1,
    defaults={
        'domain': 'devtasker-s6cp.onrender.com',  # Change to yer actual Render URL or custom domain
        'name': 'DevTasker'
    }
)
print('Arr! Default Site (id=1) be created or already exists – allauth be happy now!')
"

# 4. Collect static – silences the warning and serves CSS/JS proper
python manage.py collectstatic --no-input --clear

# 5. Superuser – only if env vars set and not exists
if [ -n "$DJANGO_SUPERUSER_USERNAME" ] && [ -n "$DJANGO_SUPERUSER_PASSWORD" ]; then
    python manage.py createsuperuser --no-input || echo "Superuser already exists – carry on!"
fi

echo "Release script complete—full speed ahead, Captain!"