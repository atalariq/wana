<h1 align="center">Wana</h1>

<p align="center">
  A warm, readable design system — <strong>Wana Light</strong> and <strong>Wana Dark</strong> — authored once in OKLCH and synced across web tokens, Penpot foundations, and 44 app themes.
</p>

<p align="center">
  <a href="#flavours">Flavours</a> ·
  <a href="#quick-start">Quick Start</a> ·
  <a href="#ecosystem">Ecosystem</a> ·
  <a href="#ports">Ports</a> ·
  <a href="docs/foundations.md">Foundations</a> ·
  <a href="docs/ports.md">Install Guide</a>
</p>

![Side-by-side preview of Wana in Wana Light and Wana Dark](assets/preview.png)

## Flavours

| Flavour | Character | Accent |
| --- | --- | --- |
| **Wana Light** | Warm editorial print paper (`#f4f0e7`) & dark ink (`#1f1915`) | Warm orange (`#985108`) |
| **Wana Dark** | Cool teal-grey shadows (`#232c2f`) & warm sand text (`#e5d4b5`) | Warm orange (`#f29e5b`) |

Every body text, muted text, and status colour meets **WCAG AA (≥ 4.5:1)** on `--bg`, `--bg-dim`, and `--surface`, and `success`/`error` remain distinguishable under red-green colour blindness.

<details>
<summary>Compare all 13 semantic roles</summary>

| Token       | Wana Light | Wana Dark  | Role                             |
| ----------- | ---------- | ---------- | -------------------------------- |
| `--bg`      | `#f4f0e7` | `#232c2f` | Page background                  |
| `--bg-dim`  | `#ece7de` | `#1c2326` | Recessed areas, code blocks      |
| `--surface` | `#e6e1d7` | `#2c363a` | Cards, panels, inputs            |
| `--overlay` | `#dcd7cd` | `#354144` | Dropdowns, tooltips, hover       |
| `--border`  | `#ccc6bd` | `#465256` | Decorative dividers (< 3:1)      |
| `--faint`   | `#847f78` | `#798a8a` | Lines & icons only (≥ 3:1)       |
| `--muted`   | `#625d56` | `#9caeac` | Secondary text, metadata (AA)    |
| `--text`    | `#1f1915` | `#e5d4b5` | Body text (AAA)                  |
| `--accent`  | `#985108` | `#f29e5b` | Warm orange — links, focus, CTA  |
| `--success` | `#4e6c34` | `#98be84` | Positive feedback                |
| `--warning` | `#805e0b` | `#e8c270` | Caution                          |
| `--error`   | `#972f27` | `#e78070` | Destructive, invalid             |
| `--info`    | `#316287` | `#80b1da` | Informational                    |

> **Broadcast accent (`#fe9d4a`, `oklch(78% 0.15 58)`):** reserved strictly for video overlays, thumbnails, and social assets (`fn-assets`) — never used in UI or editors.

</details>

## Quick Start

### Web (CSS Custom Properties)

Copy [`tokens/base.css`](tokens/base.css) into your project — zero build step required:

```css
@import "tokens/base.css";

body {
  background: var(--bg);
  color: var(--text);
  font-family: var(--font-sans);
}
a { color: var(--accent); }
```

Wana follows `prefers-color-scheme` automatically. Pin a flavour with `<html data-theme="light">` or `<html data-theme="dark">`.

### Design Tools (Penpot & W3C DTCG)

- **Penpot (native):** import [`tokens/penpot.tokens.json`](tokens/penpot.tokens.json) — includes `Global` (typography styles, spacing, radius, border widths, broadcast accent), `Color/Light`, `Color/Dark` (with mode-aware shadows & focus rings), and `Light`/`Dark` themes.
- **W3C DTCG:** import [`tokens/wana.tokens.json`](tokens/wana.tokens.json) into any DTCG-compatible design or token pipeline.

### Apps

Pick your app from [`themes/`](themes/) and check [`docs/ports.md`](docs/ports.md) for install paths.

## Ecosystem

Wana is kept lean by splitting standalone plugins and high-churn targets into dedicated repos that consume [`canon/`](canon/):

| Project | Role | Sync Source |
| --- | --- | --- |
| **`atalariq/wana`** *(this repo)* | Canonical OKLCH palettes, foundations, CSS/DTCG/Penpot tokens, 44 app ports | Source of truth ([`canon/`](canon/)) |
| [`atalariq/wana.nvim`](https://github.com/atalariq/wana.nvim) | Neovim colorscheme (hand-authored highlights + lualine) | `canon/palette-{light,dark}.json` |
| [`atalariq/wana.yazi`](https://github.com/atalariq/wana.yazi) | Yazi flavors (`wana-dark`, `wana-light`, `wana-ansi`) | `canon/palette-{light,dark}.json` |
| `atalariq/wana-userstyles` | Website userstyles for Stylebot (33 domains) | `canon/palette-{light,dark}.json` |
| **Penpot** (`Wana - Design System`) | Design System foundations & brand assets | `tokens/penpot.tokens.json` |
| [themr studio](https://themr.atalariq.dev) | Interactive OKLCH palette editor & WCAG auditor | Edits `canon/palette-{light,dark}.json` |

## Ports

See [`docs/ports.md`](docs/ports.md) for per-app install steps and upstream format links.

| Category | Ports |
| --- | --- |
| **Terminals** | [Ghostty](themes/ghostty/) · [kitty](themes/kitty/) · [Linux console](themes/tty/) · [Xresources](themes/xresources/) |
| **Shells & prompt** | [Atuin](themes/atuin/) · [fish](themes/fish/) · [Starship](themes/starship/) |
| **Command line** | [bat](themes/bat/) · [btop](themes/btop/) · [delta](themes/delta/) · [eza](themes/eza/) · [fzf](themes/fzf/) · [gh-dash](themes/gh-dash/) · [lazygit](themes/lazygit/) |
| **Editors & coding agents** | [Antigravity CLI](themes/antigravity/) · [Claude Code](themes/claude-code/) · [Codex CLI](themes/codex/) · [Gemini CLI](themes/gemini-cli/) · [OpenCode](themes/opencode/) · [Pi](themes/pi/) · [Rex Rune](themes/rex-rune/) |
| **Desktop** | [GTK](themes/gtk/) · [Kvantum](themes/kvantum/) · [Noctalia](themes/noctalia/) · [pywal](themes/pywal/) · [Umbriel](themes/umbriel/) |
| **Media & games** | [imv](themes/imv/) · [mpv](themes/mpv/) · [OBS Studio](themes/obs/) · [Prism Launcher](themes/prismlauncher/) |
| **Reading & docs** | [Anki](themes/anki/) · [Typst](themes/typst/) · [zathura](themes/zathura/) · [Zotero](themes/zotero/) |
| **Web & browsers** | [Brave / Chrome](themes/chrome/) · [Dark Reader](themes/dark-reader/) · [giscus](themes/giscus/) · [Monkeytype](themes/monkeytype/) · [shadcn/ui](themes/shadcn/) · [Tailwind CSS](themes/tailwind/) · [Vimium](themes/vimium/) |
| **Chat** | [Discord (Vencord)](themes/vencord/) · [Slack](themes/slack/) · [Telegram Desktop](themes/telegram/) |

## Authoring & Sync

Never edit files in `tokens/` or `themes/` directly. Edit only [`canon/`](canon/) or [`templates/`](templates/), then run:

```bash
nix develop -c python3 scripts/sync.py
```

`sync.py` runs `themr audit` (when `themr` is on `PATH`), regenerates `tokens/` and `themes/` cleanly (removing orphans), and executes all test suites in [`tests/`](tests/). See [`docs/foundations.md`](docs/foundations.md) for the full token specification and [`CHANGELOG.md`](CHANGELOG.md) for palette history.

## Credits

Wana is atalariq's personal design system for Journey, Portfolio, Research, and desktop tooling.

Heavily inspired by:
- [Gruvbox](https://github.com/morhetz/gruvbox) — warm, earthy contrast and comfortable long-session readability
- [Everforest](https://github.com/sainnhe/everforest) — soft slate-teal dark surfaces and gentle organic hues
- [Flexoki](https://stephango.com/flexoki) — ink-on-paper light mode tone and editorial colour discipline

Repository layout inspired by [Catppuccin](https://github.com/catppuccin/catppuccin); Kvantum SVG artwork recoloured from Base16Kvantum by Bluskript (based on [Catppuccin for Kvantum](https://github.com/catppuccin/kvantum)).
