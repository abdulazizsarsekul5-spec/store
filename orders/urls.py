from django.urls import path

from . import views

app_name = "orders"

urlpatterns = [
    path("orders/", views.index, name="index"),
    path("cheackout/", views.cheackout, name="cheackout"),
    path("checkout/", views.cheackout, name="checkout"),
]
