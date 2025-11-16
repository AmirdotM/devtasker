"""
Django settings for devtasker project.
Arr, this be the ship’s helm—configurin’ auth, apps, and DB!
"""

import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

SECRET_KEY = os.getenv("SECRET_KEY", "insecure-key-for-dev")

DEBUG = os.getenv("DEBUG", "False") == "True"

ALLOWED_HOSTS = ['*']

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'django.contrib.sites',
    'accounts',  # Added accounts app
    'allauth',
    'allauth.account',
    'allauth.socialaccount',
    'allauth.socialaccount.providers.google',
    'rest_framework',
    'rest_framework_simplejwt',
    'tasks',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
    'allauth.account.middleware.AccountMiddleware',
]

ROOT_URLCONF = 'devtasker.urls'

# Templates setup—arr, where we paint the canvas with HTML and Bootstrap flair!
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [os.path.join(BASE_DIR, 'templates')],  # Add a global templates dir for base.html, like a shared hold for all apps
        'APP_DIRS': True,  # Search in app templates folders, e.g., tasks/templates/tasks
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]


WSGI_APPLICATION = 'devtasker.wsgi.application'
ACCOUNT_FORMS = {
    'login': 'accounts.forms.CustomLoginForm',
}

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': os.getenv('DB_NAME'),
        'USER': os.getenv('DB_USER'),
        'PASSWORD': os.getenv('DB_PASSWORD'),
        'HOST': os.getenv('DB_HOST'),
        'PORT': os.getenv('DB_PORT'),
    }
}


AUTH_USER_MODEL = 'accounts.User'  # Updated to accounts.User

AUTHENTICATION_BACKENDS = [
    'django.contrib.auth.backends.ModelBackend',
    'allauth.account.auth_backends.AuthenticationBackend',
]

SITE_ID = 1
ACCOUNT_EMAIL_REQUIRED = True
ACCOUNT_EMAIL_VERIFICATION = 'mandatory'
LOGIN_REDIRECT_URL = '/'
LOGOUT_REDIRECT_URL = '/'

REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    ],
}

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True



# Add Google OAuth credentials for social login
SOCIALACCOUNT_PROVIDERS = {
    'google': {
        'APP': {
            'client_id': 'your-client-id',
            'secret': 'your-client-secret',
            'key': ''
        }
    }
}


SECRET_KEY = os.getenv('SECRET_KEY')  # Set in Render env vars for security

# Media files for user uploads
MEDIA_URL = 'media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')

# Email backend for production/testin’—console for dummy sends, like scribblin’ letters in a journal
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'  # Switches to console for testin’, no real SMTP needed—arr, keeps verification flowin’ without connection woes!

# For real emails later (e.g., SendGrid), swap to 'django.core.mail.backends.smtp.EmailBackend' with env vars
# EMAIL_HOST = os.getenv('EMAIL_HOST', 'smtp.sendgrid.net')
# EMAIL_PORT = 587
# EMAIL_USE_TLS = True
# EMAIL_HOST_USER = os.getenv('EMAIL_HOST_USER')
# EMAIL_HOST_PASSWORD = os.getenv('EMAIL_HOST_PASSWORD')

# Django Allauth settings
ACCOUNT_EMAIL_REQUIRED = True  # Still require email, like askin’ for a name before joinin’ the crew
ACCOUNT_EMAIL_VERIFICATION = os.getenv('ACCOUNT_EMAIL_VERIFICATION', 'none')  # For real emails, change to 'mandatory'
LOGIN_REDIRECT_URL = '/'  # Redirect after login—back to the main deck
LOGOUT_REDIRECT_URL = '/'  # After logout—same, like washin’ ashore after a voyage

# Static files setup—Render serves from STATIC_ROOT after collectstatic
STATIC_URL = '/static/'
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')  # Where collectstatic dumps the files, like a treasure hoard
STATICFILES_DIRS = [os.path.join(BASE_DIR, 'static')]  # Yer app's static dirs, if any—like extra chests of gold



CELERY_BROKER_URL = os.getenv('REDIS_URL', 'redis://redis:6379/0')  # Local Docker or Render Redis
CELERY_RESULT_BACKEND = CELERY_BROKER_URL
CELERY_ACCEPT_CONTENT = ['json']

from celery.schedules import crontab

CELERY_BEAT_SCHEDULE = {
    'daily-task-reminders': {
        'task': 'tasks.tasks.send_due_task_reminders',
        'schedule': crontab(hour=20, minute=0),  # 8 PM daily
    },
    'weekly-report': {
        'task': 'tasks.tasks.send_weekly_report',
        'schedule': crontab(hour=8, minute=0, day_of_week=1),  # Monday 8 AM
    },
}