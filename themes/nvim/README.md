# wana.nvim

![Neovim 0.8+](https://img.shields.io/badge/Neovim-0.8%2B-57A143?logo=neovim&logoColor=white)
![variants](https://img.shields.io/badge/variants-dark%20%2B%20light-7abb87)
![license](https://img.shields.io/badge/license-MIT-80b7f0)

A warm, bookish Dune Dark & Sietch Light Neovim colorscheme.
The palette is generated from the canonical [Wana](https://github.com/atalariq/wana)
base24 schemes; highlights are hand-authored.

![wana.nvim — dark, Python with treesitter](preview.png)

## Palette

| variant   | bg                                                | red                                               | orange                                            | yellow                                            | green                                             | cyan                                              | blue                                              | magenta                                           | fg                                                |
| --------- | ------------------------------------------------- | ------------------------------------------------- | ------------------------------------------------- | ------------------------------------------------- | ------------------------------------------------- | ------------------------------------------------- | ------------------------------------------------- | ------------------------------------------------- | ------------------------------------------------- |
| **dark**  | ![](https://placehold.co/40x22/232c2f/232c2f.png) | ![](https://placehold.co/40x22/e78070/e78070.png) | ![](https://placehold.co/40x22/f29e5b/f29e5b.png) | ![](https://placehold.co/40x22/e8c270/e8c270.png) | ![](https://placehold.co/40x22/98be84/98be84.png) | ![](https://placehold.co/40x22/75c0c0/75c0c0.png) | ![](https://placehold.co/40x22/80b1da/80b1da.png) | ![](https://placehold.co/40x22/d08dac/d08dac.png) | ![](https://placehold.co/40x22/e5d4b5/e5d4b5.png) |
| **light** | ![](https://placehold.co/40x22/f4f0e7/f4f0e7.png) | ![](https://placehold.co/40x22/972f27/972f27.png) | ![](https://placehold.co/40x22/985108/985108.png) | ![](https://placehold.co/40x22/805e0b/805e0b.png) | ![](https://placehold.co/40x22/4e6c34/4e6c34.png) | ![](https://placehold.co/40x22/266e6e/266e6e.png) | ![](https://placehold.co/40x22/316287/316287.png) | ![](https://placehold.co/40x22/874465/874465.png) | ![](https://placehold.co/40x22/1f1915/1f1915.png) |

## Install (lazy.nvim)

```lua
{ "atalariq/wana.nvim", priority = 1000, config = function()
  vim.g.wana_transparent = true -- optional: let terminal background show through
  vim.cmd.colorscheme("wana")
end }
```

## Variants & Transparency

`set background=dark` / `set background=light` (or leave `'background'` unset to follow the terminal) selects the variant, then `:colorscheme wana`. Set `vim.g.wana_transparent = true` before `:colorscheme wana` to drop the editor canvas background while keeping floats, menus, and the statusline opaque.

## lualine

```lua
require("lualine").setup({ options = { theme = "wana" } })
```

> `lua/wana/palette.lua` is generated — do not hand-edit. Edit highlights in
> `lua/wana/highlights.lua`. Source of truth: `schemes/` in atalariq/wana.
