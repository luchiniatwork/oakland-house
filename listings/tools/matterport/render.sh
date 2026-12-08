#!/usr/bin/env bash
# Step 5: plans/A-*.svg -> plans/floor-plans.pdf (vector, fonts embedded), in sheet order.
# Usage: render.sh <out-dir>     needs rsvg-convert (librsvg); fonts via FONTCONFIG_FILE (set by the dev shell)
set -euo pipefail
cd "$1/plans"
if [ -z "${FONTCONFIG_FILE:-}" ]; then
  fonts=$(nix eval --raw nixpkgs#dejavu_fonts.outPath)/share/fonts
  export FONTCONFIG_FILE=$(mktemp)
  printf '<?xml version="1.0"?><!DOCTYPE fontconfig SYSTEM "fonts.dtd"><fontconfig><dir>%s</dir></fontconfig>' "$fonts" > "$FONTCONFIG_FILE"
fi
mapfile -t sheets < <(ls A-*.svg | sort -t- -k2,2n)
rsvg-convert -f pdf "${sheets[@]}" -o floor-plans.pdf
echo "plans/floor-plans.pdf: ${sheets[*]}"
