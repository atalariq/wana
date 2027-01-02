#!/usr/bin/env python3
"""Canonical palette, foundations, base24, CSS, DTCG, Penpot, and README parity tests."""

import json
import os
import re
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

import canon
import gen
from color import contrast, hex_to_rgb, oklch_to_rgb, parse_oklch, relative_luminance, rgb_to_hex

EXPECTED_SLOT_MAP = {
    "bg": "base00",
    "bg_dim": "base10",
    "surface": "base01",
    "overlay": "base02",
    "text": "base05",
    "muted": "base03",
    "faint": "base04",
    "red": "base08",
    "orange": "base09",
    "yellow": "base0A",
    "green": "base0B",
    "cyan": "base0C",
    "blue": "base0D",
    "magenta": "base0E",
    "brown": "base0F",
}


class TestCanonSchemes(unittest.TestCase):
    def setUp(self):
        self.schemes = {v: canon.load_palette(v) for v in canon.VARIANTS}
        self.foundations = canon.load_foundations()

    def test_slot_map_contract(self):
        for v, s in self.schemes.items():
            self.assertEqual(s.slot_map, EXPECTED_SLOT_MAP, v)
            self.assertNotIn("purple", s.slot_map, v)
            self.assertEqual(len(s.palette), 24, v)
            self.assertEqual(len(s.ansi16()), 16, v)

    def test_base11_is_darker_than_bg(self):
        for v, s in self.schemes.items():
            lum_bg = relative_luminance(hex_to_rgb(s.hex("base00")))
            lum_b11 = relative_luminance(hex_to_rgb(s.hex("base11")))
            self.assertLess(lum_b11, lum_bg, f"{v}: base11 must be darker than base00")

    def test_brights_have_more_contrast_than_base_hues(self):
        pairs = (
            ("base12", "base08"),
            ("base13", "base0A"),
            ("base14", "base0B"),
            ("base15", "base0C"),
            ("base16", "base0D"),
            ("base17", "base0E"),
        )
        for v, s in self.schemes.items():
            bg = s.hex("base00")
            for bright, normal in pairs:
                self.assertGreater(
                    contrast(s.hex(bright), bg),
                    contrast(s.hex(normal), bg),
                    f"{v}: {bright} vs {normal}",
                )

    def test_ansi_colors_pass_aa(self):
        for v, s in self.schemes.items():
            bg = s.hex("base00")
            for i, col in enumerate(s.ansi16()[1:], start=1):
                self.assertGreaterEqual(contrast(col, bg), 4.5, f"{v} ansi{i} {col} on {bg}")

    def test_broadcast_accent_hex(self):
        self.assertEqual(canon.broadcast_hex(self.foundations), "#fe9d4a")


class TestBaseCss(unittest.TestCase):
    def setUp(self):
        with open(os.path.join(ROOT, "tokens", "base.css"), encoding="utf-8") as f:
            self.css = f.read()

    def test_dark_blocks_match(self):
        media = re.search(
            r'@media\s*\(prefers-color-scheme:\s*dark\)\s*\{[^{}]*:root:not\(\[data-theme="light"\]\)\s*\{([^}]+)\}',
            self.css,
            re.S,
        ).group(1)
        explicit = re.search(r'\n\[data-theme="dark"\]\s*\{([^}]+)\}', self.css, re.S).group(1)
        parse_decls = lambda b: dict(re.findall(r"--([\w-]+):\s*(oklch\([^)]*\));", b))
        self.assertEqual(parse_decls(media), parse_decls(explicit))

    def test_hex_comments_match_rendered_oklch(self):
        pairs = re.findall(r"(oklch\([^)]*\)); /\* (#[0-9a-f]{6})", self.css)
        self.assertEqual(len(pairs), 26)
        for decl, hexv in pairs:
            self.assertEqual(rgb_to_hex(oklch_to_rgb(*parse_oklch(decl))), hexv)

    def test_explicit_blocks_match_canon(self):
        for v in canon.VARIANTS:
            s = canon.load_palette(v)
            block = re.search(rf'\n\[data-theme="{v}"\]\s*\{{([^}}]+)\}}', self.css, re.S).group(1)
            rendered = {
                role: rgb_to_hex(oklch_to_rgb(*parse_oklch(val)))
                for role, val in re.findall(r"--([\w-]+):\s*(oklch\([^)]*\));", block)
            }
            expected = {prop: s.role_hex(key) for prop, key in canon.CSS_ROLES.items()}
            self.assertEqual(rendered, expected, v)


class TestTokenExports(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.files = gen.build()
        cls.dtcg = json.loads(cls.files["tokens/wana.tokens.json"])
        cls.penpot = json.loads(cls.files["tokens/penpot.tokens.json"])

    def test_dtcg_completeness(self):
        self.assertEqual(
            self.dtcg["$schema"],
            "https://design-tokens.github.io/community-group/format/",
        )
        for mode in ("light", "dark"):
            colors = self.dtcg["color"][mode]
            for key in (*canon.CSS_ROLES.keys(), *canon.HUES, "bg-darker", "text-strong"):
                self.assertIn(key, colors, f"dtcg {mode}.{key}")
                self.assertRegex(colors[key]["$value"], r"^#[0-9a-f]{6}$")
        self.assertEqual(self.dtcg["color"]["brand"]["broadcast"]["$value"], "#fe9d4a")
        self.assertIn("font", self.dtcg)
        self.assertIn("space", self.dtcg)
        self.assertIn("radius", self.dtcg)
        self.assertIn("borderWidth", self.dtcg)
        self.assertIn("motion", self.dtcg)

    def test_penpot_structure_and_mode_aware_shadows(self):
        for section in ("Global", "Color/Light", "Color/Dark", "$themes", "$metadata"):
            self.assertIn(section, self.penpot)

        self.assertEqual(self.penpot["Global"]["brand"]["broadcast"]["$value"], "#fe9d4a")
        self.assertIn("typography", self.penpot["Global"])
        self.assertIn("heading-1", self.penpot["Global"]["typography"])
        self.assertIn("body", self.penpot["Global"]["typography"])
        self.assertIn("code", self.penpot["Global"]["typography"])

        # Shadows and focus ring must live per mode (not hardcoded to light in Global).
        self.assertNotIn("shadow", self.penpot["Global"])
        light_focus = [s["color"] for s in self.penpot["Color/Light"]["shadow"]["focus"]["$value"]]
        dark_focus = [s["color"] for s in self.penpot["Color/Dark"]["shadow"]["focus"]["$value"]]
        self.assertEqual(light_focus, ["#f4f0e7", "#985108"])
        self.assertEqual(dark_focus, ["#232c2f", "#f29e5b"])

        light_shadow = self.penpot["Color/Light"]["shadow"]["default"]["$value"][0]["color"]
        dark_shadow = self.penpot["Color/Dark"]["shadow"]["default"]["$value"][0]["color"]
        self.assertTrue(light_shadow.startswith("#1f1915"))
        self.assertTrue(dark_shadow.startswith("#161c1f"))

        theme_names = {t["name"] for t in self.penpot["$themes"]}
        self.assertEqual(theme_names, {"Light", "Dark"})


class TestReadmeParity(unittest.TestCase):
    def test_readme_colour_table_matches_canon(self):
        with open(os.path.join(ROOT, "README.md"), encoding="utf-8") as f:
            readme = f.read()
        light, dark = canon.load_palette("light"), canon.load_palette("dark")
        rows = dict(
            (m[1], (m[2], m[3]))
            for m in re.finditer(
                r"\|\s*`--([\w-]+)`\s*\|\s*`(#[0-9a-f]{6})`\s*\|\s*`(#[0-9a-f]{6})`\s*\|",
                readme,
            )
        )
        for prop, key in canon.CSS_ROLES.items():
            self.assertIn(prop, rows, f"README.md missing --{prop}")
            self.assertEqual(rows[prop], (light.role_hex(key), dark.role_hex(key)), prop)


if __name__ == "__main__":
    unittest.main(verbosity=2)
