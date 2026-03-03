from django.urls import include, path
from rest_framework.routers import SimpleRouter

from . import views

app_name = "api"

router = SimpleRouter()
router.register("movies", views.MovieViewSet, basename="movies")
router.register("genres", views.GenreViewSet, basename="genres")
router.register("people", views.PersonViewSet, basename="people")
router.register("reviews", views.ReviewViewSet, basename="reviews")
router.register("countries", views.CountryViewSet, basename="countries")
router.register("languages", views.LanguageViewSet, basename="languages")
router.register("products", views.ProductViewSet, basename="products")
router.register("brands", views.BrandViewSet, basename="brands")
router.register("categories", views.CategoryViewSet, basename="categories")
router.register("product-reviews", views.ProductReviewViewSet, basename="product-reviews")
router.register("orders", views.OrderViewSet, basename="orders")

urlpatterns = [
    path("", views.index, name="index"),
    path("status/", views.status, name="status"),
    path("", include(router.urls)),
]
