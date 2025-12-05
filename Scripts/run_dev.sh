#!/usr/bin/env bash
# POSIX shell script for local development
set -euo pipefail

echo "Starting DevTasker development environment..."

# Use existing python/venv
if [ -f "./venv/bin/activate" ]; then
  # shellcheck disable=SC1091
  . ./venv/bin/activate
fi

echo "Installing dependencies (may be skipped if already installed)"
pip install -r requirements.txt || true
pip install uvicorn || true

echo "Applying migrations"
python manage.py wait_for_db
python manage.py migrate

if [ "${1:-}" = "celery" ]; then
  echo "Starting celery worker"
  celery -A devtasker worker -l info &
fi

echo "Starting ASGI server (uvicorn) on 0.0.0.0:8000"
uvicorn devtasker.asgi:application --host 0.0.0.0 --port 8000 --reload
