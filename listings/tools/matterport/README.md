# Matterport → archive, 3D model, measured floor plans

Turns a public Matterport tour into files that outlive the listing:

- the tour's 360° panoramas and stills
- a textured 3D model of the scan in standard formats (glTF `.glb`, OBJ)
- a clean architectural 3D model built from the plan data: walls, doors,
  windows with glass, floors, counters, stairs (`.glb`, OBJ)
- measured floor plans (PDF, SVG, DXF): walls, doorways, windows, glass doors,
  mirror/sliding closet doors, kitchen counters, wall-to-wall dimensions of every
  room (each leg of an L-shaped room), areas, exterior wall lengths, room schedule

Example output: [`listings/7279-snake/matterport/`](../../7279-snake/matterport/README.md).

## Run it

```sh
nix develop                 # python3, node, ffmpeg, ktx, rsvg-convert, fonts
bun install                 # glTF Transform + Draco decoder (this workspace)
listings/tools/matterport/matterport.sh <model-id> listings/<slug>/matterport
```

`<model-id>` is the `m=` value of the tour link (`my.matterport.com/show/?m=Tts31VHxfr8`).
Steps run in order: `download export3d features blueprint model render preview`.
Name steps after the folder to run only those, e.g. `... blueprint render` after
editing `plan-config.json`. Scratch files go to `$TMPDIR/matterport-<model-id>`
(or `$MATTERPORT_WORK`). Files that already exist are never downloaded again.

Takes about 5 minutes for a 39-scan house, mostly building the panoramas.

## Steps

| Step | Script | Output |
|---|---|---|
| download | `download.py` | `panos/`, `photos/`, `3d/*.dam` + textures, `model.json`, `plans/room-bounds.json`, `plans/matterport-renders/` |
| export3d | `export3d.mjs` | `3d/model.glb`, `3d/obj/` (merged finest-LOD mesh, JPEG textures) |
| features | `features.py` | `plans/features.json` (windows, glass doors, counters); review sheets in the scratch folder |
| blueprint | `blueprint.py` | `plans/A-<n>-<level>.svg`, `plans/A-<n>-<level>.dxf` |
| model | `model3d.py` | `3d/clean/model.glb`, `3d/clean/model.obj` (clean model from the plan data) |
| render | `render.sh` | `plans/floor-plans.pdf` |
| preview | `preview.py` | `3d/preview.jpg` (scan, cutaway per level), `3d/clean/preview.jpg` (clean model per level + whole house) |

## Where the data comes from

All from the public tour, through Matterport's showcase APIs (no login):

- **Walls, doorways, rooms**: Matterport's room-boundary model
  (`model.floors { vertices edges rooms }` in its GraphQL API). Edges are wall
  centerlines with a thickness and a bias; rooms carry width/depth measurements,
  areas (inside walls and including walls) and ceiling heights. The ceiling
  heights come back in **feet** even when everything else is metric.
- **3D model**: the 3D Tiles the player streams (Draco-compressed glTF,
  KTX2/Basis textures). The finest level is merged and converted to plain
  glTF/OBJ. That's the most detail Matterport serves publicly; its ~500k-triangle
  OBJ export is locked behind the owner's paid MatterPak.
- **Windows and glass doors**: not in Matterport's data. `features.py` renders
  every exterior wall straight-on from the textured mesh. Matterport
  reconstructs glass as a flat plane set 4–30 cm into the wall, carrying the
  outdoor view. A column at window height is glass if it is recessed and
  textured, or shows bright sky. Art and plants sit on the wall plane; mirrors
  produce a deep, uneven "room" behind it.
- **Counters**: up-facing mesh surfaces at counter height (0.84–1.06 m) and
  raised-bar height (1.10–1.40 m) in rooms Matterport classifies as Kitchen,
  fitted as straight runs and L-shapes.
- **Clean 3D model** (`model3d.py`): built from the same data as the plans, not
  from the scan mesh. Walls are extruded from the wall model to the ceiling of
  the rooms beside them; a lower level's exterior walls run up to the next
  floor. Sloped ceilings use Matterport's ceiling measurements (two points with
  heights). Openings are cut through the walls: doorways at Matterport's heights,
  windows and glass doors with a glass pane, mirror doors as two panels. It adds
  15 cm floor slabs (none under an upper-level stairwell), counters at their
  measured height, and stair treads read from the scan in each staircase room.
  There are no ceilings or roof, so it is a dollhouse view. It uses the same
  frame and units as the scan model (meters, Y up), so the two overlay exactly.
  Window sill/head: `features.py` takes the rows through window height whose
  color differs from the wall's paint. Going up it skips muntins up to 10 cm;
  going down it stops at the sill board, so furniture below isn't counted. Or
  set `"sill"`/`"head"` on an override; otherwise 0.90/2.10 m.
- **Room dimensions** (red): clear spans, wall face to wall face, computed from
  the wall model. Along each axis the span is constant over "bands" of the room:
  one for a rectangle, one per leg of an L. The room's longest span each way is
  always drawn, plus every other leg at least 0.9 m deep. They match Matterport's
  own width/depth measurements where it has them. The label's W × D is the
  longest span each way.

## Check the detections, then fix them in `plan-config.json`

`features` writes one review sheet per level (`review/<Floor>.png` in the
scratch folder): the elevation of every exterior wall with its room, length and
Matterport edge id, and the detections boxed (magenta window, green glass door,
orange override). Compare them with the panoramas.

Windows the scan textures flat on the wall plane (dark or washed-out glass)
cannot be told apart from framed art, so they need an override. Overrides go in
`<out-dir>/plans/plan-config.json`, which also sets the sheet titles and order:

```json
{
  "title": "7279 SNAKE RD, OAKLAND CA 94611",
  "scanDate": "2026-11-11",
  "levels": [
    { "floor": "Floor 2", "title": "MAIN LEVEL", "roomPrefix": "M" },
    { "floor": "Floor 1", "title": "LOWER LEVEL", "roomPrefix": "L" }
  ],
  "openings": [
    { "edge": "3cgpq46yi8us1f5kir7w5m5kb", "kind": "window", "from": 2.85, "to": 3.45,
      "note": "Narrow window right of the front door (pano 24)." }
  ]
}
```

- `levels`: sheet order (A-1 first), title, room-number prefix.
- `openings`: `kind` is `window`, `glass door`, `door`, `mirror doors` (bypass
  sliding doors, e.g. mirrored closet doors) or `none` (removes a false
  detection). `from`/`to` are meters along the edge from its first vertex, the
  same scale as the review sheet (2.5 cm per pixel); leave both out for the whole
  wall. An override replaces any detection it overlaps; windows and glass doors
  skip Matterport doorways.
- `walls` (handled by `edits.py`) fixes Matterport's wall model:
  - `{"replace": [edge ids], "id": "deck-glass-wall"}` turns a chain of walls into
    one straight wall, for example where Matterport put a bump into a straight
    glass wall. Its doorways are carried over.
  - `{"add": [[x, y], ...], "id": "closet-back", "floor": "Floor 2"}` adds walls
    the scan never saw. Edge ids become `closet-back-1`, `-2`, ...
- `spaces`: `{"floor", "name": "Closet", "edges": [...]}` declares an unscanned
  space enclosed by those walls, such as a closet behind closed or mirrored doors
  (mirrors make the scanner see a reflected room instead). It is numbered and
  dimensioned like a room, with an estimated area.
- `sheetNotes`: extra lines for the notes block.

Model coordinates for `add` come from `plans/room-bounds.json` (vertex
positions, meters). Then re-run `features blueprint render`.

## Limits

- Matterport estimates, ~1% accuracy; not an ANSI Z765 or appraisal measurement.
- No door swings, window sill heights or window types in the data.
- Sill and head heights are estimated in `features.json` but not drawn.
- Floor elevations are the median scan position per floor (`model.json`).
