from django.contrib.auth import get_user_model
from django.test import TestCase
from rest_framework.test import APIClient

from products.models import Brand, Category, Order, Product, ProductReview


class ProductApiSmokeTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        user_model = get_user_model()
        cls.staff_user = user_model.objects.create_user(
            username="staff",
            password="pass12345",
            is_staff=True,
        )
        cls.regular_user = user_model.objects.create_user(
            username="regular",
            password="pass12345",
        )
        cls.other_user = user_model.objects.create_user(
            username="other",
            password="pass12345",
        )

        cls.brand_apple = Brand.objects.create(name="Apple", slug="apple")
        cls.brand_canon = Brand.objects.create(name="Canon", slug="canon")

        cls.category_mobiles = Category.objects.create(name="Mobiles", slug="mobiles")
        cls.category_camera = Category.objects.create(name="Camera", slug="camera")

        cls.product_phone = Product.objects.create(
            name="iPhone 15 Pro",
            slug="iphone-15-pro",
            sku="TH-IP15PRO",
            brand=cls.brand_apple,
            price=1200,
            old_price=1399,
            stock=15,
            is_available=True,
            is_featured=True,
            color=Product.COLOR_WHITE,
        )
        cls.product_phone.categories.add(cls.category_mobiles)

        cls.product_camera = Product.objects.create(
            name="Canon EOS R7",
            slug="canon-eos-r7",
            sku="TH-CANON-R7",
            brand=cls.brand_canon,
            price=950,
            old_price=1099,
            stock=7,
            is_available=True,
            is_featured=False,
            color=Product.COLOR_BLACK,
        )
        cls.product_camera.categories.add(cls.category_camera)

        cls.review = ProductReview.objects.create(
            product=cls.product_phone,
            user=cls.regular_user,
            rating=5,
            title="Excellent",
            text="Great smartphone",
            is_published=True,
        )

        cls.order = Order.objects.create(
            user=cls.regular_user,
            status=Order.STATUS_NEW,
            total_amount=1200,
            comment="Deliver quickly",
        )

    def setUp(self):
        self.client = APIClient()

    def test_product_endpoints_available(self):
        endpoints = [
            "/api/products/",
            "/api/brands/",
            "/api/categories/",
            "/api/product-reviews/",
            "/api/orders/",
        ]
        for endpoint in endpoints:
            response = self.client.get(endpoint)
            self.assertEqual(response.status_code, 200, endpoint)

    def test_product_filters_search_and_ordering(self):
        response = self.client.get(
            "/api/products/",
            {
                "search": "iphone",
                "category": "mobiles",
                "brand": "apple",
                "min_price": 1000,
                "max_price": 1300,
                "ordering": "-price",
            },
            format="json",
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn("results", response.data)
        self.assertEqual(response.data["results"][0]["slug"], "iphone-15-pro")

    def test_product_detail_by_slug(self):
        response = self.client.get("/api/products/iphone-15-pro/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["slug"], "iphone-15-pro")

    def test_product_write_is_staff_only(self):
        payload = {
            "name": "MacBook Air M3",
            "slug": "macbook-air-m3",
            "sku": "TH-MBA-M3",
            "brand": self.brand_apple.id,
            "categories": [self.category_mobiles.id],
            "price": "1499.00",
            "old_price": "1699.00",
            "stock": 10,
            "is_available": True,
            "color": Product.COLOR_WHITE,
        }

        anon_response = self.client.post("/api/products/", payload, format="json")
        self.assertEqual(anon_response.status_code, 403)

        self.client.force_authenticate(user=self.regular_user)
        user_response = self.client.post("/api/products/", payload, format="json")
        self.assertEqual(user_response.status_code, 403)

        self.client.force_authenticate(user=self.staff_user)
        staff_response = self.client.post("/api/products/", payload, format="json")
        self.assertEqual(staff_response.status_code, 201)
        self.assertEqual(staff_response.data["slug"], "macbook-air-m3")

    def test_product_reviews_require_auth_and_owner_rules(self):
        payload = {
            "product": self.product_camera.id,
            "user": self.regular_user.id,
            "rating": 4,
            "title": "Good",
            "text": "Nice camera",
            "is_published": True,
        }

        anon_response = self.client.post(
            "/api/product-reviews/", payload, format="json"
        )
        self.assertEqual(anon_response.status_code, 403)

        self.client.force_authenticate(user=self.regular_user)
        own_response = self.client.post("/api/product-reviews/", payload, format="json")
        self.assertEqual(own_response.status_code, 201)
        review_id = own_response.data["id"]

        self.client.force_authenticate(user=self.other_user)
        forbidden_patch = self.client.patch(
            f"/api/product-reviews/{review_id}/",
            {"title": "Hacked"},
            format="json",
        )
        self.assertEqual(forbidden_patch.status_code, 403)

        self.client.force_authenticate(user=self.regular_user)
        owner_patch = self.client.patch(
            f"/api/product-reviews/{review_id}/",
            {"title": "Updated by owner"},
            format="json",
        )
        self.assertEqual(owner_patch.status_code, 200)
        self.assertEqual(owner_patch.data["title"], "Updated by owner")

    def test_orders_are_user_scoped_for_non_staff(self):
        self.client.force_authenticate(user=self.regular_user)
        response = self.client.get("/api/orders/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["count"], 1)

        self.client.force_authenticate(user=self.other_user)
        response_other = self.client.get("/api/orders/")
        self.assertEqual(response_other.status_code, 200)
        self.assertEqual(response_other.data["count"], 0)

    def test_api_error_format(self):
        response = self.client.get("/api/products/not-found/")
        self.assertEqual(response.status_code, 404)
        self.assertIn("status", response.data)
        self.assertIn("message", response.data)
        self.assertEqual(response.data["status"], 404)
