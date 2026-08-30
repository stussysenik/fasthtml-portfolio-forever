"""Layout components — shell, header, footer."""

from fasthtml.common import *
from portfolio_data import profile, social_links, site_config


def page_head(title: str = "", description: str = "") -> tuple:
    """Page head metadata."""
    ttl = f"{title} | {profile.name}" if title else site_config["title"]
    desc = description or profile.short_bio
    return (
        Title(ttl),
        Meta(name="description", content=desc),
    )


def page_head_no_title() -> tuple:
    """Page head without explicit title (uses default)."""
    return (
        Meta(name="description", content=profile.short_bio),
    )


def nav_item(href: str, label: str, current_path: str = "") -> A:
    """Single nav link."""
    active = "text-accent" if current_path.startswith(href) and href != "/" else ""
    return A(label, href=href, cls=f"nav-link font-mono text-xs uppercase tracking-wider no-underline {active}")


def shell(*content, current_path: str = "") -> Html:
    """Full page shell with header + footer."""
    return (
        Html(
            Head(
                Meta(charset="utf-8"),
                Meta(name="viewport", content="width=device-width, initial-scale=1"),
                Title(site_config["title"]),
                Link(
                    rel="stylesheet",
                    href="https://fonts.googleapis.com/css2?family=Inter:wght@100..900&family=JetBrains+Mono:wght@300;400;500&family=Space+Grotesk:wght@300;400;500;700&display=swap",
                ),
                Link(rel="stylesheet", href="/static/css/app.css"),
                Script(src="/static/js/theme.js"),
                Script(src="/static/js/nav.js"),
            ),
            Body(
                Header(
                    A(site_config["name"], href="/", cls="site-logo font-mono text-sm font-bold no-underline"),
                    Nav(
                        nav_item("/process", "process", current_path),
                        nav_item("/works", "works", current_path),
                        nav_item("/cv", "cv", current_path),
                        cls="nav-links flex gap-lg items-center",
                    ),
                    cls="shell-header flex items-center justify-between py-sm px-md border-b border-color",
                ),
                Main(
                    Div(
                        *content,
                        cls="container mx-auto",
                    ),
                    cls="shell-main",
                ),
                Footer(
                    Div(
                        Span("Made with 💙 in Bed-Stuy", cls="attribution"),
                        Span("·", cls="divider", aria_hidden="true"),
                        Span(current_path or "/home", cls="route font-mono"),
                        cls="cluster-left flex gap-xs items-center",
                    ),
                    Div(
                        Span(
                            Span("●", cls="dot available", aria_hidden="true"),
                            Span("available", cls="status-label"),
                            cls="status flex gap-xs items-center",
                        ),
                        Span("@2026 STÜSSY SENIK", cls="byline"),
                        cls="cluster-right flex gap-sm items-center",
                    ),
                    cls="shell-footer flex items-center justify-between py-sm px-md border-t border-color font-mono text-2xs",
                ),
                cls="min-h-screen flex flex-col",
                data_theme="default",
            ),
        ),
    )


def section_heading(href: str, title: str) -> Div:
    """Section heading with diamond + link + arrow."""
    return Div(
        Span("◆", cls="text-accent text-sm"),
        A(title, href=href, cls="font-mono text-base font-600 tracking-wide text-text no-underline hover:text-accent"),
        A("→", href=href, cls="ml-auto font-mono text-sm text-subtle no-underline hover:text-accent", aria_label=f"open {title}"),
        cls="flex items-baseline gap-sm mb-lg pb-sm border-b border-color",
        style="scroll-margin-top: var(--space-2xl)",
    )
