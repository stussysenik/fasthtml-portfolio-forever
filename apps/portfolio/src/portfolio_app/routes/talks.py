"""Talks route — speaking engagements."""

from fasthtml.common import *
from portfolio_data import sorted_talks
from ..components.layout import shell


def register(app):
    @app.get("/talks")
    def talks():
        return shell(
            Div(
                Div(
                    Span("◆", cls="text-accent text-sm"),
                    H1("TALKS", cls="font-mono text-2xl font-600"),
                    cls="flex items-baseline gap-sm mb-xl pb-sm border-b border-color",
                ),
                P("Speaking engagements — coming soon.", cls="text-sm text-muted font-mono"),
            ),
            current_path="/talks",
        )
