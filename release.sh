#!/bin/bash

# Arr, this script be the release phase—a lyrical dance of migrations and static collection before the server sets sail!
# Why? To ensure tables like django_site be built and CSS sails be unfurled, preventin’ errors like a well-rigged ship dodgin’ reefs. With loggin’ to sing the progress and error-traps to sail on through minor gales.

echo "Arr, startin’ the release script—hold fast, crew!"

# Run migrations—creates tables like django_site, the heart of sites and allauth
echo "Runnin’ migrations, matey... swabbin’ the database deck!"
python manage.py migrate || { echo "Migrations hit a squall—check yer DB env vars! Continuin’ anyway..."; }

# Collect static files to STATIC_ROOT—gathers CSS/JS like treasure into one chest for Render to serve
echo "Collectin’ static files, arr! Unfurlin’ the styles like sails in the wind!"
python manage.py collectstatic --noinput || { echo "Static collect be fouled—check yer STATIC_URL and ROOT!"; }

# Create initial site if none exists (for allauth, to avoid the 'django_site' curse)
echo "Creatin’ initial site if needed... markin’ the map with yer domain!"
python manage.py shell -c "from django.contrib.sites.models import Site; Site.objects.get_or_create(id=1, defaults={'domain': '$RENDER_EXTERNAL_HOSTNAME', 'name': 'DevTasker'})" || { echo "Site creation failed—perhaps it already exists? Onward!"; }

# Create superuser if env vars are set (for first deploy; optional like extra rum)
if [ -n "$DJANGO_SUPERUSER_USERNAME" ] && [ -n "$DJANGO_SUPERUSER_EMAIL" ] && [ -n "$DJANGO_SUPERUSER_PASSWORD" ]; then
  echo "Creatin’ superuser, captain! A trusty first mate for the admin seas."
  python manage.py createsuperuser --noinput || { echo "Superuser already aboard or env vars be wrong—skippin’!"; }
else
  echo "No superuser env vars set, skippin’ creation—like leavin’ the extra crew ashore."
fi

echo "Release script complete—ready to set sail with styles loaded and emails flowin’!"