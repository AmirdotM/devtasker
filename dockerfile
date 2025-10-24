# Use official Python image as base—lightweight and reliable
FROM python:3.11-slim

# Set workin' directory in the container—our ship's hold
WORKDIR /app

# Install system dependencies—build tools for pip packages
RUN apt-get update && apt-get install -y \
    gcc \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements file first—optimizes caching for faster builds
COPY requirements.txt .

# Install Python dependencies—Django and PostgreSQL adapter
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest o’ the project—our entire codebase
COPY . .

# Expose port 8000—where Django sails
EXPOSE 8000

# Command to run the app—Gunicorn for production-ready servin’
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "devtasker.wsgi:application"]