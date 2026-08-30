"""Feed routes — RSS and JSON feeds."""

from fasthtml.common import *
from portfolio_data import sorted_works, profile, site_config, format_date


def register(app):
    @app.get("/feed.json")
    def feed_json():
        """JSON Feed."""
        import json
        items = []
        for entry in sorted_works[:20]:
            for link in entry.links:
                items.append({
                    "id": f"{entry.year}-{entry.month or 0}-{entry.title}",
                    "title": entry.title,
                    "url": link["url"],
                    "date_published": f"{entry.year}-{entry.month or 1:02d}-01T00:00:00Z",
                    "content_text": entry.description or entry.title,
                })
        feed = {
            "version": "https://jsonfeed.org/version/1",
            "title": site_config["title"],
            "home_page_url": "https://www.stussysenik.com",
            "feed_url": "https://www.stussysenik.com/feed.json",
            "author": {"name": profile.name},
            "items": items,
        }
        return Pre(json.dumps(feed, indent=2), cls="font-mono text-xs p-md")

    @app.get("/feed.xml")
    def feed_xml():
        """RSS 2.0 Feed."""
        items_xml = []
        for entry in sorted_works[:20]:
            for link in entry.links:
                items_xml.append(
                    f"<item>"
                    f"<title>{entry.title}</title>"
                    f"<link>{link['url']}</link>"
                    f"<guid>{link['url']}</guid>"
                    f"<pubDate>{entry.year}-{entry.month or 1:02d}-01T00:00:00Z</pubDate>"
                    f"<description>{entry.description or entry.title}</description>"
                    f"</item>"
                )
        xml = (
            f'<?xml version="1.0" encoding="UTF-8"?>'
            f'<rss version="2.0">'
            f'<channel>'
            f'<title>{site_config["title"]}</title>'
            f'<link>https://www.stussysenik.com</link>'
            f'<description>{profile.name} portfolio feed</description>'
            f'{"".join(items_xml)}'
            f'</channel>'
            f'</rss>'
        )
        return Pre(xml, cls="font-mono text-xs p-md")
