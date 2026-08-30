"""Terminal route — terminal personality page."""

from fasthtml.common import *
from portfolio_data import profile
from ..components.layout import shell


def register(app):
    @app.get("/terminal")
    def terminal():
        return shell(
            Div(
                Div(
                    Span("◆", cls="text-accent text-sm"),
                    H1("TERMINAL", cls="font-mono text-2xl font-600"),
                    cls="flex items-baseline gap-sm mb-xl pb-sm border-b border-color",
                ),
                Pre(
                    f"""> whoami
{profile.name}
{profile.location}

> cat /etc/motd
Portfolio Forever — built with Python, FastHTML, and love.

> echo $STATUS
available for opportunities

> ls ~/projects
portfolio-forever  fyoa  byoa  ph213  untangle
""",
                    cls="terminal-output font-mono text-sm bg-alt p-md rounded-sm border border-color",
                    style="white-space: pre-wrap;",
                ),
            ),
            current_path="/terminal",
        )
