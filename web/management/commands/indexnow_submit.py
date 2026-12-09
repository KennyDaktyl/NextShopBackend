import re
import urllib.request

from django.core.management.base import BaseCommand, CommandError

from web.indexnow import indexnow_key, site_url, submit

LOC_RE = re.compile(r"<loc>\s*([^<\s]+)\s*</loc>")


class Command(BaseCommand):
    help = (
        "Submits URLs to IndexNow (Bing & co.): every URL of the live "
        "sitemap.xml by default, or the URLs given. Admin edits submit their own "
        "page automatically; use this once after setting up IndexNow, and after "
        "changing many pages at once (data migrations fire no signals)."
    )

    def add_arguments(self, parser):
        parser.add_argument("urls", nargs="*", help="URLs to submit (default: the whole sitemap).")

    def handle(self, *args, urls, **options):
        if not indexnow_key():
            raise CommandError("INDEXNOW_KEY is not set.")
        base = site_url()
        if urls:
            batch = [url for url in urls if url.startswith(f"{base}/") or url == base]
        else:
            try:
                with urllib.request.urlopen(f"{base}/sitemap.xml", timeout=30) as response:
                    batch = LOC_RE.findall(response.read().decode("utf-8"))
            except Exception as exc:
                raise CommandError(f"Cannot read {base}/sitemap.xml: {exc}") from exc
        if not batch:
            raise CommandError("No URLs to submit.")
        if not submit(batch, timeout=30):
            raise CommandError("IndexNow submit failed.")
        self.stdout.write(self.style.SUCCESS(f"{len(batch)} URLs submitted"))
