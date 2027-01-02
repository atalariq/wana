# Wana Foundations

[Wana](../README.md) generates every CSS, DTCG, Penpot, and app token from three canonical files in [`canon/`](../canon/):

- [`canon/palette-light.json`](../canon/palette-light.json) — *Sietch Light* (OKLCH, edited in [themr studio](https://themr.atalariq.dev))
- [`canon/palette-dark.json`](../canon/palette-dark.json) — *Dune Dark* (OKLCH, edited in [themr studio](https://themr.atalariq.dev))
- [`canon/foundations.json`](../canon/foundations.json) — typography, spacing, border radius, border width, motion, and broadcast brand accent

---

## Generated Token Outputs

| File | Format | Audience |
| --- | --- | --- |
| [`tokens/base.css`](../tokens/base.css) | CSS custom properties (`oklch()` + `color-mix()`) | Websites (Journey, Portfolio, Research) |
| [`tokens/penpot.tokens.json`](../tokens/penpot.tokens.json) | Penpot-native DTCG (`Global`, `Color/Light`, `Color/Dark`, `$themes`) | Penpot `Wana - Design System` |
| [`tokens/wana.tokens.json`](../tokens/wana.tokens.json) | W3C DTCG JSON | External design & asset tooling |

---

## Color System

See the [palette table](../README.md#flavours) for all 13 web semantic roles.

### Contrast contract

Enforced automatically by [`tests/test_contrast.py`](../tests/test_contrast.py):

- `text`, `text-strong`, `muted`: **≥ 4.5:1 (WCAG AA)** on `bg`, `bg-dim`, `surface`, and `overlay` (`text` reaches AAA on `bg` and `surface`).
- All 9 palette hues (`red`, `orange`, `yellow`, `green`, `cyan`, `blue`, `purple`, `magenta`, `brown`): **≥ 4.5:1** on `bg`, `bg-dim`, and `surface`; **≥ 3:1** on `overlay`.
- `faint`: **≥ 3:1** on `bg`, `bg-dim`, and `surface` — **lines and icons only, never text**.
- `success` and `error` maintain OKLab separation **≥ 0.025** under simulated deuteranopia and protanopia.

### Syntax roles

| Role | Hue |
| --- | --- |
| `keyword` | `orange` |
| `macro` | `red` |
| `string` | `green` |
| `function`, `method` | `yellow` |
| `type`, `class` | `cyan` |
| `namespace` | `purple` |
| `number`, `constant` | `magenta` |
| `property` | `blue` |
| `operator` | `brown` |
| `comment`, `punctuation` | `muted` |
| `variable`, `parameter` | `text` |

### Broadcast accent

`oklch(78% 0.15 58)` (`#fe9d4a`) is exported as `brand.broadcast` in `tokens/penpot.tokens.json` and `tokens/wana.tokens.json`. Use it only for video overlays, thumbnails, banners, and social graphics where compression dulls UI accents — never in interfaces or editors.

---

## Typography

Major third scale (`1.25×`) from `16px` base.

| Token | Value | Notes |
| --- | --- | --- |
| `--font-sans` | `Inter, ui-sans-serif, system-ui, -apple-system, "Segoe UI", sans-serif` | Penpot: `Inter` |
| `--font-serif` | `Georgia, "Iowan Old Style", "Palatino Linotype", serif` | Penpot spec: `Source Serif 4` / `Georgia` |
| `--font-mono` | `"Fira Code", ui-monospace, "SFMono-Regular", Menlo, Consolas, monospace` | Penpot: `Fira Code` |
| `--step--1` | `0.8rem` (`12.8px`) | Small / captions / code |
| `--step-0` | `1rem` (`16px`) | Body |
| `--step-1` | `1.25rem` (`20px`) | Heading 3 (`500`) |
| `--step-2` | `1.563rem` (`25px`) | Heading 2 (`700`) |
| `--step-3` | `1.953rem` (`31.25px`) | Heading 1 (`700`) |
| `--leading-heading` | `1.2` | Headings |
| `--leading-body` | `1.6` | Body prose |
| `--measure` | `65ch` (`680px`) | Max line length |

---

## Spacing, Shape & Motion

| Category | Tokens |
| --- | --- |
| **Spacing (4px base)** | `--space-2xs` (`0.25rem` / 4px), `xs` (8px), `s` (12px), `m` (16px), `l` (24px), `xl` (40px), `2xl` (64px) |
| **Radius** | `--radius: 0.25rem` (4px); Penpot/DTCG also export `md` (8px) and `full` (9999px) |
| **Border width** | `hairline` (`1px`), `focus` (`2px`) |
| **Elevation & focus** | `--shadow` (2-layer), `--ring` (`2px` `--bg` gap + `2px` solid `--accent`). In Penpot, `shadow.default` and `shadow.focus` live in `Color/Light` and `Color/Dark` so dark mode uses dark elevation (`#161c1f`) and Dune Dark focus colours. |
| **Motion** | `--duration-fast: 0.15s`, `--duration-base: 0.25s`, `--easing: ease` (`[0.25, 0.1, 0.25, 1]`). Collapses to `0s` under `prefers-reduced-motion: reduce`. |

---

## Theming & Authoring

- **Web theming:** Light is default; `prefers-color-scheme: dark` activates Dune Dark automatically unless `<html data-theme="light">` or `<html data-theme="dark">` is set.
- **Updating colours:** Edit `canon/palette-{light,dark}.json` via [themr studio](https://themr.atalariq.dev), save over `canon/`, and run:
  ```bash
  nix develop -c python3 scripts/sync.py
  ```
- **Color helpers:**
  ```bash
  python3 scripts/color.py contrast <fg> <bg>
  python3 scripts/color.py fit <C> <H> <bg> <target> <light|dark>
  python3 scripts/swatch.py
  ```
