"""
Commercial production-oriented settings.

Live payments remain disabled pending webhook validation.
Deployment requires separate infrastructure verification.
"""

import os as _os
import re as _re

from pathlib import Path as _Path
from django.core.exceptions import ImproperlyConfigured as _ConfigError


def _required(name):
    value = _os.environ.get(name, "").strip()
    if not value:
        raise _ConfigError(f"Missing required setting: {name}")
    return value


def _port(name, default):
    try:
        value = int(_os.environ.get(name, str(default)))
        if not 1 <= value <= 65535:
            raise ValueError
        return value
    except ValueError:
        raise _ConfigError(f"Invalid port: {name}") from None


_secret = _required("DJANGO_SECRET_KEY")

if (
    len(_secret) < 50
    or len(set(_secret)) < 5
    or _secret.startswith("django-insecure-")
):
    raise _ConfigError("Invalid production secret key")


_hosts = [
    value.strip().lower()
    for value in _required("DJANGO_ALLOWED_HOSTS").split(",")
    if value.strip()
]

if not _hosts or any(
    "." not in host
    or ".." in host
    or not _re.fullmatch(
        r"[a-z0-9](?:[a-z0-9.-]*[a-z0-9])?",
        host
    )
    for host in _hosts
):
    raise _ConfigError("Explicit production hosts required")


_db = {
    "ENGINE": "django.db.backends.postgresql",
    "NAME": _required("DJANGO_DB_NAME"),
    "USER": _required("DJANGO_DB_USER"),
    "PASSWORD": _required("DJANGO_DB_PASSWORD"),
    "HOST": _required("DJANGO_DB_HOST"),
    "PORT": _port("DJANGO_DB_PORT", 5432),
    "OPTIONS": {
        "sslmode": "verify-full",
    },
}

_ca = _os.environ.get("DJANGO_DB_SSLROOTCERT", "").strip()

if _ca:
    if not _Path(_ca).is_absolute() or not _Path(_ca).is_file():
        raise _ConfigError("Invalid PostgreSQL CA file")
    _db["OPTIONS"]["sslrootcert"] = _ca


_email = {
    "HOST": _required("EMAIL_HOST"),
    "PORT": _port("EMAIL_PORT", 587),
    "USER": _required("EMAIL_HOST_USER"),
    "PASSWORD": _required("EMAIL_HOST_PASSWORD"),
    "FROM": _required("DEFAULT_FROM_EMAIL"),
}

if _email["PORT"] == 465:
    raise _ConfigError("STARTTLS SMTP configuration required")


_media = _Path(_required("DJANGO_MEDIA_ROOT"))
_static = _Path(_required("DJANGO_STATIC_ROOT"))

if not _media.is_absolute() or not _static.is_absolute():
    raise _ConfigError("Absolute storage paths required")

_media = _media.resolve()
_static = _static.resolve()

if (
    _media == _static
    or _media in _static.parents
    or _static in _media.parents
):
    raise _ConfigError("Static and media paths must be separate")


_payment_mode = _required("DJANGO_PAYMENT_MODE")

if _payment_mode != "test":
    raise _ConfigError(
        "Live payments blocked pending commercial webhook validation"
    )

_stripe_secret = _required("STRIPE_SECRET_KEY")
_stripe_public = _required("STRIPE_PUBLISHABLE_KEY")
_stripe_webhook = _required("STRIPE_WEBHOOK_SECRET")

if (
    not _stripe_secret.startswith("sk_test_")
    or not _stripe_public.startswith("pk_test_")
    or not _stripe_webhook.startswith("whsec_")
):
    raise _ConfigError("Test-mode Stripe configuration required")


_proxy = _os.environ.get(
    "DJANGO_TRUST_PROXY_SSL_HEADER", "0"
)

if _proxy not in ("0", "1"):
    raise _ConfigError("Invalid trusted proxy flag")


from .settings import *

# Explicit production overrides.
DEBUG = False

SECRET_KEY = _secret
SECRET_KEY_FALLBACKS = []

ALLOWED_HOSTS = _hosts

CSRF_TRUSTED_ORIGINS = [
    f"https://{host}"
    for host in _hosts
]

SECURE_SSL_REDIRECT = True
SECURE_REDIRECT_EXEMPT = []
SECURE_CONTENT_TYPE_NOSNIFF = True
SECURE_REFERRER_POLICY = "same-origin"

SECURE_HSTS_SECONDS = 3600
SECURE_HSTS_INCLUDE_SUBDOMAINS = False
SECURE_HSTS_PRELOAD = False

SECURE_PROXY_SSL_HEADER = (
    ("HTTP_X_FORWARDED_PROTO", "https")
    if _proxy == "1"
    else None
)

USE_X_FORWARDED_HOST = False
USE_X_FORWARDED_PORT = False

SESSION_COOKIE_SECURE = True
SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_SAMESITE = "Lax"

CSRF_COOKIE_SECURE = True
CSRF_COOKIE_SAMESITE = "Lax"

X_FRAME_OPTIONS = "DENY"

DATABASES = {"default": _db}

EMAIL_BACKEND = "django.core.mail.backends.smtp.EmailBackend"
EMAIL_HOST = _email["HOST"]
EMAIL_PORT = _email["PORT"]
EMAIL_HOST_USER = _email["USER"]
EMAIL_HOST_PASSWORD = _email["PASSWORD"]
DEFAULT_FROM_EMAIL = _email["FROM"]
SERVER_EMAIL = DEFAULT_FROM_EMAIL

EMAIL_USE_TLS = True
EMAIL_USE_SSL = False
EMAIL_TIMEOUT = 15

STATIC_ROOT = _static
MEDIA_ROOT = _media

CART_REMINDER_SCHEDULER_ENABLED = False

STRIPE_SECRET_KEY = _stripe_secret
STRIPE_PUBLISHABLE_KEY = _stripe_public
STRIPE_WEBHOOK_SECRET = _stripe_webhook
STRIPE_PAYMENT_MODE = "test"
