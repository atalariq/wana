#!/usr/bin/env python3
"""gen.py contract: --check is clean; every port and token export parses cleanly."""

import json
import os
import re
import sys
import tomllib
import unittest
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

import canon
import gen
import ports


class TestGen(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.files = gen.build()
        cls.schemes = {v: canon.load_palette(v) for v in canon.VARIANTS}

    def test_check_is_clean(self):
        self.assertEqual(gen.main(["--check"]), 0)

    def test_kitty_has_16_colors(self):
        dark = self.files["themes/kitty/wana-dark.conf"]
        self.assertEqual(sum(1 for ln in dark.splitlines() if ln.startswith("color")), 16)

    def test_tty_has_16_sequences(self):
        dark = self.files["themes/tty/wana-dark.sh"]
        self.assertEqual(dark.count(r"\e]P"), 16)
        seq = next(ln for ln in dark.splitlines() if r"\e]P" in ln)
        self.assertNotIn("#", seq)

    def test_pywal_is_valid_json_16_colors(self):
        data = json.loads(self.files["themes/pywal/wana-dark.json"])
        self.assertEqual(len(data["colors"]), 16)
        self.assertIn("background", data["special"])
        self.assertTrue(data["colors"]["color0"].startswith("#"))

    def test_fzf_opts_color_string(self):
        dark = self.files["themes/fzf/wana-dark.opts"]
        self.assertTrue(dark.startswith("--color="))
        self.assertIn("prompt:#", dark)
        self.assertIn("pointer:#", dark)

    def test_bat_tmtheme_is_valid_xml(self):
        dark = self.files["themes/bat/wana-dark.tmTheme"]
        ET.fromstring(dark)
        self.assertIn("wana-dark", dark)

    def test_every_port_covers_both_variants(self):
        theme_files = {r: t for r, t in self.files.items() if r.startswith("themes/")}
        for app in {rel.split("/")[1] for rel in theme_files}:
            text = "".join(t for r, t in theme_files.items() if r.split("/")[1] == app).lower()
            for hues in (("f29e5b", "e78070"), ("985108", "972f27")):
                self.assertTrue(any(h in text for h in hues), f"{app}: none of {hues}")

    def test_no_placeholder_survives(self):
        for rel, text in self.files.items():
            self.assertNotRegex(text, r"@(?:light|dark|other)\.|@[a-z-]+[0-9]*(?::bare|/\d+)?@", rel)

    def test_structured_files_parse(self):
        import yaml

        parsers = {
            ".json": json.loads,
            ".toml": tomllib.loads,
            ".yml": yaml.safe_load,
            ".svg": ET.fromstring,
            ".tmTheme": ET.fromstring,
            ".xml": ET.fromstring,
            ".py": lambda t: compile(t, "port", "exec"),
        }
        for rel, text in self.files.items():
            parse = parsers.get(os.path.splitext(rel)[1])
            if parse:
                with self.subTest(file=rel):
                    parse(text)

    def test_unknown_role_is_an_error(self):
        for bad in ("@acent@", "@bg+nope/20@"):
            with self.assertRaises(ValueError):
                ports.render(bad, self.schemes, "dark")
        with self.assertRaises(ValueError):
            ports.render("@accent@", self.schemes, None)

    def test_placeholder_forms(self):
        for src, want in {
            "@accent@": "#f29e5b",
            "@accent:bare@": "f29e5b",
            "@accent:0x@": "0xf29e5b",
            "@accent:rgb@": "242, 158, 91",
            "@accent/20@": "rgba(242, 158, 91, 0.2)",
            "@light.accent@": "#985108",
            "@other.accent@": "#985108",
            "@variant@ @Variant@ @label@": "dark Dark Wana Dark",
            "@bg+text/0@": "#232c2f",
            "@media (min-width: 1px) { a@b.c }": "@media (min-width: 1px) { a@b.c }",
        }.items():
            self.assertEqual(ports.render(src, self.schemes, "dark"), want)

    def test_ansi_variant_uses_no_wana_hex(self):
        hexes = {
            c[1:].lower()
            for s in self.schemes.values()
            for c in ports.roles(s).values()
        }
        for template in ports.ANSI_PORTS:
            rel = "themes/" + template.replace("@variant@", "ansi")
            with self.subTest(file=rel):
                text = self.files[rel].lower()
                self.assertEqual([h for h in hexes if h in text], [])

    def test_ansi_colour_names(self):
        self.assertIn('directory: { foreground: "Blue"', self.files["themes/eza/wana-ansi.yml"])
        self.assertIn("fish_color_command bryellow\n", self.files["themes/fish/wana-ansi.theme"])
        self.assertTrue(self.files["themes/fzf/wana-ansi.opts"].startswith("--color=16,fg:-1,bg:-1,"))
        self.assertRegex(
            self.files["themes/bat/wana-ansi.tmTheme"],
            r"<key>background</key>\s*<string>#00000001</string>",
        )

    def test_ansi_unknown_role_or_form_is_an_error(self):
        args = ports.ANSI_PORTS["eza/wana-@variant@.yml"]
        for bad in ("@acent@", "@accent/20@", "@bg+error/18@", "@light.accent@"):
            with self.subTest(src=bad), self.assertRaises(ValueError):
                ports.render_ansi(bad, *args)

    def test_gtk_css_holds_both_modes(self):
        css = self.files["themes/gtk/wana.css"]
        light, dark = css.split("@media (prefers-color-scheme: dark) {")
        for part, v in ((light, "light"), (dark, "dark")):
            bg = self.schemes[v].hex("base00")
            self.assertIn(f"@define-color window_bg_color {bg};", part)


if __name__ == "__main__":
    unittest.main(verbosity=2)
