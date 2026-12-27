#!/usr/bin/env python3
"""Component contract: components/wana.css is built only from tokens."""

import glob
import os
import re
import unittest

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")


def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
        return f.read()


class TestComponents(unittest.TestCase):
    def setUp(self):
        self.css = read("components/wana.css")

    def test_no_raw_colour(self):
        rules = re.sub(r"/\*.*?\*/|url\('.*?'\)", "", self.css, flags=re.S)
        raw = re.findall(r"#[0-9a-fA-F]{3,8}\b|\b(?:oklch|rgba?|hsla?)\([\d.]", rules)
        self.assertEqual(raw, [])

    def test_every_variable_is_defined(self):
        defined = set(re.findall(r"(--[\w-]+)\s*:", read("tokens/base.css") + self.css))
        for rel in ["components/wana.css", "examples/example.css"]:
            used = set(re.findall(r"var\((--[\w-]+)", read(rel)))
            local = set(re.findall(r"(--[\w-]+)\s*:", read(rel)))
            self.assertEqual(used - defined - local, set(), rel)

    def test_inlined_icons_match_their_svg_source(self):
        icons = glob.glob(os.path.join(ROOT, "components", "icons", "*.svg"))
        self.assertGreater(len(icons), 0)
        for path in icons:
            with open(path, encoding="utf-8") as f:
                shape = re.search(r' d="([^"]+)"', f.read())[1]
            name = os.path.splitext(os.path.basename(path))[0]
            rule = re.search(rf'data-icon="{name}"\][^}}]+', self.css)[0]
            self.assertIn(shape, rule, name)


if __name__ == "__main__":
    unittest.main(verbosity=2)
