from .base import *


DEBUG = True
SECRET_KEY = os.getenv("DJANGO_SECRET_KEY") or "django-insecure-local-development-only"
