DevTasker: Task Management & Collaboration Platform
Overview
DevTasker is a backend-first Django application designed for task management and team collaboration, inspired by tools like Trello, Notion, and Slack. It features user authentication, REST APIs for tasks/projects, secure permissions, and a mock payment gateway for project completion—adapting e-commerce concepts (projects as carts, tasks as products) for productivity.
This project demonstrates my skills in Python backend development with Django, focusing on scalable architecture, database design, and DevOps.
Features

User Management: Custom user models with roles, profile photos, JWT authentication, email verification, and Google social login.
Tasks & Projects: Models for tasks with priorities, projects as task groups, CRUD operations via views and APIs.
API: Django REST Framework endpoints for tasks/projects, secured with JWT and permissions.
Security: CSRF/XSS prevention, object-level permissions, unit/integration tests.
Mock Payment: Dummy gateway for "completing" projects (simulates e-commerce checkout with random success/failure).
Deployment & Optimization: Dockerized for consistency, CI/CD with GitHub Actions, database indexes, and caching for performance.

Tech Stack

Backend: Python 3.11, Django 4.2
API: Django REST Framework, SimpleJWT
Database: PostgreSQL
DevOps: Docker, GitHub Actions (CI/CD), Render deployment
Testing: Django's built-in test framework
Other: Allauth for auth, Gunicorn for production

Installation & Setup (Local)

Clone the repo: git clone https://github.com/AmirdotM/devtasker.git
Set up virtual env: python -m venv env && source env/bin/activate
Install dependencies: pip install -r requirements.txt
Set env vars (e.g., SECRET_KEY, DB credentials)
Run migrations: python manage.py migrate
Create superuser: python manage.py createsuperuser
Start server: python manage.py runserver

For Docker: docker-compose up --build
Usage

Register/login at /accounts/signup/ or /accounts/login/.
Create projects/tasks via API or views.
"Checkout" a project with mock payment at /project/<id>/checkout/ (POST).

Lessons Learned

Implemented secure auth and permissions, mirrorin’ real-world backend challenges.
Optimized with indexes and caching, reducin’ query times for scale.
Automated CI/CD, ensurin’ robust deploys.

Future Plans

Add Celery/Redis for async tasks (e.g., notifications).
Integrate real-time features with Channels.

Contributions welcome—fork and PR!
