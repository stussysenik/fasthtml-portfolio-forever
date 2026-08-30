"""Route registration."""

from fasthtml.common import FastHTML

from . import home, works, cv, process, now, photography, likes, talks, terminal
from . import gallery, experiments, labs, books, movies, admin, feeds


def register_routes(app: FastHTML) -> None:
    """Register all route modules."""
    home.register(app)
    works.register(app)
    cv.register(app)
    process.register(app)
    now.register(app)
    photography.register(app)
    likes.register(app)
    talks.register(app)
    terminal.register(app)
    gallery.register(app)
    experiments.register(app)
    labs.register(app)
    books.register(app)
    movies.register(app)
    admin.register(app)
    feeds.register(app)
