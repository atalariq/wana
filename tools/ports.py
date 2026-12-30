#!/usr/bin/env python3
"""Render tools/ports/<app>/<file> into themes/<app>/<file>.

Dropping a file in tools/ports/ is all it takes to add an app: no Python, no
registration. A file whose name contains `@variant@` is rendered twice, once per
variant; any other file is rendered once and names its variant explicitly.

The templates listed in ANSI_PORTS get a third variant, `ansi`, that names the
terminal's own colours instead of hex, so it follows the terminal's light and
dark mode. There only `@role@` works (`:bare` is ignored), `@variant@` is the
word from ANSI_PORTS, `@Variant@` is ANSI and `@label@` is terminal colours.

    @accent@            #f29e5b                 role or hue
    @accent:bare@       f29e5b                  no leading '#'
    @accent:0x@         0xf29e5b
    @accent:rgb@        242, 158, 91
    @accent:unit@       space-separated RGB components from 0 to 1
    @accent:r@          one such component (:r, :g or :b)
    @accent/20@         rgba(242, 158, 91, 0.2)
    @bg+error/18@       18% error mixed into bg, as an opaque hex
    @light.accent@      a fixed variant, for files that carry both
    @other.accent@      the opposite variant
    @ansi0@ .. @ansi15@ terminal colours
    @variant@ @Variant@ @label@   dark, Dark, Dune Dark

Roles are listed in ROLE_SLOTS and EXTRAS. An unknown name is an error, so a
typo cannot ship. Literal text such as `@media` or `@define-color` is safe: only
`@name@` is a placeholder.
"""

from __future__ import annotations

import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import color
from scheme import Scheme

PORTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ports")
LABELS = {"dark": "Dune Dark", "light": "Sietch Light"}
OTHER = {"dark": "light", "light": "dark"}

ROLE_SLOTS = {
    "bg": "base00",
    "bg-dim": "base10",
    "bg-darker": "base11",
    "surface": "base01",
    "overlay": "base02",
    "faint": "base04",
    "muted": "base03",
    "text": "base05",
    "text-strong": "base07",
    "accent": "base09",
    "success": "base0B",
    "warning": "base0A",
    "error": "base08",
    "info": "base0D",
    "red": "base08",
    "orange": "base09",
    "yellow": "base0A",
    "green": "base0B",
    "cyan": "base0C",
    "blue": "base0D",
    "magenta": "base0E",
    "brown": "base0F",
    "br-red": "base12",
    "br-yellow": "base13",
    "br-green": "base14",
    "br-cyan": "base15",
    "br-blue": "base16",
    "br-magenta": "base17",
}
# Wana colours that base24 has no slot for; see `extras` in schemes/*.yaml.
EXTRAS = ("border", "purple")

# Role -> terminal colour number; None is the terminal's default colour.
ANSI_SLOTS = {
    "text": None, "text-strong": 15, "muted": 8, "faint": 8, "border": 8,
    "surface": 0, "overlay": 0, "bg-dim": 0, "bg-darker": 0,
    "accent": 11, "orange": 11, "purple": 13, "brown": 3,
    "red": 1, "green": 2, "yellow": 3, "blue": 4, "magenta": 5, "cyan": 6,
    "error": 1, "success": 2, "warning": 3, "info": 4,
    "br-red": 9, "br-green": 10, "br-yellow": 11, "br-blue": 12,
    "br-magenta": 13, "br-cyan": 14,
}

# template -> (colour names: default, then 0-15; slot for @bg@; word for @variant@)
ANSI_PORTS = {
    "bat/wana-@variant@.tmTheme": (
        ["#00000001", *(f"#{i:02x}000000" for i in range(16))], None, "ansi",
    ),
    "eza/wana-@variant@.yml": (
        "Default Black Red Green Yellow Blue Magenta Cyan White DarkGray LightRed "
        "LightGreen LightYellow LightBlue LightMagenta LightCyan LightGray".split(),
        0, "ansi",
    ),
    "fish/wana-@variant@.theme": (
        "normal black red green yellow blue magenta cyan white brblack brred "
        "brgreen bryellow brblue brmagenta brcyan brwhite".split(),
        None, "ansi",
    ),
    "fzf/wana-@variant@.opts": (
        [str(i) for i in range(-1, 16)], None, "16",
    ),
    # lazygit has no names for the bright colours.
    "lazygit/wana-@variant@.yml": (
        "default black red green yellow blue magenta cyan white default red "
        "green yellow blue magenta cyan white".split(),
        0, "ansi",
    ),
    "starship/wana-@variant@.toml": (
        "white black red green yellow blue purple cyan white bright-black "
        "bright-red bright-green bright-yellow bright-blue bright-purple "
        "bright-cyan bright-white".split(),
        0, "ansi",
    ),
    "yazi/wana-@variant@.yazi/flavor.toml": (
        "reset black red green yellow blue magenta cyan gray darkgray lightred "
        "lightgreen lightyellow lightblue lightmagenta lightcyan white".split(),
        0, "ansi",
    ),
}

TOKEN = re.compile(
    r"@(?:(light|dark|other)\.)?([a-z][a-z0-9-]*)"
    r"(?:\+([a-z][a-z0-9-]*))?(?:/(\d+))?(?::(bare|0x|rgb|unit|[rgb]))?@"
)


def roles(s: Scheme) -> dict[str, str]:
    out = {role: s.hex(slot) for role, slot in ROLE_SLOTS.items()}
    out.update({name: s.extras[name] for name in EXTRAS})
    out.update({f"ansi{i}": c for i, c in enumerate(s.ansi16())})
    return out


def mix(a: str, b: str, t: float) -> str:
    """Blend fraction t of hex b into hex a."""
    pairs = zip(color.hex_to_rgb(a), color.hex_to_rgb(b), strict=True)
    return color.rgb_to_hex(tuple(x * (1 - t) + y * t for x, y in pairs))


def render(text: str, schemes: dict[str, Scheme], variant: str | None) -> str:
    tables = {v: roles(s) for v, s in schemes.items()}

    def sub(m: re.Match) -> str:
        side, name, over, pct, fmt = m.groups()
        if name == "variant" and not (over or pct or fmt):
            side = {None: variant, "other": variant and OTHER[variant]}.get(side, side)
            if side is None:
                raise ValueError(f"{m[0]}: this file has no single variant")
            return side
        if side == "other":
            side = variant and OTHER[variant]
        side = side or variant
        if side is None:
            raise ValueError(f"{m[0]}: name a variant, e.g. @light.{name}@")
        table = tables[side]
        for key in filter(None, (name, over)):
            if key not in table:
                raise ValueError(f"{m[0]}: unknown role {key!r}")
        hexv = table[name]
        if over:
            hexv = mix(hexv, table[over], int(pct) / 100)
        elif pct:
            r, g, b = (round(c * 255) for c in color.hex_to_rgb(hexv))
            return f"rgba({r}, {g}, {b}, {int(pct) / 100:g})"
        if fmt == "bare":
            return hexv[1:]
        if fmt == "0x":
            return "0x" + hexv[1:]
        if fmt == "rgb":
            return ", ".join(str(round(c * 255)) for c in color.hex_to_rgb(hexv))
        if fmt in ("unit", "r", "g", "b"):
            channels = [f"{c:.8f}" for c in color.hex_to_rgb(hexv)]
            return " ".join(channels) if fmt == "unit" else channels["rgb".index(fmt)]
        return hexv

    if variant:
        text = text.replace("@Variant@", variant.capitalize())
        text = text.replace("@label@", LABELS[variant])
    out = TOKEN.sub(sub, text)
    if left := re.search(r"@(?:Variant|label)@", out):
        raise ValueError(f"{left[0]}: this file has no single variant")
    return out


def render_ansi(text: str, names: list[str], bg: int | None, word: str) -> str:
    slots = ANSI_SLOTS | {"bg": bg}

    def sub(m: re.Match) -> str:
        side, name, over, pct, fmt = m.groups()
        if side or over or pct or fmt not in (None, "bare"):
            raise ValueError(f"{m[0]}: not available in terminal colours")
        if name not in slots:
            raise ValueError(f"{m[0]}: unknown role {name!r}")
        slot = slots[name]
        return names[0 if slot is None else slot + 1]

    text = text.replace("@variant@", word).replace("@Variant@", "ANSI")
    return TOKEN.sub(sub, text.replace("@label@", "terminal colours"))


def build(schemes: dict[str, Scheme], root: str = PORTS) -> dict[str, str]:
    """Return {"themes/<app>/<file>": content}."""
    files = {}
    for folder, dirs, names in sorted(os.walk(root)):
        dirs.sort()
        for name in sorted(names):
            path = os.path.join(folder, name)
            rel = os.path.relpath(path, root)
            with open(path, encoding="utf-8") as f:
                text = f.read()
            for variant in ("dark", "light") if "@variant@" in rel else (None,):
                target = rel.replace("@variant@", variant or "")
                try:
                    files[f"themes/{target}"] = render(text, schemes, variant)
                except ValueError as err:
                    raise ValueError(f"tools/ports/{rel}: {err}") from err
            if rel in ANSI_PORTS:
                target = rel.replace("@variant@", "ansi")
                try:
                    files[f"themes/{target}"] = render_ansi(text, *ANSI_PORTS[rel])
                except ValueError as err:
                    raise ValueError(f"tools/ports/{rel}: {err}") from err
    return files
