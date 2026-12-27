#!/usr/bin/env python3
"""Run: python3 tools/test_stylebot.py

What a page looks like needs a browser. These checks hold for every style,
including the sites behind a login that no script can open.
"""

import os
import re
import unittest

import color
import ports
import stylebot
from gen import _scheme

SCHEMES = {v: _scheme(v) for v in ("light", "dark")}
ROLES = {v: ports.roles(s) for v, s in SCHEMES.items()}
SOURCES = {
    name: open(os.path.join(stylebot.SOURCES, name), encoding="utf-8").read()
    for name in sorted(os.listdir(stylebot.SOURCES))
}
FILES = stylebot.build(SCHEMES)
HUES = ("accent", "success", "warning", "error", "info", "purple")


def rules(css: str):
    """(selector, {property: value}) for each innermost rule."""
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    for selector, body in re.findall(r"([^{};]+)\{([^{}]*)\}", css):
        decls = {}
        for d in body.split(";"):
            prop, _, val = d.partition(":")
            if val:
                decls[prop.strip()] = val.replace("!important", "").strip()
        yield selector.strip(), decls


class Sources(unittest.TestCase):
    def test_no_raw_colours(self):
        for name, css in SOURCES.items():
            body = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
            hexes = [
                v
                for _, d in rules(body)
                for v in d.values()
                if re.search(r"#[0-9a-fA-F]{3,8}\b|\brgba?\(\d", v)
            ]
            self.assertEqual(hexes, [], name)

    def test_faint_is_never_text(self):
        for name, css in SOURCES.items():
            for selector, decls in rules(css):
                self.assertNotIn("--wana-faint)", decls.get("color", ""), f"{name}: {selector}")

    def test_text_on_its_own_fill_is_readable(self):
        # A rule that sets both colours is a promise about the pair.
        use = re.compile(r"var\(--wana-([a-z0-9-]+)\)")
        for name, css in SOURCES.items():
            for selector, decls in rules(css):
                fg = use.fullmatch(decls.get("color", ""))
                bg = use.fullmatch(decls.get("background-color", decls.get("background", "")))
                if not (fg and bg) or re.search(r"-a\d+$", bg[1]):
                    continue
                for variant, role in ROLES.items():
                    r = color.contrast(stylebot.value(fg[1], role), stylebot.value(bg[1], role))
                    self.assertGreaterEqual(
                        r, 4.5, f"{name} {variant}: {fg[1]} on {bg[1]} is {r:.2f} in {selector}"
                    )

    def test_does_not_filter_the_page(self):
        for name, css in SOURCES.items():
            self.assertNotIn("invert(", css, name)


class Tints(unittest.TestCase):
    def test_text_on_tints(self):
        # Every failure at once: a palette change usually moves several.
        low = []
        for variant, role in ROLES.items():
            for hue in HUES:
                tint = stylebot.value(f"{hue}-tint", role)
                for fg in ("text", "muted"):
                    r = color.contrast(role[fg], tint)
                    if r < 4.5:
                        low.append(f"{variant} {fg} on {hue}-tint: {r:.2f}")
        self.assertEqual(low, [])


class Compiled(unittest.TestCase):
    def test_every_file_has_both_themes(self):
        for path, css in FILES.items():
            with self.subTest(path):
                self.assertIn("color-scheme: light;", css)
                self.assertIn("color-scheme: dark;", css)
                self.assertEqual(css.count("{"), css.count("}"))
                self.assertNotRegex(css, r"@[a-z-]+[@/:]|@vars|@site")

    def test_every_colour_used_is_defined(self):
        for path, css in FILES.items():
            defined = set(re.findall(r"--wana-([a-z0-9-]+):", css))
            used = set(re.findall(r"var\(--wana-([a-z0-9-]+)\)", css))
            self.assertEqual(used - defined, set(), path)

    def test_a_domain_belongs_to_one_source(self):
        seen = [d for css in SOURCES.values() for d in stylebot.HEADER.match(css)[1].split()]
        self.assertEqual(len(seen), len(set(seen)))

    def test_bad_sources_are_refused(self):
        roles = ROLES
        for bad in (
            "a { color: red }",
            "/* @site x.test\n * name: X\n */\n",
            "/* @site x.test\n * name: X\n * auto: :root\n */\na { color: var(--wana-nope); }",
            "/* @site x.test\n * name: X\n * auto: :root\n */\n@vars {\n  nope: --x;\n}\n",
        ):
            with self.assertRaises(ValueError):
                stylebot.compile_site(bad, roles)


if __name__ == "__main__":
    unittest.main()
