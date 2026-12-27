import os
from pathlib import Path

from dotenv import load_dotenv


BASE_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BASE_DIR / ".env")

DEBUG = False
_allowed_hosts = os.getenv("DJANGO_ALLOWED_HOSTS", "").split(",")
ALLOWED_HOSTS = [host.strip() for host in _allowed_hosts if host.strip()]

INSTALLED_APPS = [
    "django.contrib.staticfiles",
    "tailwind",
    "theme",
    "apps.portfolio",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.middleware.common.CommonMiddleware",
]

ROOT_URLCONF = "config.urls"
WSGI_APPLICATION = "config.wsgi.application"
ASGI_APPLICATION = "config.asgi.application"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "APP_DIRS": True,
    },
]

LANGUAGE_CODE = "id"
TIME_ZONE = "Asia/Jakarta"
USE_TZ = True

STATIC_URL = "/static/"
STATIC_ROOT = BASE_DIR / "static"

TAILWIND_APP_NAME = "theme"
TAILWIND_USE_STANDALONE_BINARY = False
TAILWIND_CSS_PATH = "portfolio/css/styles.css"
NPM_BIN_PATH = os.getenv("NPM_BIN_PATH") or ("npm.cmd" if os.name == "nt" else "npm")
