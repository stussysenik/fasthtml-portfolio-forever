# CLAUDE.md

## Project Overview

Portfolio Forever — a monorepo for [stussysenik.com](https://www.stussysenik.com). Built with Python + FastHTML.

## Architecture

- **Workspace**: `uv` monorepo with `packages/` and `apps/`
- **Data layer**: `packages/data/` — pure Python dataclasses, no framework imports. Ported from the TypeScript SvelteKit source at `/data/sveltekit-portfolio-forever/src/lib/data/`.
- **Tokens**: `packages/tokens/` — CSS custom properties
- **App**: `apps/portfolio/` — FastHTML ASGI app

## Key decisions

- All content data lives in `packages/data/` as Python dataclasses — no CMS, no database for static content
- FastHTML route handlers return `ft` component trees directly — no template engine
- CSS is hand-written using design tokens from `packages/tokens/` — no UnoCSS/Tailwind
- Theme switching is client-side only via `data-theme` attribute + `localStorage`
- The SvelteKit source (`/data/sveltekit-portfolio-forever/`) is the reference implementation — FastHTML version is a faithful port

## Commands

```sh
uv sync
uv run --directory apps/portfolio portfolio
uv run pytest apps/portfolio/tests
```

## Porting reference

When porting features from the SvelteKit source:
- `/data/sveltekit-portfolio-forever/src/lib/data/` → `packages/data/`
- `/data/sveltekit-portfolio-forever/src/routes/` → `apps/portfolio/src/portfolio_app/routes/`
- `/data/sveltekit-portfolio-forever/src/app.css` → `apps/portfolio/src/portfolio_app/static/css/app.css`
- Svelte components → FastHTML ft component functions in `components/`
