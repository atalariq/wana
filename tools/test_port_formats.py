"""Check non-hex exports and formats outside the generic extension checks."""

import json
import plistlib
import unittest
import xml.etree.ElementTree as ET

import gen
import ports
from color import rgb_to_hex


class PortFormats(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.files = gen.build()

    def variants(self, app, suffix):
        for variant in ("light", "dark"):
            path = f"themes/{app}/wana-{variant}{suffix}"
            yield self.files[path], ports.roles(gen._scheme(variant))

    def test_iterm_srgb(self):
        roles = {"Background": "bg", "Foreground": "text", "Cursor": "accent",
                 "Cursor Text": "bg", "Selection": "overlay", "Selected Text": "text"}
        roles.update({f"Ansi {i}": f"ansi{i}" for i in range(16)})
        for text, palette in self.variants("iterm", ".itermcolors"):
            preset = plistlib.loads(text.encode())
            for name, role in roles.items():
                entry = preset[name + " Color"]
                self.assertEqual(entry["Color Space"], "sRGB")
                rgb = tuple(entry[c + " Component"] for c in ("Red", "Green", "Blue"))
                self.assertEqual(rgb_to_hex(rgb), palette[role])

    def test_sioyek_channels(self):
        for text, palette in self.variants("sioyek", ".config"):
            colors = {}
            for line in text.splitlines():
                if line and not line.startswith("#"):
                    key, r, g, b = line.split()
                    rgb = tuple(map(float, (r, g, b)))
                    self.assertTrue(all(0 <= c <= 1 for c in rgb))
                    colors[key] = rgb_to_hex(rgb)
            self.assertEqual(colors["custom_background_color"], palette["bg"])
            self.assertEqual(colors["custom_text_color"], palette["text"])
            self.assertEqual(colors["link_highlight_color"], palette["accent"])

    def test_chrome_rgb(self):
        for text, palette in self.variants("chrome", "/manifest.json"):
            colors = json.loads(text)["theme"]["colors"]
            for channels in colors.values():
                self.assertEqual(len(channels), 3)
                self.assertTrue(all(type(c) is int and 0 <= c <= 255 for c in channels))
            self.assertEqual(bytes(colors["ntp_link"]).hex(), palette["accent"][1:])

    def test_libreoffice_color_table(self):
        draw = "{http://openoffice.org/2000/drawing}"
        for text, palette in self.variants("libreoffice", ".soc"):
            root = ET.fromstring(text)
            self.assertEqual(root.tag, "{http://openoffice.org/2000/office}color-table")
            colors = {c.get(draw + "name"): c.get(draw + "color") for c in root}
            self.assertEqual(len(colors), len(root))
            self.assertEqual(colors["Wana Accent"], palette["accent"])

    def test_settings_fragments(self):
        for path, text in self.files.items():
            if path.endswith(".jsonc"):
                with self.subTest(path=path):
                    self.assertTrue(json.loads(text.split("\n", 1)[1]))


if __name__ == "__main__":
    unittest.main()
