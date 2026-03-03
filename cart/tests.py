from django.test import TestCase
from django.urls import reverse

from products.models import Brand, CartItem, Category, Product


class CartFlowTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.brand = Brand.objects.create(name="CartBrand", slug="cartbrand")
        cls.category = Category.objects.create(name="CartCategory", slug="cartcategory")
        cls.product = Product.objects.create(
            name="Cart Product",
            slug="cart-product",
            sku="CART-001",
            brand=cls.brand,
            price=100,
            old_price=120,
            stock=10,
            is_available=True,
            color=Product.COLOR_WHITE,
        )
        cls.product.categories.add(cls.category)

    def test_add_update_remove_and_clear_cart(self):
        add_url = reverse("cart:add", kwargs={"slug": self.product.slug})
        response_add = self.client.post(add_url, {"quantity": 2}, follow=False)
        self.assertEqual(response_add.status_code, 302)

        item = CartItem.objects.get(product=self.product)
        self.assertEqual(item.quantity, 2)

        update_url = reverse("cart:update_item", kwargs={"item_id": item.id})
        response_update = self.client.post(update_url, {"quantity": 5}, follow=False)
        self.assertEqual(response_update.status_code, 302)
        item.refresh_from_db()
        self.assertEqual(item.quantity, 5)

        remove_url = reverse("cart:remove_item", kwargs={"item_id": item.id})
        response_remove = self.client.post(remove_url, follow=False)
        self.assertEqual(response_remove.status_code, 302)
        self.assertFalse(CartItem.objects.filter(id=item.id).exists())

        self.client.post(add_url, {"quantity": 1}, follow=False)
        clear_url = reverse("cart:clear")
        response_clear = self.client.post(clear_url, follow=False)
        self.assertEqual(response_clear.status_code, 302)
        self.assertEqual(CartItem.objects.count(), 0)
