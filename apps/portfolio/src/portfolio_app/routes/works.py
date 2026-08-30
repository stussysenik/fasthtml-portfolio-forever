"""Works route — live project index."""

from fasthtml.common import *
from portfolio_data import visible_works, profile
from ..components.layout import shell


def register(app):
    @app.get("/works")
    def works():
        return shell(
            Div(
                _header(),
                Div(*[_work_entry(w) for w in visible_works], cls="works-list flex flex-col gap-2xl"),
            ),
            current_path="/works",
        )


def _header() -> Div:
    return Div(
        Span("◆", cls="text-accent text-sm"),
        H1("WORKS", cls="font-mono text-2xl font-600 tracking-wide"),
        cls="flex items-baseline gap-sm mb-xl pb-sm border-b border-color",
    )


def _work_entry(work) -> Div:
    """Single work entry — title, one-liner, materials, iframe preview."""
    materials = [
        Span(m, cls="material-chip text-xs font-mono px-sm py-2xs rounded-sm border border-color")
        for m in (work.materials or [])
    ]
    return Div(
        Div(
            H2(
                A(work.title, href=work.url, target="_blank", rel="noopener",
                  cls="text-lg font-mono weight-medium text-text no-underline hover:text-accent"),
            ),
            cls="flex items-baseline justify-between gap-md mb-sm",
        ),
        P(work.one_liner, cls="text-sm text-muted mb-sm") if work.one_liner else "",
        Div(*materials, cls="flex gap-xs flex-wrap mb-md") if materials else "",
        P(work.statement, cls="text-sm text-secondary leading-relaxed mb-md") if work.statement else "",
        # Live iframe preview
        Div(
            Iframe(
                src=work.url,
                loading="lazy",
                allow=work.allow or "",
                cls="works-iframe w-full border border-color rounded-sm",
                style="height: 400px;",
                sandbox="allow-scripts allow-same-origin allow-popups",
            ),
            cls="works-preview mt-md",
        ),
        cls="work-entry pb-xl border-b border-color",
    )
