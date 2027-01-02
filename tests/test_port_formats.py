#!/usr/bin/env python3
"""Check non-hex exports and specialised formats for kept app ports."""

import json
import os
import plistlib
import re
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

import canon
import gen
import ports
from color import contrast


class PortFormats(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.files = gen.build()

    def variants(self, app, suffix):
        for variant in ("light", "dark"):
            path = f"themes/{app}/wana-{variant}{suffix}"
            yield self.files[path], ports.roles(canon.load_palette(variant))

    def test_chrome_rgb(self):
        for text, palette in self.variants("chrome", "/manifest.json"):
            colors = json.loads(text)["theme"]["colors"]
            for channels in colors.values():
                self.assertEqual(len(channels), 3)
                self.assertTrue(all(type(c) is int and 0 <= c <= 255 for c in channels))
            self.assertEqual(bytes(colors["ntp_link"]).hex(), palette["accent"][1:])

    def test_codex_diff_backgrounds(self):
        for text, palette in self.variants("codex", ".tmTheme"):
            rules = plistlib.loads(text.encode())["settings"]
            scopes = {rule["scope"]: rule["settings"] for rule in rules if "scope" in rule}
            for scope, role in (("markup.inserted", "success"), ("markup.deleted", "error")):
                style = scopes[scope]
                self.assertEqual(style["background"], ports.mix(palette["bg"], palette[role], 0.08))
                self.assertGreaterEqual(contrast(style["foreground"], style["background"]), 4.5)

    def test_gemini_borders(self):
        for text, palette in self.variants("gemini-cli", ".jsonc"):
            themes = json.loads(text.split("\n", 1)[1])["ui"]["customThemes"]
            (theme,) = themes.values()
            self.assertEqual(theme["ui"]["focus"], palette["accent"])
            self.assertEqual(theme["DarkGray"], palette["faint"])
            self.assertNotIn("border", theme)

    def test_obs_status_colours(self):
        for text, palette in self.variants("obs", ".ovt"):
            colors = dict(re.findall(r"--(\w+): (#[0-9a-f]{6});", text))
            self.assertNotIn("warning", colors)
            self.assertNotIn("danger", colors)
            for hue, role in (("yellow", "warning"), ("red", "error")):
                self.assertEqual(colors[hue + "3"], palette[role])
                for fg, bg in (("1", "6"), ("2", "5")):
                    self.assertGreaterEqual(contrast(colors[hue + fg], colors[hue + bg]), 4.5)

    def test_settings_fragments(self):
        for path, text in self.files.items():
            if path.endswith(".jsonc"):
                with self.subTest(path=path):
                    self.assertTrue(json.loads(text.split("\n", 1)[1]))


if __name__ == "__main__":
    unittest.main(verbosity=2)
