from django.test import TestCase
from django.utils.translation import trans_real


class LanguageRoutingTests(TestCase):
    hero_msgid = "On Selected Laptops & Desktop Or Smartphone"

    @staticmethod
    def translated(lang_code: str, msgid: str) -> str:
        return trans_real.translation(lang_code).gettext(msgid)

    def test_home_default_language_is_kazakh(self) -> None:
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'lang="kk"', html=False)
        self.assertContains(
            response,
            self.translated("kk", self.hero_msgid),
            html=False,
        )

    def test_language_prefix_routes_render_expected_language(self) -> None:
        ru_response = self.client.get("/ru/")
        self.assertEqual(ru_response.status_code, 200)
        self.assertContains(ru_response, 'lang="ru"', html=False)
        self.assertContains(
            ru_response,
            self.translated("ru", self.hero_msgid),
            html=False,
        )

        en_response = self.client.get("/en/")
        self.assertEqual(en_response.status_code, 200)
        self.assertContains(en_response, 'lang="en"', html=False)
        self.assertContains(
            en_response,
            self.translated("en", self.hero_msgid),
            html=False,
        )

    def test_set_language_endpoint_sets_cookie_and_redirects(self) -> None:
        response = self.client.post(
            "/i18n/setlang/",
            {"language": "ru", "next": "/shop/"},
        )
        self.assertEqual(response.status_code, 302)
        self.assertIn("django_language", response.cookies)
        self.assertEqual(response.cookies["django_language"].value, "ru")
        self.assertTrue(response["Location"].startswith("/ru/"))

    def test_cookie_affects_non_prefixed_route(self) -> None:
        self.client.cookies["django_language"] = "en"
        response = self.client.get("/")
        self.assertEqual(response.status_code, 302)
        self.assertTrue(response["Location"].startswith("/en/"))

        follow_response = self.client.get(response["Location"])
        self.assertEqual(follow_response.status_code, 200)
        self.assertContains(follow_response, 'lang="en"', html=False)
        self.assertContains(
            follow_response,
            self.translated("en", self.hero_msgid),
            html=False,
        )

    def test_prefix_takes_priority_over_cookie(self) -> None:
        self.client.cookies["django_language"] = "en"
        response = self.client.get("/ru/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'lang="ru"', html=False)
        self.assertContains(
            response,
            self.translated("ru", self.hero_msgid),
            html=False,
        )
