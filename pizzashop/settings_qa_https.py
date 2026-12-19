"""Optional HTTPS configuration for isolated QA testing."""

from django.core.exceptions import ImproperlyConfigured

from .settings_qa import *

DEBUG = False

QA_HTTPS_HOST = qa_config.get(
    "qa",
    "QA_HTTPS_HOST",
    fallback="",
).strip()

if not QA_HTTPS_HOST:
    raise ImproperlyConfigured(
        "Configure QA_HTTPS_HOST in .env.qa."
    )

ALLOWED_HOSTS = [
    QA_HTTPS_HOST,
]

CSRF_TRUSTED_ORIGINS = [
    f"https://{QA_HTTPS_HOST}",
]

SECURE_PROXY_SSL_HEADER = (
    "HTTP_X_FORWARDED_PROTO",
    "https",
)

SECURE_SSL_REDIRECT = True

SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True

SESSION_COOKIE_NAME = "pizzashop_qa_https_sessionid"
CSRF_COOKIE_NAME = "pizzashop_qa_https_csrftoken"