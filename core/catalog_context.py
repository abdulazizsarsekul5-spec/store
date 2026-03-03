from __future__ import annotations

from django.db import OperationalError, ProgrammingError
from django.db.models import Count, Q

from products.models import Category


def global_catalog_context(request):
    fallback = {
        "accessories": 0,
        "electronics": 0,
        "laptops": 0,
        "mobiles": 0,
        "smart": 0,
    }
    slug_aliases = {
        "accessories": "accessories",
        "electronics": "electronics",
        "laptops": "laptops",
        "mobiles": "mobiles",
        "smart": "smart",
    }

    try:
        counts = (
            Category.objects.filter(is_active=True)
            .annotate(
                total=Count(
                    "products", filter=Q(products__is_available=True), distinct=True
                )
            )
            .values("slug", "total")
        )
        category_map = fallback.copy()
        for row in counts:
            slug = row["slug"]
            if slug in slug_aliases:
                category_map[slug_aliases[slug]] = row["total"]
    except (OperationalError, ProgrammingError):
        category_map = fallback

    return {
        "global_category_counts": category_map,
    }
