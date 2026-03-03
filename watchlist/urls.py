from django.urls import path

from . import views

app_name = "watchlist"

urlpatterns = [
    path("", views.index, name="index"),
    path("toggle/<slug:slug>/", views.toggle_watchlist, name="toggle"),
    path("set-status/<slug:slug>/", views.set_status, name="set_status"),
]
