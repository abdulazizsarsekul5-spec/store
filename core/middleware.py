from __future__ import annotations

from django.conf import settings
from django.http import HttpResponseRedirect

from .currency import SUPPORTED_CURRENCIES, replace_usd_with_currency, resolve_currency


class LanguageCookieRedirectMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
        self.default_lang = (settings.LANGUAGE_CODE or "kk").split("-")[0]
        self.supported_langs = {
            code.split("-")[0] for code, _ in getattr(settings, "LANGUAGES", [])
        }

    def __call__(self, request):
        if request.method == "GET" and request.path == "/":
            cookie_name = getattr(settings, "LANGUAGE_COOKIE_NAME", "django_language")
            cookie_lang = (request.COOKIES.get(cookie_name) or "").split("-")[0]
            if (
                cookie_lang
                and cookie_lang in self.supported_langs
                and cookie_lang != self.default_lang
            ):
                query = request.META.get("QUERY_STRING", "")
                query_suffix = f"?{query}" if query else ""
                return HttpResponseRedirect(f"/{cookie_lang}/{query_suffix}")
        return self.get_response(request)


class CurrencyCookieMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        current_currency = resolve_currency(request)

        requested_currency = (request.GET.get("currency") or "").upper()
        if requested_currency in SUPPORTED_CURRENCIES:
            response.set_cookie(
                "currency",
                requested_currency,
                max_age=60 * 60 * 24 * 365,
                samesite="Lax",
            )

        content_type = response.get("Content-Type", "")
        is_html = content_type.startswith("text/html")
        if (
            current_currency != "USD"
            and current_currency in SUPPORTED_CURRENCIES
            and is_html
            and not getattr(response, "streaming", False)
        ):
            charset = getattr(response, "charset", "utf-8") or "utf-8"
            html = response.content.decode(charset, errors="ignore")
            converted = replace_usd_with_currency(html, current_currency)
            response.content = converted.encode(charset)
            if response.has_header("Content-Length"):
                response["Content-Length"] = str(len(response.content))

        return response
