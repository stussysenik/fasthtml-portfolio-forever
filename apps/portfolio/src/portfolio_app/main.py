"""Main app entry point for portfolio-forever."""

import os
from pathlib import Path

from fasthtml.common import FastHTML, Meta, Link, Script, Style, Title
from starlette.staticfiles import StaticFiles
from portfolio_tokens import CSS as TOKENS_CSS

from .routes import register_routes

# Resolve static directory relative to this file
STATIC_DIR = Path(__file__).parent / "static"


def create_app() -> FastHTML:
    """Create and configure the FastHTML application."""

    app = FastHTML(
        hdrs=[
            Meta(charset="utf-8"),
            Meta(name="viewport", content="width=device-width, initial-scale=1"),
            Link(
                rel="stylesheet",
                href="https://fonts.googleapis.com/css2?family=Inter:wght@100..900&family=JetBrains+Mono:wght@300;400;500&family=Space+Grotesk:wght@300;400;500;700&display=swap",
            ),
            Link(rel="stylesheet", href="/static/css/app.css"),
            Style(TOKENS_CSS),
            Script(src="/static/js/theme.js"),
        ],
    )

    # Mount static files
    app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")

    register_routes(app)
    return app


def main():
    """Run the development server."""
    import uvicorn

    app = create_app()
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)


# ASGI app
app = create_app()
