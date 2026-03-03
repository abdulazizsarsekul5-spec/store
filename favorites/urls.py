from django.urls import path

from . import views

app_name = "favorites"

urlpatterns = [
    path("", views.index, name="index"),
    path("toggle/<slug:slug>/", views.toggle_favorite, name="toggle"),
]
