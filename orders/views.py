from __future__ import annotations

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db import transaction
from django.shortcuts import redirect, render
from django.utils.translation import gettext as _

from cart.services import calculate_cart_totals, get_or_create_cart
from core.currency import format_money, resolve_currency
from products.models import (
    DeliveryAddress,
    Order,
    OrderItem,
    OrderStatusHistory,
    Payment,
)

from .forms import CheckoutForm


def _cart_items_for_checkout(cart):
    if not cart:
        return []
    return list(cart.items.select_related("product", "product__brand").all())


@login_required
def index(request):
    orders_qs = (
        Order.objects.select_related("payment")
        .filter(user=request.user)
        .order_by("-created_at")
    )
    paginator = Paginator(orders_qs, 12)
    page_obj = paginator.get_page(request.GET.get("page"))
    currency = resolve_currency(request)

    context = {
        "orders": page_obj.object_list,
        "page_obj": page_obj,
        "is_paginated": page_obj.has_other_pages(),
        "query_string": "",
        "currency": currency,
    }
    return render(request, "orders/index.html", context)


@login_required
def cheackout(request):
    cart = get_or_create_cart(request, create=False)
    cart_items = _cart_items_for_checkout(cart)
    if not cart_items:
        messages.warning(request, _("Your cart is empty."))
        return redirect("products:shop")

    totals = calculate_cart_totals(cart)
    currency = resolve_currency(request)

    if request.method == "POST":
        form = CheckoutForm(request.POST)
        if form.is_valid():
            for item in cart_items:
                if item.product.stock < item.quantity:
                    messages.error(
                        request,
                        _("Insufficient stock for %(product)s.")
                        % {"product": item.product.name},
                    )
                    return redirect("cart:cart")

            with transaction.atomic():
                order = Order.objects.create(
                    user=request.user,
                    status=Order.STATUS_NEW,
                    total_amount=totals.subtotal,
                    comment=form.cleaned_data["comment"],
                )

                for item in cart_items:
                    OrderItem.objects.create(
                        order=order,
                        product=item.product,
                        quantity=item.quantity,
                        unit_price=item.product.price,
                    )
                    item.product.stock -= item.quantity
                    item.product.save(update_fields=["stock", "updated_at"])

                Payment.objects.create(
                    order=order,
                    method=form.cleaned_data["payment_method"],
                    status=Payment.STATUS_PENDING,
                    amount=totals.subtotal,
                )

                DeliveryAddress.objects.create(
                    user=request.user,
                    order=order,
                    city=form.cleaned_data["city"],
                    street=form.cleaned_data["street"],
                    house=form.cleaned_data["house"],
                    apartment=form.cleaned_data["apartment"],
                    postal_code=form.cleaned_data["postal_code"],
                    phone=form.cleaned_data["phone"],
                )

                OrderStatusHistory.objects.create(
                    order=order,
                    from_status=Order.STATUS_NEW,
                    to_status=Order.STATUS_NEW,
                    changed_by=request.user,
                    note="Order created from checkout",
                )

                cart.items.all().delete()

            messages.success(
                request,
                _("Order %(order)s has been created successfully.")
                % {"order": order.slug},
            )
            return redirect("orders:index")
    else:
        form = CheckoutForm(
            initial={
                "payment_method": Payment.METHOD_CARD,
                "phone": "87077067615",
                "city": "Almaty",
                "street": "Satbayev 20",
            }
        )

    context = {
        "cart_items": cart_items,
        "items_count": totals.items_count,
        "subtotal": totals.subtotal,
        "subtotal_display": format_money(totals.subtotal, currency),
        "currency": currency,
        "form": form,
    }
    return render(request, "orders/checkout.html", context)
