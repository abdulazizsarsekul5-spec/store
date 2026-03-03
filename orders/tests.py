from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from products.models import (
    Brand,
    CartItem,
    Category,
    DeliveryAddress,
    Order,
    Payment,
    Product,
)


class CheckoutFlowTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        user_model = get_user_model()
        cls.user = user_model.objects.create_user(
            username="checkout-user",
            password="StrongPass123!",
            email="checkout@example.com",
        )
        cls.brand = Brand.objects.create(name="OrderBrand", slug="orderbrand")
        cls.category = Category.objects.create(
            name="OrderCategory", slug="ordercategory"
        )
        cls.product = Product.objects.create(
            name="Order Product",
            slug="order-product",
            sku="ORDER-001",
            brand=cls.brand,
            price=250,
            old_price=300,
            stock=20,
            is_available=True,
            color=Product.COLOR_BLACK,
        )
        cls.product.categories.add(cls.category)

    def test_checkout_creates_order_payment_and_address(self):
        self.client.login(username="checkout-user", password="StrongPass123!")

        self.client.post(
            reverse("cart:add", kwargs={"slug": self.product.slug}),
            {"quantity": 3},
            follow=False,
        )
        self.assertEqual(CartItem.objects.count(), 1)

        checkout_url = reverse("orders:checkout")
        payload = {
            "city": "Almaty",
            "street": "Satbayev 20",
            "house": "20",
            "apartment": "10",
            "postal_code": "050000",
            "phone": "87077067615",
            "comment": "Test order",
            "payment_method": Payment.METHOD_CARD,
        }
        response = self.client.post(checkout_url, payload, follow=False)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response["Location"], reverse("orders:index"))

        order = Order.objects.get(user=self.user)
        self.assertEqual(order.total_amount, 750)
        self.assertTrue(Payment.objects.filter(order=order).exists())
        self.assertTrue(DeliveryAddress.objects.filter(order=order).exists())
        self.assertEqual(CartItem.objects.count(), 0)
