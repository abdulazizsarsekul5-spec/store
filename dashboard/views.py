from django.db.models import Count, Q, Sum
from django.shortcuts import render

from core.currency import format_money, resolve_currency
from core.permissions import admin_required
from products.models import Brand, Category, Order, OrderItem, Product


@admin_required
def index(request):
    valid_order_statuses = [
        Order.STATUS_NEW,
        Order.STATUS_PAID,
        Order.STATUS_SHIPPED,
        Order.STATUS_DELIVERED,
    ]

    order_totals = Order.objects.filter(status__in=valid_order_statuses).aggregate(
        total_sales=Sum("total_amount")
    )
    total_sales = order_totals.get("total_sales") or 0
    total_items_sold = (
        OrderItem.objects.filter(order__status__in=valid_order_statuses).aggregate(
            total=Sum("quantity")
        )["total"]
        or 0
    )

    total_stock = Product.objects.aggregate(total=Sum("stock")).get("total") or 0
    low_stock_qs = Product.objects.filter(stock__lte=5, is_available=True)
    low_stock_count = low_stock_qs.count()
    low_stock_products = low_stock_qs.order_by("stock", "name")[:10]
    top_selling_products = (
        Product.objects.annotate(
            sold=Sum(
                "order_items__quantity",
                filter=Q(order_items__order__status__in=valid_order_statuses),
            )
        )
        .filter(sold__gt=0)
        .order_by("-sold", "name")[:10]
    )

    category_stats = Category.objects.annotate(
        total_products=Count("products", distinct=True)
    ).order_by("-total_products", "name")[:10]
    brand_stats = Brand.objects.annotate(
        total_products=Count("products", distinct=True)
    ).order_by("-total_products", "name")[:10]
    recent_orders = Order.objects.select_related("user").order_by("-created_at")[:8]
    currency = resolve_currency(request)

    context = {
        "total_products": Product.objects.count(),
        "total_categories": Category.objects.count(),
        "total_brands": Brand.objects.count(),
        "total_orders": Order.objects.count(),
        "total_items_sold": total_items_sold,
        "total_sales": total_sales,
        "total_sales_display": format_money(total_sales, currency),
        "total_stock": total_stock,
        "low_stock_products": low_stock_products,
        "low_stock_count": low_stock_count,
        "top_selling_products": top_selling_products,
        "category_stats": category_stats,
        "brand_stats": brand_stats,
        "recent_orders": recent_orders,
    }
    return render(request, "dashboard/index.html", context)
