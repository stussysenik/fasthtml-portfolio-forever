"""Gallery route — visual gallery."""

from fasthtml.common import *
from portfolio_data import gallery_items
from ..components.layout import shell


def register(app):
    @app.get("/gallery")
    def gallery():
        return shell(
            Div(
                Div(
                    Span("◆", cls="text-accent text-sm"),
                    H1("GALLERY", cls="font-mono text-2xl font-600"),
                    cls="flex items-baseline gap-sm mb-xl pb-sm border-b border-color",
                ),
                Div(
                    *[_gallery_card(item) for item in gallery_items],
                    cls="gallery-grid grid gap-md",
                    style="grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));",
                ),
            ),
            current_path="/gallery",
        )


def _gallery_card(item) -> Div:
    return Div(
        Div(
            cls="gallery-thumb aspect-square bg-alt rounded-sm flex items-center justify-center",
            style=f"background: linear-gradient(135deg, var(--color-accent-subtle), var(--color-bg-alt));",
        ),
        P(item.title, cls="text-xs font-mono mt-sm text-text"),
        P(str(item.year), cls="text-2xs text-subtle"),
        cls="gallery-card",
    )
