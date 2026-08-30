"""Feed helpers — sorting, formatting, highlighting."""

from .content import feed_entries, talks, interviews, Entry

# Highlight color scale mapping
_HIGHLIGHT_MAP: dict[str, str] = {
    "yellow": "1",
    "green": "2",
    "electric-green": "3",
    "orange": "4",
    "ocean": "5",
    "gold": "6",
    "pink": "7",
    "cloud": "8",
    "red": "9",
}


def format_date(entry: Entry) -> str:
    """Format entry date as YYYY.MM."""
    if entry.month:
        return f"{entry.year}.{entry.month:02d}"
    return str(entry.year)


def get_highlight(entry: Entry) -> str:
    """Get numeric highlight level for an entry."""
    if not entry.featured:
        return "0"
    return _HIGHLIGHT_MAP.get(entry.featured, "0")


def sort_entries(entries: list[Entry]) -> list[Entry]:
    """Sort entries by year desc, then month desc."""
    return sorted(
        entries,
        key=lambda e: (e.year, e.month or 0),
        reverse=True,
    )


sorted_works = sort_entries(feed_entries)
sorted_talks = sort_entries(talks)
sorted_interviews = sort_entries(interviews)
