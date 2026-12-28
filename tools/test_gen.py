#!/usr/bin/env python3
"""gen.py contract: --check is clean after a build; each target carries its colors."""

import os, re, sys, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen
import ports


class TestGen(unittest.TestCase):
    def test_check_is_clean(self):
        # If this fails, run `python3 tools/gen.py` and commit the result.
        self.assertEqual(gen.main(["--check"]), 0)

    def test_kitty_has_16_colors(self):
        files = gen.build()
        dark = files["themes/kitty/wana-dark.conf"]
        self.assertEqual(
            sum(1 for ln in dark.splitlines() if ln.startswith("color")), 16
        )

    def test_tty_has_16_sequences(self):
        files = gen.build()
        dark = files["themes/tty/wana-dark.sh"]
        self.assertEqual(dark.count(r"\e]P"), 16)
        seq = next(ln for ln in dark.splitlines() if r"\e]P" in ln)
        self.assertNotIn("#", seq)  # TTY hex must be bare (no leading '#')

    def test_pywal_is_valid_json_16_colors(self):
        import json

        files = gen.build()
        data = json.loads(files["themes/pywal/wana-dark.json"])
        self.assertEqual(len(data["colors"]), 16)
        self.assertIn("background", data["special"])
        self.assertTrue(data["colors"]["color0"].startswith("#"))

    def test_fzf_opts_color_string(self):
        files = gen.build()
        dark = files["themes/fzf/wana-dark.opts"]
        self.assertTrue(dark.startswith("--color="))
        self.assertIn("prompt:#", dark)
        self.assertIn("pointer:#", dark)

    def test_bat_tmtheme_is_valid_xml(self):
        import xml.etree.ElementTree as ET

        files = gen.build()
        dark = files["themes/bat/wana-dark.tmTheme"]
        ET.fromstring(dark)  # raises if malformed
        self.assertIn("wana-dark", dark)
        self.assertIn("#", dark)

    def test_yazi_tmtheme_is_valid_xml(self):
        import xml.etree.ElementTree as ET

        files = gen.build()
        dark = files["themes/yazi/wana-dark.yazi/tmtheme.xml"]
        ET.fromstring(dark)  # raises if malformed
        self.assertIn("wana-dark", dark)
        self.assertIn("#", dark)

    def test_yazi_emits_two_flavors(self):
        files = gen.build()
        yazi = [k for k in files if k.startswith("themes/yazi/")]
        # 2 variants x (flavor.toml + tmtheme.xml), plus the ansi flavor.toml
        self.assertEqual(len(yazi), 5, yazi)

    def test_every_port_covers_both_variants(self):
        files = gen.build()
        for app in {rel.split("/")[1] for rel in files}:
            text = "".join(t for r, t in files.items() if r.split("/")[1] == app).lower()
            for hues in (("f29e5b", "e78070"), ("985108", "972f27")):
                self.assertTrue(any(h in text for h in hues), f"{app}: none of {hues}")

    def test_no_placeholder_survives(self):
        for rel, text in gen.build().items():
            self.assertNotRegex(text, r"@(?:light|dark|other)\.|@[a-z-]+[0-9]*(?::bare|/\d+)?@", rel)

    def test_structured_files_parse(self):
        import json, tomllib
        import xml.etree.ElementTree as ET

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
        for rel, text in gen.build().items():
            parse = parsers.get(os.path.splitext(rel)[1])
            if parse:
                with self.subTest(file=rel):
                    parse(text)

    def test_generated_header_present(self):
        # JSON with a fixed schema and one-line option files cannot carry one.
        bare = re.compile(r"\.opts$|themes/(penpot|noctalia|figma|dtcg|rex-rune|claude-code|pi)/")
        for rel, content in gen.build().items():
            if not bare.search(rel):
                self.assertIn("GENERATED", content[:2000], rel)

    def test_unknown_role_is_an_error(self):
        schemes = {v: gen._scheme(v) for v in ("light", "dark")}
        for bad in ("@acent@", "@bg+nope/20@"):
            with self.assertRaises(ValueError):
                ports.render(bad, schemes, "dark")
        with self.assertRaises(ValueError):
            ports.render("@accent@", schemes, None)

    def test_placeholder_forms(self):
        schemes = {v: gen._scheme(v) for v in ("light", "dark")}
        for src, want in {
            "@accent@": "#f29e5b",
            "@accent:bare@": "f29e5b",
            "@accent:0x@": "0xf29e5b",
            "@accent:rgb@": "242, 158, 91",
            "@accent/20@": "rgba(242, 158, 91, 0.2)",
            "@light.accent@": "#985108",
            "@other.accent@": "#985108",
            "@variant@ @Variant@ @label@": "dark Dark Dune Dark",
            "@bg+text/0@": "#232c2f",
            "@media (min-width: 1px) { a@b.c }": "@media (min-width: 1px) { a@b.c }",
        }.items():
            self.assertEqual(ports.render(src, schemes, "dark"), want)

    def test_ansi_variant_uses_no_wana_hex(self):
        files = gen.build()
        hexes = {
            c[1:].lower()
            for v in ("light", "dark")
            for c in ports.roles(gen._scheme(v)).values()
        }
        for template in ports.ANSI_PORTS:
            rel = "themes/" + template.replace("@variant@", "ansi")
            with self.subTest(file=rel):
                text = files[rel].lower()
                self.assertEqual([h for h in hexes if h in text], [])

    def test_ansi_colour_names(self):
        files = gen.build()
        eza = files["themes/eza/wana-ansi.yml"]
        self.assertIn('directory: { foreground: "Blue"', eza)
        fish = files["themes/fish/wana-ansi.theme"]
        self.assertIn("fish_color_command bryellow\n", fish)
        fzf = files["themes/fzf/wana-ansi.opts"]
        self.assertTrue(fzf.startswith("--color=16,fg:-1,bg:-1,"), fzf)
        bat = files["themes/bat/wana-ansi.tmTheme"]
        self.assertRegex(bat, r"<key>background</key>\s*<string>#00000001</string>")

    def test_ansi_unknown_role_or_form_is_an_error(self):
        args = ports.ANSI_PORTS["eza/wana-@variant@.yml"]
        for bad in ("@acent@", "@accent/20@", "@bg+error/18@", "@light.accent@"):
            with self.subTest(src=bad), self.assertRaises(ValueError):
                ports.render_ansi(bad, *args)

    def test_gtk_css_holds_both_modes(self):
        css = gen.build()["themes/gtk/wana.css"]
        light, dark = css.split("@media (prefers-color-scheme: dark) {")
        for part, v in ((light, "light"), (dark, "dark")):
            bg = gen._scheme(v).hex("base00")
            self.assertIn(f"@define-color window_bg_color {bg};", part)

    def test_penpot_is_valid_dtcg(self):
        import json

        files = gen.build()
        raw = files["themes/penpot/wana-tokens.json"]
        data = json.loads(raw)  # raises if malformed

        # Sets present
        self.assertIn("Global", data)
        self.assertIn("Color/Light", data)
        self.assertIn("Color/Dark", data)

        # Themes and metadata
        self.assertIn("$themes", data)
        self.assertIn("$metadata", data)
        self.assertEqual(
            data["$metadata"]["tokenSetOrder"],
            ["Global", "Color/Light", "Color/Dark"],
        )

        # Color roles in both modes
        for mode in ("Light", "Dark"):
            colors = data[f"Color/{mode}"]["color"]
            for role in (
                "bg",
                "surface",
                "overlay",
                "muted",
                "text",
                "accent",
                "success",
                "warning",
                "error",
                "info",
            ):
                self.assertIn(role, colors, f"missing {role} in Color/{mode}")
                self.assertEqual(
                    colors[role]["$type"],
                    "color",
                    f"wrong type for {role} in Color/{mode}",
                )
                self.assertTrue(
                    colors[role]["$value"].startswith("#"),
                    f"{role} in Color/{mode} is not a hex color",
                )

        # Non-color tokens in Global
        self.assertIn("font", data["Global"])
        self.assertIn("spacing", data["Global"])
        self.assertIn("borderRadius", data["Global"])
        self.assertIn("shadow", data["Global"])
        self.assertIn("motion", data["Global"])
        self.assertIn("measure", data["Global"])

        # Themes toggle the correct token sets.
        theme_names = {t["name"] for t in data["$themes"]}
        self.assertEqual(theme_names, {"Light", "Dark"})

        # Specific values from base.css
        self.assertEqual(data["Global"]["borderRadius"]["base"]["$value"], "0.25rem")
        self.assertEqual(data["Global"]["spacing"]["m"]["$value"], "1rem")
        self.assertEqual(
            data["Global"]["shadow"]["default"]["$value"][0]["color"],
            "#1f191514",
        )
        self.assertEqual(
            [s["color"] for s in data["Global"]["shadow"]["focus"]["$value"]],
            ["#f4f0e7", "#985108"],
        )

        self.assertEqual(data["Color/Light"]["color"]["success"]["$value"], "#4e6c34")
        self.assertEqual(data["Color/Dark"]["color"]["success"]["$value"], "#98be84")

    def test_nvim_palette_has_both_variants(self):
        import re

        files = gen.build()
        lua = files["themes/nvim/lua/wana/palette.lua"]
        self.assertIn("dark = {", lua)
        self.assertIn("light = {", lua)
        # named roles present, mapped to 6-digit hex
        self.assertRegex(lua, r'green\s*=\s*"#98be84"')
        hexes = re.findall(r'"(#[0-9a-fA-F]{6})"', lua)
        self.assertGreaterEqual(len(hexes), 2 * 20)  # ~20 roles x 2 variants

    def test_nvim_palette_is_generated_only_file(self):
        files = gen.build()
        nvim = [k for k in files if k.startswith("themes/nvim/")]
        # only palette.lua is generated; highlights/init/colors are hand-authored
        self.assertEqual(nvim, ["themes/nvim/lua/wana/palette.lua"])

    def test_nvim_highlights_use_known_roles(self):
        # nvim_set_hl silently ignores nil colors, so a typo like p.foreground
        # would fail invisibly. Guard it statically: every p.<role> referenced
        # in highlights.lua must be a role emitted by render_nvim_palette.
        import re

        here = os.path.dirname(os.path.abspath(__file__))
        path = os.path.join(here, "..", "themes/nvim/lua/wana/highlights.lua")
        with open(path) as f:
            used = set(re.findall(r"\bp\.(\w+)", f.read()))
        unknown = used - set(gen.NVIM_ROLES)
        self.assertEqual(unknown, set(), f"unknown palette roles: {sorted(unknown)}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
