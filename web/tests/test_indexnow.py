import json
from unittest import mock

from django.test import SimpleTestCase

from web import indexnow
from web.models.articles import Article
from web.models.categories import Category, CategoryFAQ, ServiceLocality


class IndexNowTests(SimpleTestCase):
    """Admin changes submit the URL of the page they show on, built like the
    sitemap builds it; nothing happens without a key."""

    def test_page_urls_match_the_sitemap_paths(self):
        parent = Category(slug="uslugi")
        category = Category(slug="klucze-samochodowe", parent=parent)
        self.assertEqual(indexnow.page_urls(category), ["https://serwiswrybnej.pl/uslugi/klucze-samochodowe"])
        self.assertEqual(
            indexnow.page_urls(CategoryFAQ(category=category, question="Q", answer="A")),
            ["https://serwiswrybnej.pl/uslugi/klucze-samochodowe"],
        )
        self.assertEqual(indexnow.page_urls(Article(slug="porada-id-7")), ["https://serwiswrybnej.pl/blog/porada-id-7"])
        self.assertEqual(
            indexnow.page_urls(ServiceLocality(slug="liszki")),
            [
                "https://serwiswrybnej.pl/uslugi/mobilne-dorabianie-kluczy-liszki",
                "https://serwiswrybnej.pl/uslugi/mobilne-wyrob-pieczatek-liszki",
                "https://serwiswrybnej.pl/uslugi/mobilne-kodowanie-pilotow-do-bram-liszki",
            ],
        )

    @mock.patch.dict("os.environ", {"INDEXNOW_KEY": ""})
    def test_nothing_is_queued_without_a_key(self):
        with mock.patch.object(indexnow.transaction, "on_commit") as on_commit:
            indexnow._on_change(Article, Article(slug="x"))
        on_commit.assert_not_called()

    @mock.patch.dict("os.environ", {"INDEXNOW_KEY": "testkey"})
    def test_a_change_is_queued_after_commit(self):
        with mock.patch.object(indexnow.transaction, "on_commit") as on_commit:
            indexnow._on_change(Article, Article(slug="x"))
        on_commit.assert_called_once()

    @mock.patch.dict("os.environ", {"INDEXNOW_KEY": "testkey"})
    def test_submit_posts_host_key_and_key_location(self):
        response = mock.MagicMock(status=202)
        response.__enter__.return_value = response
        with mock.patch("urllib.request.urlopen", return_value=response) as urlopen:
            self.assertTrue(indexnow.submit(["https://serwiswrybnej.pl/kontakt"]))
        request = urlopen.call_args.args[0]
        self.assertEqual(request.full_url, "https://api.indexnow.org/indexnow")
        self.assertEqual(
            json.loads(request.data),
            {
                "host": "serwiswrybnej.pl",
                "key": "testkey",
                "keyLocation": "https://serwiswrybnej.pl/testkey.txt",
                "urlList": ["https://serwiswrybnej.pl/kontakt"],
            },
        )
