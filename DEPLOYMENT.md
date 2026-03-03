# Deployment Checklist (Before Domain Connect)

## 1) Server preparation

1. Install Python 3.12+ and `venv`.
2. Install PostgreSQL (recommended for production).
3. Create Linux user and project directory.
4. Clone project and create virtual env:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## 2) Environment setup

1. Copy `.env.example` to `.env`.
2. Set production values:
   - `DJANGO_ENV=production`
   - `DJANGO_DEBUG=False`
   - `DJANGO_SECRET_KEY=<long-random-secret>`
   - `DJANGO_ALLOWED_HOSTS=yourdomain.kz,www.yourdomain.kz`
   - PostgreSQL variables (`DJANGO_DB_*`)
3. Keep secure flags enabled:
   - `DJANGO_SECURE_SSL_REDIRECT=True`
   - `DJANGO_SESSION_COOKIE_SECURE=True`
   - `DJANGO_CSRF_COOKIE_SECURE=True`

## 3) Django preparation

```bash
python manage.py migrate
python manage.py collectstatic --noinput
python manage.py check --deploy
python manage.py createsuperuser
```

## 4) Gunicorn service

Example startup command:

```bash
gunicorn config.wsgi:application --bind 127.0.0.1:8000 --workers 3
```

Use `systemd` in production for auto-restart.

## 5) Nginx reverse proxy

1. Proxy `80/443` to `127.0.0.1:8000`.
2. Serve static/media directly from:
   - `staticfiles/`
   - `media/`
3. Enable HTTPS certificate (Let's Encrypt).
4. Configure HTTP -> HTTPS redirect.

## 6) Final domain switch checks

1. Open `https://yourdomain.kz/`
2. Verify:
   - login/register/logout
   - `/shop/`, `/single/`, `/cart/`, `/cheackout/`, `/contact/`
   - `POST /i18n/setlang/`
   - admin `/admin/`
3. Check logs:
   - app logs in `logs/django.log`
   - no secrets/tokens/passwords in logs
