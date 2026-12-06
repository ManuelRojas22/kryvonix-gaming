"""
Settings for running automated tests.
Hereda de development y usa nombres cortos de apps para Django 5.2+.
"""
from .development import *  # noqa

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    # Local apps
    'apps.accounts',
    'apps.catalog',
    'apps.cart',
    'apps.wishlist',
    'apps.staff',
]

# Usar base de datos en memoria para pruebas más rápidas
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': ':memory:',
    }
}

# Deshabilitar caché para pruebas
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.dummy.DummyCache',
    }
}

# Email en memoria para pruebas
EMAIL_BACKEND = 'django.core.mail.backends.locmem.EmailBackend'

# Deshabilitar mensajes de seguridad que requieren HTTPS
SECURE_SSL_REDIRECT = False
SESSION_COOKIE_SECURE = False
CSRF_COOKIE_SECURE = False

# Deshabilitar debug toolbar en pruebas
DEBUG = False
