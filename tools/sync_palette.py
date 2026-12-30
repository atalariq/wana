#!/usr/bin/env python3
"""Propagate the canonical OKLCH palette into every hand-kept copy in this repo.

The canon is palette/wana-{light,dark}.json, edited by the owner. Its
values used to be copied by hand into five files, and the oklch() declarations
in tokens/base.css drifted away from the hex comments beside them. This script
is now the only writer of those values:

    tokens/base.css        colour declarations in all four blocks
    tools/proposals.json   D-light / D-dark
    schemes/wana-*.yaml    base24 slots, including the derived brights
    site/index.html        PALETTE rows and the ANSI strip
    README.md              the colour table
    site/app.js            the "Wana" preset

    python3 tools/sync_palette.py           # write, then run tools/gen.py
    python3 tools/sync_palette.py --check   # exit 1 if any copy is stale

Set WANA_PALETTE_DIR to read the canon from another folder.
To do everything in one go, run tools/sync.py.
"""

from __future__ import annotations

import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from color import bright_variant, contrast, oklch_to_rgb, rgb_to_hex, wcag_grade
from scheme import ANSI16_SLOTS

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
VARIANTS = ("light", "dark")

# CSS custom property -> key in the canonical JSON. Semantic roles (accent,
# success, ...) are resolved through the JSON's own `semantic` map.
CSS_ROLES = {
    "bg": "bg",
    "bg-dim": "bgDim",
    "surface": "surface",
    "overlay": "overlay",
    "border": "border",
    "faint": "faint",
    "muted": "muted",
    "text": "text",
    "accent": "accent",
    "success": "success",
    "warning": "warning",
    "error": "error",
    "info": "info",
}
FOREGROUNDS = {
    "faint", "muted", "text", "accent", "success", "warning", "error", "info",
}

SLOTS = {
    "base00": "bg",
    "base01": "surface",
    "base02": "overlay",
    "base03": "muted",
    "base04": "faint",
    "base05": "text",
    "base06": "text",
    "base08": "red",
    "base09": "orange",
    "base0A": "yellow",
    "base0B": "green",
    "base0C": "cyan",
    "base0D": "blue",
    "base0E": "magenta",
    "base0F": "brown",
    "base10": "bgDim",
}
BRIGHTS = {
    "base12": "red",
    "base13": "yellow",
    "base14": "green",
    "base15": "cyan",
    "base16": "blue",
    "base17": "magenta",
}
EXTRAS = ("border", "purple")


def palette_dir() -> str:
    return os.environ.get("WANA_PALETTE_DIR") or os.path.join(ROOT, "palette")


def load_canon(variant: str) -> dict[str, tuple[float, float, float]]:
    with open(os.path.join(palette_dir(), f"wana-{variant}.json")) as f:
        doc = json.load(f)
    raw = {**doc["neutral"], **doc["text"], **doc["hues"]}
    colors = {k: (v["l"], v["c"], v["h"]) for k, v in raw.items()}
    for role, hue in doc["semantic"].items():
        colors[role] = colors[hue]
    return colors


def to_hex(lch: tuple[float, float, float]) -> str:
    return rgb_to_hex(oklch_to_rgb(*lch))


def to_css(lch: tuple[float, float, float]) -> str:
    L, C, H = lch
    return f"{L * 100:.1f}% {C:.3f} {H:g}"


def css_lines(canon: dict, indent: str, comments: bool) -> str:
    bg, surface = to_hex(canon["bg"]), to_hex(canon["surface"])
    lines = []
    for prop, key in CSS_ROLES.items():
        line = f"{indent}--{prop}: oklch({to_css(canon[key])});"
        if comments:
            hexv = to_hex(canon[key])
            note = ""
            if prop in FOREGROUNDS:
                on_bg, on_sf = contrast(hexv, bg), contrast(hexv, surface)
                note = (
                    f"  — {on_bg:.2f} {wcag_grade(on_bg)} on bg,"
                    f" {on_sf:.2f} on surface"
                )
            line += f" /* {hexv}{note} */"
        lines.append(line)
    return "\n".join(lines) + "\n"


# (block opener, variant, indent, carries comments)
CSS_BLOCKS = (
    (r":root \{\n", "light", "  ", True),
    (r':root:not\(\[data-theme="light"\]\) \{\n', "dark", "    ", True),
    (r'\n\[data-theme="dark"\] \{\n', "dark", "  ", False),
    (r'\n\[data-theme="light"\] \{\n', "light", "  ", False),
)
COLOR_LINE = r"[ ]*--[\w-]+: oklch\([^)]*\);[^\n]*\n"


def sync_css(text: str, canon: dict) -> str:
    for opener, variant, indent, comments in CSS_BLOCKS:
        # Keep an optional heading comment, replace the run of colour lines.
        pattern = rf"({opener}(?:[ ]*/\*[^\n]*\*/\n)?)(?:{COLOR_LINE})+"
        block = css_lines(canon[variant], indent, comments)
        text, n = re.subn(pattern, lambda m: m[1] + block, text, count=1)
        if n != 1:
            raise ValueError(f"tokens/base.css: no colour block after {opener!r}")
    return text


def sync_proposals(text: str, canon: dict) -> str:
    doc = json.loads(text)
    for variant in VARIANTS:
        target = doc[f"D-{variant}"]
        for prop, key in CSS_ROLES.items():
            target[prop] = to_hex(canon[variant][key])
    return json.dumps(doc, indent=2) + "\n"


def scheme_slots(canon: dict, variant: str) -> dict[str, str]:
    colors = canon[variant]
    slots = {slot: to_hex(colors[key]) for slot, key in SLOTS.items()}
    for slot, key in BRIGHTS.items():
        slots[slot] = bright_variant(to_hex(colors[key]), variant == "dark")
    return slots


def sync_scheme(text: str, canon: dict, variant: str) -> str:
    colors = canon[variant]
    slots = scheme_slots(canon, variant)
    slots.update({name: to_hex(colors[name]) for name in EXTRAS})
    for slot, hexv in slots.items():
        text, n = re.subn(
            rf'(\n  {slot}: ")[0-9a-f]{{6}}"', rf'\g<1>{hexv.lstrip("#")}"', text
        )
        if n != 1:
            raise ValueError(f"wana-{variant}.yaml: slot {slot} matched {n} times")
    return text


def sync_showcase(text: str, canon: dict) -> str:
    def row(m: re.Match) -> str:
        light, dark = canon["light"][CSS_ROLES[m[2]]], canon["dark"][CSS_ROLES[m[2]]]
        return (
            f'{m[1]}["{m[2]}", "{to_hex(light)}", "{to_css(light)}", '
            f'"{to_hex(dark)}", "{to_css(dark)}", {m[3]}],'
        )

    pattern = r'( {8})\["([\w-]+)", "#[0-9a-f]{6}", "[^"]*", "#[0-9a-f]{6}", "[^"]*", ("[^"]*")\],'
    text, n = re.subn(pattern, row, text)
    if n < 10:
        raise ValueError(f"site/index.html: only {n} PALETTE rows matched")
    slots = scheme_slots(canon, "dark")

    def ansi(m: re.Match) -> str:
        # base07 is not in the canon; the scheme and this strip keep their own.
        old = re.findall(r"#[0-9a-f]{6}", m[2])
        new = (slots.get(s, o) for s, o in zip(ANSI16_SLOTS, old, strict=True))
        return m[1] + "".join(f'        "{c}",\n' for c in new) + m[3]

    text, n = re.subn(r"(const ANSI = \[\n)([^\]]*?)( {6}\];)", ansi, text)
    if n != 1:
        raise ValueError(f"site/index.html: ANSI matched {n} times")
    return text


def sync_readme(text: str, canon: dict) -> str:
    def row(m: re.Match) -> str:
        light, dark = (to_hex(canon[v][CSS_ROLES[m[2]]]) for v in ("light", "dark"))
        return f"{m[1]}`{light}` | `{dark}` |"

    text, n = re.subn(
        r"(\| `--([\w-]+)` +\| )`#[0-9a-f]{6}` \| `#[0-9a-f]{6}` \|", row, text
    )
    if n != len(CSS_ROLES):
        raise ValueError(f"README.md: {n} colour rows, expected {len(CSS_ROLES)}")
    return text


def sync_playground(text: str, canon: dict) -> str:
    start = text.index('name: "Wana"')
    head, tail = text[:start], text[start:]
    for variant in VARIANTS:

        def block(m: re.Match) -> str:
            return re.sub(
                r'(\w+): "#[0-9a-f]{6}"',
                lambda r: f'{r[1]}: "{to_hex(canon[variant][CSS_ROLES[r[1]]])}"',
                m[0],
            )

        tail, n = re.subn(rf"{variant}: \{{[^}}]*\}}", block, tail, count=1)
        if n != 1:
            raise ValueError(f"site/app.js: no {variant} block in the Wana preset")
    return head + tail


def build() -> dict[str, tuple[str, str]]:
    """Return {relative_path: (current, expected)}."""
    canon = {v: load_canon(v) for v in VARIANTS}
    jobs = {
        "tokens/base.css": lambda t: sync_css(t, canon),
        "tools/proposals.json": lambda t: sync_proposals(t, canon),
        "schemes/wana-light.yaml": lambda t: sync_scheme(t, canon, "light"),
        "schemes/wana-dark.yaml": lambda t: sync_scheme(t, canon, "dark"),
        "README.md": lambda t: sync_readme(t, canon),
        "site/index.html": lambda t: sync_showcase(t, canon),
        "site/app.js": lambda t: sync_playground(t, canon),
    }
    out = {}
    for rel, job in jobs.items():
        with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
            current = f.read()
        out[rel] = (current, job(current))
    return out


def main(argv: list[str]) -> int:
    stale = {rel: new for rel, (old, new) in build().items() if old != new}
    if "--check" in argv:
        for rel in stale:
            print(f"STALE {rel}")
        if stale:
            print("run: python3 tools/sync_palette.py && python3 tools/gen.py")
            return 1
        print("OK: every copy matches the canonical palette")
        return 0
    for rel, new in stale.items():
        with open(os.path.join(ROOT, rel), "w", encoding="utf-8") as f:
            f.write(new)
        print(f"wrote {rel}")
    if not stale:
        print("nothing to do")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
