"""
Arr, a sturdy script to wait for PostgreSQL to be ready!
Why? Prevents the web service from crashin’ if the DB ain’t up yet.
"""
import time
import os
import psycopg2
from django.core.management.base import BaseCommand
from django.db.utils import OperationalError

class Command(BaseCommand):
    help = 'Wait for the database to be ready before sailin’ on'

    def handle(self, *args, **options):
        self.stdout.write("Waitin’ for the database, matey...")
        max_attempts = 30
        attempt = 1

        while attempt <= max_attempts:
            try:
                conn = psycopg2.connect(
                    dbname=os.getenv('DB_NAME', 'devtasker_db'),
                    user=os.getenv('DB_USER', 'devtasker_user'),
                    password=os.getenv('DB_PASSWORD', 'devtasker_pass'),
                    host=os.getenv('DB_HOST', 'db'),  # Defaults to 'db' locally, overridden in CI
                    port=os.getenv('DB_PORT', '5432')
                )
                conn.close()
                self.stdout.write(self.style.SUCCESS("Database be ready, arr!"))
                return
            except (psycopg2.OperationalError, OperationalError) as e:
                self.stdout.write(f"Attempt {attempt}/{max_attempts}: Database not ready ({e})... waitin’ 1 second...")
                time.sleep(1)
                attempt += 1

        self.stdout.write(self.style.ERROR("Failed to connect to database after max attempts!"))
        raise Exception("Database connection timed out")