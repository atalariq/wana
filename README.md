<h1 align="center">Wana</h1>

<p align="center">One palette for the web, the terminal and the apps in between.</p>

<p align="center">
  <a href="#flavours">Flavours</a> ·
  <a href="#install">Install</a> ·
  <a href="#ports">Ports</a> ·
  <a href="docs/tokens.md">Tokens and components</a> ·
  <a href="#add-a-port">Add a port</a>
</p>

![Side-by-side preview of Wana in light and dark mode](site/preview.png)

## Flavours

| Sietch Light | Dune Dark |
| --- | --- |
| Warm paper, dark ink and spice orange links | Teal-grey shadows, sand text and spice orange links |

<details>
<summary>Compare the 13 palette colours</summary>

| Token       | Sietch Light | Dune Dark  | Role                             |
| ----------- | --------- | --------- | -------------------------------- |
| `--bg`      | `#f4f0e7` | `#232c2f` | Page background                  |
| `--bg-dim`  | `#ece7de` | `#1c2326` | Recessed areas, code blocks      |
| `--surface` | `#e6e1d7` | `#2c363a` | Cards, panels                    |
| `--overlay` | `#dcd7cd` | `#354144` | Dropdowns, tooltips, hover       |
| `--border`  | `#ccc6bd` | `#465256` | Decorative dividers below 3:1  |
| `--faint`   | `#847f78` | `#798a8a` | Non-essential marks only (3:1)   |
| `--muted`   | `#625d56` | `#9caeac` | Placeholder, secondary text (AA) |
| `--text`    | `#1f1915` | `#e5d4b5` | Body text (AAA)                  |
| `--accent`  | `#985108` | `#f29e5b` | Spice orange — links, focus, CTA |
| `--success` | `#4e6c34` | `#98be84` | Positive feedback                |
| `--warning` | `#805e0b` | `#e8c270` | Caution                          |
| `--error`   | `#972f27` | `#e78070` | Destructive, invalid             |
| `--info`    | `#316287` | `#80b1da` | Informational                    |

</details>

## Install

For a website, copy [tokens/base.css](tokens/base.css) into your project and add these three lines to your stylesheet.

```css
@import "tokens/base.css";
body { background: var(--bg); color: var(--text); }
a { color: var(--accent); }
```

Wana follows your system setting. Use `data-theme="light"` or `data-theme="dark"` on `<html>` to pin it.
Explore the [showcase](site/index.html) or use the [playground](site/playground.html) to edit tokens, check contrast and import or export a palette. Both use the same stylesheet.

## Ports

Choose an app to see its files, or open the [installation guide](docs/ports.md) for paths, settings and format sources.

| Category | Ports |
| --- | --- |
| Terminals | [Alacritty](themes/alacritty/) · [Ghostty](themes/ghostty/) · [iTerm2](themes/iterm/) · [kitty](themes/kitty/) · [Linux console](themes/tty/) · [Termux](themes/termux/) · [tmux](themes/tmux/) · [Xresources](themes/xresources/) |
| Shells and history | [Atuin](themes/atuin/) · [fish](themes/fish/) · [PowerShell](themes/powershell/) · [Starship](themes/starship/) · [Zsh](themes/zsh/) |
| Command line | [bat](themes/bat/) · [btop](themes/btop/) · [CAVA](themes/cava/) · [delta](themes/delta/) · [eza](themes/eza/) · [fzf](themes/fzf/) · [gh-dash](themes/gh-dash/) · [lazygit](themes/lazygit/) · [yazi](themes/yazi/) |
| Editors | [Godot](themes/godot/) · [Neovim](themes/nvim/) · [Obsidian](themes/obsidian/) · [Rex Rune](themes/rex-rune/) · [Vim](themes/vim/) |
| Coding assistants | [Antigravity CLI](themes/antigravity/) · [Claude Code](themes/claude-code/) · [Codex CLI](themes/codex/) · [Gemini CLI](themes/gemini-cli/) · [Herdr](themes/herdr/) · [OpenCode](themes/opencode/) · [Pi](themes/pi/) |
| Desktop | [GTK](themes/gtk/) · [Kvantum](themes/kvantum/) · [Noctalia](themes/noctalia/) · [pywal](themes/pywal/) · [Umbriel](themes/umbriel/) |
| Media and games | [imv](themes/imv/) · [Jellyfin](themes/jellyfin/) · [MangoHud](themes/mangohud/) · [mpv](themes/mpv/) · [OBS Studio](themes/obs/) · [Prism Launcher](themes/prismlauncher/) |
| Reading and writing | [Anki](themes/anki/) · [LibreOffice](themes/libreoffice/) · [Sioyek](themes/sioyek/) · [Typst](themes/typst/) · [Yomitan](themes/yomitan/) · [zathura](themes/zathura/) · [Zotero](themes/zotero/) |
| Browsers and websites | [Brave / Chrome](themes/chrome/) · [Dark Reader](themes/dark-reader/) · [Monkeytype](themes/monkeytype/) · [Stylebot](themes/stylebot/) · [Vimium](themes/vimium/) |
| Chat | [Discord (Vencord)](themes/vencord/) · [Element](themes/element/) · [Slack](themes/slack/) · [Telegram Desktop](themes/telegram/) |
| Design and development | [DTCG](themes/dtcg/) · [giscus](themes/giscus/) · [Penpot](themes/penpot/) · [shadcn/ui](themes/shadcn/) · [Tailwind CSS](themes/tailwind/) |

### Verification

These were one-off manual checks on 2026-12-30, covering both flavours of the new ports. The repository contains no app-run scripts or logs for these checks.

| Check | Result |
| --- | --- |
| Loaded in the app | Atuin read the themes during `stats`. gh-dash opened the dashboard. Typst compiled sample documents. mpv reported the expected OSD and subtitle colours. MangoHud ran with a headless OpenGL context. |
| Partial startup | OBS opened the selected Yami variants before X display setup failed. Antigravity CLI read the files at startup. Its signed-in UI is unverified. |
| Parsed outside the app | Brave / Chrome, CAVA, Codex CLI, Dark Reader, Element, Gemini CLI, giscus, Godot, imv, iTerm2, Jellyfin, LibreOffice, Monkeytype, Prism Launcher, shadcn/ui, Sioyek, Tailwind CSS, Vimium and Yomitan. Headless Chrome started without opening the manifests. Codex stopped at sign-in. These interfaces are unverified. |
| Upstream format only | PowerShell, Telegram Desktop, Termux, Xresources and Zsh. Telegram’s signed-in interface is unverified. |

No signed-in sessions were tested. Loading a file does not establish visual quality. The guide lists [earlier website checks](docs/ports.md#websites) separately.

Automated format coverage extends only to files the tests parse. Of the 19 ports in “Parsed outside the app”, [test_gen.py](tools/test_gen.py) and [test_port_formats.py](tools/test_port_formats.py) cover eight. They read JSON for Brave / Chrome and Prism Launcher, JSON fragments for Element and Gemini CLI, plists for Codex CLI and iTerm2, XML for LibreOffice and RGB settings for Sioyek. The tests also check selected OBS variables and [Telegram contrast](tools/test_contrast.py). They do not launch the apps.

## Add a port

1. Check the app’s theme format against its documentation or source. Put the template in `tools/ports/<app>/`.
2. Use [role placeholders](tools/ports.py) such as `@bg@` and `@accent@`. Put `@variant@` in the path for separate files, or use `@light.bg@` and `@dark.bg@` together in one file.
3. In `nix develop`, run `python3 tools/gen.py`, then `python3 tools/gen.py --check` and each `tools/test_*.py` with Python. Load both flavours in the app when possible and document what you checked.

## Credits

Wana is atalariq’s design system for Journey, Portfolio and Research.
The [Catppuccin project](https://github.com/catppuccin/catppuccin) inspired this guide’s layout.

The Kvantum artwork is recoloured from Base16Kvantum by Bluskript, which is based
on [Catppuccin for Kvantum](https://github.com/catppuccin/kvantum).
