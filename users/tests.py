from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse


class AuthFlowTests(TestCase):
    def setUp(self):
        self.user_model = get_user_model()
        self.password = "StrongPass123!"
        self.user = self.user_model.objects.create_user(
            username="demo",
            email="demo@example.com",
            password=self.password,
        )

    def test_register_get_and_post(self):
        response_get = self.client.get(reverse("users:register"))
        self.assertEqual(response_get.status_code, 200)

        response_post = self.client.post(
            reverse("users:register"),
            {
                "username": "newuser",
                "email": "new@example.com",
                "password1": "SafePass123!",
                "password2": "SafePass123!",
            },
            follow=True,
        )
        self.assertEqual(response_post.status_code, 200)
        self.assertTrue(self.user_model.objects.filter(username="newuser").exists())

    def test_login_next_redirect(self):
        response = self.client.post(
            reverse("users:login") + "?next=/shop/",
            {"username": "demo", "password": self.password},
            follow=False,
        )
        self.assertEqual(response.status_code, 302)
        self.assertTrue(response["Location"].endswith("/shop/"))

    def test_login_throttle_state_after_repeated_failures(self):
        login_url = reverse("users:login")
        for _ in range(5):
            self.client.post(login_url, {"username": "demo", "password": "wrong-pass"})

        state = self.client.session.get("login_throttle_state", {})
        self.assertGreaterEqual(state.get("failed_attempts", 0), 5)
        self.assertIn("lock_until", state)

    def test_profile_page_requires_auth(self):
        response = self.client.get(reverse("users:profile"))
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("users:login"), response["Location"])

    def test_logout_supports_get_and_post(self):
        self.client.login(username="demo", password=self.password)

        response_get = self.client.get(reverse("users:logout"))
        self.assertEqual(response_get.status_code, 200)

        response_post = self.client.post(reverse("users:logout"), follow=False)
        self.assertEqual(response_post.status_code, 302)
