"""Hand corrections to Matterport's room-bounds model, from plan-config.json (shared by features/blueprint).

"walls": [
  {"replace": [edge ids...], "id": "deck-glass-wall", "note": "..."}
      A chain of walls becomes one straight wall between the chain's two ends (e.g. a bump
      Matterport put into a straight glass wall). The first listed edge's free end is the new
      wall's start. Matterport doorways on the old walls are carried over.
  {"add": [[x, y], ...], "id": "closet-back", "floor": "Floor 2", "thickness": 0.16, "note": "..."}
      New walls along a polyline (model meters), e.g. a wall the scan never saw. Points within
      5 cm of an existing corner snap to it. Edge ids are "<id>-1", "<id>-2", ...
],
"spaces": [
  {"floor": "Floor 2", "name": "Closet", "edges": [edge ids...], "note": "..."}
      An unscanned space (closet behind closed doors) enclosed by these walls. It is drawn and
      numbered like a room, and its walls stop counting as exterior.
]
"""
import math


def apply(bounds, config):
    floors = {f["label"]: f for f in bounds["floors"]}
    for w in config.get("walls", []):
        if "replace" in w:
            f = next(f for f in bounds["floors"] if any(e["id"] == w["replace"][0] for e in f["edges"]))
            _replace(f, w)
        elif "add" in w:
            _add(floors[w["floor"]], w)
    for k, s in enumerate(config.get("spaces", [])):
        f = floors[s["floor"]]
        known = {e["id"] for e in f["edges"]}
        missing = [e for e in s["edges"] if e not in known]
        if missing:
            raise SystemExit(f"plan-config space {s['name']!r}: unknown edges {missing}")
        f["rooms"].append({"id": f"space-{k}", "index": 1000 + k, "label": s["name"], "space": True, "note": s.get("note", ""),
                           "classifications": [{"label": s["name"]}], "boundary": {"edges": [{"id": e} for e in s["edges"]]},
                           "holes": None, "dimensionEstimates": {}, "dimensions": {}, "ceiling": None})
    return bounds


def _pos(f):
    return {v["id"]: (v["position"]["x"], v["position"]["y"]) for v in f["vertices"]}


def _replace(f, w):
    V = _pos(f)
    old = [e for e in f["edges"] if e["id"] in w["replace"]]
    if len(old) != len(w["replace"]):
        raise SystemExit(f"plan-config wall {w['id']!r}: unknown edges in 'replace'")
    count = {}
    for e in old:
        for v in e["vertices"]:
            count[v["id"]] = count.get(v["id"], 0) + 1
    ends = [v for v, c in count.items() if c == 1]
    if len(ends) != 2:
        raise SystemExit(f"plan-config wall {w['id']!r}: 'replace' edges do not form one chain")
    first = next(e for e in old if e["id"] == w["replace"][0])
    a = next(v["id"] for v in first["vertices"] if v["id"] in ends)
    b = next(v for v in ends if v != a)
    pa, pb = V[a], V[b]
    L = math.hypot(pb[0] - pa[0], pb[1] - pa[1])
    d = ((pb[0] - pa[0]) / L, (pb[1] - pa[1]) / L)
    openings = []
    for e in old:                                   # carry Matterport doorways over (projected)
        q0, q1 = V[e["vertices"][0]["id"]], V[e["vertices"][1]["id"]]
        Le = math.hypot(q1[0] - q0[0], q1[1] - q0[1])
        for o in e["openings"] or []:
            c = (q0[0] + (q1[0] - q0[0]) * o["relativeCenter"], q0[1] + (q1[1] - q0[1]) * o["relativeCenter"])
            u = (c[0] - pa[0]) * d[0] + (c[1] - pa[1]) * d[1]
            openings.append({**o, "relativeCenter": u / L})
    lengths = sorted(((math.hypot(V[e["vertices"][1]["id"]][0] - V[e["vertices"][0]["id"]][0],
                                  V[e["vertices"][1]["id"]][1] - V[e["vertices"][0]["id"]][1]), e) for e in old), key=lambda x: -x[0])
    main = lengths[0][1]                            # thickness/bias of the longest replaced wall
    new = {"id": w["id"], "type": "wall", "thickness": main["thickness"], "centerLineBias": main["centerLineBias"],
           "vertices": [{"id": a}, {"id": b}], "openings": openings, "edited": w.get("note", "replaced")}
    gone = set(w["replace"])
    f["edges"] = [e for e in f["edges"] if e["id"] not in gone] + [new]
    for r in f["rooms"]:
        for key in ("boundary", "holes"):
            reg = r.get(key)
            if reg and any(e["id"] in gone for e in reg["edges"]):
                reg["edges"] = [e for e in reg["edges"] if e["id"] not in gone] + [{"id": w["id"]}]


def _add(f, w):
    V = _pos(f)
    ids = []
    for k, (x, y) in enumerate(w["add"]):
        near = min(V.items(), key=lambda kv: math.hypot(kv[1][0] - x, kv[1][1] - y), default=None)
        if near and math.hypot(near[1][0] - x, near[1][1] - y) <= 0.05:
            ids.append(near[0])
        else:
            vid = f"{w['id']}-v{k}"
            f["vertices"].append({"id": vid, "position": {"x": x, "y": y}})
            V[vid] = (x, y)
            ids.append(vid)
    for k in range(len(ids) - 1):
        f["edges"].append({"id": f"{w['id']}-{k + 1}", "type": "wall", "thickness": w.get("thickness", 0.16),
                           "centerLineBias": 0.5, "vertices": [{"id": ids[k]}, {"id": ids[k + 1]}], "openings": [],
                           "edited": w.get("note", "added")})
