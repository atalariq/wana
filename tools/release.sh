#!/usr/bin/env bash
# Push this repo and its standalone ports, then list who still has to update.
# Run it after tools/sync.py and a commit:
#
#   nix develop -c tools/release.sh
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
python3 tools/sync_palette.py --check
python3 tools/gen.py --check

git push origin main
tools/publish.sh all

cat <<'EOF'

Published. Copies outside this repo do not update themselves:
  .dotfiles      scripts/sync-wana.py, modules/palette/schemes.nix
  fn-assets      logo/recolor.py
  nvim.fn        config/nvim/colors/wana.lua
  dev-journey    src/styles/tokens-base.css
  themr-studio   the built-in Wana presets
EOF
