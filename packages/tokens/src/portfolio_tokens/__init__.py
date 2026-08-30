"""Design tokens for portfolio-forever."""

CSS = """:root {
  --space-unit: 1rem;
  --space-3xs: calc(var(--space-unit) * 0.0625);
  --space-2xs: calc(var(--space-unit) * 0.125);
  --space-xs: calc(var(--space-unit) * 0.25);
  --space-sm: calc(var(--space-unit) * 0.5);
  --space-md: var(--space-unit);
  --space-lg: calc(var(--space-unit) * 1.5);
  --space-xl: calc(var(--space-unit) * 2);
  --space-2xl: calc(var(--space-unit) * 3);
  --space-3xl: calc(var(--space-unit) * 4);
  --space-4xl: calc(var(--space-unit) * 6);
  --space-5xl: calc(var(--space-unit) * 8);
  --space-6xl: calc(var(--space-unit) * 12);
  --section-gap: var(--space-3xl);
  --font-size-3xs: clamp(0.5625rem, 0.5rem + 0.15vw, 0.625rem);
  --font-size-2xs: clamp(0.625rem, 0.58rem + 0.2vw, 0.75rem);
  --font-size-xs: clamp(0.75rem, 0.7rem + 0.2vw, 0.875rem);
  --font-size-sm: clamp(0.875rem, 0.82rem + 0.25vw, 1rem);
  --font-size-base: clamp(1rem, 0.95rem + 0.25vw, 1.125rem);
  --font-size-lg: clamp(1.125rem, 1rem + 0.5vw, 1.375rem);
  --font-size-xl: clamp(1.375rem, 1.15rem + 0.75vw, 1.875rem);
  --font-size-2xl: clamp(1.75rem, 1.4rem + 1.25vw, 2.5rem);
  --font-size-3xl: clamp(2.25rem, 1.75rem + 1.75vw, 3.5rem);
  --font-size-4xl: clamp(3rem, 2.25rem + 2.5vw, 5rem);
  --font-size-display: clamp(3.5rem, 2.5rem + 4vw, 8rem);
  --font-size-hero: clamp(4rem, 3rem + 5vw, 10rem);
  --font-mono: 'JetBrains Mono', ui-monospace, 'SF Mono', 'Cascadia Code', monospace;
  --font-sans: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
  --font-weight-light: 300;
  --font-weight-normal: 400;
  --font-weight-medium: 500;
  --font-weight-semibold: 600;
  --font-weight-bold: 700;
  --line-height-tight: 1.05;
  --line-height-snug: 1.2;
  --line-height-normal: 1.55;
  --line-height-relaxed: 1.7;
  --letter-spacing-tighter: -0.04em;
  --letter-spacing-tight: -0.025em;
  --letter-spacing-normal: -0.011em;
  --letter-spacing-wide: 0.025em;
  --color-bg: oklch(0.985 0.002 80);
  --color-bg-alt: oklch(0.970 0.002 80);
  --color-surface: oklch(1.000 0 0);
  --color-surface-raised: oklch(1.000 0 0);
  --color-text: oklch(0.145 0 0);
  --color-text-secondary: oklch(0.400 0 0);
  --color-text-muted: oklch(0.525 0 0);
  --color-text-subtle: oklch(0.680 0 0);
  --color-accent: oklch(0.546 0.245 264);
  --color-accent-hover: oklch(0.488 0.243 264);
  --color-accent-subtle: oklch(0.932 0.042 264);
  --color-electric-green: #44D62C;
  --color-orange: #F97242;
  --color-ocean: #B3EBF2;
  --color-gold: #D2AF26;
  --color-pink: #FFC5D3;
  --color-cloud: #F0EEE9;
  --color-red: #691424;
  --color-highlight-ink: #141414;
  --color-highlight-ink-inverse: #F7F7F5;
  --border-width: 1px;
  --border-color: oklch(0.910 0.002 80);
  --border-color-strong: oklch(0.670 0.005 285);
  --radius-sm: 4px;
  --radius-md: 8px;
  --radius-lg: 12px;
  --container-padding: var(--space-md);
  --container-max: 1600px;
  --duration-fast: 120ms;
  --duration-normal: 220ms;
  --duration-slow: 400ms;
  --easing: cubic-bezier(0.25, 0.1, 0.25, 1);
}

[data-theme="terminal"] {
  --color-bg: #000000;
  --color-bg-alt: #08090A;
  --color-surface: #0C0D0F;
  --color-surface-raised: #16171A;
  --color-text: #F4F4F5;
  --color-text-secondary: #B4B4B8;
  --color-text-muted: #8A8A90;
  --color-text-subtle: #5C5C63;
  --color-accent: #3B82F6;
  --color-accent-hover: #60A5FA;
  --color-accent-subtle: #11244A;
  --border-color: #1C1D21;
  --border-color-strong: #2E2F35;
}

@media (min-width: 768px) {
  :root {
    --container-padding: var(--space-2xl);
    --section-gap: var(--space-3xl);
  }
}

@media (min-width: 1024px) {
  :root {
    --container-padding: var(--space-3xl);
  }
}
"""
