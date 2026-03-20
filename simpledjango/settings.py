"""Django settings for simpledjango project."""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = "django-insecure-dev-key-change-in-production"
DEBUG = True
ALLOWED_HOSTS = ["*"]

INSTALLED_APPS = [
    "django.contrib.contenttypes",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.middleware.common.CommonMiddleware",
]

ROOT_URLCONF = "simpledjango.urls"
WSGI_APPLICATION = "simpledjango.wsgi.application"

TEMPLATES = []
DATABASES = {}
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
