# Wana → Penpot Tokens Export

**Date:** 2026-06-26  
**Status:** Approved  
**Scope:** tokens, tools, site

## Context

Wana is a personal design system for atalariq, consumed by Journey, Portfolio, Research site, and future projects. The canonical token file is `tokens/base.css` and the playground at `site/index.html` already exports CSS, DTCG JSON, and Figma Tokens JSON.

atalariq wants to use Wana inside Penpot for UI component design. Penpot natively supports the W3C Design Tokens Community Group (DTCG) JSON format, so the export path is a DTCG-compatible token file organized into sets and themes.

## Goals

1. Make Wana tokens importable into Penpot with one file.
2. Preserve the light/dark color-mode switching that Wana uses on the web.
3. Export the full token set: color, typography, spacing, radius, shadow, motion.
4. Keep the Penpot export in sync with `tokens/base.css` through the existing generator pipeline.

## Scope

### In scope

- Add a **Penpot** export tab to the playground (`site/index.html` + `site/app.js`).
- Add a **Penpot renderer** to `tools/gen.py` that writes `themes/penpot/wana-tokens.json`.
- Define the DTCG JSON structure: token sets, themes, and metadata.

### Out of scope

- Applying token updates to the live sites (follow-up phase).
- Penpot Plugin API automation (potential future enhancement; file-based import is sufficient for now).

## Token Format Specification

### File format

Single JSON file using the DTCG standard, importable directly into Penpot via **Tokens → Tools → Import → Single JSON file**.

### Token sets

First-level keys are token-set names:

| Set           | Contents                                                       |
| ------------- | -------------------------------------------------------------- |
| `Global`      | Non-color tokens: spacing, typography, radius, shadow, motion. |
| `Color/Light` | All `color.*` tokens for the light palette.                    |
| `Color/Dark`  | All `color.*` tokens for the dark palette.                     |

### Themes

A `$themes` block defines two Penpot themes:

- `Color mode/Light` — enables `Global` + `Color/Light`, disables `Color/Dark`.
- `Color mode/Dark` — enables `Global` + `Color/Dark`, disables `Color/Light`.

### Metadata

`$metadata` declares:

- `tokenSetOrder`: `["Global", "Color/Light", "Color/Dark"]`
- `activeThemes`: `["Color mode/Light"]`
- `activeSets`: `["Global", "Color/Light"]`

### Token mapping

| Wana CSS token                                                                                                   | DTCG token path                                           | DTCG `$type`            | Notes                                                       |
| ---------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------- | ----------------------- | ----------------------------------------------------------- |
| `--bg`, `--surface`, `--overlay`, `--muted`, `--text`, `--accent`, `--success`, `--warning`, `--error`, `--info` | `Color/{mode}.color.{role}`                               | `color`                 | Hex values from `tokens/base.css`.                          |
| `--font-sans`, `--font-serif`, `--font-mono`                                                                     | `Global.font.{sans,serif,mono}`                           | `fontFamily`            | Font stack as a single string.                              |
| `--step--1` … `--step-3`                                                                                         | `Global.fontSize.step-{n}`                                | `fontSize`              | Base value of the fluid `clamp()` (e.g. `1rem`, `1.25rem`). |
| `--measure`                                                                                                      | `Global.lineHeight.measure` or `Global.dimension.measure` | `dimension`             | `65ch`.                                                     |
| `--space-2xs` … `--space-2xl`                                                                                    | `Global.spacing.{size}`                                   | `spacing`               | Rem values.                                                 |
| `--radius`                                                                                                       | `Global.borderRadius.base`                                | `borderRadius`          | `0.25rem`.                                                  |
| `--shadow`                                                                                                       | `Global.shadow.default`                                   | `shadow`                | Static approximation of the CSS `color-mix()` shadow.       |
| `--ring`                                                                                                         | `Global.shadow.focus`                                     | `shadow`                | Static approximation of the focus ring.                     |
| `--duration-fast`, `--duration-base`                                                                             | `Global.motion.{fast,base}`                               | `duration`              | `0.15s`, `0.25s`.                                           |
| `--easing`                                                                                                       | `Global.motion.ease`                                      | `cubicBezier` or string | `ease`; fallback to plain string if needed.                 |

### Shadow approximation

Wana shadows use `color-mix(in oklch, var(--text) 8%, transparent)`. For Penpot they are resolved to a static shadow object:

```json
{
  "color": "#100f0f14",
  "offsetX": "0px",
  "offsetY": "1px",
  "blur": "2px",
  "spread": "0px"
}
```

The second shadow layer is similarly resolved. This is a static snapshot; future work may parameterize it with tokens.

## Playground Integration

### UI

Add a new tab labeled **Penpot** in the existing export tab bar in `site/index.html`, alongside CSS / JSON / Figma.

### Logic

Add `exportPenpot()` in `site/app.js`:

- Build the DTCG document from the current editable tokens.
- Return `JSON.stringify(doc, null, 2)`.
- Filename: `wana-tokens.penpot.json`.
- Live-update when the user edits tokens, just like the other export tabs.

## Generator Integration

Add a `penpot` renderer to `tools/gen.py`:

- Input: parsed `tokens/base.css` values and the canonical schemes in `schemes/`.
- Output: `themes/penpot/wana-tokens.json`.
- The output must match the playground export for the default Wana proposal to prevent drift.
- Follow the existing renderer pattern used for kitty, yazi, tmux, etc.

## Import Workflow

1. Import `themes/penpot/wana-tokens.json` into a Penpot file.
2. Activate the desired color theme (Light / Dark).
3. Build UI components in Penpot using the Wana tokens.

## Acceptance Criteria

- [ ] `site/index.html` shows a working **Penpot** export tab.
- [ ] Downloaded `wana-tokens.penpot.json` imports successfully into Penpot without errors.
- [ ] All 10 color roles appear in both `Color/Light` and `Color/Dark` sets.
- [ ] Typography, spacing, radius, shadow, and motion tokens appear in `Global`.
- [ ] `python3 tools/gen.py` writes `themes/penpot/wana-tokens.json`.
- [ ] Generated file is byte-for-byte equivalent to the playground's default Wana export (same proposal defaults).
- [ ] Existing tests and renderers continue to pass.

## Future Work

- Penpot Plugin API integration to push tokens directly into an open Penpot file without manual import.
- Consider a multifile export option if version-control diffing of token sets becomes important.

## Risks & Open Questions

- Penpot's support for some DTCG types (e.g. `cubicBezier`, composite `shadow`) may require fallback to string values; the implementation will validate against an actual Penpot import.
- Fluid `clamp()` typography cannot be represented precisely in Penpot; we export the base value and accept the loss of viewport scaling inside Penpot.
