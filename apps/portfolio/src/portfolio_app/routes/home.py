"""Home route — feed-style landing page."""

from fasthtml.common import *
from portfolio_data import (
    profile,
    cv_data,
    sorted_works,
    format_date,
    get_highlight,
)
from ..components.layout import shell, section_heading

HIGHLIGHT_COLORS = {
    "1": "hsl(50, 100%, 88%)",
    "2": "hsl(140, 60%, 88%)",
    "3": "#44D62C",
    "4": "#F97242",
    "5": "#B3EBF2",
    "6": "#D2AF26",
    "7": "#FFC5D3",
    "8": "#F0EEE9",
    "9": "#691424",
}


def register(app):
    @app.get("/")
    def home():
        return shell(
            _hero(),
            _works_section(),
            _process_section(),
            _now_section(),
            _cv_section(),
            current_path="/",
        )


def _hero() -> Div:
    """Hero section — identity + donut."""
    interests_text = ", ".join(profile.interests) if profile.interests else ""
    return Div(
        Div(
            Div(
                H1(profile.name, cls="hero-name text-hero font-bold leading-tight"),
                P(
                    profile.taglines[0]["text"] if profile.taglines else "",
                    cls="tagline text-lg font-mono text-secondary",
                ),
            ),
            Div(
                _ascii_donut(),
                cls="hero-donut flex items-center justify-center",
                style="min-height: 200px;",
            ),
            cls="hero-row flex flex-wrap items-start gap-2xl mb-xl",
        ),
        P(profile.short_bio, cls="hero-bio text-sm font-mono text-muted max-w-prose"),
        cls="hero-section",
    )


def _ascii_donut() -> Pre:
    """Simple ASCII donut placeholder."""
    art = r"""
   .-.
  (   )
   |~|
   | |
  _| |_
 / | | \
|  | |  |
`-.| |.-'
   | |
   |_|
    """
    return Pre(art, cls="ascii-donut font-mono text-xs text-accent")


def _works_section() -> Section:
    """WORKS feed section."""
    items = []
    for entry in sorted_works:
        hl = get_highlight(entry)
        bg_style = ""
        if hl != "0":
            bg = HIGHLIGHT_COLORS.get(hl, "")
            bg_style = f"background: {bg};"
            if hl == "9":
                bg_style += " color: #F7F7F5;"
            else:
                bg_style += " color: #141414;"

        links = []
        for link in entry.links:
            links.append(
                A(link["label"], href=link["url"], target="_blank", rel="noopener",
                  cls="works-link text-xs font-mono text-accent no-underline hover:underline")
            )

        items.append(
            Li(
                Span(format_date(entry), cls="works-date text-xs text-subtle font-mono", style="min-width: 5ch;"),
                Span(entry.title, cls="works-title text-sm weight-medium"),
                Div(*links, cls="works-links flex gap-sm") if links else "",
                cls="works-row flex items-center gap-md py-sm",
                style=bg_style,
            )
        )

    return Section(
        section_heading("/works", "WORKS"),
        Ul(*items, cls="flex flex-col gap-sm"),
        cls="feed-section mb-section-gap",
    )


def _process_section() -> Section:
    """PROCESS section."""
    return Section(
        section_heading("/process", "PROCESS"),
        Div(
            P("1. REMIX  2. RE-THINK  3. RE:IMAGINE",
              cls="text-sm font-mono text-muted text-center"),
            cls="process-stage flex flex-col items-center justify-center gap-lg",
        ),
        cls="feed-section mb-section-gap",
    )


def _now_section() -> Section:
    """NOW section."""
    return Section(
        section_heading("/now", "NOW"),
        P("Currently building at the intersection of AI, design, and open web.",
          cls="text-sm font-mono text-muted"),
        cls="feed-section mb-section-gap",
    )


def _cv_section() -> Section:
    """CV preview section on home."""
    return Section(
        section_heading("/cv", "CV"),
        Div(
            P(f"{cv_data.name}", cls="text-sm weight-medium"),
            P(cv_data.job_title, cls="text-xs text-subtle"),
            P(f"education ({len(cv_data.education)})", cls="text-2xs text-subtle mt-md uppercase"),
            cls="flex flex-col gap-xs",
        ),
        cls="feed-section mb-section-gap",
    )
