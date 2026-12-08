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
| `3d/` | The 3D mesh as served: Matterport `.dam` files (proprietary format) plus 3 texture sheets. Opening them needs Matterport's viewer or a third-party converter. The OBJ export is locked (paid). |
| `model.json` | Floors, rooms with Matterport's area estimates, scan positions (model coordinates, meters) mapped to pano files, and the photo list. No download links: they expire after ~10 minutes. |

Panoramas open as flat images in any image viewer. Any 360° photo viewer
shows them as walk-around views.

The images and `.dam` files are stored in Git LFS; `README.md` and
`model.json` are plain git. See [docs/git-lfs.md](../../../docs/git-lfs.md).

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
"void" areas (14 sq ft). These are floor areas inside the walls. Recorded
living area is usually measured from the outside walls, which typically adds
8-15%, so this total does not settle 1,585 (public record, SFLS) against
1,725 (MLS, "Measured").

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
