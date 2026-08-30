"""Admin route — admin panel placeholder."""

from fasthtml.common import *
from portfolio_data import profile
from ..components.layout import shell


def register(app):
    @app.get("/admin")
    def admin():
        return shell(
            Div(
                Div(
                    Span("◆", cls="text-accent text-sm"),
                    H1("ADMIN", cls="font-mono text-2xl font-600"),
                    cls="flex items-baseline gap-sm mb-xl pb-sm border-b border-color",
                ),
                P("Admin panel — authentication required.", cls="text-sm text-muted font-mono"),
            ),
            current_path="/admin",
        )
