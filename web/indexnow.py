"""IndexNow: tell Bing (and through it ChatGPT search, Yandex, Seznam...)
which pages of serwiswrybnej.pl changed, so they are recrawled within
minutes instead of whenever the crawler comes back.

An Admin save or delete of a category, product/service, article, service
locality or a category/product FAQ submits the URL of the page it shows on,
built exactly like the sitemap builds it (the frontend's sitemap.ts reads
the same model paths). Inactive and deleted pages are submitted too:
IndexNow is also how a search engine learns a URL is gone. Changes of one
Admin save are collected and sent once, after commit, from a background
thread: a save never waits for, or fails because of, IndexNow.

The key is public by design: the frontend serves it as /<key>.txt (its
public/ folder). INDEXNOW_KEY in the environment turns submitting on; empty
(dev, tests) is a silent no-op. `manage.py indexnow_submit` sends the whole
live sitemap.
"""

import json
import logging
import os
import threading
import urllib.request

from django.db import transaction
from django.db.models.signals import post_delete, post_save

logger = logging.getLogger(__name__)

ENDPOINT = "https://api.indexnow.org/indexnow"

# The mobile services that get a subpage per service locality
# (/uslugi/<service>-<locality>) — the same list as the frontend's sitemap.ts.
MOBILE_SERVICE_SLUGS = (
    "mobilne-dorabianie-kluczy",
    "mobilne-wyrob-pieczatek",
    "mobilne-kodowanie-pilotow-do-bram",
)


def indexnow_key():
    return os.environ.get("INDEXNOW_KEY", "").strip()


def site_url():
    return os.environ.get("INDEXNOW_SITE_URL", "https://serwiswrybnej.pl").rstrip("/")


def _category_paths(category):
    return [category.get_full_path()]


def _product_paths(product):
    return [product.full_path]


def _article_paths(article):
    return [article.full_path]


def _locality_paths(locality):
    return [f"/uslugi/{service}-{locality.slug}" for service in MOBILE_SERVICE_SLUGS]


def _registry():
    """Model class -> function(obj) -> site paths of its page(s). Built
    lazily so model imports don't run at import time."""
    from web.models.articles import Article
    from web.models.categories import Category, CategoryFAQ, ServiceLocality
    from web.models.products import Product, ProductFAQ

    return {
        Category: _category_paths,
        CategoryFAQ: lambda faq: _category_paths(faq.category),
        Product: _product_paths,
        ProductFAQ: lambda faq: _product_paths(faq.product),
        Article: _article_paths,
        ServiceLocality: _locality_paths,
    }


def page_urls(instance):
    """Absolute URLs of the page(s) an object shows on; [] when it has none
    (parent already deleted in a cascade, no slug yet)."""
    paths_of = _registry().get(type(instance))
    if paths_of is None:
        return []
    try:
        paths = paths_of(instance)
    except Exception:
        return []
    base = site_url()
    return [f"{base}{path}" for path in paths if path and path.startswith("/")]


# --- collecting committed changes ---------------------------------------------

FLUSH_DELAY_SECONDS = 0.5

_lock = threading.Lock()
_batch = set()
_timer = None


def _committed(urls):
    global _timer
    with _lock:
        _batch.update(urls)
        if _timer is None:
            _timer = threading.Timer(FLUSH_DELAY_SECONDS, _flush)
            _timer.daemon = True
            _timer.start()


def _flush():
    global _timer
    with _lock:
        urls = sorted(_batch)
        _batch.clear()
        _timer = None
    submit(urls)


def _on_change(sender, instance, **kwargs):
    if kwargs.get("raw") or not indexnow_key():
        return
    urls = page_urls(instance)
    if urls:
        transaction.on_commit(lambda: _committed(urls))


def connect_signals():
    for model in _registry():
        uid = f"indexnow-{model.__name__}"
        post_save.connect(_on_change, sender=model, dispatch_uid=f"{uid}-save")
        post_delete.connect(_on_change, sender=model, dispatch_uid=f"{uid}-delete")


# --- sending ------------------------------------------------------------------


def submit(urls, timeout=10):
    """POST the URLs to IndexNow. Returns True when accepted (200/202); no
    key or no URLs is a no-op returning False. Never raises."""
    key = indexnow_key()
    base = site_url()
    if not key or not urls:
        return False
    payload = {
        "host": base.split("://", 1)[1],
        "key": key,
        "keyLocation": f"{base}/{key}.txt",
        "urlList": list(urls)[:10_000],  # the protocol's per-request maximum
    }
    request = urllib.request.Request(
        ENDPOINT,
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json; charset=utf-8"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            ok = response.status in (200, 202)
    except Exception as exc:
        logger.warning("IndexNow submit (%d URLs) failed: %s", len(payload["urlList"]), exc)
        return False
    if ok:
        logger.info("IndexNow: %s", ", ".join(payload["urlList"][:20]))
    return ok
