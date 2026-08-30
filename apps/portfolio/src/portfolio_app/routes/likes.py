"""Likes route — Are.na-synced channels."""

from fasthtml.common import *
from ..components.layout import shell


LIKES_CHANNELS = [
    {"href": "/likes/photos", "label": "photos"},
    {"href": "/likes/videos", "label": "videos"},
    {"href": "/likes/misc", "label": "miscellaneous"},
    {"href": "/likes/books", "label": "books"},
    {"href": "/likes/movies", "label": "movies"},
]


def register(app):
    @app.get("/likes")
    def likes():
        return shell(
            Div(
                Div(
                    Span("◆", cls="text-accent text-sm"),
                    H1("LIKES", cls="font-mono text-2xl font-600"),
                    cls="flex items-baseline gap-sm mb-xl pb-sm border-b border-color",
                ),
                Div(
                    *[
                        A(
                            ch["label"],
                            href=ch["href"],
                            cls="text-sm font-mono text-accent no-underline hover:underline",
                        )
                        for ch in LIKES_CHANNELS
                    ],
                    cls="flex flex-col gap-sm",
                ),
            ),
            current_path="/likes",
        )

    @app.get("/likes/{channel}")
    def likes_channel(channel: str):
        return shell(
            Div(
                Div(
                    Span("◆", cls="text-accent text-sm"),
                    H1(f"LIKES / {channel.upper()}", cls="font-mono text-2xl font-600"),
                    cls="flex items-baseline gap-sm mb-xl pb-sm border-b border-color",
                ),
                P(f"Channel: {channel} — content coming soon.", cls="text-sm text-muted font-mono"),
            ),
            current_path=f"/likes/{channel}",
        )
