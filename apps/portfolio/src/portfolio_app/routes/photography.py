"""Photography route — photo log."""

from fasthtml.common import *
from portfolio_data import profile
from ..components.layout import shell


def register(app):
    @app.get("/photography")
    def photography():
        return shell(
            Div(
                Div(
                    Span("◆", cls="text-accent text-sm"),
                    H1("PHOTOGRAPHY", cls="font-mono text-2xl font-600"),
                    cls="flex items-baseline gap-sm mb-xl pb-sm border-b border-color",
                ),
                P("Visual log — coming soon.", cls="text-sm text-muted font-mono"),
            ),
            current_path="/photography",
        )
