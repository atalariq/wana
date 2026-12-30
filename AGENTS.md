# Wana — Agent Guide

Wana — a personal design system for atalariq. Used across:

- **Journey** (digital garden, Astro) — `journey.atalariq.dev`
- **Portfolio** (atalariq.github.io)
- **Research site** (research.atalariq.dev)
- **Future projects**

## Goals

1. **Consistency** — one token system, many sites
2. **Accessibility** — WCAG AA minimum, AAA where possible
3. **Personality** — warm, readable, not generic Bootstrap-feel
4. **Simplicity** — CSS custom properties, no build-time token transformers (for now)

## Tokens

The ratified token file is `tokens/base.css` — **Wana (Light / Dark)**, the palette that grew from the Proposal D "Forest" direction.

| Category   | Key tokens                                                                                                       |
| ---------- | ---------------------------------------------------------------------------------------------------------------- |
| Color      | `--bg`, `--bg-dim`, `--surface`, `--overlay`, `--border`, `--faint`, `--muted`, `--text`, `--accent`, `--success`, `--warning`, `--error`, `--info` |
| Typography | `--font-sans`, `--font-serif`, `--font-mono`, `--step--1` → `--step-3`, `--measure`                              |
| Spacing    | `--space-2xs` → `--space-2xl`                                                                                    |
| Radius     | `--radius: 0.25rem`                                                                                              |
| Shadow     | `--shadow`, `--ring`                                                                                             |
| Motion     | `--duration-fast`, `--duration-base`, `--easing`                                                                 |

Colors: Sietch Light (`#f4f0e7`) + Dune Dark (`#232c2f`), spice-orange accent hue 57–58 (`#985108` / `#f29e5b`), yellow warning (`#805e0b` / `#e8c270`).
Text and status colours are WCAG AA on `--bg`, `--bg-dim` and `--surface`; `--faint` is for lines and icons, never text (`tools/test_contrast.py`). Verify with: `python3 tools/color.py contrast <fg> <bg>`

Never edit a colour value in this repo by hand. The canon is `palette/wana-{light,dark}.json`; after changing it run `nix develop -c python3 tools/sync.py`. Publishing is separate, `tools/release.sh`, and only the owner decides when.

The playground (`site/index.html`) imports `tokens/base.css` as its source of truth.

## Research Structure

```
research/
  color-theory.md          # Fundamentals: HSL, perceptual uniformity, contrast
  colorscheme-analysis.md  # Deep analysis of reference schemes
  accessibility.md         # WCAG guidelines, testing methodology
  typography.md            # Type scale, font pairing, readability
proposals/
  proposal-D.md            # "Forest" — the chosen direction
tokens/
  base.css                 # The chosen baseline token file
components/
  wana.css                 # six components, tokens only (no raw colours)
  icons/                   # SVG sources of the icons inlined in wana.css
examples/                  # openable from file://; the visual check for components
palette/
  wana-{light,dark}.json   # THE CANON: OKLCH, edited in themr studio; the other files here are exports
schemes/
  wana-{light,dark}.yaml   # GENERATED: base24 for tools/gen.py
tools/
  sync.py                  # audit, export, sync_palette, gen, tests
  release.sh               # push, publish the ports, list who must update
  sync_palette.py          # canonical JSON -> tokens, schemes, proposals, site
  gen.py                   # schemes -> themes/ (--check fails on stale or leftover files)
  ports.py, ports/<app>/   # app templates with @role@ placeholders
  stylebot.py, stylebot/   # website styles, one source per site
  test_*.py                # run each with: nix develop -c python3 tools/<file>
  scheme.py                # base24 loader + ANSI-16 mapping
themes/                    # GENERATED: edit tools/ports, tools/stylebot or gen.py instead
  yazi/                    # -> atalariq/wana.yazi (private)
  nvim/                    # -> atalariq/wana.nvim (private); only palette.lua is generated
```

## Commit Conventions

Conventional Commits: `<type>(<scope>): <description>`
Scope: `research`, `tokens`, `themes`, `stylebot`, `proposals`, `docs`
