"""Opt-in overlay for an offline PyGoat installation. Not a production configuration."""
from .settings import *  # noqa: F403
from os import environ
SECRET_KEY = environ['LAB_DJANGO_KEY']
ALLOWED_HOSTS = ['lab.test']
DEBUG = False
CSRF_TRUSTED_ORIGINS = []
SESSION_COOKIE_SECURE = CSRF_COOKIE_SECURE = True
SESSION_COOKIE_DOMAIN = CSRF_COOKIE_DOMAIN = None
MIDDLEWARE = ['pygoat.profile.LabPolicy', *MIDDLEWARE]
