"""Now route — what I'm doing right now."""

from fasthtml.common import *
from portfolio_data import profile
from ..components.layout import shell


def register(app):
    @app.get("/now")
    def now():
        return shell(
            Div(
                Div(
                    Span("◆", cls="text-accent text-sm"),
                    H1("NOW", cls="font-mono text-2xl font-600"),
                    cls="flex items-baseline gap-sm mb-xl pb-sm border-b border-color",
                ),
                Div(
                    _now_content(),
                    cls="now-content max-w-prose",
                ),
            ),
            current_path="/now",
        )


def _now_content() -> Div:
    """Now page content."""
    return Div(
        P("Currently:", cls="text-sm font-mono text-secondary mb-md"),
        Ul(
            Li("Building at the intersection of AI, design, and open web.", cls="text-sm mb-sm"),
            Li("Shipping production-ready B2B features at Attendu.", cls="text-sm mb-sm"),
            Li("Exploring self-hosted AI and personal curation tools.", cls="text-sm mb-sm"),
            cls="list-disc pl-md flex flex-col gap-sm",
        ),
        P(f"Last updated: {profile.created_date}", cls="text-xs text-subtle mt-xl font-mono"),
    )
