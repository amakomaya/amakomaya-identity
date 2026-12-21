#!/usr/bin/env bash
# Regenerate every Amakomaya brand asset, then validate.
# Usage: ./scripts/build_all.sh          (uses .venv/bin/python if present, else python3)
set -euo pipefail
cd "$(dirname "$0")"
PY="${PYTHON:-$( [ -x ../.venv/bin/python ] && echo ../.venv/bin/python || echo python3 )}"
command -v rsvg-convert >/dev/null || { echo "rsvg-convert missing: brew install librsvg (or apt install librsvg2-bin)"; exit 1; }
command -v magick >/dev/null || { echo "ImageMagick missing: brew install imagemagick"; exit 1; }
export FONTCONFIG_FILE="$PWD/fonts.conf"   # makes /fonts available to PNG previews

for step in build_tokens build_logos build_official build_stamp build_social build_graphics build_icons build_illustrations build_templates validate; do
  echo "▸ $step"
  "$PY" "$step.py"
done
echo "Done. Rebuild the website with: (cd web && npm run build)"
