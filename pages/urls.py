from django.urls import path

from . import views

app_name = "pages"

urlpatterns = [
    path("bestseller/", views.bestseller, name="bestseller"),
    path("contact/", views.contact, name="contact"),
    path("404/", views.error_404_preview, name="error_404_preview"),
]
