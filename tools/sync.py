#!/usr/bin/env python3
"""Carry the canonical palette into everything this repo generates.

    nix develop -c python3 tools/sync.py

palette/wana-{light,dark}.json is the only place a colour is edited. This
script never writes those two files. It runs, and stops at the first failure:

    1. themr audit      contrast and gamut, before anything is written
    2. themr export     palette/: base24, base16, DESIGN.md, PROMPT.md
    3. sync_palette.py  tokens, schemes, site, README
    4. gen.py           themes/
    5. test_*.py        every test in tools/

Nothing leaves this machine; tools/release.sh publishes. Needs themr 0.8.0 or
newer on PATH, or THEMR_BIN.
"""

from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PALETTE = ROOT / "palette"
TOOLS = ROOT / "tools"
MIN_THEMR = (0, 8, 0)
TARGETS = {
    "base24": "base24.yaml",
    "base16": "base16.yaml",
    "design": "DESIGN.md",
    "prompt": "PROMPT.md",
}


def find_themr() -> str:
    themr = os.environ.get("THEMR_BIN") or shutil.which("themr")
    if not themr:
        sys.exit("themr not found: install it from themr-studio, or set THEMR_BIN")
    out = subprocess.run([themr, "--version"], capture_output=True, text=True).stdout
    found = re.search(r"(\d+)\.(\d+)\.(\d+)", out)
    if not found or tuple(map(int, found.groups())) < MIN_THEMR:
        need = ".".join(map(str, MIN_THEMR))
        sys.exit(f"{themr} is {out.strip() or 'unknown'}; need {need} or newer")
    return themr


def step(*cmd: str) -> None:
    print(f"\n$ {' '.join(cmd)}", flush=True)
    if subprocess.run(cmd, cwd=ROOT).returncode:
        sys.exit("sync stopped: the step above failed")


def main() -> None:
    themr = find_themr()
    sources = {v: PALETTE / f"wana-{v}.json" for v in ("light", "dark")}
    for path in sources.values():
        step(themr, "audit", "--native", str(path))
    for variant, path in sources.items():
        for target, suffix in TARGETS.items():
            out = subprocess.run(
                [themr, "export", "--native", str(path), "--target", target],
                capture_output=True, text=True,
            )
            if out.returncode:
                sys.exit(f"themr export {target} failed: {out.stderr.strip()}")
            (PALETTE / f"wana-{variant}.{suffix}").write_text(out.stdout)
    step(sys.executable, "tools/sync_palette.py")
    step(sys.executable, "tools/gen.py")
    for test in sorted(TOOLS.glob("test_*.py")):
        step(sys.executable, str(test.relative_to(ROOT)))
    print("\nOK. Review the diff, commit, then run tools/release.sh")


if __name__ == "__main__":
    main()
