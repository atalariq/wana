# Installing Wana ports

Start in [themes/](../themes/). Pick the file or folder for your flavour. Merge snippets into existing settings so you keep your other preferences. For foreground-only themes, match the terminal background to your chosen flavour.

## New ports

The format links point to the upstream documentation or source used for each mapping. The [verification notes](../README.md#verification) distinguish application runs from syntax checks.

| Port | What to do | Format |
| --- | --- | --- |
| **Terminal and shell** | | |
| Atuin | Copy both TOML files into `~/.atuin/themes/`. In the `[theme]` section of Atuin’s config, set `name = "wana-dark"` or `"wana-light"`. | [Theme meanings](https://docs.atuin.sh/18.25/guide/theming/) |
| CAVA | Merge the `[color]` section into your config for a vertical gradient. | [Example config](https://github.com/karlstav/cava/blob/master/example_files/config) |
| gh-dash | Merge `theme.colors` into `config.yml` or pass the file with `--config`. | [Theme settings](https://www.gh-dash.dev/configuration/theme/) |
| iTerm2 | Import the `.itermcolors` preset from Profiles → Colors. | [Colour presets](https://github.com/gnachman/iTerm2/blob/master/plists/ColorPresets.plist) |
| PowerShell | Dot-source the `.ps1` after importing PSReadLine to colour command tokens. | [Set-PSReadLineOption](https://learn.microsoft.com/en-us/powershell/module/psreadline/set-psreadlineoption) |
| Termux | Save one file as `~/.termux/colors.properties` and run `termux-reload-settings`. | [TerminalColorScheme](https://github.com/termux/termux-app/blob/master/terminal-emulator/src/main/java/com/termux/terminal/TerminalColorScheme.java) |
| Xresources | Run `xrdb -merge themes/xresources/wana-dark.Xresources` and open a new xterm. The resources target xterm only. | [xterm resources](https://invisible-island.net/xterm/manpage/xterm.html) |
| Zsh | Source the `.zsh` in `.zshrc` to set ZLE selection, search, paste and special-character highlighting. | [Character highlighting](https://zsh.sourceforge.io/Doc/Release/Zsh-Line-Editor.html#Character-Highlighting) |
| **Editors and assistants** | | |
| Antigravity CLI | Copy the JSON files into `~/.gemini/antigravity-cli/themes/` and choose one with `/theme`. This targets the CLI only. | [Native JSON](https://antigravity.google/docs/themes/) |
| Codex CLI | Put the `.tmTheme` files in `$CODEX_HOME/themes/` and choose one with `/theme`. This colours fenced code and diffs. | [CLI customization](https://learn.chatgpt.com/docs/cli-customization) |
| Gemini CLI | Merge the entries under `ui.customThemes` into `settings.json`. Select a name with `/theme`. | [Custom themes](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/themes.md) |
| Godot 4.4 | Put the `.tet` files in the editor’s `text_editor_themes` directory. Select one as the text editor colour theme. | [Editor settings](https://github.com/godotengine/godot/blob/4.4/editor/editor_settings.cpp) |
| **Media and games** | | |
| imv | Merge `[options]` into the imv config for the canvas and overlay. | [imv(5)](https://github.com/eXeC64/imv/blob/master/doc/imv.5.txt) |
| Jellyfin Web | Paste the CSS into Custom CSS. It overrides palette variables used by the web client. | [Web theme](https://github.com/jellyfin/jellyfin-web/blob/master/src/themes/_base/_theme.scss) |
| MangoHud | Merge the colour lines into `MangoHud.conf` or point `MANGOHUD_CONFIGFILE` at one file. | [Example config](https://github.com/flightlessmango/MangoHud/blob/master/data/MangoHud.conf) |
| mpv | Add `include=/path/to/wana-dark.conf` to `mpv.conf` for OSD and subtitle colours. Styled subtitles can supply their own colours. | [mpv manual](https://mpv.io/manual/stable/) |
| OBS Studio | Copy both `.ovt` files to the OBS config directory’s `themes/` folder. Choose Yami and a Wana variant in Appearance. | [Yami variant](https://github.com/obsproject/obs-studio/blob/master/frontend/data/themes/Yami_Grey.ovt) |
| Prism Launcher | Copy each folder containing `theme.json` into the launcher’s `themes/` directory and restart. | [Example theme](https://github.com/PrismLauncher/Themes/blob/main/themes/Breeze-Dark/theme.json) |
| **Documents and chat** | | |
| Element Web | Merge the object below the header comment into `config.json` when hosting Element. Keep the existing `setting_defaults` entries. | [Custom themes](https://github.com/element-hq/element-web/blob/develop/docs/theming.md) |
| LibreOffice | Copy both `.soc` files to `<user-profile>/user/config/` (normally `~/.config/libreoffice/4/user/config/` on Linux). Restart LibreOffice and select a Wana palette in the document colour picker. The application interface stays unchanged. | [Palette path](https://github.com/LibreOffice/core/blob/master/officecfg/registry/data/org/openoffice/Office/Paths.xcu#L132-L138) · [Palette discovery](https://github.com/LibreOffice/core/blob/master/svx/source/tbxctrls/PaletteManager.cxx#L79-L120) |
| Sioyek | Merge a file into `prefs_user.config`. Run `toggle_custom_color` for the paper and text colours. | [Default preferences](https://github.com/ahrm/sioyek/blob/main/pdf_viewer/prefs.config) |
| Telegram Desktop | Open the `.tdesktop-palette` as a theme. It sets colours for windows, active buttons and incoming and outgoing messages, including selections. The signed-in interface is unverified. | [Palette keys](https://github.com/desktop-app/lib_ui/blob/master/ui/colors.palette) |
| Typst | Import the wrapper with `#import "wana-dark.typ": wana` and put `#show: wana` before your content. | [Page fill](https://typst.app/docs/reference/layout/page/) and [RGB](https://typst.app/docs/reference/visualize/color/) |
| **Web and browsers** | | |
| Brave / Chrome | Each folder contains a Manifest V3 theme. Try **Load unpacked** in the extensions developer interface where supported. | [Chrome themes](https://developer.chrome.com/docs/extensions/develop/ui/themes) and [colour keys](https://github.com/chromium/chromium/blob/main/chrome/browser/themes/browser_theme_pack.cc) |
| Dark Reader | Import the `.mjs` in a project that provides the `darkreader` npm package. It calls `enable` with a light or dark scheme. This targets the JS API only. | [Theme API](https://github.com/darkreader/darkreader/blob/main/index.d.ts) |
| giscus | Serve the CSS at a URL that allows access from giscus and use that URL for `data-theme`. | [Custom CSS](https://github.com/giscus/giscus/blob/main/ADVANCED-USAGE.md) and [variables](https://github.com/giscus/giscus/blob/main/styles/themes/light.css) |
| Monkeytype | Enter the ten named colours in the custom theme editor. The last line gives the same values as a `customThemeColors` array. | [Colour order](https://github.com/monkeytypegame/monkeytype/blob/master/frontend/src/ts/utils/colors.ts) |
| shadcn/ui | Replace the matching `:root` and `.dark` colour variables in your global CSS. Keep the existing Tailwind mappings. | [Theming](https://ui.shadcn.com/docs/theming) |
| Tailwind CSS v4 | Import one CSS file after Tailwind. Try `bg-wana-bg text-wana-text` and `text-wana-accent`. | [Theme variables](https://tailwindcss.com/docs/color) |
| Vimium | Paste into the custom CSS field for link hints. | [Hint selectors](https://github.com/philc/vimium/blob/master/content_scripts/vimium.css) |
| Yomitan | Paste into the custom CSS field for popup content. | [Display variables](https://github.com/yomidevs/yomitan/blob/master/ext/css/display.css) |

## Existing ports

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
| Penpot | `penpot/wana-tokens.json` | import as tokens |
| Any DTCG tool | `dtcg/wana.tokens.json` | import it |

Where the file is named `wana-dark`, a `wana-light` sits beside it. Some apps keep both modes in one file.

The `wana-ansi` files follow the terminal’s 16 colours. Use them when your terminal switches between light and dark modes.

### Websites

`themes/stylebot/<domain>.css` styles a site with
[Stylebot](https://stylebot.dev). Each file holds both modes and follows the
site's own light or dark setting, or the system's where the site has none.

| Checked in a browser, both modes | Compiled, not yet seen on the live site |
| --- | --- |
| arXiv, crates.io, docs.rs, GitHub, Hacker News, MDN, NixOS Search, NixOS Wiki, PyPI, Wikipedia | ArchWiki, Brave Search, ChatGPT, Claude, Codeberg, Discord, Freedium, Gemini, GitLab, Google, Letterboxd, Linear, LinkedIn, Notion (app.notion.com and www.notion.so), npm, Reddit (new and old), Slack, WhatsApp, X, YouTube |

"Checked" means every visible text on one or two public pages reached 4.5:1
(3:1 for large text). These results describe the pages at the time of the checks.

To add a site, write `tools/stylebot/<name>.css`. The header names the domains
and the selectors for each mode, and `@vars` maps Wana colours to the site's own
variables. `tools/stylebot.py` documents the format.

### Standalone repos

Some targets ship as their own installable repos, generated from `schemes/`
and published one-way with `tools/publish.sh`.

- `themes/yazi/` → `atalariq/wana.yazi` — `wana-dark`, `wana-light` and `wana-ansi`
  (run `ya pkg add atalariq/wana.yazi:wana-dark` or see the [Yazi guide](../themes/yazi/README.md))
- `themes/nvim/` → `atalariq/wana.nvim` (generated palette and hand-authored highlights)
