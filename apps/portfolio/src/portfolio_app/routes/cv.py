"""CV route — full resume."""

from fasthtml.common import *
from portfolio_data import cv_data, profile
from ..components.layout import shell


def _format_date_range(start: str, end: str = "") -> str:
    """Format a date range for display."""
    from datetime import datetime

    try:
        start_date = datetime.strptime(start, "%Y-%m")
        start_str = start_date.strftime("%b %Y")
    except (ValueError, TypeError):
        start_str = start

    if not end:
        return start_str
    if end == "present":
        return f"{start_str} → present"
    try:
        end_date = datetime.strptime(end, "%Y-%m")
        return f"{start_str} → {end_date.strftime('%b %Y')}"
    except (ValueError, TypeError):
        return f"{start_str} → {end}"


def register(app):
    @app.get("/cv")
    def cv():
        return shell(
            Div(
                _header(),
                _education_section(),
            ),
            current_path="/cv",
        )


def _header() -> Div:
    return Div(
        H1(cv_data.name, cls="font-mono text-2xl font-600 mb-sm"),
        P(cv_data.job_title, cls="text-sm font-mono text-muted max-w-prose"),
        cls="flex flex-col gap-sm",
    )


def _education_section() -> Section:
    items = []
    for entry in cv_data.education:
        org = ""
        if entry.organization:
            if entry.url or entry.wikipedia:
                org_parts = [entry.organization]
                if entry.location:
                    org_parts.append(entry.location)
                org = Span(
                    " · ".join(org_parts),
                    cls="text-xs font-mono text-muted",
                )
            else:
                org = Span(
                    f"{entry.organization}" + (f" · {entry.location}" if entry.location else ""),
                    cls="text-xs font-mono text-muted",
                )

        items.append(
            Div(
                Div(
                    Span(entry.title, cls="text-sm weight-medium"),
                    Span(
                        _format_date_range(entry.start_date, entry.end_date),
                        cls="text-2xs text-subtle whitespace-nowrap",
                    ),
                    cls="flex items-baseline justify-between gap-sm",
                ),
                org,
                cls="flex flex-col gap-xs",
            )
        )

    return Section(
        Div(
            Span("◆", cls="text-accent text-sm"),
            H2("EDUCATION", cls="font-mono text-lg font-600"),
            Span(f"({len(cv_data.education)})", cls="text-2xs text-subtle"),
            cls="flex items-baseline gap-sm mb-lg pb-sm border-b border-color",
        ),
        Div(*items, cls="flex flex-col gap-lg"),
    )
