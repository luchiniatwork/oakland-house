"""Step 1: archive a public Matterport tour and fetch what the 3D and plan steps need.

Usage: python3 -I download.py <model-id> <out-dir> <work-dir>

<out-dir> (kept with the listing):
  panos/                      one 8192x4096 equirectangular JPEG per scan position
  photos/                     the stills Matterport serves (highlight reel, hero, room shots)
  3d/*.dam, 3d/texture_*.jpg  Matterport's own mesh format, as served
  model.json                  floors (with elevations), rooms, scan positions, photo list
  plans/room-bounds.json      Matterport's wall / doorway / room model (what the plans are drawn from)
  plans/matterport-renders/   Matterport's auto-rendered measure plans and top-down views
<work-dir> (scratch):
  faces/  pano cube faces;  tiles/  finest-LOD glTF chunks + KTX2 textures (input to export3d.mjs)

Files that already exist are never downloaded again. Hand edits to model.json
(pano names, room labels, extra notes) are carried over on re-runs.
"""
import json
import os
import re
import statistics
import subprocess
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor

SID, OUT, WORK = sys.argv[1], sys.argv[2], sys.argv[3]
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
GRAPH = "https://my.matterport.com/api/mp/models/graph"

Q_MODEL = """query GetModel($modelId: ID!) { model(id: $modelId) { id name created
  assets { meshes { id status filename format resolution url } textures { id status format resolution quality urlTemplate }
           floorplans { status format floor { id } url } tilesets { status urlTemplate } }
  floors { id label sequence }
  rooms { id label floor { id } classifications { id label } dimensionEstimates { area width depth height units } }
  locations { id index floor { id } room { id } position { x y z }
    pano { id skyboxes { resolution status urlTemplate } } } } }"""

DIMS = ("dimensionEstimates(units: metric) { area areaIndoor areaIndoorWithWalls width depth height lowerElevation units "
        "widthData { points { x y } } depthData { points { x y } } }")
Q_BOUNDS = """query Q($modelId: ID!) { model(id: $modelId) {
  floors { id label sequence meshId
    %s
    vertices { id position { x y } }
    edges { id type thickness centerLineBias vertices { id } openings { id type width height lowerElevation relativeCenter } }
    rooms { id index label meshId classifications { label } %s
      dimensions(units: metric) { areaFloor areaFloorIndoor areaCeiling areaWall width depth height volume }
      ceiling { minHeight maxHeight }
      boundary { edges { id } } holes { edges { id } } }
  } } }""" % (DIMS, DIMS)


def req(url, data=None):
    headers = {"User-Agent": UA}
    if data is not None:
        headers["Content-Type"] = "application/json"
        data = json.dumps(data).encode()
    with urllib.request.urlopen(urllib.request.Request(url, data=data, headers=headers), timeout=60) as resp:
        return resp.read()


def graph(query):
    r = json.loads(req(GRAPH, {"operationName": "GetModel" if "GetModel" in query else "Q",
                               "variables": {"modelId": SID}, "query": query}))
    if r.get("errors"):
        raise SystemExit(f"Matterport API error: {r['errors'][0].get('message')}")
    return r["data"]["model"]


def fetch(url, path):
    if os.path.exists(path) and os.path.getsize(path) > 0:
        return path
    body = req(url)
    with open(path, "wb") as f:
        f.write(body)
    return path


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", (s or "").lower()).strip("-") or "unlabeled"


def main():
    for d in ("panos", "photos", "3d", "plans/matterport-renders"):
        os.makedirs(os.path.join(OUT, d), exist_ok=True)
    for d in ("faces", "tiles"):
        os.makedirs(os.path.join(WORK, d), exist_ok=True)

    model = graph(Q_MODEL)
    player = json.loads(req(f"https://my.matterport.com/api/v1/player/models/{SID}/"))
    prev_path = os.path.join(OUT, "model.json")
    prev = json.load(open(prev_path)) if os.path.exists(prev_path) else {}
    prev_locs = {l["index"]: l for l in prev.get("locations", [])}

    floors = {f["id"]: f for f in model["floors"]}
    rooms = {r["id"]: r for r in model["rooms"]}

    def room_label(rid):
        r = rooms.get(rid)
        if not r:
            return None
        return r["label"] or ", ".join(c["label"] for c in r["classifications"]) or None

    # --- panoramas: 2k cube faces -> 8192x4096 equirectangular -------------
    locs = sorted(model["locations"], key=lambda l: l["index"])
    names, jobs = {}, []
    for l in locs:
        fl = floors[l["floor"]["id"]]["label"] if l.get("floor") else "no-floor"
        p = prev_locs.get(l["index"])
        if p and os.path.exists(os.path.join(OUT, p["file"])):
            names[l["index"]] = (p["file"], p.get("room"))           # keep hand-edited names
            continue
        rl = room_label((l.get("room") or {}).get("id"))
        names[l["index"]] = (f"panos/{l['index']:02d}-{slug(fl)}-{slug(rl)}.jpg", rl)
        sky = next(s for s in l["pano"]["skyboxes"] if s["resolution"] == "2k" and s["status"] == "available")
        for face in range(6):
            jobs.append((sky["urlTemplate"].replace("<face>", str(face)), os.path.join(WORK, "faces", f"{l['id']}_{face}.jpg")))
    with ThreadPoolExecutor(8) as ex:
        list(ex.map(lambda j: fetch(*j), jobs))
    loc_meta = []
    for l in locs:
        rel, rl = names[l["index"]]
        dst = os.path.join(OUT, rel)
        if not os.path.exists(dst):
            cmd = ["ffmpeg", "-loglevel", "error", "-y"]
            for i in range(6):
                cmd += ["-i", os.path.join(WORK, "faces", f"{l['id']}_{i}.jpg")]
            # Matterport skybox faces: 0 up, 1 front, 2 right, 3 back, 4 left, 5 down (checked visually).
            cmd += ["-filter_complex", "hstack=inputs=6,v360=input=c6x1:output=e:in_forder=ufrbld:w=8192:h=4096:interp=lanczos",
                    "-q:v", "3", dst]
            subprocess.run(cmd, check=True)
        loc_meta.append({"index": l["index"], "file": rel, "floor": floors[l["floor"]["id"]]["label"] if l.get("floor") else None,
                         "room": rl, "roomId": (l.get("room") or {}).get("id"), "position": l["position"]})
    print(f"panos: {len(loc_meta)}", flush=True)

    # --- stills --------------------------------------------------------------
    img_meta = []
    for i, im in enumerate(player["images"]):
        label = re.sub(r"^\d{2}\.\d{2}\.\d{4}_\d{2}\.\d{2}\.\d{2}_?", "", im["name"]) or "hero"
        name = f"{i:02d}-{im['category']}-{slug(label)}.jpg"
        fetch(im["signed_src"], os.path.join(OUT, "photos", name))
        img_meta.append({"file": f"photos/{name}", "category": im["category"], "name": im["name"],
                         "width": im["width"], "height": im["height"], "created": im["created"],
                         "isHero": im.get("is_hero", False) or im["sid"] == player.get("icon")})
    print(f"photos: {len(img_meta)}", flush=True)

    # --- Matterport mesh as served (.dam + textures) --------------------------
    mesh_meta = []
    for m in model["assets"]["meshes"]:
        if m["status"] == "available" and m["url"]:
            fetch(m["url"], os.path.join(OUT, "3d", m["filename"]))
            mesh_meta.append({"file": f"3d/{m['filename']}", "format": m["format"], "resolution": m["resolution"]})
    ntex = 0
    tex = next((t for t in model["assets"]["textures"] if t["id"] == "50k-high"), None)
    while tex:
        try:
            fetch(tex["urlTemplate"].replace("<texture>", f"{ntex:03d}"), os.path.join(OUT, "3d", f"texture_50k_high_{ntex:03d}.jpg"))
        except Exception:
            break
        ntex += 1

    # --- 3D tiles: finest level of detail, for export3d.mjs --------------------
    ts = next((t for t in model["assets"]["tilesets"] if t["status"] == "available"), None)
    if ts:
        get = lambda f: req(ts["urlTemplate"].replace("<file>", f))
        tileset = json.loads(get("tileset.json"))
        leaves = []

        def walk(n):
            kids = n.get("children") or []
            if not kids and (n.get("content") or {}).get("uri"):
                leaves.append(n["content"]["uri"])
            for k in kids:
                walk(k)
        walk(tileset["root"])
        for uri in leaves:
            dst = os.path.join(WORK, "tiles", os.path.basename(uri))
            if not os.path.exists(dst):
                open(dst, "wb").write(get(uri))
            b = open(dst, "rb").read()
            L = int.from_bytes(b[12:16], "little")
            for im in json.loads(b[20:20 + L]).get("images", []):
                if im.get("uri"):
                    t = os.path.join(WORK, "tiles", im["uri"])
                    if not os.path.exists(t):
                        open(t, "wb").write(get(os.path.join(os.path.dirname(uri), im["uri"])))
        print(f"3d tiles: {len(leaves)} finest-level chunks", flush=True)

    # --- room-bounds model + Matterport's own plan renders ---------------------
    bounds = graph(Q_BOUNDS)
    with open(os.path.join(OUT, "plans", "room-bounds.json"), "w") as f:
        json.dump(bounds, f, indent=1)
        f.write("\n")
    for fp in model["assets"]["floorplans"]:
        m = re.search(r"/render/(measureplan_imperial_room|colorplan)_(\d+)\.jpg", fp["url"] or "")
        if fp["status"] != "available" or not m or not fp.get("floor"):
            continue
        kind = "measureplan" if m.group(1).startswith("measure") else "topdown"
        fetch(fp["url"], os.path.join(OUT, "plans", "matterport-renders", f"{slug(floors[fp['floor']['id']]['label'])}-{kind}.jpg"))

    # --- metadata (no signed URLs) --------------------------------------------
    elev = {}
    for f in model["floors"]:
        zs = [l["position"]["z"] for l in locs if (l.get("floor") or {}).get("id") == f["id"]]
        elev[f["id"]] = round(statistics.median(zs), 3) if zs else None
    meta = {k: v for k, v in prev.items() if k not in ("locations", "photos", "mesh", "textures", "floors", "rooms")}
    meta.update({
        "source": f"https://my.matterport.com/show/?m={SID}", "sid": SID, "name": model["name"], "created": model["created"],
        "modified": player.get("modified"), "presentedBy": player.get("presented_by"), "address": player.get("address"),
        "unitType": player.get("unit_type"),
        "floors": [{**f, "elevation": elev[f["id"]]} for f in sorted(model["floors"], key=lambda f: f["sequence"])],
        "rooms": [{"id": r["id"], "floor": floors[r["floor"]["id"]]["label"] if r.get("floor") else None,
                   "label": room_label(r["id"]), "dimensionEstimates": r["dimensionEstimates"]} for r in model["rooms"]],
        "locations": loc_meta, "photos": img_meta, "mesh": mesh_meta, "textures": ntex,
    })
    with open(prev_path, "w") as f:
        json.dump(meta, f, indent=2)
        f.write("\n")
    print("model.json, plans/room-bounds.json written", flush=True)


main()
