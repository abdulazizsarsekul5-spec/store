from __future__ import annotations

from decimal import Decimal
from uuid import uuid4

from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.validators import (
    FileExtensionValidator,
    MaxValueValidator,
    MinValueValidator,
)
from django.db import models
from django.db.models import Avg, Q
from django.template.defaultfilters import slugify
from django.urls import reverse
from django.utils.translation import gettext_lazy as _


def validate_image_file_size(file_obj):
    max_size = 5 * 1024 * 1024  # 5 MB
    if file_obj and file_obj.size > max_size:
        raise ValidationError(_("Image file is too large (max 5 MB)."))


def build_unique_slug(
    model_cls: type[models.Model], value: str, instance_id=None
) -> str:
    base = slugify(value)[:220] or uuid4().hex[:12]
    slug = base
    idx = 2
    queryset = model_cls.objects.all()
    if instance_id:
        queryset = queryset.exclude(pk=instance_id)
    while queryset.filter(slug=slug).exists():
        suffix = f"-{idx}"
        slug = f"{base[:220 - len(suffix)]}{suffix}"
        idx += 1
    return slug


class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Brand(TimeStampedModel):
    name = models.CharField(max_length=140, unique=True)
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["name"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = build_unique_slug(Brand, self.name, self.pk)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Category(TimeStampedModel):
    name = models.CharField(max_length=140, unique=True)
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    parent = models.ForeignKey(
        "self",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="children",
    )
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["name"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = build_unique_slug(Category, self.name, self.pk)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class ProductTag(TimeStampedModel):
    name = models.CharField(max_length=80, unique=True)
    slug = models.SlugField(max_length=120, unique=True, blank=True)

    class Meta:
        ordering = ["name"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = build_unique_slug(ProductTag, self.name, self.pk)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Product(TimeStampedModel):
    COLOR_GOLD = "gold"
    COLOR_GREEN = "green"
    COLOR_WHITE = "white"
    COLOR_BLACK = "black"
    COLOR_CHOICES = [
        (COLOR_GOLD, _("Gold")),
        (COLOR_GREEN, _("Green")),
        (COLOR_WHITE, _("White")),
        (COLOR_BLACK, _("Black")),
    ]

    name = models.CharField(max_length=220)
    slug = models.SlugField(max_length=240, unique=True, blank=True)
    sku = models.CharField(max_length=64, unique=True)
    brand = models.ForeignKey(Brand, on_delete=models.PROTECT, related_name="products")
    categories = models.ManyToManyField(Category, related_name="products", blank=True)
    tags = models.ManyToManyField(ProductTag, related_name="products", blank=True)
    short_description = models.CharField(max_length=280, blank=True)
    description = models.TextField(blank=True)
    legacy_image = models.CharField(max_length=255, blank=True, default="")
    color = models.CharField(
        max_length=16,
        choices=COLOR_CHOICES,
        default=COLOR_WHITE,
    )
    price = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0.01"))],
    )
    old_price = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        null=True,
        blank=True,
        validators=[MinValueValidator(Decimal("0.01"))],
    )
    stock = models.PositiveIntegerField(default=0)
    is_available = models.BooleanField(default=True)
    is_featured = models.BooleanField(default=False)
    is_new_arrival = models.BooleanField(default=False)
    is_top_selling = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at", "name"]
        indexes = [
            models.Index(fields=["name"]),
            models.Index(fields=["slug"]),
            models.Index(fields=["sku"]),
        ]

    def clean(self):
        if self.price is not None and self.price <= 0:
            raise ValidationError({"price": _("Price must be greater than 0.")})
        if self.old_price and self.old_price < self.price:
            raise ValidationError(
                {"old_price": _("Old price must be greater or equal to current price.")}
            )

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = build_unique_slug(Product, self.name, self.pk)
        self.full_clean()
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("products:single", kwargs={"slug": self.slug})

    @property
    def average_rating(self) -> Decimal:
        result = self.reviews.aggregate(avg=Avg("rating"))
        return Decimal(str(result.get("avg") or 0)).quantize(Decimal("0.1"))

    @property
    def primary_image(self):
        return self.images.filter(is_primary=True).first() or self.images.first()

    def __str__(self):
        return self.name


class ProductImage(TimeStampedModel):
    product = models.ForeignKey(
        Product, on_delete=models.CASCADE, related_name="images"
    )
    image = models.ImageField(
        upload_to="products/images/%Y/%m/%d",
        validators=[
            FileExtensionValidator(["jpg", "jpeg", "png", "webp"]),
            validate_image_file_size,
        ],
    )
    alt_text = models.CharField(max_length=180, blank=True)
    is_primary = models.BooleanField(default=False)

    class Meta:
        ordering = ["-is_primary", "-created_at"]
        constraints = [
            models.UniqueConstraint(
                fields=["product", "is_primary"],
                condition=Q(is_primary=True),
                name="one_primary_product_image",
            )
        ]

    def __str__(self):
        return f"{self.product.name} image"


class WishlistItem(TimeStampedModel):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="wishlist_items",
    )
    product = models.ForeignKey(
        Product, on_delete=models.CASCADE, related_name="wishlisted_by"
    )

    class Meta:
        ordering = ["-created_at"]
        constraints = [
            models.UniqueConstraint(
                fields=["user", "product"], name="unique_wishlist_item"
            )
        ]

    def __str__(self):
        return f"{self.user} -> {self.product}"


class Cart(TimeStampedModel):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="carts",
        null=True,
        blank=True,
    )
    session_key = models.CharField(max_length=120, blank=True, null=True, db_index=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["-updated_at"]

    def __str__(self):
        owner = self.user.username if self.user_id else self.session_key or "anonymous"
        return f"Cart({owner})"


class CartItem(TimeStampedModel):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name="items")
    product = models.ForeignKey(
        Product, on_delete=models.CASCADE, related_name="cart_items"
    )
    quantity = models.PositiveIntegerField(default=1, validators=[MinValueValidator(1)])
    unit_price = models.DecimalField(
        max_digits=12, decimal_places=2, validators=[MinValueValidator(Decimal("0.01"))]
    )

    class Meta:
        ordering = ["-created_at"]
        constraints = [
            models.UniqueConstraint(fields=["cart", "product"], name="unique_cart_item")
        ]

    @property
    def line_total(self) -> Decimal:
        return self.unit_price * self.quantity

    def __str__(self):
        return f"{self.product} x {self.quantity}"


class Order(TimeStampedModel):
    STATUS_NEW = "new"
    STATUS_PAID = "paid"
    STATUS_SHIPPED = "shipped"
    STATUS_DELIVERED = "delivered"
    STATUS_CANCELED = "canceled"
    STATUS_CHOICES = [
        (STATUS_NEW, _("New")),
        (STATUS_PAID, _("Paid")),
        (STATUS_SHIPPED, _("Shipped")),
        (STATUS_DELIVERED, _("Delivered")),
        (STATUS_CANCELED, _("Canceled")),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="orders"
    )
    slug = models.SlugField(max_length=240, unique=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_NEW)
    total_amount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0.00"))],
        default=0,
    )
    comment = models.TextField(blank=True)

    class Meta:
        ordering = ["-created_at"]

    def save(self, *args, **kwargs):
        if not self.slug:
            base = f"order-{self.user_id or 'guest'}-{uuid4().hex[:8]}"
            self.slug = build_unique_slug(Order, base, self.pk)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Order {self.slug}"


class OrderItem(TimeStampedModel):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="items")
    product = models.ForeignKey(
        Product, on_delete=models.PROTECT, related_name="order_items"
    )
    quantity = models.PositiveIntegerField(default=1, validators=[MinValueValidator(1)])
    unit_price = models.DecimalField(
        max_digits=12, decimal_places=2, validators=[MinValueValidator(Decimal("0.01"))]
    )

    class Meta:
        ordering = ["id"]

    @property
    def line_total(self) -> Decimal:
        return self.unit_price * self.quantity

    def __str__(self):
        return f"{self.order.slug}: {self.product} x {self.quantity}"


class Payment(TimeStampedModel):
    METHOD_CARD = "card"
    METHOD_CASH = "cash"
    METHOD_BANK = "bank"
    METHOD_CHOICES = [
        (METHOD_CARD, _("Card")),
        (METHOD_CASH, _("Cash")),
        (METHOD_BANK, _("Bank transfer")),
    ]

    STATUS_PENDING = "pending"
    STATUS_SUCCESS = "success"
    STATUS_FAILED = "failed"
    STATUS_CHOICES = [
        (STATUS_PENDING, _("Pending")),
        (STATUS_SUCCESS, _("Success")),
        (STATUS_FAILED, _("Failed")),
    ]

    order = models.OneToOneField(
        Order, on_delete=models.CASCADE, related_name="payment"
    )
    method = models.CharField(
        max_length=20, choices=METHOD_CHOICES, default=METHOD_CARD
    )
    status = models.CharField(
        max_length=20, choices=STATUS_CHOICES, default=STATUS_PENDING
    )
    transaction_id = models.CharField(max_length=120, blank=True)
    amount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0.00"))],
        default=0,
    )

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"Payment {self.order.slug}"


class DeliveryAddress(TimeStampedModel):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="delivery_addresses",
    )
    order = models.OneToOneField(
        Order,
        on_delete=models.CASCADE,
        related_name="delivery_address",
        null=True,
        blank=True,
    )
    city = models.CharField(max_length=120)
    street = models.CharField(max_length=220)
    house = models.CharField(max_length=40, blank=True)
    apartment = models.CharField(max_length=40, blank=True)
    postal_code = models.CharField(max_length=24, blank=True)
    phone = models.CharField(max_length=40)
    is_default = models.BooleanField(default=False)

    class Meta:
        ordering = ["-is_default", "-created_at"]

    def __str__(self):
        return f"{self.city}, {self.street}"


class OrderStatusHistory(TimeStampedModel):
    order = models.ForeignKey(
        Order, on_delete=models.CASCADE, related_name="status_history"
    )
    from_status = models.CharField(max_length=20, choices=Order.STATUS_CHOICES)
    to_status = models.CharField(max_length=20, choices=Order.STATUS_CHOICES)
    changed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="changed_order_statuses",
    )
    note = models.CharField(max_length=255, blank=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.order.slug}: {self.from_status} -> {self.to_status}"


class ProductReview(TimeStampedModel):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="product_reviews",
    )
    product = models.ForeignKey(
        Product, on_delete=models.CASCADE, related_name="reviews"
    )
    rating = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    title = models.CharField(max_length=180, blank=True)
    text = models.TextField(blank=True)
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ["-created_at"]
        constraints = [
            models.UniqueConstraint(
                fields=["user", "product"], name="unique_product_review"
            )
        ]

    def clean(self):
        if self.rating < 1 or self.rating > 5:
            raise ValidationError({"rating": _("Rating must be between 1 and 5.")})

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.user} review of {self.product}"


class InventoryLog(TimeStampedModel):
    REASON_PURCHASE = "purchase"
    REASON_RETURN = "return"
    REASON_MANUAL = "manual"
    REASON_CHOICES = [
        (REASON_PURCHASE, _("Purchase")),
        (REASON_RETURN, _("Return")),
        (REASON_MANUAL, _("Manual correction")),
    ]

    product = models.ForeignKey(
        Product, on_delete=models.CASCADE, related_name="inventory_logs"
    )
    delta = models.IntegerField()
    reason = models.CharField(
        max_length=20, choices=REASON_CHOICES, default=REASON_MANUAL
    )
    changed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="inventory_changes",
    )
    note = models.CharField(max_length=255, blank=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.product.sku}: {self.delta}"
