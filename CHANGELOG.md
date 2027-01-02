# Palette & System Changes

Newest first. Contrast is WCAG 2 on the rendered hex.

## 2027-01-02 — repository restructure, canonical foundations & Penpot sync

- Consolidated all hand-edited sources into `canon/` (`palette-light.json`,
  `palette-dark.json`, and new `foundations.json` covering typography, spacing,
  radius, border width, motion, and broadcast accent `#fe9d4a`).
- Made `tokens/base.css`, `tokens/wana.tokens.json` (W3C DTCG), and
  `tokens/penpot.tokens.json` 100% generated from `canon/` with strict orphan
  detection across `tokens/` and `themes/`.
- Fixed Penpot dark-mode shadows & focus rings (now mode-aware inside
  `Color/Light` and `Color/Dark`, no longer hardcoded to Sietch Light in
  `Global`), added 9 palette hues, composite typography tokens, and synced
  directly into Penpot `Wana - Design System` with a visual `Foundations` page.
- Removed obsolete/superseded artifacts: `site/` (superseded by `themr-studio`),
  `components/`, `examples/`, `proposals/`, `research/`, `docs/superpowers/`,
  `schemes/`, and dead scripts in `tools/`.
- Split out standalone targets (`wana.nvim`, `wana.yazi`, and `wana-userstyles`
  for Stylebot) and pruned 17 unused app ports (44 app ports kept).

## 2026-12-30 — one base24

The palette moved into this repo (`palette/`), and themr's base24 export is now
the only one. Before, themr and `tools/sync_palette.py` each filled the slots
their own way, so two different files were called "Wana Dark".

- The slot order did not change here: `base03` is still `muted`, `base04` still
  `faint`. The palette's `slot_map` records it.
- Bright colours (`base12` to `base17`) move by a hair: themr shifts lightness
  by 0.06, the old script by 0.08 plus some chroma.
- `base06` is now a step past `text` instead of equal to it.
- `base11` keeps its hand-picked value through `passthrough`.

## 2026-12-27 — errors, muted text and punctuation, both modes

Four colours were still hard to read or hard to tell apart.

| Colour             | OKLCH L       | Hex                   | on `--bg`   | on `--surface` | on `--overlay` |
| ------------------ | ------------- | --------------------- | ----------- | -------------- | -------------- |
| dark red (error)   | 0.700 → 0.710 | `#e47d6d` → `#e78070` | 5.06 → 5.24 | 4.39 → 4.55    | 3.74 → 3.88    |
| dark brown         | 0.660 → 0.700 | `#b48769` → `#c19375` | 4.49 → 5.23 | 3.90 → 4.54    | 3.32 → 3.87    |
| dark muted         | 0.730 → 0.735 | `#9aacaa` → `#9caeac` | 6.01 → 6.15 | 5.22 → 5.34    | 4.45 → 4.55    |
| light red (error)  | 0.500 → 0.460 | `#a43c33` → `#972f27` | 5.64 → 6.71 | 4.92 → 5.86    | 4.47 → 5.32    |

- Light red moved for colour blindness, not contrast. With deuteranopia, light
  success and error were almost the same brown (OKLab distance 0.019). The
  darker red puts them 0.029 apart.
- Punctuation in code used `faint`, which is 3:1. It now uses `muted`.
- `faint` is for lines and icons only. Several app themes used it for comments,
  hints and inactive tabs; those now use `muted`.
- `tools/test_contrast.py` checks the palette and the generated themes, so a
  later change cannot quietly undo this.

## 2026-12-27 — Sietch Light on `--surface`

Accent and status text must reach 4.5:1 on both `--bg` and `--surface`. The
palette audit only measured `--bg`, so three roles had slipped below it on
cards and panels. Only lightness moved; hue and chroma are unchanged.

| Hue              | OKLCH L       | Hex                   | on `--bg`   | on `--surface` |
| ---------------- | ------------- | --------------------- | ----------- | -------------- |
| orange (accent)  | 0.520 → 0.510 | `#9b540e` → `#985108` | 5.03 → 5.25 | 4.39 → 4.58    |
| yellow (warning) | 0.520 → 0.505 | `#856313` → `#805e0b` | 4.87 → 5.24 | 4.25 → 4.57    |
| green (success)  | 0.500 → 0.495 | `#506e35` → `#4e6c34` | 5.10 → 5.25 | 4.45 → 4.58    |
| cyan             | 0.500 → 0.495 | `#287070` → `#266e6e` | 5.07 → 5.22 | 4.43 → 4.56    |

Dune Dark did not move in this step; the entry above covers it.

### `tokens/base.css` had drifted from the canon

The hex comments were right but the `oklch()` declarations beside them were
not, so browsers painted other colours. The old test compared only comments.
The largest differences (OKLab distance; about 0.02 is visible side by side):

| Token             | Comment said | Browser painted | Distance |
| ----------------- | ------------ | --------------- | -------- |
| light `--accent`  | `#9b540e`    | `#8f4d05`       | 0.031    |
| light `--error`   | `#a43c33`    | `#98352c`       | 0.030    |
| dark `--warning`  | `#e8c270`    | `#e0c07b`       | 0.018    |
| dark `--error`    | `#e47d6d`    | `#db8074`       | 0.016    |
| dark `--accent`   | `#f29e5b`    | `#ea9d60`       | 0.014    |
| light `--warning` | `#856313`    | `#7e6117`       | 0.012    |

So sites using `base.css` will see dark mode change slightly too: it now shows
the documented Dune Dark. `tools/sync_palette.py` writes every copy from here on,
and `tools/test_drift.py` checks the rendered colour.

### Also changed

- `--ring` was a 35% accent tint at 1.66:1 (light) and 2.01:1 (dark) against
  `--bg`. It is now solid `--accent`: 5.25:1 and 6.67:1. WCAG 1.4.11 asks for 3:1.
- New tokens from the canon: `--bg-dim`, `--border`, `--faint`.
- The Penpot export carried an old font stack and type scale; it now matches
  `base.css`.
