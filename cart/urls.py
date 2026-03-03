from django.urls import path

from . import views

app_name = "cart"

urlpatterns = [
    path("cart/", views.cart_detail, name="cart"),
    path("cart/add/<slug:slug>/", views.add_to_cart, name="add"),
    path("cart/item/<int:item_id>/update/", views.update_cart_item, name="update_item"),
    path("cart/item/<int:item_id>/remove/", views.remove_cart_item, name="remove_item"),
    path("cart/clear/", views.clear_cart, name="clear"),
]
