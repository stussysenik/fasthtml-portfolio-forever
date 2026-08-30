"""Movies route — watching log."""

from fasthtml.common import *
from ..components.layout import shell


def register(app):
    @app.get("/movies")
    def movies():
        return shell(
            Div(
                Div(
                    Span("◆", cls="text-accent text-sm"),
                    H1("MOVIES", cls="font-mono text-2xl font-600"),
                    cls="flex items-baseline gap-sm mb-xl pb-sm border-b border-color",
                ),
                P("Watching log — coming soon.", cls="text-sm text-muted font-mono"),
            ),
            current_path="/movies",
        )
