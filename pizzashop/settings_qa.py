"""
Isolated QA configuration for the Pizzashop project.

Usage:
    python manage.py runserver 127.0.0.1:8001 --settings=pizzashop.settings_qa
"""

from .settings import *

# Isolated QA database
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db_qa.sqlite3',
    }
}

# Isolated media storage
MEDIA_ROOT = BASE_DIR / 'media_qa'

# Capture emails locally instead of sending real emails
EMAIL_BACKEND = 'django.core.mail.backends.filebased.EmailBackend'
EMAIL_FILE_PATH = BASE_DIR / 'qa_emails'

# Disable background reminder scheduler by default
CART_REMINDER_SCHEDULER_ENABLED = False

# Enable Stripe exclusively with test-mode credentials.
STRIPE_PUBLISHABLE_KEY = (
    STRIPE_PUBLISHABLE_KEY
    if STRIPE_PUBLISHABLE_KEY.startswith("pk_test_")
    else ""
)

STRIPE_SECRET_KEY = (
    STRIPE_SECRET_KEY
    if STRIPE_SECRET_KEY.startswith("sk_test_")
    else ""
)

# Disable both keys if either credential is not in test mode.
if not STRIPE_PUBLISHABLE_KEY or not STRIPE_SECRET_KEY:
    STRIPE_PUBLISHABLE_KEY = ""
    STRIPE_SECRET_KEY = ""

# Separate browser cookies
SESSION_COOKIE_NAME = 'pizzashop_qa_sessionid'
CSRF_COOKIE_NAME = 'pizzashop_qa_csrftoken'

# Local QA environment
DEBUG = True

ALLOWED_HOSTS = [
    '127.0.0.1',
    'localhost',
]

CSRF_TRUSTED_ORIGINS = [
    'http://127.0.0.1:8001',
    'http://localhost:8001',
]
# Dedicated Google OAuth credentials for QA
from copy import deepcopy
from configparser import ConfigParser

qa_config = ConfigParser(interpolation=None)

qa_env_path = BASE_DIR / ".env.qa"

if qa_env_path.exists():
    qa_config.read_string(
        "[qa]\n" + qa_env_path.read_text(encoding="utf-8-sig")
    )

SOCIALACCOUNT_PROVIDERS = deepcopy(SOCIALACCOUNT_PROVIDERS)

SOCIALACCOUNT_PROVIDERS["google"]["APP"] = {
    "client_id": qa_config.get(
        "qa", "GOOGLE_CLIENT_ID", fallback=""
    ),
    "secret": qa_config.get(
        "qa", "GOOGLE_CLIENT_SECRET", fallback=""
    ),
    "key": "",
}
# Dedicated Facebook OAuth credentials for QA
SOCIALACCOUNT_PROVIDERS["facebook"]["APP"] = {
    "client_id": qa_config.get(
        "qa", "FACEBOOK_CLIENT_ID", fallback=""
    ),
    "secret": qa_config.get(
        "qa", "FACEBOOK_CLIENT_SECRET", fallback=""
    ),
    "key": "",
}