#!/usr/bin/env python3
"""Consumption contract: the DTCG artifact and the slot_map.

`themes/dtcg/wana.tokens.json` (W3C DTCG) is what external design tools consume;
Penpot has its own file, checked in test_gen.py. It is built from tools/proposals.json D-light/D-dark, the ratified role source that
test_drift.py keeps in parity with schemes/*.yaml and tokens/base.css.

`slot_map` in schemes/*.yaml lets the studio re-import the canonical schemes
without losing the Wana role mapping; tools/gen.py ignores it (it reads only
`palette`).
"""

import json
import os
import sys
import unittest

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")

ROLES = [
    "bg",
    "bg-dim",
    "surface",
    "overlay",
    "border",
    "faint",
    "muted",
    "text",
    "accent",
    "success",
    "warning",
    "error",
    "info",
]

DTCG = "themes/dtcg/wana.tokens.json"

# Wana role -> base24 slot. `purple` is absent on purpose: base0E is magenta.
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

SCHEME_FILES = ("wana-dark.yaml", "wana-light.yaml")


def read_scheme(fname: str) -> dict:
    with open(os.path.join(ROOT, "schemes", fname)) as f:
        return yaml.safe_load(f)


class TestSlotMap(unittest.TestCase):
    def test_slot_map_is_the_role_contract(self):
        for fname in SCHEME_FILES:
            data = read_scheme(fname)
            self.assertEqual(data.get("slot_map"), EXPECTED_SLOT_MAP, fname)

    def test_the_canon_carries_the_same_map(self):
        for variant in ("dark", "light"):
            with open(os.path.join(ROOT, "palette", f"wana-{variant}.json")) as f:
                self.assertEqual(json.load(f)["slot_map"], EXPECTED_SLOT_MAP, variant)

    def test_slot_map_has_no_purple(self):
        for fname in SCHEME_FILES:
            self.assertNotIn("purple", read_scheme(fname).get("slot_map", {}), fname)

    def test_slot_map_targets_exist_in_palette(self):
        for fname in SCHEME_FILES:
            data = read_scheme(fname)
            for role, slot in data["slot_map"].items():
                self.assertIn(slot, data["palette"], f"{fname}: {role} -> {slot}")


class TestArtifactsAreBuilt(unittest.TestCase):
    def test_build_emits_dtcg(self):
        files = gen.build()
        self.assertIn(DTCG, files)


class TestDtcgArtifact(unittest.TestCase):
    def setUp(self):
        self.doc = json.loads(gen.build()[DTCG])

    def test_schema_and_color_groups(self):
        self.assertEqual(
            self.doc["$schema"],
            "https://design-tokens.github.io/community-group/format/",
        )
        for mode in ("light", "dark"):
            colors = self.doc["color"][mode]
            self.assertEqual(sorted(colors), sorted(ROLES), mode)
            for role, token in colors.items():
                self.assertEqual(token["$type"], "color", f"{mode}.{role}")
                self.assertRegex(token["$value"], r"^#[0-9a-f]{6}$", f"{mode}.{role}")

    def test_space_and_radius_dimensions(self):
        self.assertEqual(self.doc["space"]["m"]["$type"], "dimension")
        self.assertEqual(self.doc["space"]["m"]["$value"], "1rem")
        self.assertEqual(self.doc["space"]["2xl"]["$value"], "4rem")
        self.assertEqual(self.doc["radius"], {"$type": "dimension", "$value": "0.25rem"})


class TestLightWarningValue(unittest.TestCase):
    def test_artifacts_ship_the_gamut_clamped_warning(self):
        files = gen.build()
        dtcg = json.loads(files[DTCG])
        self.assertEqual(dtcg["color"]["light"]["warning"]["$value"], "#805e0b")


if __name__ == "__main__":
    unittest.main(verbosity=2)
