"""Step: a clean architectural 3D model built from the plan data (not the scan mesh).

Usage: python3 -I model3d.py <out-dir>
Reads   plans/room-bounds.json (+ plan-config.json edits), plans/features.json, model.json,
        3d/obj/model.obj (only to read stair treads)
Writes  3d/clean/model.glb   glTF binary, meters, Y up, same frame as 3d/model.glb (they overlay)
        3d/clean/model.obj + model.mtl
What it builds, per level (floor elevation from model.json):
  walls     extruded from Matterport's wall model (centerline, thickness, bias) to the ceiling
            of the rooms beside them; exterior walls of a lower level run up to the next floor.
            Sloped ceilings come from Matterport's ceiling measurements (two points + heights).
  openings  doorways (Matterport heights), windows and glass doors (features.json sill/head, or
            "sill"/"head" in plan-config overrides, else 0.90/2.10 m) with a glass pane;
            mirror sliding doors as two panels.
  floors    a 15 cm slab under every room (none under an upper-level stairwell).
  counters  prisms to their measured height.
  stairs    treads read from the scan inside each staircase room that has a level above.
No ceilings or roof: it is a dollhouse model.
"""
import json
import math
import os
import struct
import sys

sys.dont_write_bytecode = True                        # no __pycache__ in the repo
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import edits  # noqa: E402

OUT = sys.argv[1]
PLANS = os.path.join(OUT, "plans")
cfg_path = os.path.join(PLANS, "plan-config.json")
config = json.load(open(cfg_path)) if os.path.exists(cfg_path) else {}
bounds = edits.apply(json.load(open(os.path.join(PLANS, "room-bounds.json"))), config)
meta = json.load(open(os.path.join(OUT, "model.json")))
feat_path = os.path.join(PLANS, "features.json")
features = json.load(open(feat_path)) if os.path.exists(feat_path) else {"openings": [], "counters": []}
ELEV = {f["label"]: f.get("elevation") or 0.0 for f in meta["floors"]}
TITLES = {l["floor"]: l["title"].title() for l in config.get("levels", [])}
FT = 0.3048
DEFAULT_CEILING = 2.44
SLAB = 0.15

MATERIALS = {          # name: (r, g, b, alpha, metallic, roughness)
    "walls": (0.93, 0.92, 0.89, 1.0, 0.0, 0.9),
    "floors": (0.78, 0.63, 0.45, 1.0, 0.0, 0.8),
    "glass": (0.55, 0.75, 0.92, 0.3, 0.0, 0.05),
    "counters": (0.94, 0.94, 0.93, 1.0, 0.0, 0.5),
    "raised bar": (0.80, 0.80, 0.79, 1.0, 0.0, 0.5),
    "mirror doors": (0.80, 0.85, 0.88, 1.0, 0.6, 0.15),
    "stairs": (0.70, 0.55, 0.40, 1.0, 0.0, 0.8),
}
mesh = {}             # (level, material) -> list of triangles [(p, p, p)] in model coords (z up)


# ------------------------------------------------------------- helpers ---
def tri(level, mat, a, b, c):
    mesh.setdefault((level, mat), []).append((a, b, c))


def quad(level, mat, a, b, c, d):
    tri(level, mat, a, b, c); tri(level, mat, a, c, d)


def area2(poly):
    return sum(poly[i - 1][0] * poly[i][1] - poly[i][0] * poly[i - 1][1] for i in range(len(poly))) / 2


def triangulate(poly):
    """Ear clipping for a simple polygon (counter-clockwise). Returns index triples."""
    idx = list(range(len(poly)))
    if area2(poly) < 0:
        idx.reverse()
    out, guard = [], 0
    while len(idx) > 3 and guard < 10000:
        guard += 1
        for k in range(len(idx)):
            i0, i1, i2 = idx[k - 1], idx[k], idx[(k + 1) % len(idx)]
            a, b, c = poly[i0], poly[i1], poly[i2]
            cross = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
            if cross <= 1e-12:
                continue
            ok = True
            for j in idx:
                if j in (i0, i1, i2):
                    continue
                p = poly[j]
                d1 = (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])
                d2 = (c[0] - b[0]) * (p[1] - b[1]) - (c[1] - b[1]) * (p[0] - b[0])
                d3 = (a[0] - c[0]) * (p[1] - c[1]) - (a[1] - c[1]) * (p[0] - c[0])
                if d1 >= 0 and d2 >= 0 and d3 >= 0:
                    ok = False; break
            if ok:
                out.append((i0, i1, i2)); idx.pop(k); break
        else:
            break
    if len(idx) == 3:
        out.append(tuple(idx))
    return out


def prism(level, mat, poly, z0, ztop):
    """Extrude a 2D polygon from z0 to ztop (a number, or a function of (x, y) for sloped tops)."""
    if len(poly) < 3:
        return
    if area2(poly) < 0:
        poly = poly[::-1]
    top = (lambda x, y: ztop) if not callable(ztop) else ztop
    for a, b, c in triangulate(poly):
        A, B, C = poly[a], poly[b], poly[c]
        tri(level, mat, (*A, top(*A)), (*B, top(*B)), (*C, top(*C)))
        tri(level, mat, (*C, z0), (*B, z0), (*A, z0))
    for i in range(len(poly)):
        p, q = poly[i - 1], poly[i]
        quad(level, mat, (*p, z0), (*q, z0), (*q, top(*q)), (*p, top(*p)))


def inside(pt, poly):
    x, y = pt; c = False
    for i in range(len(poly)):
        x0, y0 = poly[i]; x1, y1 = poly[i - 1]
        if (y0 > y) != (y1 > y) and x < (x1 - x0) * (y - y0) / (y1 - y0) + x0:
            c = not c
    return c


def loop(eids, E):
    segs = [tuple(v["id"] for v in E[i]["vertices"]) for i in eids]
    lp, used = [segs[0][0], segs[0][1]], {0}
    while len(used) < len(segs):
        for k, s in enumerate(segs):
            if k in used:
                continue
            if s[0] == lp[-1]:
                lp.append(s[1]); used.add(k); break
            if s[1] == lp[-1]:
                lp.append(s[0]); used.add(k); break
        else:
            break
    return lp[:-1] if lp[0] == lp[-1] else lp


def ceiling_fn(rm):
    """Ceiling height above the floor (m) as a function of (x, y)."""
    est, dim, c = rm.get("dimensionEstimates") or {}, rm.get("dimensions") or {}, rm.get("ceiling") or {}
    pts = [(m["bottom"]["x"], m["bottom"]["y"], m["height"] * FT) for p in (c.get("planes") or [])
           for m in (p.get("measurements") or []) if m.get("bottom") and m.get("height") and m["height"] > 0]
    if len(pts) >= 2 and abs(pts[0][2] - pts[1][2]) > 0.05:       # sloped: linear between two measurements
        (x1, y1, h1), (x2, y2, h2) = pts[0], pts[1]
        L2 = (x2 - x1) ** 2 + (y2 - y1) ** 2 or 1e-9
        lo, hi = min(h1, h2), max(h1, h2)
        return lambda x, y: min(hi, max(lo, h1 + (h2 - h1) * ((x - x1) * (x2 - x1) + (y - y1) * (y2 - y1)) / L2))
    h = est.get("height") or dim.get("height") or (c.get("maxHeight") * FT if c.get("maxHeight") and c["maxHeight"] > 0 else None)
    h = h or DEFAULT_CEILING
    return lambda x, y: h


# --------------------------------------------------------------- stairs ---
def load_scan():
    path = os.path.join(OUT, "3d", "obj", "model.obj")
    if not os.path.exists(path):
        return [], []
    V, F = [], []
    for line in open(path):
        if line.startswith("v "):
            x, y, z = map(float, line.split()[1:4]); V.append((x, -z, y))
        elif line.startswith("f "):
            F.append([int(t.split("/")[0]) - 1 for t in line.split()[1:]])
    return V, F


SCAN_V, SCAN_F = load_scan()


def stair_treads(poly, z0, z1):
    """Treads inside a staircase room, from up-facing scan surfaces between two floors.
    Returns [(u0, u1, height above z0)] along the room's long axis, plus the axis frame."""
    xs, ys = [p[0] for p in poly], [p[1] for p in poly]
    along_x = max(xs) - min(xs) >= max(ys) - min(ys)
    hits = []
    for f in SCAN_F:
        P = [SCAN_V[i] for i in f]
        ux, uy, uz = [P[1][k] - P[0][k] for k in range(3)]
        vx, vy, vz = [P[2][k] - P[0][k] for k in range(3)]
        nz = ux * vy - uy * vx
        nl = math.sqrt((uy * vz - uz * vy) ** 2 + (uz * vx - ux * vz) ** 2 + nz ** 2) or 1
        if nz / nl < 0.9:
            continue
        cx, cy, cz = (sum(p[k] for p in P) / 3 for k in range(3))
        if not (z0 + 0.08 < cz < z1 - 0.05) or not inside((cx, cy), poly):
            continue
        u = [p[0] if along_x else p[1] for p in P]
        hits.append((cz - z0, min(u), max(u), abs(nz) / 2))
    hits.sort()
    groups, cur = [], []
    for h in hits:                                   # cluster by height (risers are ~18 cm apart)
        if cur and h[0] - cur[-1][0] > 0.06:
            groups.append(cur); cur = []
        cur.append(h)
    if cur:
        groups.append(cur)
    treads = []
    for g in groups:
        if sum(x[3] for x in g) < 0.03:              # too little surface: noise
            continue
        hs = sorted(x[0] for x in g)
        u0s, u1s = sorted(x[1] for x in g), sorted(x[2] for x in g)
        treads.append((u0s[len(u0s) // 10], u1s[-1 - len(u1s) // 10], hs[len(hs) // 2]))
    return treads, along_x, (min(xs), max(xs), min(ys), max(ys))


# --------------------------------------------------------------- build ---
floors = sorted(bounds["floors"], key=lambda f: f["sequence"])
openings_by_edge = {}
for o in features.get("openings", []):
    openings_by_edge.setdefault(o["edge"], []).append(o)
overrides = {(o["edge"], o.get("from"), o.get("to")): o for o in config.get("openings", [])}
DEFAULTS = {"window": (0.90, 2.10), "glass door": (0.0, 2.10), "door": (0.0, 2.03), "mirror doors": (0.0, 2.10)}
counts = {}

for li, f in enumerate(floors):
    level = TITLES.get(f["label"], f["label"])
    z0 = ELEV.get(f["label"], 0.0)
    z_next = ELEV.get(floors[li + 1]["label"]) if li + 1 < len(floors) else None
    V = {v["id"]: (v["position"]["x"], v["position"]["y"]) for v in f["vertices"]}
    E = {e["id"]: e for e in f["edges"]}
    rooms = [(r, [V[v] for v in loop([e["id"] for e in r["boundary"]["edges"]], E)]) for r in f["rooms"]]
    ceil = {r["id"]: ceiling_fn(r) for r, _ in rooms}
    is_stair = lambda r: any(c["label"] == "Staircase" for c in r["classifications"])
    is_void = lambda r: any(c["label"] == "Void" for c in r["classifications"])

    # floors
    for r, poly in rooms:
        if is_void(r) or (is_stair(r) and li > 0):
            continue
        prism(level, "floors", poly, z0 - SLAB, z0)

    # walls with openings
    for e in f["edges"]:
        p0, p1 = V[e["vertices"][0]["id"]], V[e["vertices"][1]["id"]]
        L = math.hypot(p1[0] - p0[0], p1[1] - p0[1])
        if L < 1e-6:
            continue
        d = ((p1[0] - p0[0]) / L, (p1[1] - p0[1]) / L); n = (-d[1], d[0])
        t, b = e["thickness"], e["centerLineBias"]
        left, right = b * t, -(1 - b) * t
        at = lambda u, off: (p0[0] + d[0] * u + n[0] * off, p0[1] + d[1] * u + n[1] * off)
        mid = at(L / 2, 0); pr = t / 2 + 0.15
        sides = [r for r, pg in rooms if not is_void(r) and (inside((mid[0] + n[0] * pr, mid[1] + n[1] * pr), pg)
                                                            or inside((mid[0] - n[0] * pr, mid[1] - n[1] * pr), pg))]
        exterior = len(sides) < 2

        def top(u):
            x, y = at(u, 0)
            hs = [ceil[r["id"]](x, y) for r in sides if not is_stair(r)] or [DEFAULT_CEILING]
            h = max(hs)
            if exterior and z_next is not None:
                h = max(h, z_next - z0)
            return h

        gaps = []
        for o in e["openings"] or []:
            low = o.get("lowerElevation") or 0.0
            head = (low if abs(low) < 0.3 else 0.0) + (o.get("height") or 2.03)
            gaps.append((o["relativeCenter"] * L - o["width"] / 2, o["relativeCenter"] * L + o["width"] / 2, "door", 0.0, head))
        for o in openings_by_edge.get(e["id"], []):
            sill, head = DEFAULTS.get(o["kind"], (0.9, 2.1))
            ov = next((v for (eid, a, bb), v in overrides.items() if eid == e["id"] and (a is None or a <= o["from"] + 1e-6)
                       and (bb is None or bb >= o["to"] - 1e-6)), None)
            if ov and "sill" in ov:
                sill, head = ov["sill"], ov.get("head", head)
            elif o.get("sill") is not None and o.get("head") is not None and o["head"] - o["sill"] >= 0.3:
                sill, head = (0.0 if o["kind"] == "glass door" else o["sill"]), o["head"]
            room_top = min(top(o["from"]), top(o["to"])) - 0.05     # glass stays inside the wall
            sill, head = max(0.0, min(sill, room_top - 0.3)), min(head, room_top)
            gaps.append((o["from"], o["to"], o["kind"], sill, head))
        gaps.sort()
        ext = t / 2

        def box(u0, u1, zb, zt_fn, mat="walls", off0=right, off1=left):
            c = [at(u0, off0), at(u1, off0), at(u1, off1), at(u0, off1)]
            us = [u0, u1, u1, u0]
            zt = {cc: zt_fn(uu) for cc, uu in zip(c, us)}
            prism(level, mat, c, z0 + zb, lambda x, y: z0 + zt[min(zt, key=lambda cc: (cc[0] - x) ** 2 + (cc[1] - y) ** 2)])

        s = -ext
        for a, bb, kind, sill, head in gaps:
            if a > s:
                box(s, a, 0.0, top)
            a2, b2 = max(a, s), bb
            if b2 > a2:
                if sill > 0.02:
                    box(a2, b2, 0.0, lambda u: sill)
                box(a2, b2, head, top) if head < top((a2 + b2) / 2) - 0.02 else None
                midoff = (left + right) / 2
                if kind in ("window", "glass door"):
                    box(a2, b2, sill, lambda u: head, "glass", midoff - 0.01, midoff + 0.01)
                    counts["glazing"] = counts.get("glazing", 0) + 1
                elif kind == "mirror doors":
                    q = (left - right) / 4; c_ = (a2 + b2) / 2
                    box(a2, c_ + 0.05, 0.0, lambda u: head, "mirror doors", midoff + q - 0.02, midoff + q + 0.02)
                    box(c_ - 0.05, b2, 0.0, lambda u: head, "mirror doors", midoff - q - 0.02, midoff - q + 0.02)
            s = max(s, bb)
        if L + ext > s:
            box(s, L + ext, 0.0, top)
        counts["walls"] = counts.get("walls", 0) + 1

    # counters
    for c in features.get("counters", []):
        if c["level"] == f["label"]:
            prism(level, "raised bar" if c["kind"] == "raised bar" else "counters", [tuple(p) for p in c["poly"]], z0, z0 + c["height"])
            counts["counters"] = counts.get("counters", 0) + 1

    # stairs (in staircase rooms with a level above)
    if z_next is not None and SCAN_F:
        for r, poly in rooms:
            if not is_stair(r):
                continue
            treads, along_x, (x0, x1, y0, y1) = stair_treads(poly, z0, z_next)
            inset = 0.08
            for u0, u1, h in treads:
                if along_x:
                    pg = [(u0, y0 + inset), (u1, y0 + inset), (u1, y1 - inset), (u0, y1 - inset)]
                else:
                    pg = [(x0 + inset, u0), (x1 - inset, u0), (x1 - inset, u1), (x0 + inset, u1)]
                prism(level, "stairs", pg, z0, z0 + h)
            counts["stair treads"] = counts.get("stair treads", 0) + len(treads)


# ----------------------------------------------------------------- export ---
def to_gltf(p):
    return (p[0], p[2], -p[1])                               # model z-up -> glTF y-up (same as 3d/model.glb)


def normal(a, b, c):
    ux, uy, uz = b[0] - a[0], b[1] - a[1], b[2] - a[2]
    vx, vy, vz = c[0] - a[0], c[1] - a[1], c[2] - a[2]
    n = (uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx)
    ln = math.sqrt(sum(x * x for x in n)) or 1.0
    return tuple(x / ln for x in n)


dst = os.path.join(OUT, "3d", "clean")
os.makedirs(dst, exist_ok=True)
mat_names = list(MATERIALS)
bin_ = bytearray()
views, accessors, meshes, nodes = [], [], [], []


def add_view(data, target):
    while len(bin_) % 4:
        bin_.append(0)
    views.append({"buffer": 0, "byteOffset": len(bin_), "byteLength": len(data), "target": target})
    bin_.extend(data)
    return len(views) - 1


obj_lines = ["# Clean architectural model built from the floor-plan data (listings/tools/matterport/model3d.py)",
             "# Units: meters. Axes: Y up (glTF convention), same frame as ../model.glb.", "mtllib model.mtl"]
vbase = 1
for (level, mat), tris in sorted(mesh.items(), key=lambda kv: (kv[0][0], mat_names.index(kv[0][1]))):
    pos, nor = [], []
    for a, b, c in tris:
        A, B, C = to_gltf(a), to_gltf(b), to_gltf(c)
        nn = normal(A, B, C)
        pos += [A, B, C]; nor += [nn, nn, nn]
    pv = add_view(b"".join(struct.pack("<3f", *p) for p in pos), 34962)
    nv = add_view(b"".join(struct.pack("<3f", *p) for p in nor), 34962)
    iv = add_view(b"".join(struct.pack("<I", i) for i in range(len(pos))), 34963)
    accessors += [
        {"bufferView": pv, "componentType": 5126, "count": len(pos), "type": "VEC3",
         "min": [min(p[k] for p in pos) for k in range(3)], "max": [max(p[k] for p in pos) for k in range(3)]},
        {"bufferView": nv, "componentType": 5126, "count": len(nor), "type": "VEC3"},
        {"bufferView": iv, "componentType": 5125, "count": len(pos), "type": "SCALAR"},
    ]
    a0 = len(accessors) - 3
    meshes.append({"name": f"{level}: {mat}", "primitives": [{"attributes": {"POSITION": a0, "NORMAL": a0 + 1}, "indices": a0 + 2,
                                                              "material": mat_names.index(mat)}]})
    nodes.append({"name": f"{level}: {mat}", "mesh": len(meshes) - 1})
    obj_lines += [f"o {level.replace(' ', '_')}:{mat.replace(' ', '_')}", f"usemtl {mat.replace(' ', '_')}"]
    obj_lines += [f"v {p[0]:.4f} {p[1]:.4f} {p[2]:.4f}" for p in pos]
    obj_lines += [f"vn {p[0]:.4f} {p[1]:.4f} {p[2]:.4f}" for p in nor]
    obj_lines += [f"f {vbase + i}//{vbase + i} {vbase + i + 1}//{vbase + i + 1} {vbase + i + 2}//{vbase + i + 2}" for i in range(0, len(pos), 3)]
    vbase += len(pos)

gl = {
    "asset": {"version": "2.0", "generator": "oakland-house listings/tools/matterport/model3d.py"},
    "scene": 0, "scenes": [{"name": "clean model", "nodes": list(range(len(nodes)))}], "nodes": nodes, "meshes": meshes,
    "materials": [{"name": m, "doubleSided": True,
                   "pbrMetallicRoughness": {"baseColorFactor": list(v[:4]), "metallicFactor": v[4], "roughnessFactor": v[5]},
                   **({"alphaMode": "BLEND"} if v[3] < 1 else {})} for m, v in MATERIALS.items()],
    "accessors": accessors, "bufferViews": views, "buffers": [{"byteLength": len(bin_)}],
}
js = json.dumps(gl, separators=(",", ":")).encode()
js += b" " * (-len(js) % 4)
bin_ += b"\0" * (-len(bin_) % 4)
glb = struct.pack("<4sII", b"glTF", 2, 12 + 8 + len(js) + 8 + len(bin_)) + struct.pack("<I4s", len(js), b"JSON") + js \
    + struct.pack("<I4s", len(bin_), b"BIN\0") + bytes(bin_)
open(os.path.join(dst, "model.glb"), "wb").write(glb)
open(os.path.join(dst, "model.obj"), "w").write("\n".join(obj_lines) + "\n")
open(os.path.join(dst, "model.mtl"), "w").write("\n".join(
    f"newmtl {m.replace(' ', '_')}\nKd {v[0]:.3f} {v[1]:.3f} {v[2]:.3f}\nKa 0 0 0\nKs 0 0 0\nd {v[3]:.2f}\nillum 1\n" for m, v in MATERIALS.items()))
ntri = sum(len(t) for t in mesh.values())
print(f"3d/clean/model.glb: {ntri} triangles, {len(nodes)} parts; " + ", ".join(f"{v} {k}" for k, v in counts.items())
      + f"; {len(glb) / 1024:.0f} KB")
