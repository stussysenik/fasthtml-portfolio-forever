# Portfolio Forever

Personal portfolio for [Stüssy Senik](https://www.stussysenik.com) — a monorepo built with Python and [FastHTML](https://fastht.ml).

## Quick start

```sh
# Install dependencies with uv
uv sync

# Run the dev server
uv run --directory apps/portfolio portfolio
# → http://localhost:8000
```

Or directly:

```sh
cd apps/portfolio
uv run python -m portfolio_app.main
```

## Monorepo structure

```
portfolio-forever/
├── packages/
│   ├── tokens/          # Design tokens (CSS custom properties)
│   └── data/            # Shared data layer — profile, works, CV, content
├── apps/
│   └── portfolio/       # The FastHTML web app
│       ├── src/portfolio_app/
│       │   ├── main.py          # App factory + ASGI entry
│       │   ├── routes/          # All route handlers
│       │   ├── components/      # Shared UI components
│       │   └── static/          # CSS + JS assets
│       └── tests/               # Route tests
├── pyproject.toml       # Root workspace config
└── .gitignore
```

## Stack

| Layer | Tech |
|---|---|
| Language | Python 3.12+ |
| Framework | FastHTML (ASGI, `python-fasthtml`) |
| Server | Uvicorn |
| Styling | CSS custom properties (design tokens) + hand-written utility classes |
| Package manager | `uv` with workspaces |
| Deployment | `uvicorn` (any ASGI host — Vercel, Render, Fly, etc.) |

## Routes

| Route | What it is |
|---|---|
| `/` | Feed-style home: works, process, now, CV preview |
| `/works` | Live project index with iframe previews |
| `/cv` | Full resume |
| `/process` | Design/engineering process |
| `/now` | What I'm doing right now |
| `/photography` | Photo log |
| `/likes/{channel}` | Curated collections |
| `/talks` | Speaking engagements |
| `/terminal` | Terminal personality |
| `/gallery` | Visual gallery |
| `/experiments` / `/labs` | Active experiments |
| `/books` / `/movies` | Reading / watching logs |
| `/feed.json` `/feed.xml` | JSON + RSS feeds |

## Commands

```sh
uv sync                              # install all workspace deps
uv run --directory apps/portfolio portfolio   # dev server
uv run pytest apps/portfolio/tests    # run tests
```

## Design system

Design tokens live in `packages/tokens/` as CSS custom properties consumed by every app. Theme switching (light / terminal-dark / accessible) is handled client-side via `data-theme` on `<html>` with `localStorage` persistence.
