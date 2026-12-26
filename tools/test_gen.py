#!/usr/bin/env python3
"""gen.py contract: --check is clean after a build; each target carries its colors."""

import os, sys, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen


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

    def test_alacritty_has_16_colors(self):
        files = gen.build()
        dark = files["themes/alacritty/wana-dark.toml"]
        names = ("black", "red", "green", "yellow", "blue", "magenta", "cyan", "white")
        for name in names:
            self.assertIn(name, dark)
        # 8 normal + 8 bright assignments
        self.assertEqual(
            dark.count(' = "'), 8 + 8 + 2 + 2 + 2
        )  # +primary/cursor/selection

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

    def test_yazi_flavor_is_valid_toml(self):
        import tomllib

        files = gen.build()
        raw = files["themes/yazi/wana-dark.yazi/flavor.toml"]
        data = tomllib.loads(raw)  # raises if malformed
        for section in ("mgr", "mode", "status", "tabs", "which", "filetype"):
            self.assertIn(section, data, f"missing [{section}]")
        # flavor uses its own tmtheme -> must NOT set syntect_theme
        self.assertNotIn("syntect_theme", data["mgr"])
        # cwd is the dark blue (base0D)
        self.assertEqual(data["mgr"]["cwd"]["fg"].lower(), "#80b1da")

    def test_yazi_emits_two_flavors(self):
        files = gen.build()
        yazi = [k for k in files if k.startswith("themes/yazi/")]
        # 2 variants x (flavor.toml + tmtheme.xml)
        self.assertEqual(len(yazi), 4, yazi)

    def test_starship_palette_block(self):
        files = gen.build()
        out = files["themes/starship/wana.toml"]
        self.assertIn("[palettes.wana]", out)
        self.assertIn("blue", out)
        self.assertIn("surface0", out)
        self.assertEqual(out.count(' = "#'), 30)

    def test_delta_gitconfig(self):
        files = gen.build()
        dark = files["themes/delta/wana-dark.gitconfig"]
        self.assertIn('[delta "wana-dark"]', dark)
        self.assertIn("syntax-theme = wana-dark", dark)
        self.assertIn("minus-style = syntax ", dark)
        self.assertIn("plus-style = syntax ", dark)
        # diff backgrounds are tinted (not equal to the plain bg)
        self.assertNotIn('syntax "#232c2f"', dark)

    def test_fish_theme(self):
        files = gen.build()
        dark = files["themes/fish/wana-dark.theme"]
        self.assertIn("# name: 'Wana Dark'", dark)
        self.assertIn("fish_color_command 98be84", dark)
        # fish theme values are bare hex (no leading '#')
        line = next(
            ln for ln in dark.splitlines() if ln.startswith("fish_color_command")
        )
        self.assertNotIn("#", line)

    def test_eza_theme_is_valid_yaml(self):
        import yaml

        files = gen.build()
        dark = files["themes/eza/wana-dark.yml"]
        data = yaml.safe_load(dark)  # raises if malformed
        # directory is the accent blue (base0D), bold
        self.assertEqual(data["filekinds"]["directory"]["foreground"], "#80b1da")
        self.assertTrue(data["filekinds"]["directory"]["is_bold"])
        self.assertIn("perms", data)
        self.assertIn("git", data)

    def test_zathura_theme(self):
        files = gen.build()
        dark = files["themes/zathura/wana-dark"]
        self.assertIn('set default-bg              "#232c2f"', dark)
        self.assertIn('set index-active-bg         "#f29e5b"', dark)
        # search highlight is translucent so text stays readable
        self.assertIn("rgba(", dark)

    def test_btop_has_37_keys(self):
        files = gen.build()
        dark = files["themes/btop/wana-dark.theme"]
        self.assertEqual(dark.count("theme["), 37)
        self.assertIn('theme[main_bg]="#', dark)

    def test_lazygit_theme_block(self):
        files = gen.build()
        out = files["themes/lazygit/wana.yml"]
        self.assertIn("activeBorderColor", out)
        self.assertIn("defaultFgColor", out)
        self.assertIn('"#', out)

    def test_opencode_is_valid_json(self):
        import json

        files = gen.build()
        data = json.loads(files["themes/opencode/wana.json"])
        self.assertEqual(len(data["defs"]), 16)
        self.assertIn("dark", data["theme"]["primary"])
        self.assertIn("light", data["theme"]["text"])

    def test_tmux_has_styles(self):
        files = gen.build()
        dark = files["themes/tmux/wana-dark.conf"]
        self.assertIn("status-style", dark)
        self.assertIn("pane-active-border-style", dark)
        self.assertEqual(dark.count("set -g "), 9)
        self.assertIn("fg=#", dark)

    def test_herdr_theme_block(self):
        files = gen.build()
        out = files["themes/herdr/wana.toml"]
        self.assertIn("[theme.custom]", out)
        for key in ("panel_bg", "accent", "green", "blue", "red", "yellow"):
            self.assertIn(key, out)
        self.assertIn('"#', out)

    def test_generated_header_present(self):
        for rel, content in gen.build().items():
            if rel.endswith(".opts"):
                continue  # single-line opts file has no comment syntax
            if rel in (
                "themes/penpot/wana-tokens.json",
                "themes/noctalia/Wana.json",
                "themes/figma/wana.figma.json",
                "themes/dtcg/wana.tokens.json",
            ):
                # JSON artifacts cannot carry generated banners.
                continue
            self.assertIn("GENERATED", content)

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
            data["Global"]["shadow"]["focus"]["$value"][0]["color"],
            "#9b540e59",
        )

        # Success is hardcoded from base.css because the scheme slot diverges.
        self.assertEqual(data["Color/Light"]["color"]["success"]["$value"], "#506e35")
        self.assertEqual(data["Color/Dark"]["color"]["success"]["$value"], "#98be84")

    def test_noctalia_palette(self):
        import json

        files = gen.build()
        data = json.loads(files["themes/noctalia/Wana.json"])
        for variant in ("dark", "light"):
            v = data[variant]
            for role in gen.NOCTALIA_ROLES:
                self.assertTrue(v[role].startswith("#"), f"{role} in {variant} not hex")
            term = v["terminal"]
            self.assertEqual(len(term["normal"]), 8)
            self.assertEqual(len(term["bright"]), 8)
            self.assertTrue(term["background"].startswith("#"))
        # primary is the green accent (base0B)
        self.assertEqual(data["dark"]["mPrimary"].lower(), "#f29e5b")
        self.assertEqual(data["light"]["mPrimary"].lower(), "#9b540e")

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
