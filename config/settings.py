"""Django settings for the Electro-based project."""

import importlib.util
import os
import sqlite3
import tempfile
from pathlib import Path

from django.core.exceptions import ImproperlyConfigured
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


def env_bool(name: str, default: bool = False) -> bool:
    raw_value = os.getenv(name)
    if raw_value is None:
        return default
    return raw_value.strip().lower() in {"1", "true", "yes", "on"}


def env_list(name: str, default: str = "") -> list[str]:
    raw_value = os.getenv(name, default)
    return [item.strip() for item in raw_value.split(",") if item.strip()]


def _sqlite_path_is_usable(db_path: Path) -> bool:
    probe_table = "__db_write_probe"
    connection = None
    try:
        db_path.parent.mkdir(parents=True, exist_ok=True)
        connection = sqlite3.connect(str(db_path))
        cursor = connection.cursor()
        cursor.execute(f"CREATE TABLE IF NOT EXISTS {probe_table} (id INTEGER)")
        cursor.execute(f"INSERT INTO {probe_table}(id) VALUES (1)")
        cursor.execute(f"DELETE FROM {probe_table}")
        connection.commit()
        cursor.execute(f"DROP TABLE IF EXISTS {probe_table}")
        connection.commit()
        quick_check = cursor.execute("PRAGMA quick_check").fetchone()
        if not quick_check or quick_check[0] != "ok":
            return False
        return True
    except sqlite3.Error:
        return False
    finally:
        if connection is not None:
            connection.close()


def resolve_sqlite_db_name() -> str:
    explicit_name = os.getenv("DJANGO_DB_NAME")
    if explicit_name:
        explicit_name = explicit_name.strip()
        if explicit_name in {":memory:"} or explicit_name.startswith("file:"):
            return explicit_name

        explicit_path = Path(explicit_name).expanduser()
        if _sqlite_path_is_usable(explicit_path):
            return str(explicit_path)

    default_path = BASE_DIR / "db.sqlite3"
    if _sqlite_path_is_usable(default_path):
        return str(default_path)

    fallback_path = Path(tempfile.gettempdir()) / "technohub" / "db.sqlite3"
    if _sqlite_path_is_usable(fallback_path):
        return str(fallback_path)

    raise ImproperlyConfigured(
        "Could not initialize a writable SQLite database path."
    )


ENVIRONMENT = os.getenv("DJANGO_ENV", "development").strip().lower()
DEBUG = env_bool("DJANGO_DEBUG", ENVIRONMENT != "production")

if ENVIRONMENT == "production" and DEBUG:
    raise ImproperlyConfigured(
        "DJANGO_DEBUG must be False when DJANGO_ENV is production."
    )

SECRET_KEY = os.getenv("DJANGO_SECRET_KEY", "dev-only-change-me")
if not DEBUG and SECRET_KEY == "dev-only-change-me":
    raise ImproperlyConfigured(
        "Set DJANGO_SECRET_KEY for production. Current value is insecure."
    )

ALLOWED_HOSTS = env_list(
    "DJANGO_ALLOWED_HOSTS",
    "127.0.0.1,localhost,testserver" if DEBUG else "",
)
CSRF_TRUSTED_ORIGINS = env_list("DJANGO_CSRF_TRUSTED_ORIGINS", "")


INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "rest_framework",
    "django_filters",
    "core.apps.CoreConfig",
    "pages.apps.PagesConfig",
    "products.apps.ProductsConfig",
    "categories.apps.CategoriesConfig",
    "books.apps.BooksConfig",
    "authors.apps.AuthorsConfig",
    "cart.apps.CartConfig",
    "orders.apps.OrdersConfig",
    "users.apps.UsersConfig",
    "payments.apps.PaymentsConfig",
    "reviews.apps.ReviewsConfig",
    "movies.apps.MoviesConfig",
    "genres.apps.GenresConfig",
    "people.apps.PeopleConfig",
    "favorites.apps.FavoritesConfig",
    "watchlist.apps.WatchlistConfig",
    "marketing.apps.MarketingConfig",
    "dashboard.apps.DashboardConfig",
    "api.apps.ApiConfig",
]

WHITENOISE_INSTALLED = importlib.util.find_spec("whitenoise") is not None

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "core.middleware.LanguageCookieRedirectMiddleware",
    "core.middleware.CurrencyCookieMiddleware",
    "django.middleware.locale.LocaleMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]
if WHITENOISE_INSTALLED:
    MIDDLEWARE.insert(1, "whitenoise.middleware.WhiteNoiseMiddleware")

ROOT_URLCONF = "config.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                "core.context_processors.currency_context",
                "core.context_processors.auth_context",
                "core.catalog_context.global_catalog_context",
            ],
        },
    },
]

WSGI_APPLICATION = "config.wsgi.application"
ASGI_APPLICATION = "config.asgi.application"


db_engine = os.getenv("DJANGO_DB_ENGINE", "django.db.backends.sqlite3")
default_db_name = (
    resolve_sqlite_db_name()
    if db_engine == "django.db.backends.sqlite3"
    else str(BASE_DIR / "db.sqlite3")
)
DATABASES = {
    "default": {
        "ENGINE": db_engine,
        "NAME": default_db_name
        if db_engine == "django.db.backends.sqlite3"
        else os.getenv("DJANGO_DB_NAME", default_db_name),
        "USER": os.getenv("DJANGO_DB_USER", ""),
        "PASSWORD": os.getenv("DJANGO_DB_PASSWORD", ""),
        "HOST": os.getenv("DJANGO_DB_HOST", ""),
        "PORT": os.getenv("DJANGO_DB_PORT", ""),
    }
}
if db_engine == "django.db.backends.sqlite3":
    for key in ("USER", "PASSWORD", "HOST", "PORT"):
        DATABASES["default"].pop(key, None)


AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.CommonPasswordValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.NumericPasswordValidator",
    },
]


LANGUAGE_CODE = os.getenv("DJANGO_LANGUAGE_CODE", "kk")
LANGUAGES = [
    ("kk", "Қазақша"),
    ("ru", "Русский"),
    ("en", "English"),
]
TIME_ZONE = os.getenv("DJANGO_TIME_ZONE", "UTC")
USE_I18N = True
USE_TZ = True
LOCALE_PATHS = [BASE_DIR / "locale"]


STATIC_URL = "/static/"
STATICFILES_DIRS = [BASE_DIR / "static"]
STATIC_ROOT = BASE_DIR / "staticfiles"
STORAGES = {"default": {"BACKEND": "django.core.files.storage.FileSystemStorage"}}
if WHITENOISE_INSTALLED:
    STORAGES["staticfiles"] = {
        "BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage"
    }
else:
    STORAGES["staticfiles"] = {
        "BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage"
    }
WHITENOISE_MAX_AGE = int(os.getenv("DJANGO_WHITENOISE_MAX_AGE", "31536000"))
WHITENOISE_USE_FINDERS = DEBUG

MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"


if not DEBUG:
    SECURE_SSL_REDIRECT = env_bool("DJANGO_SECURE_SSL_REDIRECT", True)
    SESSION_COOKIE_SECURE = env_bool("DJANGO_SESSION_COOKIE_SECURE", True)
    CSRF_COOKIE_SECURE = env_bool("DJANGO_CSRF_COOKIE_SECURE", True)
    SECURE_HSTS_SECONDS = int(os.getenv("DJANGO_SECURE_HSTS_SECONDS", "31536000"))
    SECURE_HSTS_INCLUDE_SUBDOMAINS = env_bool(
        "DJANGO_SECURE_HSTS_INCLUDE_SUBDOMAINS", True
    )
    SECURE_HSTS_PRELOAD = env_bool("DJANGO_SECURE_HSTS_PRELOAD", True)
    SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
    SECURE_CONTENT_TYPE_NOSNIFF = True
    SECURE_REFERRER_POLICY = "strict-origin-when-cross-origin"
    X_FRAME_OPTIONS = "DENY"
else:
    SECURE_SSL_REDIRECT = False
    SESSION_COOKIE_SECURE = False
    CSRF_COOKIE_SECURE = False


LOGIN_URL = "users:login"
LOGIN_REDIRECT_URL = "users:profile"
LOGOUT_REDIRECT_URL = "core:home"
EMAIL_BACKEND = os.getenv(
    "DJANGO_EMAIL_BACKEND",
    "django.core.mail.backends.console.EmailBackend",
)
DEFAULT_FROM_EMAIL = os.getenv("DJANGO_DEFAULT_FROM_EMAIL", "noreply@technohub.local")


REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": [
        "rest_framework.authentication.SessionAuthentication",
        "rest_framework.authentication.BasicAuthentication",
    ],
    "DEFAULT_PERMISSION_CLASSES": [
        "rest_framework.permissions.AllowAny",
    ],
    "DEFAULT_FILTER_BACKENDS": [
        "django_filters.rest_framework.DjangoFilterBackend",
        "rest_framework.filters.SearchFilter",
        "rest_framework.filters.OrderingFilter",
    ],
    "DEFAULT_PAGINATION_CLASS": "rest_framework.pagination.PageNumberPagination",
    "PAGE_SIZE": 12,
    "EXCEPTION_HANDLER": "api.exceptions.custom_exception_handler",
}


LOG_DIR = Path(os.getenv("DJANGO_LOG_DIR", "logs"))
if not LOG_DIR.is_absolute():
    LOG_DIR = BASE_DIR / LOG_DIR
LOG_DIR.mkdir(parents=True, exist_ok=True)

LOG_LEVEL = os.getenv("DJANGO_LOG_LEVEL", "INFO").upper()
if not DEBUG and LOG_LEVEL == "DEBUG":
    LOG_LEVEL = "INFO"
if LOG_LEVEL not in {"CRITICAL", "ERROR", "WARNING", "INFO", "DEBUG"}:
    LOG_LEVEL = "INFO"

LOG_MAX_BYTES = int(os.getenv("DJANGO_LOG_MAX_BYTES", str(5 * 1024 * 1024)))
LOG_BACKUP_COUNT = int(os.getenv("DJANGO_LOG_BACKUP_COUNT", "5"))
DJANGO_SQL_LOG = env_bool("DJANGO_SQL_LOG", False)

LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "filters": {
        "sanitize": {"()": "config.logging_filters.SensitiveDataFilter"},
    },
    "formatters": {
        "verbose": {
            "format": "%(asctime)s [%(levelname)s] %(name)s:%(lineno)d %(message)s",
        },
        "simple": {
            "format": "%(levelname)s %(message)s",
        },
    },
    "handlers": {
        "console": {
            "class": "logging.StreamHandler",
            "formatter": "simple",
            "level": LOG_LEVEL,
            "filters": ["sanitize"],
        },
        "file": {
            "class": "logging.handlers.RotatingFileHandler",
            "filename": str(LOG_DIR / "django.log"),
            "maxBytes": LOG_MAX_BYTES,
            "backupCount": LOG_BACKUP_COUNT,
            "formatter": "verbose",
            "level": LOG_LEVEL,
            "filters": ["sanitize"],
        },
    },
    "root": {
        "handlers": ["console", "file"],
        "level": LOG_LEVEL,
    },
    "loggers": {
        "django": {
            "handlers": ["console", "file"],
            "level": LOG_LEVEL,
            "propagate": False,
        },
        "django.request": {
            "handlers": ["console", "file"],
            "level": "WARNING",
            "propagate": False,
        },
        "django.server": {
            "handlers": ["console", "file"],
            "level": LOG_LEVEL,
            "propagate": False,
        },
        "django.db.backends": {
            "handlers": ["console"],
            "level": "DEBUG" if DJANGO_SQL_LOG else "WARNING",
            "propagate": False,
        },
    },
}


DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

