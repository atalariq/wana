#!/usr/bin/env python3
"""Generate app themes from schemes/*.yaml into themes/.

    python3 tools/gen.py          # regenerate all themes
    python3 tools/gen.py --check  # exit 1 if any committed theme is stale

Most apps are plain templates: add tools/ports/<app>/<file> and it is picked up,
see tools/ports.py. Websites are tools/stylebot/<site>.css, see tools/stylebot.py.
Write a render_<x>() here only when a target needs logic.
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ports  # noqa: E402
import stylebot  # noqa: E402
from scheme import Scheme, load  # noqa: E402

ROOT = os.path.join(os.path.dirname(__file__), "..")
SCHEMES = {"dark": "wana-dark.yaml", "light": "wana-light.yaml"}


def _scheme(variant: str) -> Scheme:
    return load(os.path.join(ROOT, "schemes", SCHEMES[variant]))


def render_penpot() -> tuple[str, str]:
    """Render a Penpot-native DTCG token JSON file.

    Non-color tokens mirror tokens/base.css. Color tokens come from the scheme.

    Note: Global.shadow uses light-mode text/accent colors. Penpot's shared
    Global set cannot resolve theme-aware aliases, so dark-mode shadows would
    need to move into Color/Dark.
    """
    light = _scheme("light")
    dark = _scheme("dark")

    def color_group(scheme: Scheme) -> dict:
        roles = {
            "bg": "base00",
            "bg-dim": "base10",
            "surface": "base01",
            "overlay": "base02",
            "faint": "base04",
            "muted": "base03",
            "text": "base05",
            "accent": "base09",
            "success": "base0B",
            "warning": "base0A",
            "error": "base08",
            "info": "base0D",
        }
        group = {role: scheme.hex(slot) for role, slot in roles.items()}
        # base24 has no slot for border, so it comes from the role source.
        group["border"] = scheme.extras["border"]
        return {
            role: {"$value": group[role], "$type": "color", "$description": ""}
            for role in ROLES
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
    light_accent = light.hex("base09")
    light_bg = light.hex("base00")

    light_colors = color_group(light)
    dark_colors = color_group(dark)

    doc = {
        "Global": {
            "font": {
                "sans": {
                    "$type": "fontFamily",
                    "$description": "",
                    "$value": 'Inter, ui-sans-serif, system-ui, -apple-system, "Segoe UI", sans-serif',
                },
                "serif": {
                    "$type": "fontFamily",
                    "$description": "",
                    "$value": 'Georgia, "Iowan Old Style", "Palatino Linotype", serif',
                },
                "mono": {
                    "$type": "fontFamily",
                    "$description": "",
                    "$value": '"Fira Code", ui-monospace, "SFMono-Regular", Menlo, Consolas, monospace',
                },
            },
            "fontSize": {
                "step--1": {
                    "$type": "fontSize",
                    "$description": "",
                    "$value": "0.8rem",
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
                    "$value": "1.563rem",
                },
                "step-3": {
                    "$type": "fontSize",
                    "$description": "",
                    "$value": "1.953rem",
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
                            "color": ring_color,
                            "offsetX": "0px",
                            "offsetY": "0px",
                            "blur": "0px",
                            "spread": spread,
                        }
                        for ring_color, spread in (
                            (light_bg, "2px"),
                            (light_accent, "4px"),
                        )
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


# nvim role -> base24 slot
NVIM_ROLES = {
    "bg": "base00",
    "bg_dim": "base10",
    "bg_alt": "base01",
    "surface": "base01",
    "sel": "base02",
    "overlay": "base02",
    "muted": "base03",
    "faint": "base04",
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


def render_nvim_palette() -> tuple[str, str]:
    dark, light = _scheme("dark"), _scheme("light")
    out = (
        "-- GENERATED by tools/gen.py from schemes/ — do not edit.\n"
        "return {\n"
        "  dark = {\n" + _lua_palette(dark) + "\n  },\n"
        "  light = {\n" + _lua_palette(light) + "\n  },\n"
        "}\n"
    )
    return "themes/nvim/lua/wana/palette.lua", out


# Wana web roles, in the order tokens/base.css declares them.
ROLES = [
    "bg",
    "bg-dim",
    "surface",
    "overlay",
    "border",
    "faint",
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
    """Return {"light": {...}, "dark": {...}} of the web roles in hex.

    tools/proposals.json D-light/D-dark is the ratified role source;
    tools/sync_palette.py writes it and test_drift.py keeps it in parity with
    schemes/*.yaml and tokens/base.css.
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


def render_gtk_css() -> tuple[str, str]:
    """Both modes in one file, built from the per-variant GTK template."""
    schemes = {variant: _scheme(variant) for variant in SCHEMES}
    with open(os.path.join(ports.PORTS, "gtk", "wana-@variant@.css")) as f:
        template = f.read()
    light, dark = (ports.render(template, schemes, v) for v in ("light", "dark"))
    out = (
        "/* GENERATED by wana tools/gen.py — do not edit. */\n"
        "/* Needs GTK 4.20 or newer, for @media (prefers-color-scheme). */\n"
        + light
        + "@media (prefers-color-scheme: dark) {\n"
        + dark
        + "}\n"
    )
    return "themes/gtk/wana.css", out


# Targets built in code: token exports with their own schema, the nvim palette
# and the two-mode GTK file. Every other app is a template under tools/ports/.
RENDERERS = [
    render_penpot,
    render_nvim_palette,
    render_figma,
    render_dtcg,
    render_gtk_css,
]


def build() -> dict:
    """Return {relative_path: content} for every target."""
    schemes = {variant: _scheme(variant) for variant in SCHEMES}
    files = ports.build(schemes) | stylebot.build(schemes)
    for render in RENDERERS:
        rel, content = render()
        files[rel] = content
    return files


def orphans(files: dict) -> list[str]:
    """Generated files left behind by a renamed or removed target."""
    out = []
    for folder, _, names in os.walk(os.path.join(ROOT, "themes")):
        for name in names:
            path = os.path.join(folder, name)
            rel = os.path.relpath(path, ROOT)
            if rel in files or name.endswith((".png", ".md")):
                continue
            with open(path, encoding="utf-8") as f:
                if "GENERATED" in f.read(2000):
                    out.append(rel)
    return sorted(out)


def main(argv: list[str]) -> int:
    check = "--check" in argv
    files = build()
    stale = [f"{rel}  (no source any more: delete it)" for rel in orphans(files)]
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
