# TechnoHub Django Project

Electro free HTML template integrated into Django with multilingual UI (kk/ru/en), ORM catalog, protected API, admin workflow, and production-oriented configuration.

## 1) Project structure

Main apps:

1. `core`
2. `pages`
3. `products`
4. `categories`
5. `cart`
6. `orders`
7. `users`
8. `payments`
9. `reviews`
10. `marketing`
11. `dashboard`
12. `api`

All apps have `apps.py`, `urls.py`, `views.py`, and templates.

## 2) What is implemented

- `DEBUG` controlled by env (`DJANGO_DEBUG`), production-ready path with `DJANGO_ENV=production`.
- `ALLOWED_HOSTS`, `SECRET_KEY`, DB credentials from env.
- `include + namespace` URL style in `config/urls.py`.
- Shared `templates/base.html` with header/footer/menu and active section behavior.
- Custom handlers:
  - `templates/404.html`
  - `templates/500.html`
- Product domain on ORM:
  - Models: `Product`, `Brand`, `Category` + 12 additional (`Order`, `OrderItem`, `Cart`, `CartItem`, `ProductReview`, `WishlistItem`, `ProductImage`, `Payment`, `DeliveryAddress`, `OrderStatusHistory`, `ProductTag`, `InventoryLog`)
  - Slug, unique SKU/slug, model validation.
  - Catalog search/filter/sort/pagination in `/shop/` with querystring preservation.
  - Product detail by slug in `/single/<slug>/`.
  - Wishlist and reviews (1-5 rating).
  - Working cart flow (add/update/remove/clear) and checkout order creation.
  - Brands list page with search + pagination (`/brands/`).
  - CRUD forms for `product/brand/category` (staff/manager/admin).
- API endpoints (JSON) for product domain:
  - `/api/products/`
  - `/api/brands/`
  - `/api/categories/`
  - `/api/product-reviews/`
  - `/api/orders/`
  - write methods protected (auth/staff).
- Admin:
  - Product-domain models registered.
  - `list_display/search_fields/list_filter` on multiple models.
  - inlines (`ProductImageInline`, `OrderItemInline`, `OrderStatusHistoryInline`).
  - admin actions (`mark available/unavailable`).
  - `fieldsets`, `prepopulated_fields`, `readonly_fields`.
- Users/auth:
  - Register/login/logout/profile.
  - CSRF protection.
  - `next=` redirects.
  - Logout supports GET (confirm page) + POST (safe action).
  - Password change/reset.
  - Profile edit includes avatar upload.
  - Simple login rate-limit (session based).
  - New users automatically get `customer` role group.
- Logging:
  - Sensitive data redaction filter in `config/logging_filters.py`.
  - Console/file handlers use sanitize filter.
- Currency switch (`USD/KZT/RUB`) with conversion rates from env.
- Dark/light theme with `localStorage` state.
- Team/About page: `/about/`.
- Dashboard statistics (`annotate + Count`) by category/brand.
- Seed command: `python manage.py seed_products`.

## 3) URL map (main)

- `/` -> `core:home`
- `/shop/` -> catalog page
- `/brands/` -> brands list page
- `/single/` -> legacy redirect to first product detail
- `/single/<slug>/` -> product detail
- `/products/manage/*` -> CRUD screens for staff
- `/wishlist/` -> user wishlist
- `/cart/` -> cart page
- `/checkout/` and `/cheackout/` -> checkout
- `/orders/` -> user orders
- `/contact/`, `/bestseller/`, `/about/`
- `/dashboard/` -> stats
- `/api/` -> API index
- `/api/status/` -> status JSON
- i18n:
  - `/ru/...`, `/en/...`
  - `POST /i18n/setlang/`

## 4) Local setup

```powershell
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
Copy-Item .env.example .env
python manage.py migrate
python manage.py seed_products
python manage.py setup_roles
python manage.py createsuperuser
python manage.py runserver
```

SQLite fallback note:
- If local disk blocks writes (`disk I/O error`), leave `DJANGO_DB_NAME` unset.
- Project auto-falls back to `%TEMP%\\technohub\\db.sqlite3`.

## 5) Test pages for auth

- `/users/register/`
- `/users/login/`
- `/users/logout/` (GET confirm + POST logout)
- `/users/profile/`
- `/users/password-change/`
- `/users/password-reset/`

## 6) Roles and permissions

Roles used:

1. `Customer` (authenticated user, `customer` group)
2. `Staff/Manager` (`is_staff=True` or `manager`/`admin` group)
3. `Admin` (`is_superuser=True`)

Restrictions:
- Product CRUD pages: staff/manager/admin only.
- Product write API: staff/admin only.
- Review create/update: authenticated + owner/staff rules.
- Django admin: staff/admin only.

Role bootstrap command:

`python manage.py setup_roles`

Creates groups `customer`, `manager`, `admin` and assigns manager/admin product-management permissions.

## 7) Product API mini docs

List products (filters):

`GET /api/products/?search=iphone&category=mobiles&brand=apple&min_price=500&max_price=1500&ordering=-price`

Product detail:

`GET /api/products/<slug>/`

Create product (staff only):

`POST /api/products/`

Product reviews:

`GET /api/product-reviews/?product=iphone-15-pro&rating_min=4`

Orders:

`GET /api/orders/` (non-staff sees only own orders)

Error format:

```json
{
  "status": 404,
  "message": "Not found."
}
```

## 8) Migrations, seed, and quality checks

```powershell
python manage.py makemigrations
python manage.py migrate
python manage.py seed_products
python manage.py setup_roles
python manage.py check
python manage.py test --noinput
```

## 9) Static and media

- `STATIC_URL=/static/`, `STATICFILES_DIRS=static`, `STATIC_ROOT=staticfiles`
- `MEDIA_URL=/media/`, `MEDIA_ROOT=media`
- Product/user image validators:
  - file extension restrictions
  - size limit
- Placeholder image: `static/img/placeholder-product.png`
- Favicon via static: `static/img/favicon.png`
- Password reset emails use console backend by default in local/dev (`DJANGO_EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend`).

Collectstatic:

```powershell
python manage.py collectstatic --noinput
```

## 10) Production/hosting notes

- Set:
  - `DJANGO_ENV=production`
  - `DJANGO_DEBUG=False`
  - `DJANGO_SECRET_KEY=<secure>`
  - `DJANGO_ALLOWED_HOSTS=<domain>`
- Optional PostgreSQL env:
  - `DJANGO_DB_ENGINE=django.db.backends.postgresql`
  - `DJANGO_DB_NAME`, `DJANGO_DB_USER`, `DJANGO_DB_PASSWORD`, `DJANGO_DB_HOST`, `DJANGO_DB_PORT`
- HTTPS/secure headers are enabled in production settings block.
- Gunicorn:
  - `gunicorn config.wsgi:application -c gunicorn.conf.py`

## 11) Monitoring and operations

Logs:
- `logs/django.log`

Restart examples:
- systemd: `sudo systemctl restart technohub`
- docker compose: `docker compose restart web`

Backup strategy (minimum):
1. Daily DB dump.
2. Keep last 7 dumps.
3. Weekly restore check on staging.

PostgreSQL dump example:

```bash
pg_dump -Fc technohub > backups/technohub_YYYYMMDD.dump
```

## 12) Formatting/linting

`pyproject.toml` includes `black` + `isort`.

```powershell
python -m isort .
python -m black .
```

## 13) Security logging

`config/logging_filters.py` redacts:
- `SECRET`, `SECRET_KEY`, `DJANGO_SECRET_KEY`
- `TOKEN`, `API_KEY`, `PASSWORD`
- `Authorization`, `Bearer ...`
