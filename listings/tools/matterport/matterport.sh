#!/usr/bin/env bash
# Archive a Matterport tour and turn it into a 3D model and measured floor plans.
#
# Usage (inside `nix develop`, after `bun install`):
#   listings/tools/matterport/matterport.sh <model-id> <out-dir> [step...]
#   e.g. listings/tools/matterport/matterport.sh Tts31VHxfr8 listings/7279-snake/matterport
# Steps (default: all, in order): download export3d features blueprint model render preview
# Scratch files go to ${MATTERPORT_WORK:-$TMPDIR/matterport-<model-id>}.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
[ $# -ge 2 ] || { sed -n '2,9p' "$0" | sed 's/^# \{0,1\}//'; exit 2; }
id=$1; out=$2; shift 2
steps=("$@"); [ ${#steps[@]} -gt 0 ] || steps=(download export3d features blueprint model render preview)
work=${MATTERPORT_WORK:-${TMPDIR:-/tmp}/matterport-$id}
mkdir -p "$out" "$work"
for step in "${steps[@]}"; do
  echo "== $step"
  case $step in
    download)  python3 -I "$here/download.py" "$id" "$out" "$work" ;;
    export3d)  node "$here/export3d.mjs" "$work" "$out" ;;
    features)  python3 -I "$here/features.py" "$out" "$work" ;;
    blueprint) python3 -I "$here/blueprint.py" "$out" ;;
    model)     python3 -I "$here/model3d.py" "$out" ;;
    render)    "$here/render.sh" "$out" ;;
    preview)   python3 -I "$here/preview.py" "$out" "$work" ;;
    *) echo "unknown step: $step" >&2; exit 2 ;;
  esac
done
echo "review: $work/review/*.png (window detections), $out/plans/floor-plans.pdf"
