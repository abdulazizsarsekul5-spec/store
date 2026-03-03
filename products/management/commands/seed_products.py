from __future__ import annotations

from django.core.management.base import BaseCommand
from django.db import transaction

from products.models import Brand, Category, Product

SAMPLE_CATEGORIES = [
    ("Accessories", "accessories"),
    ("Electronics & Computer", "electronics"),
    ("Laptops & Desktops", "laptops"),
    ("Mobiles & Tablets", "mobiles"),
    ("Smart Devices", "smart"),
]

SAMPLE_BRANDS = [
    ("Apple", "apple"),
    ("Canon", "canon"),
    ("Sony", "sony"),
    ("Samsung", "samsung"),
    ("Lenovo", "lenovo"),
    ("ASUS", "asus"),
]

SAMPLE_PRODUCTS = [
    (
        "iPhone 15 Pro",
        "TH-0001",
        "apple",
        "mobiles",
        1200,
        1399,
        Product.COLOR_WHITE,
        "img/product-3.png",
    ),
    (
        "Canon EOS 5D DSLR",
        "TH-0002",
        "canon",
        "electronics",
        990,
        1180,
        Product.COLOR_BLACK,
        "img/product-4.png",
    ),
    (
        "Sigma 24-70mm Lens",
        "TH-0003",
        "canon",
        "accessories",
        780,
        890,
        Product.COLOR_GOLD,
        "img/product-5.png",
    ),
    (
        "YI Home Security Cam",
        "TH-0004",
        "samsung",
        "smart",
        199,
        249,
        Product.COLOR_WHITE,
        "img/product-6.png",
    ),
    (
        "Polaroid OneStep 2",
        "TH-0005",
        "canon",
        "electronics",
        449,
        539,
        Product.COLOR_GREEN,
        "img/product-7.png",
    ),
    (
        "Sony WH-1000XM4",
        "TH-0006",
        "sony",
        "accessories",
        329,
        399,
        Product.COLOR_BLACK,
        "img/product-8.png",
    ),
    (
        "Apple iMac 24-inch",
        "TH-0007",
        "apple",
        "electronics",
        1499,
        1699,
        Product.COLOR_GREEN,
        "img/product-9.png",
    ),
    (
        "iPhone 14",
        "TH-0008",
        "apple",
        "mobiles",
        799,
        899,
        Product.COLOR_GOLD,
        "img/product-10.png",
    ),
    (
        "Ultrabook Air 14",
        "TH-0009",
        "lenovo",
        "laptops",
        1199,
        1399,
        Product.COLOR_WHITE,
        "img/product-11.png",
    ),
    (
        "Tablet Stand Pro 10",
        "TH-0010",
        "samsung",
        "accessories",
        139,
        179,
        Product.COLOR_WHITE,
        "img/product-12.png",
    ),
    (
        "Smart Watch Orbit",
        "TH-0011",
        "samsung",
        "smart",
        289,
        349,
        Product.COLOR_GOLD,
        "img/product-13.png",
    ),
    (
        "AeroDrone X4",
        "TH-0012",
        "sony",
        "electronics",
        859,
        999,
        Product.COLOR_WHITE,
        "img/product-14.png",
    ),
    (
        "NeoBuds Wireless",
        "TH-0013",
        "sony",
        "accessories",
        159,
        199,
        Product.COLOR_GREEN,
        "img/product-15.png",
    ),
    (
        "GamePad Fusion",
        "TH-0014",
        "samsung",
        "smart",
        109,
        139,
        Product.COLOR_WHITE,
        "img/product-16.png",
    ),
    (
        "Pulse Soundbar Mini",
        "TH-0015",
        "sony",
        "smart",
        259,
        309,
        Product.COLOR_BLACK,
        "img/product-17.png",
    ),
    (
        "PowerBank Core 20K",
        "TH-0016",
        "samsung",
        "accessories",
        79,
        99,
        Product.COLOR_WHITE,
        "img/product-18.png",
    ),
    (
        "Galaxy S24 Ultra",
        "TH-0017",
        "samsung",
        "mobiles",
        1299,
        1449,
        Product.COLOR_GREEN,
        "img/product-3.png",
    ),
    (
        "Redmi Note 13 Pro",
        "TH-0018",
        "samsung",
        "mobiles",
        449,
        529,
        Product.COLOR_WHITE,
        "img/product-10.png",
    ),
    (
        "ASUS TUF A15",
        "TH-0019",
        "asus",
        "laptops",
        1399,
        1549,
        Product.COLOR_BLACK,
        "img/product-11.png",
    ),
    (
        "Lenovo IdeaPad 5",
        "TH-0020",
        "lenovo",
        "laptops",
        999,
        1129,
        Product.COLOR_GREEN,
        "img/product-11.png",
    ),
    (
        "HP Pavilion 15",
        "TH-0021",
        "lenovo",
        "laptops",
        1049,
        1189,
        Product.COLOR_WHITE,
        "img/product-11.png",
    ),
    (
        "iPad Air 5",
        "TH-0022",
        "apple",
        "mobiles",
        699,
        799,
        Product.COLOR_GOLD,
        "img/product-12.png",
    ),
    (
        "Smart TV Box 4K",
        "TH-0023",
        "samsung",
        "smart",
        189,
        239,
        Product.COLOR_WHITE,
        "img/product-12.png",
    ),
    (
        "Wi-Fi Router AX3000",
        "TH-0024",
        "samsung",
        "electronics",
        229,
        279,
        Product.COLOR_GREEN,
        "img/product-13.png",
    ),
]


class Command(BaseCommand):
    help = "Seed demo brands/categories/products for TechnoHub storefront."

    @transaction.atomic
    def handle(self, *args, **options):
        categories = {}
        for name, slug in SAMPLE_CATEGORIES:
            category, _ = Category.objects.get_or_create(
                slug=slug,
                defaults={"name": name, "is_active": True},
            )
            if category.name != name:
                category.name = name
                category.is_active = True
                category.save(update_fields=["name", "is_active", "updated_at"])
            categories[slug] = category

        brands = {}
        for name, slug in SAMPLE_BRANDS:
            brand, _ = Brand.objects.get_or_create(
                slug=slug,
                defaults={"name": name, "is_active": True},
            )
            if brand.name != name:
                brand.name = name
                brand.is_active = True
                brand.save(update_fields=["name", "is_active", "updated_at"])
            brands[slug] = brand

        for index, row in enumerate(SAMPLE_PRODUCTS, start=1):
            (
                name,
                sku,
                brand_slug,
                category_slug,
                price,
                old_price,
                color,
                legacy_image,
            ) = row

            product, _ = Product.objects.get_or_create(
                sku=sku,
                defaults={
                    "name": name,
                    "slug": name.lower().replace(" ", "-").replace("&", "and"),
                    "brand": brands[brand_slug],
                    "price": price,
                    "old_price": old_price,
                    "stock": 10 + (index % 12),
                    "is_available": True,
                    "color": color,
                    "legacy_image": legacy_image,
                    "is_featured": index <= 8,
                    "is_new_arrival": index % 2 == 0,
                    "is_top_selling": index % 3 == 0,
                    "short_description": f"{name} from TechnoHub catalog.",
                    "description": f"{name} official catalog item with warranty and delivery support.",
                },
            )
            product.brand = brands[brand_slug]
            product.name = name
            product.price = price
            product.old_price = old_price
            product.color = color
            product.legacy_image = legacy_image
            product.is_available = True
            product.is_featured = index <= 8
            product.is_new_arrival = index % 2 == 0
            product.is_top_selling = index % 3 == 0
            product.stock = 10 + (index % 12)
            product.short_description = f"{name} from TechnoHub catalog."
            product.description = (
                f"{name} official catalog item with warranty and delivery support."
            )
            product.save()
            product.categories.set([categories[category_slug]])

        self.stdout.write(
            self.style.SUCCESS(
                "Seed complete: brands, categories, and 24 products are ready."
            )
        )
