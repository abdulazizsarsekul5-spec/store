from __future__ import annotations

from django.conf import settings

from cart.services import calculate_cart_totals, get_or_create_cart
from .permissions import is_admin_user, is_manager_user
from .currency import (
    USD_TO_KZT_RATE,
    USD_TO_RUB_RATE,
    build_currency_switch_url,
    format_money,
    resolve_currency,
)


def _language_neutral_next(full_path: str) -> str:
    if not full_path:
        return "/"
    if not full_path.startswith("/"):
        full_path = "/" + full_path

    for code, _ in settings.LANGUAGES:
        slash_prefix = f"/{code}/"
        exact_prefix = f"/{code}"

        if full_path.startswith(slash_prefix):
            remainder = full_path[len(slash_prefix) :]
            return "/" + remainder if remainder else "/"
        if full_path == exact_prefix:
            return "/"
        if full_path.startswith(exact_prefix + "?"):
            return "/" + full_path[len(exact_prefix) :]

    return full_path


def currency_context(request):
    current_currency = resolve_currency(request)
    neutral_next = _language_neutral_next(request.get_full_path())
    try:
        cart = get_or_create_cart(request, create=False)
        cart_totals = calculate_cart_totals(cart)
        cart_total_display = format_money(cart_totals.subtotal, current_currency)
    except Exception:
        cart_total_display = format_money(0, current_currency)

    return {
        "current_currency": current_currency,
        "currency_switch_urls": {
            "USD": build_currency_switch_url(request, "USD"),
            "KZT": build_currency_switch_url(request, "KZT"),
            "RUB": build_currency_switch_url(request, "RUB"),
        },
        "usd_to_kzt_rate": str(USD_TO_KZT_RATE),
        "usd_to_rub_rate": str(USD_TO_RUB_RATE),
        "cart_total_display": cart_total_display,
        "language_switch_next": neutral_next,
    }


def auth_context(request):
    return {
        "is_admin": is_admin_user(request.user),
        "is_manager": is_manager_user(request.user),
    }
