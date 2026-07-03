# Wana Showcase Page

**Date:** 2026-07-03
**Status:** Approved (direction)
**Scope:** site/

## Context

`site/index.html` is a rich token _playground_ (palette grids, type scale, spacing,
components gallery, live editor, import/export) but a weak _front door_: it opens
into a swatch grid with tabs/sliders and has no hero or design rationale. The user
wants a calm, editorial showcase like https://stephango.com/flexoki.

## Decision

**Split showcase from tool.** The showcase becomes the landing page (`index.html`);
the existing playground moves to `playground.html`. They cross-link. No framework,
no new deps — same vanilla HTML/CSS the site already uses, sourced from
`tokens/base.css` (single source of truth) and reusing `style.css` chrome.

## Showcase sections (single scrolling page)

1. **Hero** — "Wana", one-line positioning, dark/light toggle. Text-only mark (no
   logo — branding was dropped). Link to the playground.
2. **The palette** — the 10 semantic roles (bg, surface, overlay, muted, text,
   accent, success, warning, error, info) shown for _both_ variants side by side,
   each row: swatch chip · role · hex · oklch · AA ratio. Values mirror the
   documented comments in `tokens/base.css`. Chips use `var(--role)` so the actual
   color stays live; the text labels are static (base.css palette is ratified).
3. **The idea** — short prose: warm-gruvbox character, base24 structure, the
   oklch-canonical / AA-fitting method, light = Flexoki paper vs dark = gruvbox.
   Drafted from `research/`; user owns the final words.
4. **In use** — a compact snapshot (one card, a code block, buttons) — proof, not
   the full gallery.
5. **In the terminal** — the ANSI-16 row + a small terminal mock. A differentiator
   Flexoki lacks (Wana ships a whole theme pipeline).
6. **Get it** — links to the app themes (nvim, yazi, kitty, …), the token file,
   and "Open the playground →".

## Components / files

- `site/index.html` — new showcase markup (was: playground).
- `site/playground.html` — the former `index.html`, with a "← Showcase" link.
- `site/showcase.css` — showcase-only styles; relies on `base.css` tokens and
  reuses `style.css` chrome (header, toggle, buttons). Loaded after `style.css`.
- Minimal inline `<script>` on the showcase: dark/light toggle only (no `app.js`).
- `README.md` — update the one line describing the site (showcase + playground).

## Non-goals (YAGNI)

- No new build tooling, framework, or JS bundler.
- No generated-from-schemes palette section (static mirror is fine; base.css is
  ratified — revisit only if drift becomes real).
- No screenshots/raster embeds (separate task; needs a real terminal).

## Testing / verification

- Page loads with no broken asset refs; both `data-theme` states render.
- Manual eyeball in a browser (no headless render available here).
