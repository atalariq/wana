# wana.yazi

Warm, bookish Gruvbox-leaning [yazi](https://github.com/sxyazi/yazi) flavors with
dark + light variants, generated from the canonical
[Wana](https://github.com/atalariq/wana) base24 palette.

![wana.yazi — dark](preview.png)

This repo ships **three** flavors — `wana-dark`, `wana-light` and `wana-ansi`
(not `wana`). `wana-ansi` uses the terminal's own 16 colours, so it follows a
light/dark switch without a restart.

## Install

```sh
ya pkg add atalariq/wana.yazi:wana-dark
ya pkg add atalariq/wana.yazi:wana-light
ya pkg add atalariq/wana.yazi:wana-ansi
```

Then in `~/.config/yazi/theme.toml`:

```toml
[flavor]
dark  = "wana-dark"
light = "wana-light"
```

Or, to use the terminal's colours in both modes:

```toml
[flavor]
dark  = "wana-ansi"
light = "wana-ansi"
```

Restart yazi to apply (theme.toml is read at startup).

> **Gotcha:** yazi resolves a flavor by `<name>.yazi/`, so the flavor name must
> be `wana-dark` / `wana-light` — `dark = "wana"` looks for a nonexistent
> `wana.yazi/`.

## Manual / local install

Copy or symlink a flavor into `~/.config/yazi/flavors/` (symlink is handy when
hacking on the flavor itself):

```sh
ln -s /path/to/wana-dark.yazi  ~/.config/yazi/flavors/wana-dark.yazi
ln -s /path/to/wana-light.yazi ~/.config/yazi/flavors/wana-light.yazi
```

> Generated — do not hand-edit the flavor files. Source of truth: `schemes/` in
> [atalariq/wana](https://github.com/atalariq/wana).
