"""Process route — design/engineering process cycle."""

from fasthtml.common import *
from portfolio_data import process_steps, profile
from ..components.layout import shell


def register(app):
    @app.get("/process")
    def process():
        return shell(
            Div(
                H1("PROCESS", cls="font-mono text-2xl font-600 mb-xl"),
                Div(*[_step(s) for s in process_steps], cls="process-steps flex flex-col gap-2xl"),
            ),
            current_path="/process",
        )


def _step(step) -> Div:
    """Single process step."""
    return Div(
        Div(
            Span(step.number, cls="text-accent font-mono text-sm"),
            H3(step.title, cls="font-mono text-base weight-medium"),
            cls="flex items-baseline gap-sm mb-sm",
        ),
        P(step.description, cls="text-sm text-secondary"),
        cls="process-step",
    )
