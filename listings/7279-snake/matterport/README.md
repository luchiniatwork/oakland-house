# 7279 Snake Rd — Matterport tour archive

| | |
|---|---|
| Tour | https://my.matterport.com/show/?m=Tts31VHxfr8 |
| Model | `Tts31VHxfr8` — "7279 Snake Road, Oakland", presented by Open Homes |
| Scanned | 2026-11-11 (model created 2026-11-12 03:27 UTC), staged, 3 days before the 11/14 listing |
| Linked from | MLS 41153843 ($998K listing) as its virtual tour, on IDX mirrors (theknightgroupla.com, crowncoastalhomes.com); not on Compass |
| Downloaded | 2026-12-08, public model, no password |

Listing tours usually come down after close. This copy keeps the house as
marketed: the staged, finished flip on 11/11.

## Contents

| Path | What |
|---|---|
| `panos/` | 39 × 360° panoramas, one per scan position. Equirectangular JPEG, 8192×4096, converted from Matterport's 2048 px cube faces (no resolution lost). The blurred patch at the bottom is where Matterport hides the tripod. |
| `photos/` | 23 stills Matterport served: 8 highlight-reel shots (`tour`, ~760 px wide), the hero shot (`user`, 3034×1707), 14 auto-generated room shots (`auto`, 2880×1620) including the dollhouse view. |
| `3d/model.glb` | **The 3D model in a standard format.** One textured glTF file (meters, Y up). Opens in Blender, Windows 3D Viewer, macOS Reality Converter, three.js, <https://gltf-viewer.donmccurdy.com>. |
| `3d/obj/` | The same model as OBJ + MTL + 5 JPEG textures, for tools without glTF import (SketchUp, older CAD). Keep the files together. |
| `3d/preview.jpg` | Cutaway render of both levels from the exported OBJ (a check that geometry and textures are intact). |
| `3d/clean/model.glb` | **Clean architectural 3D model** built from the floor-plan data: walls to the real ceiling heights (sloped in the main bedroom), doors, windows with glass, the continuous deck glass wall, mirror closet doors, floors, kitchen counters and raised bar, and the stair (15 risers, read from the scan). 209 KB, same frame as `model.glb`. Validates clean (Khronos glTF validator: 0 errors, 0 warnings). |
| `3d/clean/model.obj` | The same, as OBJ + MTL (colors, no textures). |
| `3d/clean/preview.jpg` | Renders of the clean model: each level, then the whole house. |
| `3d/*.dam`, `3d/texture_50k_high_*.jpg` | The mesh in Matterport's own format, as served. Kept as the source; use `model.glb` instead. |
| `plans/floor-plans.pdf` | **Measured floor plans**, 2 sheets (A-1 main level, A-2 lower level), 3/16" = 1'-0" on Letter landscape. Walls, doorways, windows and glass doors with widths, kitchen counters and raised bar with heights, room names with W × D and area, room schedule, exterior wall lengths, overall dimensions, scale bar. |
| `plans/A-*.svg` | The same sheets as vector SVG. |
| `plans/A-*.dxf` | CAD version per level (DXF R12, **inches**, Matterport model origin). Layers: `A-WALL`, `A-DOOR`, `A-GLAZ` (windows, glass doors), `A-FLOR-CASE` (counters), `A-AREA-CENTERLINE` (room outlines), `A-ANNO-TEXT`, `A-ANNO-DIMS`. |
| `plans/plan-config.json` | Sheet order and titles, plus three openings checked by hand against the panoramas (see below). |
| `plans/features.json` | Windows, glass doors and counters detected from the 3D scan, plus the overrides. |
| `plans/room-bounds.json` | Matterport's room-boundary data behind the plans: wall centerlines, thickness, doorways, room outlines, dimensions, ceiling heights. |
| `plans/matterport-renders/` | Matterport's own auto-rendered plans per floor: dimensioned "measure plans" (the Floor 1 room table is cut off in Matterport's image) and top-down photo views. |
| `model.json` | Floors, rooms with Matterport's area estimates, scan positions (model coordinates, meters) mapped to pano files, and the photo list. No download links: they expire after ~10 minutes. |

Panoramas open as flat images in any image viewer. Any 360° photo viewer
shows them as walk-around views.

The images, PDF and 3D files are stored in Git LFS. The README, JSON, SVG,
DXF and MTL files are plain git. See [docs/git-lfs.md](../../../docs/git-lfs.md).

## Floor plans and 3D model

Made with [`listings/tools/matterport`](../../tools/matterport/README.md):

```sh
listings/tools/matterport/matterport.sh Tts31VHxfr8 listings/7279-snake/matterport
```

**Walls, doorways** come from Matterport's room-boundary model (wall
centerlines with thickness, doorways, room outlines).

**Room dimensions** (red): every room, wall face to wall face, one line per
leg of an L-shaped room (main bedroom: 13'2" along the closet, 10'9" past it;
kitchen/living: 23'6" through the galley, 20'3" past the bathroom). Where
Matterport measured a room itself, the numbers match.

**Windows and glass doors** are not in Matterport's data. They were detected
from the textured 3D scan and checked against the panoramas:

| Level | Room | Openings |
|---|---|---|
| Main | Kitchen / living | One continuous glass wall to the deck, corner to corner (3'10" + the 2'11" deck door + 14'0"); narrow window right of the front door (2'0"); back door at the end of the galley (2'10") |
| Main | Bedroom M2 | Window (5'0"); French glass doors to the deck (6'1"); mirrored sliding closet doors (7'9") |
| Main | Staircase M5 | Narrow window (1'5") |
| Lower | Living room L1 | Two windows (3'10", 6'2") |
| Lower | Bedrooms L2, L3 | One window each (5'4", 5'3") |

Hand corrections in `plans/plan-config.json`, each checked against the panoramas:

- **Deck glass wall.** Matterport's wall model puts a 0.73 × 0.40 m bump in the
  middle of the living room's deck-side glass, which reads as a pillar and splits
  the glass in two. The wall is drawn straight and glazed end to end, keeping the
  deck door.
- **Main-bedroom closet (M6).** Matterport has no room here: with the mirrored
  doors closed, the scanner saw a reflected room instead. The closet is drawn
  from the walls around it, about 1'9" deep along the doors and 3'0" at the
  hallway end, 9'3" long. Its back wall was never scanned and is assumed to be in
  line with the bedroom's back wall. The area (≈19 sq ft) is an estimate and is
  not in Matterport's totals.
- **Three openings the scan textures too poorly to detect:** the narrow window by
  the front door, the stair window (both flat on the wall plane, like framed
  art), and the galley back door (Matterport doesn't mark it as a doorway; the
  scan saw only its glass panel).

Window widths include the frame (±10 cm).

**Kitchen**: a galley with counters on both sides (3'2" and 3'1" high) and a
raised bar (4'0" high) on the living-room side that separates the kitchen from
the living/dining area, returning along the dining end.

**3D model.** Matterport's player streams the mesh as 3D Tiles: 12 glTF chunks
in 4 levels of detail, Draco-compressed, with KTX2 (Basis) textures.
`model.glb` merges the 5 most detailed chunks (39,463 triangles, 5 × 2048 px
textures), decompresses them and converts the textures to JPEG. That's the
most detail Matterport serves publicly. The ~500k-triangle OBJ export is
locked behind the owner's paid MatterPak.

Checks: the wall-bias convention was confirmed against a cross-section of the
mesh; the DXF files open with 0 errors in ezdxf, and their wall extents match the
overall dimensions on the sheets (46'3", 44'6").

## Scan positions

File names are `NN-floor-room.jpg`. `NN` is Matterport's scan index. Room
names come from Matterport's automatic classification.

| Level | Scans |
|---|---|
| Floor 2: main/entry level | 20–22 stairs · 23–29 kitchen/living · 30, 32 hallway · 31 bathroom · 33–36 bedroom · **38 rear deck** |
| Floor 1: lower level | 09–13 living (family) room · 01, 02, 06 bedrooms · 05 bathroom · 03, 04, 07, 08, 14 hallways · 00, 15 closets · 16–19 stairs · **37 back yard** |

## Matterport room-area estimates

Automatic estimates of floor area inside the walls. Not an ANSI or appraisal
measurement. Square feet.

| Level | Room | Area | W × D (ft) | Ceiling (ft) |
|---|---|---:|---|---:|
| Floor 2 | Kitchen / living | 381 | — | — |
| Floor 2 | Bedroom | 240 | — | — |
| Floor 2 | Staircase | 44 | 3.5 × 12.5 | — |
| Floor 2 | Bathroom | 26 | 4.7 × 5.5 | 8.9 |
| Floor 2 | Hallway | 21 | 7.4 × 2.9 | 8.7 |
| Floor 1 | Living (family) room | 255 | — | 8.3 |
| Floor 1 | Bedroom | 180 | 11.6 × 15.5 | 8.2 |
| Floor 1 | Bedroom | 87 | 8.5 × 10.3 | 8.1 |
| Floor 1 | Staircase | 64 | 3.4 × 18.8 | — |
| Floor 1 | Closet | 47 | 12.3 × 3.8 | 7.2 |
| Floor 1 | Hallway | 47 | 8.1 × 5.8 | 7.2 |
| Floor 1 | Hallway | 43 | 13.2 × 3.3 | 8.3 |
| Floor 1 | Bathroom | 38 | 7.6 × 5.0 | 7.3 |
| Floor 1 | Closet | 20 | 3.9 × 5.2 | 7.0 |
| Floor 1 | Hallway | 13 | 3.2 × 4.0 | 7.0 |
| | **Total** | **≈1,505** | Floor 2 ≈711 · Floor 1 ≈794 | |

The total counts the stairwell on both levels and leaves out two small
"void" areas (14 sq ft). These are floor areas inside the walls.

Matterport's room-boundary data also gives each level's area **including
walls**: 933 sq ft (lower) + 815 sq ft (main) = **1,748 sq ft**, against
1,505 sq ft inside the walls. Recorded living area is usually measured to the
outside of the walls, so 1,748 is the closer comparison. It sits near the MLS
figure (1,725, "Measured") and well above the public record (1,585, SFLS).
It is still a scan estimate with the stairwell counted on both levels, not an
ANSI Z765 or appraisal measurement.

## How it was made

Matterport's public showcase API (`/api/mp/models/graph` for scan positions,
rooms and mesh; `/api/v1/player/models/<id>/` for the stills) returns
short-lived signed links. Each panorama is six cube faces (`skybox0`–`5` =
up, front, right, back, left, down), joined with:

```sh
ffmpeg -i f0.jpg … -i f5.jpg -filter_complex \
  "hstack=inputs=6,v360=input=c6x1:output=e:in_forder=ufrbld:w=8192:h=4096:interp=lanczos" \
  -q:v 3 pano.jpg
```
