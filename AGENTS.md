# Wana — Agent Guide

Wana is atalariq's personal design system (*Sietch Light* `#f4f0e7` & *Dune Dark* `#232c2f`, spice-orange accent `#985108` / `#f29e5b`, broadcast asset accent `#fe9d4a`).

## Single Source of Truth

**Never edit files in `tokens/` or `themes/` by hand.**

| Path | Role | Editable? |
| --- | --- | --- |
| `canon/palette-{light,dark}.json` | Canonical OKLCH palettes (edited in `themr-studio`) | **Yes** |
| `canon/foundations.json` | Typography, spacing, radius, border width, motion, broadcast accent | **Yes** |
| `templates/<app>/` | App port templates with `@role@` placeholders | **Yes** |
| `tokens/` | **GENERATED:** `base.css`, `wana.tokens.json` (DTCG), `penpot.tokens.json` | No |
| `themes/` | **GENERATED:** 44 app themes | No |
| `scripts/` | Build/sync/release engine (`canon.py`, `ports.py`, `gen.py`, `sync.py`, `color.py`, `swatch.py`, `release.sh`) | **Yes** |
| `tests/` | Test suite (`test_canon.py`, `test_color.py`, `test_contrast.py`, `test_gen.py`, `test_port_formats.py`) | **Yes** |
| `docs/` | `foundations.md` and `ports.md` | **Yes** |
| `assets/` | `preview.png` for `README.md` | **Yes** |

## Standard Workflow

After editing anything in `canon/` or `templates/`:

```bash
nix develop -c python3 scripts/sync.py
```

`scripts/sync.py` runs `themr audit` (if `themr` is on `PATH`), regenerates `tokens/` and `themes/` via `scripts/gen.py --clean`, checks parity with `--check`, and runs every test in `tests/`.

Publishing (`scripts/release.sh`) is maintainer-only.

## Contrast Rules

- `text`, `text-strong`, `muted`: ≥ 4.5:1 (AA) on `bg`, `bg-dim`, `surface`, `overlay`.
- All 9 hues: ≥ 4.5:1 on `bg`, `bg-dim`, `surface`; ≥ 3:1 on `overlay`.
- `faint`: ≥ 3:1 — **lines and icons only, never text**.
- `brand.broadcast` (`#fe9d4a`): video overlays, thumbnails, social assets only — never UI/editors.
- Quick check: `python3 scripts/color.py contrast <fg> <bg>`

## Split Repositories

These live in their own repositories and consume `canon/palette-{light,dark}.json`:

- `atalariq/wana.nvim` — Neovim colorscheme
- `atalariq/wana.yazi` — Yazi flavors
- `atalariq/wana-userstyles` — Website userstyles (Stylebot)

## Commit Conventions

Conventional Commits: `<type>(<scope>): <description>`
Scopes: `canon`, `tokens`, `themes`, `scripts`, `tests`, `docs`
