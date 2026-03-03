from django.contrib import admin

from .models import (
    Brand,
    Cart,
    CartItem,
    Category,
    DeliveryAddress,
    InventoryLog,
    Order,
    OrderItem,
    OrderStatusHistory,
    Payment,
    Product,
    ProductImage,
    ProductReview,
    ProductTag,
    WishlistItem,
)


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1
    fields = ("image", "alt_text", "is_primary")


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    fields = ("product", "quantity", "unit_price")


class OrderStatusHistoryInline(admin.TabularInline):
    model = OrderStatusHistory
    extra = 0
    fields = ("from_status", "to_status", "changed_by", "note", "created_at")
    readonly_fields = ("created_at",)


@admin.action(description="Mark selected products as available")
def mark_available(modeladmin, request, queryset):
    queryset.update(is_available=True)


@admin.action(description="Mark selected products as unavailable")
def mark_unavailable(modeladmin, request, queryset):
    queryset.update(is_available=False)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "name",
        "sku",
        "brand",
        "price",
        "stock",
        "is_available",
        "is_featured",
    )
    search_fields = ("name", "sku", "slug", "brand__name")
    list_filter = ("is_available", "is_featured", "is_new_arrival", "color", "brand")
    prepopulated_fields = {"slug": ("name",)}
    filter_horizontal = ("categories", "tags")
    readonly_fields = ("created_at", "updated_at")
    actions = (mark_available, mark_unavailable)
    inlines = [ProductImageInline]
    fieldsets = (
        ("Main", {"fields": ("name", "slug", "sku", "brand", "categories", "tags")}),
        (
            "Content",
            {"fields": ("short_description", "description", "legacy_image", "color")},
        ),
        (
            "Pricing and Stock",
            {"fields": ("price", "old_price", "stock", "is_available")},
        ),
        (
            "Flags",
            {"fields": ("is_featured", "is_new_arrival", "is_top_selling")},
        ),
        ("Audit", {"fields": ("created_at", "updated_at")}),
    )


@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "slug", "is_active", "created_at")
    search_fields = ("name", "slug")
    list_filter = ("is_active", "created_at")
    prepopulated_fields = {"slug": ("name",)}
    readonly_fields = ("created_at", "updated_at")


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "slug", "parent", "is_active", "created_at")
    search_fields = ("name", "slug", "parent__name")
    list_filter = ("is_active", "parent", "created_at")
    prepopulated_fields = {"slug": ("name",)}
    readonly_fields = ("created_at", "updated_at")


@admin.register(ProductTag)
class ProductTagAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "slug", "created_at")
    search_fields = ("name", "slug")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(ProductImage)
class ProductImageAdmin(admin.ModelAdmin):
    list_display = ("id", "product", "is_primary", "created_at")
    search_fields = ("product__name", "product__sku", "alt_text")
    list_filter = ("is_primary", "created_at")


@admin.register(ProductReview)
class ProductReviewAdmin(admin.ModelAdmin):
    list_display = ("id", "product", "user", "rating", "is_published", "created_at")
    search_fields = ("product__name", "user__username", "title", "text")
    list_filter = ("is_published", "rating", "created_at")


@admin.register(WishlistItem)
class WishlistItemAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "product", "created_at")
    search_fields = ("user__username", "product__name", "product__sku")
    list_filter = ("created_at",)


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "session_key", "is_active", "updated_at")
    search_fields = ("user__username", "session_key")
    list_filter = ("is_active", "updated_at")


@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display = ("id", "cart", "product", "quantity", "unit_price", "created_at")
    search_fields = (
        "product__name",
        "product__sku",
        "cart__session_key",
        "cart__user__username",
    )
    list_filter = ("created_at",)


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "slug", "user", "status", "total_amount", "created_at")
    search_fields = ("slug", "user__username", "user__email")
    list_filter = ("status", "created_at")
    readonly_fields = ("created_at", "updated_at")
    inlines = [OrderItemInline, OrderStatusHistoryInline]


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ("id", "order", "method", "status", "amount", "created_at")
    search_fields = ("order__slug", "transaction_id")
    list_filter = ("status", "method", "created_at")


@admin.register(DeliveryAddress)
class DeliveryAddressAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "city", "street", "phone", "is_default")
    search_fields = ("user__username", "city", "street", "phone")
    list_filter = ("is_default", "city")


@admin.register(OrderStatusHistory)
class OrderStatusHistoryAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "order",
        "from_status",
        "to_status",
        "changed_by",
        "created_at",
    )
    search_fields = ("order__slug", "changed_by__username", "note")
    list_filter = ("from_status", "to_status", "created_at")


@admin.register(InventoryLog)
class InventoryLogAdmin(admin.ModelAdmin):
    list_display = ("id", "product", "delta", "reason", "changed_by", "created_at")
    search_fields = ("product__name", "product__sku", "note")
    list_filter = ("reason", "created_at")
