#!/usr/bin/env bash
# Push this repo after verifying generated files and tests, then list downstream
# consumers that pull from canon/ or tokens/.
#
#   nix develop -c scripts/release.sh
set -euo pipefail
cd "$(dirname "$0")/.."

[ "$(git branch --show-current)" = main ] || {
	echo "release from main only" >&2
	exit 1
}
[ -z "$(git status --porcelain)" ] || {
	echo "uncommitted changes: commit or stash them first" >&2
	exit 1
}

python3 scripts/gen.py --check
for t in tests/test_*.py; do
	python3 "$t"
done

git push origin main

cat <<'EOF'

Published. Downstream consumers pull from canon/ or tokens/:
  wana-userstyles  scripts/sync_palette.py (reads canon/palette-{light,dark}.json)
  wana.nvim        sync lua/wana/palette.lua from canon/palette-{light,dark}.json
  wana.yazi        sync flavor.toml/tmtheme.xml from canon/palette-{light,dark}.json
  Penpot           import tokens/penpot.tokens.json into "Wana - Design System"
  .dotfiles        scripts/sync-wana.py, modules/palette/schemes.nix
  fn-assets        logo/recolor.py (palette + broadcast accent #fe9d4a)
  dev-journey      src/styles/tokens-base.css (copy of tokens/base.css)
  themr-studio     built-in Wana presets
EOF
