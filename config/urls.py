"""Project URL configuration."""

from django.conf import settings
from django.conf.urls.i18n import i18n_patterns
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

# Ensure admin panel is superuser-only.
from config import admin_site  # noqa: F401

urlpatterns = [
    path("admin/", admin.site.urls),
    path("i18n/", include("django.conf.urls.i18n")),
]

localized_urlpatterns = [
    path("", include(("core.urls", "core"), namespace="core")),
    path("", include(("products.urls", "products"), namespace="products")),
    path("", include(("pages.urls", "pages"), namespace="pages")),
    path("", include(("cart.urls", "cart"), namespace="cart")),
    path("", include(("orders.urls", "orders"), namespace="orders")),
    path("books/", include(("books.urls", "books"), namespace="books")),
    path("authors/", include(("authors.urls", "authors"), namespace="authors")),
    path("categories/", include(("categories.urls", "categories"), namespace="categories")),
    path("movies/", include(("movies.urls", "movies"), namespace="movies")),
    path("favorites/", include(("favorites.urls", "favorites"), namespace="favorites")),
    path("watchlist/", include(("watchlist.urls", "watchlist"), namespace="watchlist")),
    path("genres/", include(("genres.urls", "genres"), namespace="genres")),
    path("people/", include(("people.urls", "people"), namespace="people")),
    path("users/", include(("users.urls", "users"), namespace="users")),
    path("payments/", include(("payments.urls", "payments"), namespace="payments")),
    path("reviews/", include(("reviews.urls", "reviews"), namespace="reviews")),
    path("marketing/", include(("marketing.urls", "marketing"), namespace="marketing")),
    path("dashboard/", include(("dashboard.urls", "dashboard"), namespace="dashboard")),
    path("api/", include(("api.urls", "api"), namespace="api")),
]

urlpatterns += i18n_patterns(
    *localized_urlpatterns,
    prefix_default_language=False,
)

handler404 = "core.views.error_404"
handler500 = "core.views.error_500"

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
