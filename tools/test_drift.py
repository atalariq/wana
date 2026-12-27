#!/usr/bin/env python3
"""Drift guard: colors shared between tokens/base.css, proposals.json (D-*),
and schemes/*.yaml must agree."""

import json, os, re, sys, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scheme import load

import sync_palette
from color import contrast, oklch_to_rgb, parse_oklch, rgb_to_hex

ROOT = os.path.join(os.path.dirname(__file__), "..")
SHARED = {  # web role -> base24 slot
    "bg": "base00",
    "surface": "base01",
    "overlay": "base02",
    "muted": "base03",
    "text": "base05",
    "error": "base08",
    "accent": "base09",
    "warning": "base0A",
    "success": "base0B",
    "info": "base0D",
}


def css_hex_comments(block):
    """role -> hex pulled from the '/* #rrggbb */' comments in a base.css block."""
    out = {}
    for role, hexv in re.findall(r"--(\w+):[^;]+;\s*/\*\s*(#[0-9a-fA-F]{6})", block):
        out[role] = hexv.lower()
    return out


class TestDrift(unittest.TestCase):
    def _check(self, scheme_file, proposal_key, block_pattern):
        with open(os.path.join(ROOT, "tokens", "base.css")) as f:
            css = f.read()
        block = re.search(block_pattern, css, re.DOTALL).group(1)
        css_roles = css_hex_comments(block)
        with open(os.path.join(ROOT, "tools", "proposals.json")) as f:
            prop = json.load(f)[proposal_key]
        s = load(os.path.join(ROOT, "schemes", scheme_file))
        for role, slot in SHARED.items():
            sv = s.hex(slot)
            self.assertEqual(
                sv,
                prop[role],
                f"{scheme_file}:{slot} vs proposals {proposal_key}:{role}",
            )
            # Every shared role carries a /* #hex */ comment in both blocks, so
            # the CSS check is mandatory — a missing comment is itself drift.
            self.assertIn(role, css_roles, f"{scheme_file}: no base.css hex for {role}")
            self.assertEqual(
                sv, css_roles[role], f"{scheme_file}:{slot} vs base.css {role}"
            )

    def test_light(self):
        # First ':root { ... }' block = the light token defaults.
        self._check("wana-light.yaml", "D-light", r":root\s*\{([^}]+)\}")

    def test_dark(self):
        # The @media dark block carries the hex comments; the bare
        # [data-theme="dark"] block does not, so parse the @media one.
        self._check(
            "wana-dark.yaml",
            "D-dark",
            r'prefers-color-scheme:\s*dark\)\s*\{\s*:root:not\(\[data-theme="light"\]\)\s*\{([^}]+)\}',
        )


def css_block(variant):
    """The explicit [data-theme=...] block: role -> rendered hex."""
    with open(os.path.join(ROOT, "tokens", "base.css")) as f:
        css = f.read()
    block = re.search(rf'\n\[data-theme="{variant}"\] \{{([^}}]+)\}}', css).group(1)
    return {
        role: rgb_to_hex(oklch_to_rgb(*parse_oklch(value)))
        for role, value in re.findall(r"--([\w-]+): (oklch\([^)]*\))", block)
    }


class TestRenderedColor(unittest.TestCase):
    """What the browser paints, not what the hex comment claims."""

    def test_oklch_renders_to_the_ratified_hex(self):
        with open(os.path.join(ROOT, "tools", "proposals.json")) as f:
            proposals = json.load(f)
        for variant in ("light", "dark"):
            expected = {
                k: v for k, v in proposals[f"D-{variant}"].items() if k != "_bgs"
            }
            self.assertEqual(css_block(variant), expected, variant)

    def test_hex_comments_match_the_declaration_beside_them(self):
        with open(os.path.join(ROOT, "tokens", "base.css")) as f:
            pairs = re.findall(r"(oklch\([^)]*\)); /\* (#[0-9a-f]{6})", f.read())
        self.assertEqual(len(pairs), 26)
        for value, hexv in pairs:
            self.assertEqual(rgb_to_hex(oklch_to_rgb(*parse_oklch(value))), hexv)

    def test_text_and_status_are_aa_on_every_page_ground(self):
        gaps = set()
        for variant in ("light", "dark"):
            colors = css_block(variant)
            for role in (
                "text", "muted", "accent", "success", "warning", "error", "info",
            ):
                for ground in ("bg", "bg-dim", "surface"):
                    if contrast(colors[role], colors[ground]) < 4.5:
                        gaps.add((variant, role, ground))
        self.assertEqual(gaps, set())


class TestCanon(unittest.TestCase):
    @unittest.skipUnless(
        os.path.isdir(sync_palette.palette_dir()), "canonical palette not on this machine"
    )
    def test_every_copy_matches_the_canon(self):
        stale = [rel for rel, (old, new) in sync_palette.build().items() if old != new]
        self.assertEqual(stale, [], "run tools/sync_palette.py")


if __name__ == "__main__":
    unittest.main(verbosity=2)
