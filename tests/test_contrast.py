#!/usr/bin/env python3
"""Readability contract, checked on the canonical palette and generated app themes."""

import json
import math
import os
import re
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

import canon
import gen
import ports
from color import contrast, hex_to_rgb, rgb_to_oklch

VARIANTS = canon.VARIANTS
HUES = canon.HUES
HEX = r"#[0-9a-f]{6}"
ROLES = {v: ports.roles(canon.load_palette(v)) for v in VARIANTS}
FILES = {
    r: t
    for r, t in gen.build().items()
    if r.startswith("themes/") and "-ansi" not in r and r != "themes/gtk/wana.css"
}

# Dichromat simulation on linear RGB: Machado et al. 2009, severity 1.0.
CVD = {
    "deuteranopia": (
        (0.367322, 0.860646, -0.227968),
        (0.280085, 0.672501, 0.047413),
        (-0.011820, 0.042940, 0.968881),
    ),
    "protanopia": (
        (0.152286, 1.052583, -0.204868),
        (0.114503, 0.786281, 0.099216),
        (-0.003882, -0.048116, 1.051998),
    ),
}


def simulate(hexv: str, kind: str) -> tuple[float, ...]:
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in hex_to_rgb(hexv)]
    out = (min(1, max(0, sum(a * b for a, b in zip(row, lin)))) for row in CVD[kind])
    return tuple(12.92 * c if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055 for c in out)


def distance(a: tuple, b: tuple) -> float:
    def lab(rgb):
        L, C, H = rgb_to_oklch(rgb)
        return L / 100, C * math.cos(math.radians(H)), C * math.sin(math.radians(H))

    return math.dist(lab(a), lab(b))


class TestPalette(unittest.TestCase):
    def check(self, names, grounds, minimum):
        for v in VARIANTS:
            for name in names:
                for ground in grounds:
                    ratio = contrast(ROLES[v][name], ROLES[v][ground])
                    with self.subTest(variant=v, fg=name, bg=ground):
                        self.assertGreaterEqual(ratio, minimum)

    def test_reading_text_is_aa_everywhere(self):
        self.check(("text", "text-strong", "muted"), ("bg", "bg-dim", "surface", "overlay"), 4.5)

    def test_hues_are_aa_on_page_and_cards(self):
        self.check(HUES, ("bg", "bg-dim", "surface"), 4.5)
        self.check(HUES, ("overlay",), 3)

    def test_faint_is_visible_as_a_line_or_icon(self):
        self.check(("faint",), ("bg", "bg-dim", "surface"), 3)

    def test_terminal_colours_are_aa(self):
        self.check([f"ansi{i}" for i in range(1, 16)], ("bg", "ansi0"), 4.5)

    def test_success_and_error_survive_colour_blindness(self):
        for v in VARIANTS:
            for kind in CVD:
                a, b = (simulate(ROLES[v][r], kind) for r in ("success", "error"))
                with self.subTest(variant=v, kind=kind):
                    self.assertGreaterEqual(distance(a, b), 0.025)


def variant_of(rel: str) -> str:
    return "light" if "light" in rel else "dark"


class TestApps(unittest.TestCase):
    def aa(self, rel, pairs, minimum=4.5):
        pairs = list(pairs)
        self.assertTrue(pairs, f"{rel}: no pair extracted")
        for fg, bg in pairs:
            with self.subTest(file=rel, fg=fg, bg=bg):
                self.assertGreaterEqual(contrast(fg, bg), minimum)

    def each(self, app):
        found = [(r, t) for r, t in FILES.items() if r.startswith(f"themes/{app}/")]
        self.assertTrue(found, app)
        for rel, text in found:
            yield rel, text, ROLES[variant_of(rel)]

    def test_single_ground_apps(self):
        for app, pattern in (
            ("eza", rf'foreground: "({HEX})" [^,b]'),
            ("bat", rf"<key>foreground</key>\s*<string>({HEX})</string>\s*(?!<key>background)<"),
            ("fish", r"^\w+ ([0-9a-f]{6})\b"),
        ):
            for rel, text, role in self.each(app):
                fgs = {"#" + h.lstrip("#") for h in re.findall(pattern, text, re.M)}
                self.aa(rel, ((fg, role["bg"]) for fg in fgs if fg != role["bg"]))

    def test_telegram(self):
        for rel, text, _ in self.each("telegram"):
            colors = dict(re.findall(rf"^(\w+): ({HEX});$", text, re.M))
            pairs = [("windowFgActive", "windowBgActive"), ("windowActiveTextFg", "windowBg")]
            for state in ("", "Over"):
                for fg in ("windowFg", "windowSubTextFg", "windowBoldFg"):
                    pairs.append((fg + state, "windowBg" + state))
                    pairs.append((fg + state, "windowBgRipple"))
                for fg in ("activeButtonFg", "activeButtonSecondaryFg"):
                    pairs.append((fg + state, "activeButtonBg" + state))
                    pairs.append((fg + state, "activeButtonBgRipple"))
            for side in ("In", "Out"):
                for state in ("", "Selected"):
                    bg = f"msg{side}Bg{state}"
                    for fg in (f"historyText{side}Fg", f"historyLink{side}Fg", f"msg{side}DateFg"):
                        pairs.append((fg + state, bg))
            for fg, bg in pairs:
                with self.subTest(file=rel, fg=fg, bg=bg):
                    self.assertGreaterEqual(contrast(colors[fg], colors[bg]), 4.5)

    def test_named_pairs(self):
        shapes = {
            "kitty": (rf"^(\w+)_foreground +({HEX})", r"^{0}_background +({1})"),
            "zathura": (
                rf'^set (default|statusbar|inputbar|completion\S*|index\S*|notification\S*)-fg "({HEX})"',
                r'^set {0}-bg "({1})"',
            ),
            "gtk": (rf"^@define-color (\w+)_fg_color ({HEX})", r"^@define-color {0}_bg_color ({1})"),
            "btop": (rf'^theme\[(selected|main)_fg\]="({HEX})"', r'^theme\[{0}_bg\]="({1})"'),
        }
        for app, (fg_re, bg_re) in shapes.items():
            for rel, text, _ in self.each(app):
                pairs = []
                for name, fg in re.findall(fg_re, text, re.M):
                    bg = re.search(bg_re.format(re.escape(name), HEX), text, re.M)
                    if bg:
                        pairs.append((fg, bg[1]))
                self.aa(rel, pairs)

    def test_delta(self):
        for rel, text, _ in self.each("delta"):
            styles = "\n".join(ln for ln in text.splitlines() if "-style" in ln)
            self.aa(rel, re.findall(rf'"({HEX})" "({HEX})"', styles))

    def test_noctalia(self):
        doc = json.loads(FILES["themes/noctalia/Wana.json"])
        for v in VARIANTS:
            t = doc[v]
            pairs = [(t[f"on_{r}"], t[r]) for r in ("primary", "secondary", "tertiary", "error", "surface", "hover")]
            pairs += [(t["on_surface_variant"], t[g]) for g in ("surface", "surface_container", "hover")]
            self.aa("noctalia/" + v, pairs)

    def test_opencode(self):
        doc = json.loads(FILES["themes/opencode/wana.json"])["theme"]
        for v in VARIANTS:
            t = {k: val[v] for k, val in doc.items()}
            grounds = [t["background"], t["backgroundPanel"], t["backgroundElement"]]
            fgs = [c for k, c in t.items() if not re.search(r"background|border|Bg$|Rule$", k)]
            self.aa("opencode/" + v, ((f, g) for f in fgs for g in grounds))
            for kind in ("Added", "Removed"):
                self.aa("opencode/" + v, [(t["text"], t[f"diff{kind}Bg"]), (t[f"diff{kind}"], t[f"diff{kind}Bg"])], 4)
            self.assertEqual(t["background"], ROLES[v]["bg"])

    def test_agents(self):
        for rel, text, role in self.each("claude-code"):
            o = json.loads(text)["overrides"]
            self.aa(
                rel,
                (
                    (o[k], role["bg"])
                    for k in (
                        "claude", "text", "inactive", "subtle", "suggestion",
                        "permission", "success", "error", "warning", "planMode", "bashBorder",
                    )
                ),
            )
            self.aa(
                rel,
                (
                    (o[f], o[b])
                    for f in ("text", "inactive")
                    for b in ("userMessageBackground", "userMessageBackgroundHover", "selectionBg")
                ),
            )
        for rel, text, role in self.each("pi"):
            doc = json.loads(text)
            col = {k: doc["vars"][c] for k, c in doc["colors"].items()}
            fgs = [c for k, c in col.items() if not re.search(r"Bg$|[bB]order|scrollbar|Hr$|thinking(Off|Min)", k)]
            self.aa(rel, ((f, role["bg"]) for f in fgs))
            self.aa(rel, [(col["userMessageText"], col["userMessageBg"]), (col["toolOutput"], col["toolErrorBg"])])

    def test_kvantum_pressed_and_selected_items(self):
        for rel, svg, role in self.each("kvantum"):
            if rel.endswith(".svg"):
                fills = re.findall(rf'id="(?:itemview|button|tbutton)-(?:toggled|pressed)" style="fill:({HEX})', svg)
                self.aa(rel, ((role["text"], f) for f in fills))

    def test_css_themes(self):
        for app in ("vencord", "zotero", "anki"):
            for rel, text, _ in self.each(app):
                strays = {h for h in re.findall(HEX, text) if not any(h in r.values() for r in ROLES.values())}
                mixes = {ports.mix(ROLES[v]["accent"], ROLES[v]["text-strong"], p) for v in VARIANTS for p in (0.15, 0.2, 0.3)}
                self.assertEqual(strays - mixes, set(), rel)


if __name__ == "__main__":
    unittest.main(verbosity=1)
