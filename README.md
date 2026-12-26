# Wana

A personal CSS custom-property design system used across atalariq's sites — Journey, Portfolio, and Research. No build step, no framework, no preprocessor. Drop in one CSS file and use `var(--token)`. The ratified palette is **Wana**, with two flavors: **Sietch Light** (`#f4f0e7` warm editorial print paper) and **Dune Dark** (`#232c2f` cool teal-gray shadows), tied together by a **Spice Orange** accent (`#9b540e` / `#f29e5b`, OKLCH hue 58).

![Wana showcase — light and dark](site/preview.png)

---

## Quick start

**CSS import**

```css
@import "tokens/base.css";
```

**HTML link**

```html
<link rel="stylesheet" href="tokens/base.css" />
```

**Usage**

```css
.button {
  background: var(--accent);
  color: var(--bg);
  border-radius: var(--radius);
  padding: var(--space-2xs) var(--space-m);
  transition: opacity var(--duration-fast) var(--easing);
}
```

---

## Token reference

### Color

| Token       | Light hex | Dark hex  | Role                             |
| ----------- | --------- | --------- | -------------------------------- |
| `--bg`      | `#f4f0e7` | `#232c2f` | Page background                  |
| `--surface` | `#e6e1d7` | `#2c363a` | Cards, panels                    |
| `--overlay` | `#dcd7cd` | `#354144` | Dropdowns, tooltips              |
| `--muted`   | `#625d56` | `#9aacaa` | Placeholder, secondary text (AA) |
| `--text`    | `#1f1915` | `#e5d4b5` | Body text (AAA)                  |
| `--accent`  | `#9b540e` | `#f29e5b` | Spice orange — links, focus, CTA |
| `--success` | `#506e35` | `#98be84` | Positive feedback                |
| `--warning` | `#856313` | `#e8c270` | Caution                          |
| `--error`   | `#a43c33` | `#e47d6d` | Destructive, invalid             |
| `--info`    | `#316287` | `#80b1da` | Informational                    |

All fg/bg pairs are WCAG AA at minimum. See `proposals/proposal-D.md` for full contrast ratios.

### Typography

| Token          | Value                                                                     |
| -------------- | ------------------------------------------------------------------------- |
| `--font-sans`  | `ui-sans-serif, system-ui, -apple-system, "Segoe UI", Roboto, sans-serif` |
| `--font-serif` | `ui-serif, Georgia, Cambria, "Times New Roman", serif`                    |
| `--font-mono`  | `ui-monospace, "SFMono-Regular", Menlo, Consolas, monospace`              |
| `--step--1`    | `clamp(0.83rem, 0.8rem + 0.15vw, 0.9rem)`                                 |
| `--step-0`     | `clamp(1rem, 0.95rem + 0.25vw, 1.125rem)`                                 |
| `--step-1`     | `clamp(1.25rem, 1.15rem + 0.5vw, 1.5rem)`                                 |
| `--step-2`     | `clamp(1.56rem, 1.4rem + 0.8vw, 2rem)`                                    |
| `--step-3`     | `clamp(1.95rem, 1.7rem + 1.25vw, 2.75rem)`                                |
| `--measure`    | `65ch`                                                                    |

Minor-third scale (×1.25), fluid via `clamp()`.

### Spacing

| Token         | Value            |
| ------------- | ---------------- |
| `--space-2xs` | `0.25rem` (4px)  |
| `--space-xs`  | `0.5rem` (8px)   |
| `--space-s`   | `0.75rem` (12px) |
| `--space-m`   | `1rem` (16px)    |
| `--space-l`   | `1.5rem` (24px)  |
| `--space-xl`  | `2.5rem` (40px)  |
| `--space-2xl` | `4rem` (64px)    |

### Misc

| Token             | Value                | Notes                                                 |
| ----------------- | -------------------- | ----------------------------------------------------- |
| `--radius`        | `0.25rem`            | Applied uniformly                                     |
| `--shadow`        | two-layer box-shadow | Via `color-mix(in oklch, var(--text) …)`              |
| `--ring`          | focus ring           | `color-mix(in oklch, var(--accent) 35%, transparent)` |
| `--duration-fast` | `0.15s`              | Hover, micro-interactions                             |
| `--duration-base` | `0.25s`              | Theme switch, larger transitions                      |
| `--easing`        | `ease`               |                                                       |

---

## Theming

Light mode is the default. To pin a mode explicitly, set `data-theme` on `<html>`:

```html
<html data-theme="dark">
  <!-- force dark -->
  <html data-theme="light">
    <!-- force light, even on dark-OS -->
  </html>
</html>
```

Without `data-theme`, OS preference is honored automatically via `@media (prefers-color-scheme: dark)`. Reduced motion is also respected — `--duration-fast` and `--duration-base` collapse to `0s` when `prefers-reduced-motion: reduce` is active.

---

## Authoring colors

OKLCH is the canonical format. Hex values are kept as comments for eyeballing only. To verify contrast for any new pair:

```bash
python3 tools/color.py contrast <fg> <bg>
```

To generate a new semantic color fitted to a contrast target:

```bash
python3 tools/color.py fit <C> <H> <bg> <target> <light|dark>
```

Every shipped fg/bg pair is WCAG AA or better. See `research/accessibility.md` and `research/color-theory.md` for methodology.

---

## Browser support

This system uses `oklch()` and `color-mix()`. Modern evergreen browsers only (Chrome 111+, Firefox 113+, Safari 16.4+). No fallback hex values are shipped — if you need IE or older support, this is the wrong tool.

---

## App themes

Terminal/editor themes are generated from the canonical base24 schemes in
`schemes/` by `tools/gen.py`, into `themes/` (never hand-edited). Regenerate
with `python3 tools/gen.py`; freshness is checked with `python3 tools/gen.py --check`.

### Install

**Default variants:** dark for terminals and editors (every generated terminal
palette is the dark scheme), light for the web — `tokens/base.css` defines the
light palette in `:root` and dark behind `prefers-color-scheme`.

| Target       | Artifact                       | Install                                                                                       |
| ------------ | ------------------------------ | --------------------------------------------------------------------------------------------- |
| **nvim**     | `themes/nvim/`                 | `vim.o.background = "dark"` then `vim.cmd.colorscheme("wana")` — see `themes/nvim/README.md`  |
| **yazi**     | `themes/yazi/wana-dark.yazi/`  | `ya pkg add atalariq/wana.yazi:wana-dark`, then `[flavor] dark = "wana-dark"` in `theme.toml` |
| **kitty**    | `themes/kitty/wana-dark.conf`  | `include /path/to/wana-dark.conf` in `kitty.conf`                                             |
| **starship** | `themes/starship/wana.toml`    | paste into `~/.config/starship.toml`, then set `palette = "wana"` (dark only)                 |
| **bat**      | `themes/bat/wana-dark.tmTheme` | copy into `$(bat --config-dir)/themes/`, then `bat cache --build`                             |
| **noctalia** | `themes/noctalia/Wana.json`    | load the `dark` (or `light`) object from the file as your Noctalia palette                    |
| **Figma**    | `themes/figma/wana.figma.json` | Tokens Studio → Tools → Import → Single JSON file                                             |
| **DTCG**     | `themes/dtcg/wana.tokens.json` | import into Penpot or any DTCG tool (Style Dictionary and friends)                            |

Targets whose artifact ends in `-dark` also ship a `-light` sibling — swap the
suffix to switch. `themes/starship/wana.toml` is dark-only. `themes/nvim/`,
`themes/noctalia/Wana.json`, `themes/figma/wana.figma.json` and
`themes/dtcg/wana.tokens.json` carry both variants in one artifact.

### Standalone repos

Some targets ship as their own installable repos, generated from `schemes/`
and published one-way with `tools/publish.sh`:

- `themes/yazi/` → `atalariq/wana.yazi` — two flavors, `wana-dark` + `wana-light`
  (install: `ya pkg add atalariq/wana.yazi:wana-dark`; see `themes/yazi/README.md`)
- `themes/nvim/` → `atalariq/wana.nvim` (palette generated; highlights hand-authored)

---

## Site

`site/index.html` is the showcase — a calm, editorial landing (palette, rationale, terminal preview) built from `tokens/base.css`. `site/playground.html` behind it is the live, no-build token playground with an editor, contrast checker, and import/export. Both dogfood `tokens/base.css` as their source of truth.
