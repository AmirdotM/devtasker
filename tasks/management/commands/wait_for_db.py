"""Management command that waits for the database to become available.

This is useful in containerized environments where the database service
may take a few seconds to start. The command attempts to connect several
times before failing with an error.
"""

import time
import os
import psycopg2
from django.core.management.base import BaseCommand
from django.db.utils import OperationalError


class Command(BaseCommand):
    help = 'Wait for the database to be ready before continuing.'

    def handle(self, *args, **options):
        self.stdout.write("Waiting for database connection...")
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
                self.stdout.write(self.style.SUCCESS("Database is ready."))
                return
            except (psycopg2.OperationalError, OperationalError) as e:
                self.stdout.write(f"Attempt {attempt}/{max_attempts}: Database not ready ({e})... waiting 1 second...")
                time.sleep(1)
                attempt += 1

        self.stdout.write(self.style.ERROR("Failed to connect to database after max attempts."))
        raise Exception("Database connection timed out")