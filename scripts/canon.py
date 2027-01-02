#!/usr/bin/env python3
"""Load canonical Wana OKLCH palettes and foundations from canon/.

Everything in tokens/ and themes/ derives from:
  - canon/palette-light.json
  - canon/palette-dark.json
  - canon/foundations.json

No PyYAML or intermediate schemes/*.yaml is needed: base24 slots (base00..base17)
are derived identically to `themr export --target base24`.
"""

from __future__ import annotations

from dataclasses import dataclass, field
import json
import os

from color import oklch_to_rgb, rgb_to_hex

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CANON_DIR = os.path.join(ROOT, "canon")
VARIANTS = ("light", "dark")

SLOTS = [f"base{n:02X}" for n in range(24)]

# base24 -> 16-colour terminal mapping (index = ANSI colour number).
# color0 uses base01 (surface) so dim black lifts off the background.
ANSI16_SLOTS = [
    "base01",
    "base08",
    "base0B",
    "base0A",
    "base0D",
    "base0E",
    "base0C",
    "base05",
    "base03",
    "base12",
    "base14",
    "base13",
    "base16",
    "base17",
    "base15",
    "base07",
]

# Web CSS custom property order -> key in canonical palette JSON.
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

HUES = ("red", "orange", "yellow", "green", "cyan", "blue", "purple", "magenta", "brown")
NEUTRALS = ("bg", "bgDim", "surface", "overlay", "border")
TEXT_ROLES = ("text", "muted", "faint")
SEMANTIC_ROLES = ("accent", "success", "warning", "error", "info")

# Role -> base24 slot used by port templates.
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
EXTRAS = ("border", "purple")


def canon_dir() -> str:
    return os.environ.get("WANA_CANON_DIR") or CANON_DIR


def lch_to_hex(lch: tuple[float, float, float]) -> str:
    return rgb_to_hex(oklch_to_rgb(*lch))


def lch_to_css(lch: tuple[float, float, float]) -> str:
    L, C, H = lch
    return f"{L * 100:.1f}% {C:.3f} {H:g}"


def _shift_l(lch: tuple[float, float, float], dl: float) -> str:
    L, C, H = lch
    return lch_to_hex((max(0.0, min(1.0, L + dl)), C, H)).lstrip("#")


@dataclass
class Scheme:
    name: str
    variant: str  # "light" | "dark"
    palette: dict[str, str]  # base00..base17 -> 6-digit hex WITHOUT '#'
    oklch: dict[str, tuple[float, float, float]]  # raw + semantic role -> (L, C, H)
    semantic: dict[str, str]  # semantic role -> hue name
    syntax: dict[str, str]  # syntax role -> hue/text name
    slot_map: dict[str, str]
    extras: dict[str, str] = field(default_factory=dict)  # name -> '#rrggbb'

    def hex(self, slot: str) -> str:
        return "#" + self.palette[slot].lstrip("#").lower()

    def role_hex(self, key: str) -> str:
        return lch_to_hex(self.oklch[key])

    def ansi16(self) -> list[str]:
        return [self.hex(s) for s in ANSI16_SLOTS]

    def validate(self) -> "Scheme":
        for slot in SLOTS:
            v = self.palette.get(slot)
            if v is None:
                raise ValueError(f"{self.name}: missing slot {slot}")
            digits = v.lstrip("#")
            if len(digits) != 6 or any(c not in "0123456789abcdefABCDEF" for c in digits):
                raise ValueError(f"{self.name}: {slot} not 6-digit hex: {v!r}")
        return self


def load_palette(variant: str, directory: str | None = None) -> Scheme:
    if variant not in VARIANTS:
        raise ValueError(f"unknown variant {variant!r}; expected 'light' or 'dark'")
    base = directory or canon_dir()
    with open(os.path.join(base, f"palette-{variant}.json"), encoding="utf-8") as f:
        doc = json.load(f)

    raw_entries = {**doc["neutral"], **doc["text"], **doc["hues"]}
    oklch = {k: (v["l"], v["c"], v["h"]) for k, v in raw_entries.items()}
    for role, hue in doc["semantic"].items():
        oklch[role] = oklch[hue]

    # Map canonical roles into base24 slots via slot_map (bg_dim -> bgDim).
    key_alias = {"bg_dim": "bgDim"}
    slots: dict[str, str] = {}
    for role_key, slot in doc["slot_map"].items():
        src = key_alias.get(role_key, role_key)
        slots[slot] = lch_to_hex(oklch[src]).lstrip("#")

    sign = 1.0 if variant == "dark" else -1.0
    slots["base06"] = _shift_l(oklch["text"], 0.04 * sign)
    slots["base07"] = _shift_l(oklch["text"], 0.08 * sign)
    for slot, hue in (
        ("base12", "red"),
        ("base13", "yellow"),
        ("base14", "green"),
        ("base15", "cyan"),
        ("base16", "blue"),
        ("base17", "magenta"),
    ):
        slots[slot] = _shift_l(oklch[hue], 0.06 * sign)

    for slot, hexv in doc.get("passthrough", {}).items():
        slots[slot] = hexv.lstrip("#").lower()

    extras = {name: lch_to_hex(oklch[name]) for name in EXTRAS}

    return Scheme(
        name=doc["name"],
        variant=variant,
        palette=slots,
        oklch=oklch,
        semantic=dict(doc["semantic"]),
        syntax=dict(doc["syntax"]),
        slot_map=dict(doc["slot_map"]),
        extras=extras,
    ).validate()


def load_foundations(directory: str | None = None) -> dict:
    base = directory or canon_dir()
    with open(os.path.join(base, "foundations.json"), encoding="utf-8") as f:
        return json.load(f)


def broadcast_hex(foundations: dict) -> str:
    b = foundations["brand"]["broadcast"]
    return lch_to_hex((b["l"], b["c"], b["h"]))
