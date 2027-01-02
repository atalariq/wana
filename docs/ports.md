# Installing Wana Ports

All generated app themes live in [`themes/`](../themes/). Most ports ship `wana-dark` and `wana-light` side by side; some carry both modes in one file.

Terminal apps marked **ANSI** also ship a `wana-ansi` variant that uses the terminal's own 16 ANSI colours so they follow light/dark switches automatically without restarting.

## Terminals

| Port | Files | Install |
| --- | --- | --- |
| Ghostty | `ghostty/wana-{dark,light}` | Copy both to `~/.config/ghostty/themes/`, then set `theme = light:wana-light,dark:wana-dark`. |
| kitty | `kitty/wana-{dark,light}.conf` | `include` the variant file in `kitty.conf`. |
| Linux console | `tty/wana-{dark,light}.sh` | Run from a login shell. |
| Xresources | `xresources/wana-{dark,light}.Xresources` | Run `xrdb -merge themes/xresources/wana-dark.Xresources` (targets xterm). |

## Shells & Prompt

| Port | Files | Install |
| --- | --- | --- |
| Atuin | `atuin/wana-{dark,light}.toml` | Copy to `~/.atuin/themes/`, set `name = "wana-dark"` or `"wana-light"` under `[theme]`. |
| fish *(+ ANSI)* | `fish/wana-{dark,light,ansi}.theme` | Copy to `~/.config/fish/themes/`, then run `fish_config theme choose wana-dark` (or `wana-ansi`). |
| Starship *(+ ANSI)* | `starship/wana-{dark,light,ansi}.toml` | Paste into `starship.toml`, then set `palette = "wana"`. |

## Command Line

| Port | Files | Install |
| --- | --- | --- |
| bat *(+ ANSI)* | `bat/wana-{dark,light,ansi}.tmTheme` | Copy to `$(bat --config-dir)/themes/`, run `bat cache --build`, use `--theme-light wana-light --theme-dark wana-dark` (or `--theme wana-ansi`). |
| btop | `btop/wana-{dark,light}.theme` | Copy to `~/.config/btop/themes/`. |
| delta | `delta/wana-{dark,light}.gitconfig` | `include` in gitconfig, then set `features = wana-dark` under `[delta]`. |
| eza *(+ ANSI)* | `eza/wana-{dark,light,ansi}.yml` | Copy chosen variant to `~/.config/eza/theme.yml`. |
| fzf *(+ ANSI)* | `fzf/wana-{dark,light,ansi}.opts` | Append the line to `FZF_DEFAULT_OPTS`. |
| gh-dash | `gh-dash/wana-{dark,light}.yml` | Merge `theme.colors` into `config.yml` or pass with `--config`. |
| lazygit *(+ ANSI)* | `lazygit/wana-{dark,light,ansi}.yml` | Merge into `config.yml`. |

## Editors & Coding Agents

| Port | Files | Install |
| --- | --- | --- |
| Antigravity CLI | `antigravity/wana-{dark,light}.json` | Copy to `~/.gemini/antigravity-cli/themes/` and choose with `/theme`. |
| Claude Code | `claude-code/wana-{dark,light}.json` | Copy to `~/.claude/themes/`. |
| Codex CLI | `codex/wana-{dark,light}.tmTheme` | Copy to `$CODEX_HOME/themes/` and choose with `/theme`. |
| Gemini CLI | `gemini-cli/wana-{dark,light}.jsonc` | Merge `ui.customThemes` into `settings.json` and choose with `/theme`. |
| OpenCode | `opencode/wana.json` | Copy to `~/.config/opencode/themes/` (both modes in one file). |
| Pi | `pi/wana-{dark,light}.json` | Copy to the Pi themes folder. |
| Rex Rune | `rex-rune/wana-{dark,light}.json` | Copy to the Rune themes folder. |

## Desktop

| Port | Files | Install |
| --- | --- | --- |
| GTK 3 / 4 | `gtk/wana-{dark,light}.css`, `gtk/wana.css` | Copy variant to `gtk-3.0/gtk.css` / `gtk-4.0/gtk.css` (or `wana.css` for GTK 4.20+ auto dark/light). |
| Kvantum (Qt) | `kvantum/wana-{dark,light}/` | Copy folders to `~/.config/Kvantum/`. |
| Noctalia | `noctalia/Wana.json` | Copy to `~/.config/noctalia/palettes/` (both modes in one file). |
| pywal | `pywal/wana-{dark,light}.json` | Run `wal --theme <file>`. |
| Umbriel | `umbriel/wana-{dark,light}.toml` | Merge into `config.toml`. |

## Media & Games

| Port | Files | Install |
| --- | --- | --- |
| imv | `imv/wana-{dark,light}.conf` | Merge `[options]` into your imv config. |
| mpv | `mpv/wana-{dark,light}.conf` | Add `include=/path/to/wana-dark.conf` to `mpv.conf`. |
| OBS Studio | `obs/wana-{dark,light}.ovt` | Copy to OBS's `themes/` directory; select Yami + Wana variant in Appearance. |
| Prism Launcher | `prismlauncher/wana-{dark,light}/` | Copy each folder containing `theme.json` into Prism Launcher's `themes/` directory and restart. |

## Reading & Docs

| Port | Files | Install |
| --- | --- | --- |
| Anki | `anki/wana_theme/` | Copy into Anki's `addons21/` directory. |
| Typst | `typst/wana-{dark,light}.typ` | `#import "wana-dark.typ": wana` then `#show: wana`. |
| zathura | `zathura/wana-{dark,light}` | `include` the file in `zathurarc`. |
| Zotero | `zotero/user{Chrome,Content}.css` | Copy into `chrome/` inside your Zotero profile. |

## Web, Browsers & CSS Frameworks

| Port | Files | Install |
| --- | --- | --- |
| Brave / Chrome | `chrome/wana-{dark,light}/` | Load unpacked Manifest V3 theme folder in extensions developer mode. |
| Dark Reader | `dark-reader/wana-{dark,light}.mjs` | Import in a JS project using the `darkreader` npm package. |
| giscus | `giscus/wana-{dark,light}.css` | Serve with CORS enabled and pass the URL to `data-theme`. |
| Monkeytype | `monkeytype/wana-{dark,light}.txt` | Paste colours into the custom theme editor (or import the array on the last line). |
| shadcn/ui | `shadcn/wana.css` | Replace `:root` and `.dark` colour tokens in your global CSS. |
| Tailwind CSS v4 | `tailwind/wana-{dark,light}.css` | Import after Tailwind (`bg-wana-bg`, `text-wana-text`, `text-wana-accent`). |
| Vimium | `vimium/wana-{dark,light}.css` | Paste into Vimium's custom CSS field. |

## Chat

| Port | Files | Install |
| --- | --- | --- |
| Discord (Vencord) | `vencord/wana-{dark,light}.theme.css` | Copy both to the Vencord themes folder and enable both. |
| Slack | `slack/wana.txt` | Paste a theme string in Preferences → Themes. |
| Telegram Desktop | `telegram/wana-{dark,light}.tdesktop-palette` | Open the `.tdesktop-palette` file in Telegram Desktop. |

---

## Adding a Port

1. Add a template under `templates/<app>/` using role placeholders from [`scripts/ports.py`](../scripts/ports.py) (`@bg@`, `@accent@`, `@light.bg@`, `@dark.bg@`, `@variant@`).
2. Run `nix develop -c python3 scripts/sync.py` to generate and verify contrast & format tests.
3. Add an entry to this file and [`README.md`](../README.md).
