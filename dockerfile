# Use official Python image—light and reliable
FROM python:3.11-slim

# Set workin’ directory
WORKDIR /app

# Install system dependencies for psycopg2 and Gunicorn
RUN apt-get update && apt-get install -y \
    gcc \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy project files
COPY . .

# Make release script executable—arr, prepare the cannons!
RUN chmod +x release.sh

# Run release script, database migrations, then start Gunicorn.
# Use a shell form so complex combined commands and environment expansion work.
CMD ["sh", "-c", "python manage.py makemigrations && python manage.py migrate && ./release.sh && gunicorn --workers 3 --bind 0.0.0.0:${PORT:-8000} devtasker.wsgi:application"]