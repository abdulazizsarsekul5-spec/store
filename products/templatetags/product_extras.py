from __future__ import annotations

from decimal import Decimal

from django import template

from core.currency import format_money

register = template.Library()


@register.filter
def format_price(amount, currency="USD"):
    if amount in (None, ""):
        return "-"
    return format_money(amount, currency)


@register.filter
def discount_percent(product):
    if not product or not getattr(product, "old_price", None):
        return 0
    old_price = Decimal(str(product.old_price))
    price = Decimal(str(product.price))
    if old_price <= 0 or old_price <= price:
        return 0
    return int(((old_price - price) / old_price) * Decimal("100"))


@register.filter
def status_badge(status: str):
    mapping = {
        "new": "badge bg-primary",
        "paid": "badge bg-success",
        "shipped": "badge bg-info text-dark",
        "delivered": "badge bg-success",
        "canceled": "badge bg-danger",
        "pending": "badge bg-warning text-dark",
        "failed": "badge bg-danger",
    }
    return mapping.get((status or "").lower(), "badge bg-secondary")
