from __future__ import annotations

from core.currency import format_money


CATEGORY_LABELS = {
    "accessories": "Accessories",
    "electronics": "Electronics & Computer",
    "laptops": "Laptops & Desktops",
    "mobiles": "Mobiles & Tablets",
    "smart": "SmartPhone & Smart TV",
}

BADGE_LABELS = {
    "new": "New",
    "sale": "SALE",
}

PRODUCTS = [
    {"name": "iPhone 6 Mockup", "category": "mobiles", "color": "white", "image": "img/product-3.png", "price": 1050.00, "old_price": 1250.00, "badge": "sale"},
    {"name": "Canon EOS 5D DSLR", "category": "electronics", "color": "black", "image": "img/product-4.png", "price": 990.00, "old_price": 1180.00, "badge": "new"},
    {"name": "Sigma 24-70mm Lens", "category": "accessories", "color": "gold", "image": "img/product-5.png", "price": 780.00, "old_price": 890.00, "badge": "new"},
    {"name": "YI Home Security Cam", "category": "smart", "color": "white", "image": "img/product-6.png", "price": 199.00, "old_price": 249.00, "badge": "sale"},
    {"name": "Polaroid OneStep 2", "category": "electronics", "color": "green", "image": "img/product-7.png", "price": 449.00, "old_price": 539.00, "badge": "new"},
    {"name": "Sony WH-1000XM4", "category": "accessories", "color": "white", "image": "img/product-8.png", "price": 329.00, "old_price": 399.00, "badge": "sale"},
    {"name": "Apple iMac 24-inch", "category": "electronics", "color": "green", "image": "img/product-9.png", "price": 1499.00, "old_price": 1699.00, "badge": "new"},
    {"name": "iPhone 5s Bundle", "category": "mobiles", "color": "gold", "image": "img/product-10.png", "price": 529.00, "old_price": 649.00, "badge": "sale"},
    {"name": "Ultrabook Air 14", "category": "laptops", "color": "white", "image": "img/product-11.png", "price": 1199.00, "old_price": 1399.00, "badge": "new"},
    {"name": "Tablet Stand Pro 10", "category": "accessories", "color": "white", "image": "img/product-12.png", "price": 139.00, "old_price": 179.00, "badge": "new"},
    {"name": "Smart Watch Orbit", "category": "smart", "color": "gold", "image": "img/product-13.png", "price": 289.00, "old_price": 349.00, "badge": "sale"},
    {"name": "AeroDrone X4", "category": "electronics", "color": "white", "image": "img/product-14.png", "price": 859.00, "old_price": 999.00, "badge": "new"},
    {"name": "NeoBuds Wireless", "category": "accessories", "color": "green", "image": "img/product-15.png", "price": 159.00, "old_price": 199.00, "badge": "sale"},
    {"name": "GamePad Fusion", "category": "smart", "color": "white", "image": "img/product-16.png", "price": 109.00, "old_price": 139.00, "badge": "new"},
    {"name": "Pulse Soundbar Mini", "category": "smart", "color": "black", "image": "img/product-17.png", "price": 259.00, "old_price": 309.00, "badge": "sale"},
    {"name": "PowerBank Core 20K", "category": "accessories", "color": "white", "image": "img/product-18.png", "price": 79.00, "old_price": 99.00, "badge": "new"},
    {"name": "Galaxy S22 Ultra", "category": "mobiles", "color": "green", "image": "img/product-3.png", "price": 1299.00, "old_price": 1449.00, "badge": "new"},
    {"name": "Redmi Note 13 Pro", "category": "mobiles", "color": "white", "image": "img/product-10.png", "price": 449.00, "old_price": 529.00, "badge": "sale"},
    {"name": "ASUS TUF A15", "category": "laptops", "color": "black", "image": "img/product-11.png", "price": 1399.00, "old_price": 1549.00, "badge": "new"},
    {"name": "Lenovo IdeaPad 5", "category": "laptops", "color": "green", "image": "img/product-11.png", "price": 999.00, "old_price": 1129.00, "badge": "sale"},
    {"name": "HP Pavilion 15", "category": "laptops", "color": "white", "image": "img/product-11.png", "price": 1049.00, "old_price": 1189.00, "badge": "new"},
    {"name": "iPad Air 5", "category": "mobiles", "color": "gold", "image": "img/product-12.png", "price": 699.00, "old_price": 799.00, "badge": "new"},
    {"name": "Smart TV Box 4K", "category": "smart", "color": "white", "image": "img/product-12.png", "price": 189.00, "old_price": 239.00, "badge": "sale"},
    {"name": "Wi-Fi Router AX3000", "category": "electronics", "color": "green", "image": "img/product-13.png", "price": 229.00, "old_price": 279.00, "badge": "new"},
]


def build_products(currency: str):
    items = []
    for idx, item in enumerate(PRODUCTS, start=1):
        items.append(
            {
                "id": idx,
                "name": item["name"],
                "category": item["category"],
                "category_label": CATEGORY_LABELS[item["category"]],
                "color": item["color"],
                "image": item["image"],
                "sku": f"TH-{idx:04d}",
                "stock": 12 + (idx % 11),
                "price_usd": item["price"],
                "old_price_usd": item["old_price"],
                "price_display": format_money(item["price"], currency),
                "old_price_display": format_money(item["old_price"], currency),
                "badge": BADGE_LABELS.get(item.get("badge"), ""),
            }
        )
    return items


def category_counts():
    counts = {key: 0 for key in CATEGORY_LABELS}
    for item in PRODUCTS:
        counts[item["category"]] += 1
    return counts


def color_counts():
    counts = {"gold": 0, "green": 0, "white": 0}
    for item in PRODUCTS:
        if item["color"] in counts:
            counts[item["color"]] += 1
    return counts
