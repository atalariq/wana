#!/usr/bin/env python3
"""Unit tests for scripts/color.py."""

import os
import re
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

from color import (
    contrast,
    fit_lightness,
    hex_to_rgb,
    in_gamut,
    oklch_to_rgb,
    parse,
    parse_oklch,
    relative_luminance,
    rgb_to_hex,
    rgb_to_oklch,
)


class TestRelativeLuminance(unittest.TestCase):
    def test_black(self):
        self.assertEqual(relative_luminance((0, 0, 0)), 0.0)

    def test_white(self):
        self.assertAlmostEqual(relative_luminance((1, 1, 1)), 1.0, places=6)

    def test_white_black_contrast(self):
        self.assertAlmostEqual(contrast("#ffffff", "#000000"), 21.0, places=4)


class TestRoundTrip(unittest.TestCase):
    def _assert_roundtrip(self, hexv: str):
        rgb = hex_to_rgb(hexv)
        l, c, h = rgb_to_oklch(rgb)
        back = rgb_to_hex(oklch_to_rgb(l / 100, c, h))
        r1, g1, b1 = (int(hexv[i : i + 2], 16) for i in (1, 3, 5))
        r2, g2, b2 = (int(back[i : i + 2], 16) for i in (1, 3, 5))
        self.assertLessEqual(max(abs(r1 - r2), abs(g1 - g2), abs(b1 - b2)), 1, f"{hexv} -> {back}")

    def test_canonical_colours(self):
        for hexv in ("#f4f0e7", "#232c2f", "#985108", "#f29e5b", "#1f1915", "#e5d4b5"):
            with self.subTest(hexv=hexv):
                self._assert_roundtrip(hexv)


class TestContrast(unittest.TestCase):
    def test_symmetry(self):
        self.assertAlmostEqual(contrast("#1f1915", "#f4f0e7"), contrast("#f4f0e7", "#1f1915"), places=6)

    def test_self_contrast(self):
        self.assertAlmostEqual(contrast("#232c2f", "#232c2f"), 1.0, places=6)

    def test_text_and_accent_on_bg(self):
        self.assertGreaterEqual(contrast("#1f1915", "#f4f0e7"), 15.0)
        self.assertGreaterEqual(contrast("#e5d4b5", "#232c2f"), 9.5)
        self.assertGreaterEqual(contrast("#985108", "#f4f0e7"), 4.5)
        self.assertGreaterEqual(contrast("#f29e5b", "#232c2f"), 4.5)


class TestFitLightness(unittest.TestCase):
    def test_light_and_dark_targets(self):
        for mode, bg, target in (("light", "#f4f0e7", 5.5), ("dark", "#232c2f", 5.5)):
            l, rgb, ratio = fit_lightness(0.10, 58, bg, target, mode)
            self.assertTrue(0.0 < l < 1.0)
            self.assertGreaterEqual(ratio, target - 0.05)
            self.assertTrue(all(0.0 <= c <= 1.0 for c in rgb))


class TestParsing(unittest.TestCase):
    def test_oklch_forms(self):
        l1, c1, h1 = parse_oklch("oklch(51.0% 0.120 57)")
        l2, c2, h2 = parse_oklch("0.51 0.12 57")
        self.assertAlmostEqual(l1, l2, places=6)
        self.assertAlmostEqual(c1, c2, places=6)
        self.assertAlmostEqual(h1, h2, places=6)
        self.assertEqual(rgb_to_hex(parse("#f4f0e7")), "#f4f0e7")


class TestSrgbGamut(unittest.TestCase):
    def test_base_css_declarations_fit_srgb(self):
        path = os.path.join(ROOT, "tokens", "base.css")
        with open(path, encoding="utf-8") as f:
            declarations = re.findall(r"oklch\([^)]+\)", f.read())
        self.assertGreaterEqual(len(declarations), 26)
        for decl in declarations:
            self.assertTrue(in_gamut(*parse_oklch(decl)), f"out of sRGB gamut: {decl}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
