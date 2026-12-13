#!/usr/bin/env python3
"""Generate app themes from schemes/*.yaml into themes/.

    python3 tools/gen.py          # regenerate all themes
    python3 tools/gen.py --check  # exit 1 if any committed theme is stale

Add a new target by writing tools/templates/<x> and a render_<x>() below.
Templates are str.format strings: any LITERAL brace in a target's config
(e.g. JSON for noctalia) must be escaped as {{ }} or it will break rendering.
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import color  # noqa: E402
from scheme import Scheme, load  # noqa: E402

ROOT = os.path.join(os.path.dirname(__file__), "..")
TPL = os.path.join(os.path.dirname(__file__), "templates")
SCHEMES = {"dark": "wana-dark.yaml", "light": "wana-light.yaml"}


def _scheme(variant: str) -> Scheme:
    return load(os.path.join(ROOT, "schemes", SCHEMES[variant]))


def _term_fields(s: Scheme) -> dict:
    a = s.ansi16()
    fields = {f"c{i}": a[i] for i in range(16)}
    fields.update(
        name=s.name,
        bg=s.hex("base00"),
        fg=s.hex("base05"),
        cursor=s.hex("base0B"),  # accent green caret
        sel_bg=s.hex("base02"),
        sel_fg=s.hex("base05"),
    )
    return fields


def render_kitty(s: Scheme) -> tuple[str, str]:
    with open(os.path.join(TPL, "kitty.conf.tmpl")) as f:
        tpl = f.read()
    out = tpl.format(**_term_fields(s))
    rel = f"themes/kitty/wana-{s.variant}.conf"
    return rel, out


def render_alacritty(s: Scheme) -> tuple[str, str]:
    with open(os.path.join(TPL, "alacritty.toml.tmpl")) as f:
        tpl = f.read()
    out = tpl.format(**_term_fields(s))
    rel = f"themes/alacritty/wana-{s.variant}.toml"
    return rel, out


def render_tty(s: Scheme) -> tuple[str, str]:
    with open(os.path.join(TPL, "tty.sh.tmpl")) as f:
        tpl = f.read()
    a = s.ansi16()
    fields = {"name": s.name}
    fields.update({f"c{i}s": a[i].lstrip("#") for i in range(16)})
    out = tpl.format(**fields)
    rel = f"themes/tty/wana-{s.variant}.sh"
    return rel, out


def render_pywal(s: Scheme) -> tuple[str, str]:
    with open(os.path.join(TPL, "pywal.json.tmpl")) as f:
        tpl = f.read()
    out = tpl.format(**_term_fields(s))
    rel = f"themes/pywal/wana-{s.variant}.json"
    return rel, out


def render_fzf(s: Scheme) -> tuple[str, str]:
    with open(os.path.join(TPL, "fzf.opts.tmpl")) as f:
        tpl = f.read()
    out = tpl.format(**_term_fields(s))
    rel = f"themes/fzf/wana-{s.variant}.opts"
    return rel, out


def render_bat(s: Scheme) -> tuple[str, str]:
    with open(os.path.join(TPL, "bat.tmTheme.tmpl")) as f:
        tpl = f.read()
    fields = {"name": f"wana-{s.variant}"}
    fields.update({f"base{n:02X}": s.hex(f"base{n:02X}") for n in range(16)})
    out = tpl.format(**fields)
    rel = f"themes/bat/wana-{s.variant}.tmTheme"
    return rel, out


def render_yazi_tmtheme(s: Scheme) -> tuple[str, str]:
    with open(os.path.join(TPL, "bat.tmTheme.tmpl")) as f:
        tpl = f.read()
    fields = {"name": f"wana-{s.variant}"}
    fields.update({f"base{n:02X}": s.hex(f"base{n:02X}") for n in range(16)})
    out = tpl.format(**fields)
    rel = f"themes/yazi/wana-{s.variant}.yazi/tmtheme.xml"
    return rel, out


def render_yazi_flavor(s: Scheme) -> tuple[str, str]:
    with open(os.path.join(TPL, "yazi.flavor.toml.tmpl")) as f:
        tpl = f.read()
    fields = {f"base{n:02X}": s.hex(f"base{n:02X}") for n in range(16)}
    out = tpl.format(**fields)
    rel = f"themes/yazi/wana-{s.variant}.yazi/flavor.toml"
    return rel, out


def render_starship(s: Scheme) -> tuple[str, str]:
    d = _scheme("dark")
    with open(os.path.join(TPL, "starship.toml.tmpl")) as f:
        tpl = f.read()
    fields = {f"base{n:02X}": d.hex(f"base{n:02X}") for n in range(24)}
    out = tpl.format(**fields)
    return "themes/starship/wana.toml", out


def _mix(a: str, b: str, t: float) -> str:
    """Blend fraction t of hex b into hex a (both #rrggbb)."""
    ra, rb = color.hex_to_rgb(a), color.hex_to_rgb(b)
    blended = tuple(x * (1 - t) + y * t for x, y in zip(ra, rb, strict=True))
    return color.rgb_to_hex(blended)  # type: ignore[arg-type]


def render_delta(s: Scheme) -> tuple[str, str]:
    with open(os.path.join(TPL, "delta.gitconfig.tmpl")) as f:
        tpl = f.read()
    bg = s.hex("base00")
    fields = {
        "variant": s.variant,
        "bg": bg,
        "surface": s.hex("base01"),
        "overlay": s.hex("base02"),
        "darker": s.hex("base10"),
        "fg": s.hex("base05"),
        "muted": s.hex("base03"),
        "red": s.hex("base08"),
        "green": s.hex("base0B"),
        "yellow": s.hex("base0A"),
        "minus_bg": _mix(bg, s.hex("base08"), 0.18),
        "minus_emph_bg": _mix(bg, s.hex("base08"), 0.32),
        "plus_bg": _mix(bg, s.hex("base0B"), 0.18),
        "plus_emph_bg": _mix(bg, s.hex("base0B"), 0.32),
    }
    out = tpl.format(**fields)
    return f"themes/delta/wana-{s.variant}.gitconfig", out


def render_fish(s: Scheme) -> tuple[str, str]:
    with open(os.path.join(TPL, "fish.theme.tmpl")) as f:
        tpl = f.read()
    # fish theme files use bare hex (no leading '#').
    slots = {
        "fg": "base05",
        "fg_dim": "base04",
        "muted": "base03",
        "red": "base08",
        "orange": "base09",
        "yellow": "base0A",
        "green": "base0B",
        "cyan": "base0C",
        "blue": "base0D",
        "magenta": "base0E",
        "overlay": "base02",
    }
    fields = {k: s.hex(v).lstrip("#") for k, v in slots.items()}
    fields["Variant"] = s.variant.capitalize()
    out = tpl.format(**fields)
    return f"themes/fish/wana-{s.variant}.theme", out


def render_eza(s: Scheme) -> tuple[str, str]:
    with open(os.path.join(TPL, "eza.yml.tmpl")) as f:
        tpl = f.read()
    slots = {
        "fg": "base05",
        "muted": "base03",
        "red": "base08",
        "orange": "base09",
        "yellow": "base0A",
        "green": "base0B",
        "cyan": "base0C",
        "blue": "base0D",
        "magenta": "base0E",
    }
    fields = {k: s.hex(v) for k, v in slots.items()}
    out = tpl.format(**fields)
    return f"themes/eza/wana-{s.variant}.yml", out


def _rgba(hex_color: str, alpha: float) -> str:
    r, g, b = (round(c * 255) for c in color.hex_to_rgb(hex_color))
    return f"rgba({r},{g},{b},{alpha})"


def render_zathura(s: Scheme) -> tuple[str, str]:
    with open(os.path.join(TPL, "zathura.tmpl")) as f:
        tpl = f.read()
    fields = {
        "variant": s.variant,
        "bg": s.hex("base00"),
        "surface": s.hex("base01"),
        "fg": s.hex("base05"),
        "red": s.hex("base08"),
        "orange": s.hex("base09"),
        "green": s.hex("base0B"),
        # search highlights are translucent so text stays legible underneath
        "highlight": _rgba(s.hex("base0A"), 0.5),
        "highlight_active": _rgba(s.hex("base09"), 0.5),
    }
    out = tpl.format(**fields)
    return f"themes/zathura/wana-{s.variant}", out


def render_btop(s: Scheme) -> tuple[str, str]:
    with open(os.path.join(TPL, "btop.theme.tmpl")) as f:
        tpl = f.read()
    out = tpl.format(**_term_fields(s))
    rel = f"themes/btop/wana-{s.variant}.theme"
    return rel, out


def render_lazygit(s: Scheme) -> tuple[str, str]:
    d = _scheme("dark")
    with open(os.path.join(TPL, "lazygit.yml.tmpl")) as f:
        tpl = f.read()
    fields = {f"base{n:02X}": d.hex(f"base{n:02X}") for n in range(16)}
    out = tpl.format(**fields)
    return "themes/lazygit/wana.yml", out


def render_opencode(s: Scheme) -> tuple[str, str]:
    d = _scheme("dark")
    with open(os.path.join(TPL, "opencode.json.tmpl")) as f:
        tpl = f.read()
    fields = {f"base{n:02X}": d.hex(f"base{n:02X}") for n in range(16)}
    out = tpl.format(**fields)
    return "themes/opencode/wana.json", out


def render_herdr(s: Scheme) -> tuple[str, str]:
    d = _scheme("dark")
    with open(os.path.join(TPL, "herdr.toml.tmpl")) as f:
        tpl = f.read()
    fields = {f"base{n:02X}": d.hex(f"base{n:02X}") for n in range(16)}
    out = tpl.format(**fields)
    return "themes/herdr/wana.toml", out


def render_tmux(s: Scheme) -> tuple[str, str]:
    with open(os.path.join(TPL, "tmux.conf.tmpl")) as f:
        tpl = f.read()
    out = tpl.format(**_term_fields(s))
    rel = f"themes/tmux/wana-{s.variant}.conf"
    return rel, out


def render_penpot(s: Scheme) -> tuple[str, str]:
    """Render a Penpot-native DTCG token JSON file.

    Non-color tokens mirror tokens/base.css. Color tokens come from the scheme,
    except success which is taken from base.css because the scheme's base14
    does not match the ratified --success token.

    Note: Global.shadow uses light-mode text/accent colors. Penpot's shared
    Global set cannot resolve theme-aware aliases, so dark-mode shadows would
    need to move into Color/Dark.
    """
    light = _scheme("light")
    dark = _scheme("dark")

    def color_group(scheme: Scheme) -> dict:
        roles = {
            "bg": "base00",
            "surface": "base01",
            "overlay": "base02",
            "muted": "base03",
            "text": "base05",
            "accent": "base0B",
            "warning": "base09",
            "error": "base08",
            "info": "base0D",
        }
        return {
            role: {"$value": scheme.hex(slot), "$type": "color", "$description": ""}
            for role, slot in roles.items()
        }

    # 8-bit hex alpha approximations of the color-mix() percentages in base.css.
    def shadow_stack(text_hex: str) -> dict:
        return {
            "$type": "shadow",
            "$description": "",
            "$value": [
                {
                    "color": text_hex + "14",
                    "offsetX": "0px",
                    "offsetY": "1px",
                    "blur": "2px",
                    "spread": "0px",
                },
                {
                    "color": text_hex + "0f",
                    "offsetX": "0px",
                    "offsetY": "4px",
                    "blur": "12px",
                    "spread": "0px",
                },
            ],
        }

    light_text = light.hex("base05")
    light_accent = light.hex("base0B")

    light_colors = color_group(light)
    light_colors["success"] = {
        "$value": "#5f7a0a",
        "$type": "color",
        "$description": "",
    }

    dark_colors = color_group(dark)
    dark_colors["success"] = {
        "$value": "#9fbe5c",
        "$type": "color",
        "$description": "",
    }

    doc = {
        "Global": {
            "font": {
                "sans": {
                    "$type": "fontFamily",
                    "$description": "",
                    "$value": 'ui-sans-serif, system-ui, -apple-system, "Segoe UI", Roboto, sans-serif',
                },
                "serif": {
                    "$type": "fontFamily",
                    "$description": "",
                    "$value": 'ui-serif, Georgia, Cambria, "Times New Roman", serif',
                },
                "mono": {
                    "$type": "fontFamily",
                    "$description": "",
                    "$value": 'ui-monospace, "SFMono-Regular", Menlo, Consolas, monospace',
                },
            },
            "fontSize": {
                "step--1": {
                    "$type": "fontSize",
                    "$description": "",
                    "$value": "0.83rem",
                },
                "step-0": {"$type": "fontSize", "$description": "", "$value": "1rem"},
                "step-1": {
                    "$type": "fontSize",
                    "$description": "",
                    "$value": "1.25rem",
                },
                "step-2": {
                    "$type": "fontSize",
                    "$description": "",
                    "$value": "1.56rem",
                },
                "step-3": {
                    "$type": "fontSize",
                    "$description": "",
                    "$value": "1.95rem",
                },
            },
            "measure": {
                "max": {"$type": "dimension", "$description": "", "$value": "65ch"},
            },
            "spacing": {
                "2xs": {"$type": "spacing", "$description": "", "$value": "0.25rem"},
                "xs": {"$type": "spacing", "$description": "", "$value": "0.5rem"},
                "s": {"$type": "spacing", "$description": "", "$value": "0.75rem"},
                "m": {"$type": "spacing", "$description": "", "$value": "1rem"},
                "l": {"$type": "spacing", "$description": "", "$value": "1.5rem"},
                "xl": {"$type": "spacing", "$description": "", "$value": "2.5rem"},
                "2xl": {"$type": "spacing", "$description": "", "$value": "4rem"},
            },
            "borderRadius": {
                "base": {
                    "$type": "borderRadius",
                    "$description": "",
                    "$value": "0.25rem",
                },
            },
            "shadow": {
                "default": shadow_stack(light_text),
                "focus": {
                    "$type": "shadow",
                    "$description": "",
                    "$value": [
                        {
                            "color": light_accent + "59",
                            "offsetX": "0px",
                            "offsetY": "0px",
                            "blur": "0px",
                            "spread": "3px",
                        }
                    ],
                },
            },
            "motion": {
                "fast": {"$type": "duration", "$description": "", "$value": "0.15s"},
                "base": {"$type": "duration", "$description": "", "$value": "0.25s"},
                "ease": {
                    "$type": "cubicBezier",
                    "$description": "",
                    "$value": [0.25, 0.1, 0.25, 1],
                },
            },
        },
        "Color/Light": {"color": light_colors},
        "Color/Dark": {"color": dark_colors},
        "$themes": [
            {
                "id": "light",
                "name": "Light",
                "group": "Color mode",
                "selectedTokenSets": {
                    "Global": "enabled",
                    "Color/Light": "enabled",
                    "Color/Dark": "disabled",
                },
            },
            {
                "id": "dark",
                "name": "Dark",
                "group": "Color mode",
                "selectedTokenSets": {
                    "Global": "enabled",
                    "Color/Light": "disabled",
                    "Color/Dark": "enabled",
                },
            },
        ],
        "$metadata": {
            "tokenSetOrder": ["Global", "Color/Light", "Color/Dark"],
            "activeThemes": ["Color mode/Light"],
            "activeSets": ["Global", "Color/Light"],
        },
    }

    return "themes/penpot/wana-tokens.json", json.dumps(doc, indent=2) + "\n"


# Wana base24 slot -> Noctalia Material Design 3 role.
NOCTALIA_ROLES = {
    "mPrimary": "base0B",  # green accent
    "mOnPrimary": "base00",
    "mSecondary": "base0D",  # blue
    "mOnSecondary": "base00",
    "mTertiary": "base0E",  # magenta
    "mOnTertiary": "base00",
    "mError": "base08",  # red
    "mOnError": "base00",
    "mSurface": "base00",  # shell bg
    "mOnSurface": "base05",  # text
    "mSurfaceVariant": "base01",  # cards / panels
    "mOnSurfaceVariant": "base04",  # secondary text
    "mOutline": "base03",  # borders / separators
    "mShadow": "base11",  # darkest bg
    "mHover": "base02",  # hover / selection tone
    "mOnHover": "base05",
}

_ANSI_NAMES = ("black", "red", "green", "yellow", "blue", "magenta", "cyan", "white")


def _noctalia_variant(s: Scheme) -> dict:
    a = s.ansi16()
    v: dict[str, object] = {role: s.hex(slot) for role, slot in NOCTALIA_ROLES.items()}
    v["terminal"] = {
        "background": s.hex("base00"),
        "foreground": s.hex("base05"),
        "cursor": s.hex("base0B"),
        "cursorText": s.hex("base00"),
        "selectionBg": s.hex("base02"),
        "selectionFg": s.hex("base05"),
        "normal": {name: a[i] for i, name in enumerate(_ANSI_NAMES)},
        "bright": {name: a[i + 8] for i, name in enumerate(_ANSI_NAMES)},
    }
    return v


def render_noctalia(s: Scheme) -> tuple[str, str]:
    """Render a Noctalia v5 palette (single file, both variants)."""
    doc = {
        "dark": _noctalia_variant(_scheme("dark")),
        "light": _noctalia_variant(_scheme("light")),
    }
    return "themes/noctalia/Wana.json", json.dumps(doc, indent=2) + "\n"


# nvim role -> base24 slot
NVIM_ROLES = {
    "bg": "base00",
    "bg_dim": "base10",
    "bg_alt": "base01",
    "surface": "base01",
    "sel": "base02",
    "overlay": "base02",
    "muted": "base03",
    "fg_dim": "base04",
    "fg": "base05",
    "fg_bright": "base07",
    "red": "base08",
    "orange": "base09",
    "yellow": "base0A",
    "green": "base0B",
    "cyan": "base0C",
    "blue": "base0D",
    "magenta": "base0E",
    "brown": "base0F",
    "br_red": "base12",
    "br_yellow": "base13",
    "br_green": "base14",
    "br_cyan": "base15",
    "br_blue": "base16",
    "br_magenta": "base17",
}


def _lua_palette(s: Scheme) -> str:
    lines = []
    for role, slot in NVIM_ROLES.items():
        lines.append(f'    {role} = "{s.hex(slot)}",')
    return "\n".join(lines)


def render_nvim_palette(s: Scheme) -> tuple[str, str]:
    dark, light = _scheme("dark"), _scheme("light")
    out = (
        "-- GENERATED by tools/gen.py from schemes/ — do not edit.\n"
        "return {\n"
        "  dark = {\n" + _lua_palette(dark) + "\n  },\n"
        "  light = {\n" + _lua_palette(light) + "\n  },\n"
        "}\n"
    )
    return "themes/nvim/lua/wana/palette.lua", out


# Wana web roles, in the order the site playground presents them.
ROLES = [
    "bg",
    "surface",
    "overlay",
    "muted",
    "text",
    "accent",
    "success",
    "warning",
    "error",
    "info",
]

# Matches tokens/base.css --space-* (see the spacing table in README.md).
SPACE = {
    "2xs": "0.25rem",
    "xs": "0.5rem",
    "s": "0.75rem",
    "m": "1rem",
    "l": "1.5rem",
    "xl": "2.5rem",
    "2xl": "4rem",
}


def _role_colors() -> dict[str, dict[str, str]]:
    """Return {"light": {...}, "dark": {...}} of the 10 roles in hex.

    tools/proposals.json D-light/D-dark is the ratified role source;
    test_drift.py keeps it in parity with schemes/*.yaml and tokens/base.css.
    success comes from there too — it is not a base24 slot.
    """
    with open(os.path.join(ROOT, "tools", "proposals.json")) as f:
        proposals = json.load(f)
    return {"light": proposals["D-light"], "dark": proposals["D-dark"]}


def render_figma() -> tuple[str, str]:
    """Tokens Studio JSON: a color set per variant plus a shared global set."""
    roles = _role_colors()

    def color_set(pal: dict) -> dict:
        return {"color": {r: {"value": pal[r], "type": "color"} for r in ROLES}}

    doc = {
        "light": color_set(roles["light"]),
        "dark": color_set(roles["dark"]),
        "global": {
            "spacing": {k: {"value": v, "type": "spacing"} for k, v in SPACE.items()},
            "radius": {"value": "0.25rem", "type": "borderRadius"},
        },
        "$themes": [],
        "$metadata": {"tokenSetOrder": ["global", "light", "dark"]},
    }
    return "themes/figma/wana.figma.json", json.dumps(doc, indent=2) + "\n"


def render_dtcg() -> tuple[str, str]:
    """W3C DTCG JSON: a color group per variant plus space/radius dimensions."""
    roles = _role_colors()

    def color_group(pal: dict) -> dict:
        return {r: {"$type": "color", "$value": pal[r]} for r in ROLES}

    doc = {
        "$schema": "https://design-tokens.github.io/community-group/format/",
        "color": {
            "$type": "color",
            "light": color_group(roles["light"]),
            "dark": color_group(roles["dark"]),
        },
        "space": {
            k: {"$type": "dimension", "$value": v} for k, v in SPACE.items()
        },
        "radius": {"$type": "dimension", "$value": "0.25rem"},
    }
    return "themes/dtcg/wana.tokens.json", json.dumps(doc, indent=2) + "\n"


RENDERERS = [
    render_kitty,
    render_alacritty,
    render_tty,
    render_pywal,
    render_fzf,
    render_bat,
    render_yazi_tmtheme,
    render_yazi_flavor,
    render_starship,
    render_delta,
    render_fish,
    render_eza,
    render_zathura,
    render_btop,
    render_lazygit,
    render_opencode,
    render_tmux,
    render_herdr,
    render_penpot,
    render_noctalia,
    render_nvim_palette,
]

# Renderers that emit one file covering both variants, so they take no Scheme.
COMBINED_RENDERERS = [
    render_figma,
    render_dtcg,
]


def build() -> dict:
    """Return {relative_path: content} for every target/flavor."""
    files = {}
    for variant, fname in SCHEMES.items():
        s = load(os.path.join(ROOT, "schemes", fname))
        for render in RENDERERS:
            rel, content = render(s)
            files[rel] = content
    for render in COMBINED_RENDERERS:
        rel, content = render()
        files[rel] = content
    return files


def main(argv: list[str]) -> int:
    check = "--check" in argv
    files = build()
    stale = []
    for rel, content in files.items():
        path = os.path.join(ROOT, rel)
        if os.path.exists(path):
            with open(path) as f:
                existing = f.read()
        else:
            existing = None
        if check:
            if existing != content:
                stale.append(rel)
        else:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w") as f:
                f.write(content)
            print(f"wrote {rel}")
    if check and stale:
        print("STALE (run tools/gen.py):")
        for rel in stale:
            print(f"  {rel}")
        return 1
    if check:
        print(f"OK: {len(files)} themes up to date")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
