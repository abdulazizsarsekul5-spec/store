from __future__ import annotations

import os
import re
from decimal import Decimal, ROUND_HALF_UP

SUPPORTED_CURRENCIES = ("USD", "KZT", "RUB")
DEFAULT_CURRENCY = "USD"
USD_TO_KZT_RATE = Decimal(os.getenv("DJANGO_USD_TO_KZT_RATE", "510"))
USD_TO_RUB_RATE = Decimal(os.getenv("DJANGO_USD_TO_RUB_RATE", "95"))
USD_MONEY_PATTERN = re.compile(
    r"\$(\d{1,3}(?:,\d{3})*(?:\.\d{1,2})?|\d+(?:\.\d{1,2})?)"
)


def resolve_currency(request) -> str:
    requested = (request.GET.get("currency") or "").upper()
    cookie_currency = (request.COOKIES.get("currency") or "").upper()

    if requested in SUPPORTED_CURRENCIES:
        return requested
    if cookie_currency in SUPPORTED_CURRENCIES:
        return cookie_currency
    return DEFAULT_CURRENCY


def convert_from_usd(amount_usd: float | int | Decimal, currency: str) -> Decimal:
    amount = Decimal(str(amount_usd))
    if currency == "KZT":
        amount = amount * USD_TO_KZT_RATE
    elif currency == "RUB":
        amount = amount * USD_TO_RUB_RATE
    return amount.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def format_money(amount_usd: float | int | Decimal, currency: str) -> str:
    amount = convert_from_usd(amount_usd, currency)
    if currency == "KZT":
        return f"{amount:,.0f} KZT"
    if currency == "RUB":
        return f"{amount:,.0f} RUB"
    return f"${amount:,.2f}"


def build_currency_switch_url(request, target_currency: str) -> str:
    params = request.GET.copy()
    params["currency"] = target_currency
    query = params.urlencode()
    if query:
        return f"{request.path}?{query}"
    return request.path


def replace_usd_with_currency(html: str, currency: str) -> str:
    if currency == "USD":
        return html

    def _to_target_currency(match):
        raw = match.group(1).replace(",", "")
        try:
            usd = Decimal(raw)
        except Exception:
            return match.group(0)

        converted = convert_from_usd(usd, currency)
        if currency in {"KZT", "RUB"}:
            if converted == converted.to_integral():
                return f"{int(converted):,} {currency}"
            return f"{converted:,.2f} {currency}"
        return f"${converted:,.2f}"

    return USD_MONEY_PATTERN.sub(_to_target_currency, html)


def replace_usd_with_kzt(html: str) -> str:
    return replace_usd_with_currency(html, "KZT")
