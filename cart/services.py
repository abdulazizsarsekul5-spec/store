from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal

from django.db import transaction

from products.models import Cart, CartItem


@dataclass
class CartTotals:
    subtotal: Decimal
    items_count: int


def _ensure_session_key(request) -> str:
    if not request.session.session_key:
        request.session.create()
    return request.session.session_key


def _merge_cart_items(target_cart: Cart, source_cart: Cart) -> None:
    for source_item in source_cart.items.select_related("product"):
        target_item = CartItem.objects.filter(
            cart=target_cart,
            product=source_item.product,
        ).first()
        if target_item:
            target_item.quantity += source_item.quantity
            target_item.unit_price = source_item.product.price
            target_item.save(update_fields=["quantity", "unit_price", "updated_at"])
        else:
            source_item.cart = target_cart
            source_item.unit_price = source_item.product.price
            source_item.save(update_fields=["cart", "unit_price", "updated_at"])

    source_cart.is_active = False
    source_cart.save(update_fields=["is_active", "updated_at"])


@transaction.atomic
def get_or_create_cart(request, *, create: bool = True) -> Cart | None:
    session_key = request.session.session_key
    if create:
        session_key = _ensure_session_key(request)

    if request.user.is_authenticated:
        user_cart = (
            Cart.objects.filter(user=request.user, is_active=True)
            .order_by("-updated_at")
            .first()
        )
        guest_cart = None
        if session_key:
            guest_cart = (
                Cart.objects.filter(
                    user__isnull=True, session_key=session_key, is_active=True
                )
                .order_by("-updated_at")
                .first()
            )

        if not user_cart and not create:
            return guest_cart

        if not user_cart and create:
            user_cart = Cart.objects.create(
                user=request.user,
                session_key=session_key,
                is_active=True,
            )
        elif user_cart and session_key and not user_cart.session_key:
            user_cart.session_key = session_key
            user_cart.save(update_fields=["session_key", "updated_at"])

        if user_cart and guest_cart and guest_cart.pk != user_cart.pk:
            _merge_cart_items(user_cart, guest_cart)

        return user_cart

    if not session_key and not create:
        return None

    if create and not session_key:
        session_key = _ensure_session_key(request)

    if not session_key:
        return None

    cart = (
        Cart.objects.filter(user__isnull=True, session_key=session_key, is_active=True)
        .order_by("-updated_at")
        .first()
    )
    if cart:
        return cart
    if not create:
        return None
    return Cart.objects.create(session_key=session_key, is_active=True)


def calculate_cart_totals(cart: Cart | None) -> CartTotals:
    if not cart:
        return CartTotals(subtotal=Decimal("0.00"), items_count=0)

    subtotal = Decimal("0.00")
    items_count = 0
    for item in cart.items.all():
        subtotal += item.line_total
        items_count += item.quantity
    return CartTotals(subtotal=subtotal, items_count=items_count)
