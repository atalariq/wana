#!/usr/bin/env python3
"""Print a Wana palette as truecolor blocks in the terminal.

    python3 scripts/swatch.py          # both variants
    python3 scripts/swatch.py dark     # one variant
"""

from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from canon import Scheme, load_palette

ROLES = [
    ("bg", "base00"),
    ("surface", "base01"),
    ("overlay", "base02"),
    ("muted", "base03"),
    ("fg", "base05"),
    ("bright", "base07"),
    ("red", "base08"),
    ("orange", "base09"),
    ("yellow", "base0A"),
    ("green", "base0B"),
    ("cyan", "base0C"),
    ("blue", "base0D"),
    ("magenta", "base0E"),
    ("brown", "base0F"),
]


def _rgb(hex_color: str) -> tuple[int, int, int]:
    h = hex_color.lstrip("#")
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def _block(hex_color: str, text: str, fg: str) -> str:
    br, bg, bb = _rgb(hex_color)
    fr, fg_, fb = _rgb(fg)
    return f"\033[48;2;{br};{bg};{bb}m\033[38;2;{fr};{fg_};{fb}m{text}\033[0m"


def show(s: Scheme) -> None:
    fg = s.hex("base05")
    bg = s.hex("base00")
    title = "  Wana " + s.variant.capitalize() + "  "
    print()
    print(_block(s.hex("base0B"), title.ljust(46), bg) + "\033[0m")
    for label, slot in ROLES:
        hexv = s.hex(slot)
        swatch = _block(hexv, "      ", hexv)
        sample = _block(bg, f" {label:<8}", hexv) + _block(bg, f" {hexv} ", fg)
        print(f"{swatch} {sample}\033[0m")
    ansi = s.ansi16()
    print("  " + "".join(_block(c, "  ", c) for c in ansi[:8]) + "\033[0m")
    print("  " + "".join(_block(c, "  ", c) for c in ansi[8:]) + "\033[0m")
    print()


def main(argv: list[str]) -> int:
    variants = argv or ["dark", "light"]
    for v in variants:
        if v not in ("dark", "light"):
            print(f"unknown variant: {v} (use dark|light)", file=sys.stderr)
            return 1
        show(load_palette(v))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
