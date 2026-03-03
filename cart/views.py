from __future__ import annotations

from django.contrib import messages
from django.http import HttpResponseRedirect
from django.shortcuts import get_object_or_404, render
from django.urls import reverse
from django.utils.translation import gettext as _
from django.views.decorators.http import require_POST

from core.currency import format_money, resolve_currency
from products.models import CartItem, Product

from .services import calculate_cart_totals, get_or_create_cart


def _parse_quantity(raw_quantity: str, default: int = 1) -> int:
    try:
        value = int(raw_quantity)
    except (TypeError, ValueError):
        return default
    return min(max(value, 1), 99)


def _next_or_default(request, fallback: str) -> str:
    next_url = request.POST.get("next") or request.GET.get("next")
    if next_url:
        return next_url
    return fallback


def _cart_item_for_request(request, item_id: int):
    cart = get_or_create_cart(request, create=False)
    if not cart:
        return None, None
    item = (
        CartItem.objects.filter(cart=cart, pk=item_id).select_related("product").first()
    )
    return cart, item


def cart_detail(request):
    cart = get_or_create_cart(request, create=False)
    items = (
        cart.items.select_related("product", "product__brand").prefetch_related(
            "product__images"
        )
        if cart
        else []
    )
    totals = calculate_cart_totals(cart)
    currency = resolve_currency(request)

    context = {
        "cart": cart,
        "cart_items": items,
        "items_count": totals.items_count,
        "subtotal": totals.subtotal,
        "subtotal_display": format_money(totals.subtotal, currency),
        "currency": currency,
    }
    return render(request, "cart/cart.html", context)


@require_POST
def add_to_cart(request, slug):
    product = get_object_or_404(Product, slug=slug, is_available=True)
    quantity = _parse_quantity(request.POST.get("quantity"), default=1)
    cart = get_or_create_cart(request, create=True)

    item, created = CartItem.objects.get_or_create(
        cart=cart,
        product=product,
        defaults={"quantity": quantity, "unit_price": product.price},
    )
    if created:
        messages.success(request, _("Product added to cart."))
    else:
        item.quantity = min(item.quantity + quantity, 99)
        item.unit_price = product.price
        item.save(update_fields=["quantity", "unit_price", "updated_at"])
        messages.success(request, _("Cart quantity updated."))

    return HttpResponseRedirect(_next_or_default(request, reverse("cart:cart")))


@require_POST
def update_cart_item(request, item_id):
    cart, item = _cart_item_for_request(request, item_id)
    if not cart or not item:
        messages.error(request, _("Cart item not found."))
        return HttpResponseRedirect(reverse("cart:cart"))

    quantity = _parse_quantity(request.POST.get("quantity"), default=item.quantity)
    item.quantity = quantity
    item.unit_price = item.product.price
    item.save(update_fields=["quantity", "unit_price", "updated_at"])
    messages.success(request, _("Cart item updated."))
    return HttpResponseRedirect(reverse("cart:cart"))


@require_POST
def remove_cart_item(request, item_id):
    cart, item = _cart_item_for_request(request, item_id)
    if not cart or not item:
        messages.error(request, _("Cart item not found."))
        return HttpResponseRedirect(reverse("cart:cart"))

    item.delete()
    messages.info(request, _("Item removed from cart."))
    return HttpResponseRedirect(reverse("cart:cart"))


@require_POST
def clear_cart(request):
    cart = get_or_create_cart(request, create=False)
    if cart:
        cart.items.all().delete()
    messages.info(request, _("Cart cleared."))
    return HttpResponseRedirect(reverse("cart:cart"))
