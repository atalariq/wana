# Wana

A personal CSS custom-property design system used across atalariq's sites — Journey, Portfolio, and Research. No build step, no framework, no preprocessor. Drop in one CSS file and use `var(--token)`. The ratified palette is **Wana**, with two flavors: **Sietch Light** (`#f4f0e7` warm editorial print paper) and **Dune Dark** (`#232c2f` cool teal-gray shadows), tied together by a **Spice Orange** accent (`#985108` / `#f29e5b`, OKLCH hue 57–58).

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
| `--bg-dim`  | `#ece7de` | `#1c2326` | Recessed areas, code blocks      |
| `--surface` | `#e6e1d7` | `#2c363a` | Cards, panels                    |
| `--overlay` | `#dcd7cd` | `#354144` | Dropdowns, tooltips, hover       |
| `--border`  | `#ccc6bd` | `#465256` | Dividers; decorative, under 3:1  |
| `--faint`   | `#847f78` | `#798a8a` | Non-essential marks only (3:1)   |
| `--muted`   | `#625d56` | `#9caeac` | Placeholder, secondary text (AA) |
| `--text`    | `#1f1915` | `#e5d4b5` | Body text (AAA)                  |
| `--accent`  | `#985108` | `#f29e5b` | Spice orange — links, focus, CTA |
| `--success` | `#4e6c34` | `#98be84` | Positive feedback                |
| `--warning` | `#805e0b` | `#e8c270` | Caution                          |
| `--error`   | `#972f27` | `#e78070` | Destructive, invalid             |
| `--info`    | `#316287` | `#80b1da` | Informational                    |

Text, muted text and status colours reach WCAG AA (4.5:1) on `--bg`, `--bg-dim` and `--surface`; text and muted text also reach it on `--overlay`. Success and error stay apart for people with red-green colour blindness. `tools/test_contrast.py` checks this on the palette and on every generated theme.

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

Major third (×1.25) from 16px. The fonts are named, not bundled: load them yourself or accept the fallbacks.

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

`components/wana.css` holds six components, built only from the tokens above. Load it after `tokens/base.css`.

| Component   | Markup                                        | States                             |
| ----------- | --------------------------------------------- | ---------------------------------- |
| Button      | `.wana-button`, `data-variant="secondary"`    | hover, focus, disabled             |
| Link        | `.wana-link`                                  | hover, focus                       |
| Choice Card | `label.wana-choice` around a real radio       | hover, focus, selected, disabled   |
| Callout     | `.wana-callout`, `data-tone="info \| success \| warning \| error"` | —          |
| Code Block  | `figure.wana-code`; `<ins>`/`<del>` for diffs | focus (keyboard scrolling)         |
| Dialog      | `dialog.wana-dialog`, opened by `showModal()` | —                                  |

Open these files directly in a browser; they need no server or network:

- `examples/components.html` — every component and state
- `examples/link-lama.html` — portfolio story: choose, see the result, repeat
- `examples/kolab-review.html` — Kolab review: diff, accept or reject, resolve a conflict

Add `?theme=light` or `?theme=dark` to pin a theme.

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

OKLCH is the canonical format, and `palette/wana-light.json` / `palette/wana-dark.json` are the only place to edit it. Every other copy in this repo is written by a script:

1. Import the JSON into [themr studio](https://themr.atalariq.dev), edit, and export it as native JSON.
2. Save it over the file in `palette/`.
3. Run the sync, then review the diff and commit:

   ```bash
   nix develop -c python3 tools/sync.py  # audit, exports, tokens, themes, tests
   ```

`sync.py` needs `themr` 0.8.0 or newer and publishes nothing. `tools/release.sh` pushes this repo, `wana.nvim` and `wana.yazi`.

`tools/sync_palette.py --check` fails if any copy is stale. Palette changes are logged in `docs/palette-changes.md`.

To verify contrast for any new pair:

```bash
python3 tools/color.py contrast <fg> <bg>
```

To generate a new semantic color fitted to a contrast target:

```bash
python3 tools/color.py fit <C> <H> <bg> <target> <light|dark>
```

See `research/accessibility.md` and `research/color-theory.md` for methodology.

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

This system uses `oklch()` and `color-mix()`. Modern evergreen browsers only (Chrome 111+, Firefox 113+, Safari 16.4+). No fallback hex values are shipped — if you need IE or older support, this is the wrong tool.

---

## App themes

One palette, in the apps I use. Everything in `themes/` is generated by
`tools/gen.py`; every port has Sietch Light and Dune Dark.

| Port | File | Install |
| ---- | ---- | ------- |
| **Terminal** | | |
| Alacritty | `alacritty/wana-dark.toml` | `import` it in `alacritty.toml` |
| Ghostty | `ghostty/wana-dark` | copy both to `~/.config/ghostty/themes/`, then `theme = light:wana-light,dark:wana-dark` |
| kitty | `kitty/wana-dark.conf` | `include` it in `kitty.conf` |
| Linux console | `tty/wana-dark.sh` | run it from a login shell |
| tmux | `tmux/wana-dark.conf` | `source-file` it in `tmux.conf` |
| **Command line** | | |
| bat | `bat/wana-dark.tmTheme` | copy both to `$(bat --config-dir)/themes/`, run `bat cache --build`, then `--theme-light wana-light --theme-dark wana-dark` |
| bat, terminal colours | `bat/wana-ansi.tmTheme` | copy to `$(bat --config-dir)/themes/`, run `bat cache --build`, then `--theme wana-ansi` |
| btop | `btop/wana-dark.theme` | copy to `~/.config/btop/themes/` |
| delta | `delta/wana-dark.gitconfig` | `include` it, then `features = wana-dark` under `[delta]` |
| eza | `eza/wana-dark.yml` | copy to `~/.config/eza/theme.yml` |
| eza, terminal colours | `eza/wana-ansi.yml` | copy to `~/.config/eza/theme.yml` |
| fish | `fish/wana-dark.theme` | copy to `~/.config/fish/themes/`, then `fish_config theme choose wana-dark` |
| fish, terminal colours | `fish/wana-ansi.theme` | copy to `~/.config/fish/themes/`, then `fish_config theme choose wana-ansi` |
| fzf | `fzf/wana-dark.opts` | add the line to `FZF_DEFAULT_OPTS` |
| fzf, terminal colours | `fzf/wana-ansi.opts` | add the line to `FZF_DEFAULT_OPTS` |
| lazygit | `lazygit/wana-dark.yml` | merge into `config.yml` |
| lazygit, terminal colours | `lazygit/wana-ansi.yml` | merge into `config.yml` |
| Starship | `starship/wana-dark.toml` | paste into `starship.toml`, then `palette = "wana"` |
| Starship, terminal colours | `starship/wana-ansi.toml` | paste into `starship.toml`, then `palette = "wana"` |
| yazi | `yazi/wana-dark.yazi/` | see `themes/yazi/README.md` |
| yazi, terminal colours | `yazi/wana-ansi.yazi/` | copy to `~/.config/yazi/flavors/`, then name `wana-ansi` for both `dark` and `light` |
| **Editors and agents** | | |
| Neovim | `nvim/` | see `themes/nvim/README.md` |
| Vim | `vim/wana.vim` | copy to `~/.vim/colors/`, then `colorscheme wana` |
| Claude Code | `claude-code/wana-dark.json` | copy to `~/.claude/themes/` |
| Herdr | `herdr/wana-dark.toml` | merge into `config.toml` |
| OpenCode | `opencode/wana.json` | copy to `~/.config/opencode/themes/` |
| Pi | `pi/wana-dark.json` | copy to the Pi themes folder |
| Rex Rune | `rex-rune/wana-dark.json` | copy to the Rune themes folder |
| **Desktop** | | |
| Anki | `anki/wana_theme/` | copy to Anki's `addons21/` |
| Discord (Vencord) | `vencord/wana-dark.theme.css` | copy both to the Vencord themes folder and enable both |
| GTK 3 and 4 | `gtk/wana-dark.css` | copy to `gtk-3.0/gtk.css` and `gtk-4.0/gtk.css` |
| GTK 4.20 or newer, both modes | `gtk/wana.css` | copy to `gtk-4.0/gtk.css` |
| Kvantum (Qt) | `kvantum/wana-dark/` | copy to `~/.config/Kvantum/` |
| Noctalia | `noctalia/Wana.json` | copy to `~/.config/noctalia/palettes/` |
| Obsidian | `obsidian/wana.css` | copy to `.obsidian/snippets/` and enable the snippet |
| pywal | `pywal/wana-dark.json` | `wal --theme` with the file |
| Slack | `slack/wana.txt` | paste a string into Preferences → Themes |
| Umbriel | `umbriel/wana-dark.toml` | merge into `config.toml` |
| zathura | `zathura/wana-dark` | `include` it in `zathurarc` |
| Zotero | `zotero/` | copy to `chrome/` in the profile |
| **Design tools** | | |
| Figma | `figma/wana.figma.json` | Tokens Studio → Tools → Import → Single JSON file |
| Penpot | `penpot/wana-tokens.json` | import as tokens |
| Any DTCG tool | `dtcg/wana.tokens.json` | import it |

Where the file is named `wana-dark`, a `wana-light` sits beside it. The others
hold both modes.

Use the `wana-ansi` files in a terminal that follows light and dark mode: they
name the terminal's own 16 colours, so the terminal decides what each one looks
like.

To add a port, put its config in `tools/ports/<app>/` with `@bg@`, `@accent@`
and so on in place of colours, and `@variant@` in the file name if the app needs
one file per mode. `tools/ports.py` lists every form.

The Kvantum artwork is recoloured from Base16Kvantum by Bluskript, which is based
on [Catppuccin for Kvantum](https://github.com/catppuccin/kvantum).

### Websites

`themes/stylebot/<domain>.css` styles a site with
[Stylebot](https://stylebot.dev). Each file holds both modes and follows the
site's own light or dark setting, or the system's where the site has none.

| Checked in a browser, both modes | Compiled, not yet seen on the live site |
| --- | --- |
| arXiv, crates.io, docs.rs, GitHub, Hacker News, MDN, NixOS Search, NixOS Wiki, PyPI, Wikipedia | ArchWiki, Brave Search, ChatGPT, Claude, Codeberg, Discord, Freedium, GitLab, Google, Reddit (new and old), Slack, WhatsApp, YouTube |

"Checked" means every visible text on one or two public pages reached 4.5:1
(3:1 for large text). Sites change; the test does not notice.

To add a site, write `tools/stylebot/<name>.css`. The header names the domains
and the selectors for each mode, and `@vars` maps Wana colours to the site's own
variables. `tools/stylebot.py` documents the format.

### Standalone repos

Some targets ship as their own installable repos, generated from `schemes/`
and published one-way with `tools/publish.sh`:

- `themes/yazi/` → `atalariq/wana.yazi` — two flavors, `wana-dark` + `wana-light`
  (install: `ya pkg add atalariq/wana.yazi:wana-dark`; see `themes/yazi/README.md`)
- `themes/nvim/` → `atalariq/wana.nvim` (palette generated; highlights hand-authored)

---

## Site

`site/index.html` is the showcase — a calm, editorial landing (palette, rationale, terminal preview) built from `tokens/base.css`. `site/playground.html` behind it is the live, no-build token playground with an editor, contrast checker, and import/export. Both dogfood `tokens/base.css` as their source of truth.
