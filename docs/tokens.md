# Wana tokens and components

[Wana](../README.md) supplies CSS custom properties for Journey, Portfolio and Research.
It needs no build step, framework or preprocessor. Paths in the examples start at the repository root.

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

See the [palette table](../README.md#flavours) for all 13 roles, their uses and both hex values. The spice orange accent has an OKLCH hue of 57–58.

Text, muted text and status colours reach WCAG AA (4.5:1) on `--bg`, `--bg-dim` and `--surface`. Text and muted text also reach it on `--overlay`. The success and error colours stay distinct in simulated protanopia and deuteranopia. `tools/test_contrast.py` checks these palette properties and selected colour pairs in generated themes.

### Typography

| Token          | Value                                                                        |
| -------------- | ---------------------------------------------------------------------------- |
| `--font-sans`  | `Inter, ui-sans-serif, system-ui, -apple-system, "Segoe UI", sans-serif`     |
| `--font-serif` | `Georgia, "Iowan Old Style", "Palatino Linotype", serif`                     |
| `--font-mono`  | `"Fira Code", ui-monospace, "SFMono-Regular", Menlo, Consolas, monospace`    |
| `--step--1`    | `0.8rem`                                                                     |
| `--step-0`     | `1rem`                                                                       |
| `--step-1`     | `1.25rem`                                                                    |
| `--step-2`     | `1.563rem`                                                                   |
| `--step-3`     | `1.953rem`                                                                   |
| `--measure`    | `65ch`                                                                       |

Major third (×1.25) from 16px. Load the named fonts yourself or use the fallbacks.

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
| `--ring`          | focus ring           | 2px `--bg` gap, then 2px solid `--accent`             |
| `--duration-fast` | `0.15s`              | Hover, micro-interactions                             |
| `--duration-base` | `0.25s`              | Theme switch, larger transitions                      |
| `--easing`        | `ease`               |                                                       |

---

## Components

[`components/wana.css`](../components/wana.css) holds six components, built only from the tokens above. Load it after `tokens/base.css`.

| Component   | Markup                                        | States                             |
| ----------- | --------------------------------------------- | ---------------------------------- |
| Button      | `.wana-button`, `data-variant="secondary"`    | hover, focus, disabled             |
| Link        | `.wana-link`                                  | hover, focus                       |
| Choice Card | `label.wana-choice` around a real radio       | hover, focus, selected, disabled   |
| Callout     | `.wana-callout`, `data-tone="info \| success \| warning \| error"` | —          |
| Code Block  | `figure.wana-code` with `<ins>`/`<del>` for diffs | focus (keyboard scrolling)         |
| Dialog      | `dialog.wana-dialog`, opened by `showModal()` | —                                  |

Open the examples directly in a browser. They work offline.

- [`examples/components.html`](../examples/components.html) — every component and state
- [`examples/link-lama.html`](../examples/link-lama.html) — choose a portfolio story, see the result and try again
- [`examples/kolab-review.html`](../examples/kolab-review.html) — review a Kolab diff, accept or reject it and resolve a conflict

Add `?theme=light` or `?theme=dark` to pin a theme.

---

## Theming

Light mode is the default. Set `<html data-theme="dark">` to force dark mode or `<html data-theme="light">` to keep light mode even on a dark desktop.

Without `data-theme`, OS preference is honored automatically via `@media (prefers-color-scheme: dark)`. Reduced motion is also respected — `--duration-fast` and `--duration-base` collapse to `0s` when `prefers-reduced-motion: reduce` is active.

---

## Authoring colors

OKLCH is the canonical format, and `palette/wana-light.json` / `palette/wana-dark.json` are the only place to edit it. The sync script updates the derived files.

1. Import the JSON into [themr studio](https://themr.atalariq.dev), edit, and export it as native JSON.
2. Save it over the file in `palette/`.
3. Run the sync, then review the diff and commit.

   ```bash
   nix develop -c python3 tools/sync.py  # audit, exports, tokens, themes, tests
   ```

`sync.py` needs `themr` 0.8.0 or newer and publishes nothing. `tools/release.sh` pushes this repo, `wana.nvim` and `wana.yazi`.

`tools/sync_palette.py --check` fails if any copy is stale. Palette changes are logged in [`docs/palette-changes.md`](../docs/palette-changes.md).

Check the contrast of a pair with this command.

```bash
python3 tools/color.py contrast <fg> <bg>
```

Fit a semantic colour to a contrast target with this command.

```bash
python3 tools/color.py fit <C> <H> <bg> <target> <light|dark>
```

See [`research/accessibility.md`](../research/accessibility.md) and [`research/color-theory.md`](../research/color-theory.md) for methodology.

### Syntax roles

| Role | Hue |
| --- | --- |
| keyword | orange |
| macro | red |
| string | green |
| function, method | yellow |
| type, class | cyan |
| namespace | purple |
| number, constant | magenta |
| property | blue |
| operator | brown |
| comment, punctuation | muted |
| variable, parameter | text |

### Broadcast accent

`oklch(0.78 0.15 58)` (`#fe9d4a`) is a stronger orange for video overlays, thumbnails and social posts, where compression dulls colour. Never use it in an interface or an editor.

---

## Browser support

This system uses `oklch()` and `color-mix()`. Modern evergreen browsers only (Chrome 111+, Firefox 113+, Safari 16.4+). There are no hex fallbacks for Internet Explorer or older browsers.
