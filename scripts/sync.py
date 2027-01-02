#!/usr/bin/env python3
"""Audit the canonical palette, regenerate tokens/ & themes/, and run all tests.

    nix develop -c python3 scripts/sync.py

canon/palette-{light,dark}.json and canon/foundations.json are the only places
edited by hand. Nothing leaves this machine; scripts/release.sh publishes.
"""

from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CANON = ROOT / "canon"
TESTS = ROOT / "tests"
MIN_THEMR = (0, 8, 0)


def find_themr() -> str | None:
    themr = os.environ.get("THEMR_BIN") or shutil.which("themr")
    if not themr:
        return None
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
    if themr:
        for variant in ("light", "dark"):
            step(themr, "audit", "--native", str(CANON / f"palette-{variant}.json"))
    else:
        print("note: `themr` not on PATH — skipping `themr audit`")

    step(sys.executable, "scripts/gen.py", "--clean")
    step(sys.executable, "scripts/gen.py", "--check")
    for test in sorted(TESTS.glob("test_*.py")):
        step(sys.executable, str(test.relative_to(ROOT)))
    print("\nOK. Review the diff, commit, then run scripts/release.sh")


if __name__ == "__main__":
    main()
