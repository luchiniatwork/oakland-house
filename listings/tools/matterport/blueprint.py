"""Step 4: measured floor plans (SVG sheets + DXF) from Matterport's room-bounds model.

Usage: python3 -I blueprint.py <out-dir>
Reads   <out-dir>/plans/room-bounds.json, plans/features.json (step 3, optional),
        plans/plan-config.json (optional), model.json
Writes  <out-dir>/plans/A-<n>-<level>.svg  Letter landscape, 3/16" = 1'-0" (1:64)
        <out-dir>/plans/A-<n>-<level>.dxf  DXF R12, inches, Matterport model origin

Walls: Matterport edges are wall centerlines with a thickness and a bias; the left face
(looking from the first vertex to the second) is at +bias*thickness, the right face at
-(1-bias)*thickness. (Checked against a cross-section of the scan mesh.)
plan-config.json:
  {"title": "...", "scanDate": "YYYY-MM-DD",
   "levels": [{"floor": "Floor 2", "title": "MAIN LEVEL", "roomPrefix": "M"}, ...],   # sheet order
   "openings": [...]}                                                                   # see features.py
"""
import glob
import json
import math
import os
import sys

sys.dont_write_bytecode = True                        # no __pycache__ in the repo
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import edits  # noqa: E402  (hand corrections from plan-config.json)

OUT = sys.argv[1]
PLANS = os.path.join(OUT, "plans")
M_PER_IN = 0.0254
SQFT = 10.7639
SCALE = 1000 / 64              # paper mm per model meter (3/16" = 1'-0")
PAGE_W, PAGE_H = 279.4, 215.9  # Letter landscape, mm
FONT = "DejaVu Sans, Helvetica, Arial, sans-serif"

cfg_path = os.path.join(PLANS, "plan-config.json")
config = json.load(open(cfg_path)) if os.path.exists(cfg_path) else {}
bounds = edits.apply(json.load(open(os.path.join(PLANS, "room-bounds.json"))), config)
meta = json.load(open(os.path.join(OUT, "model.json")))
feat_path = os.path.join(PLANS, "features.json")
features = json.load(open(feat_path)) if os.path.exists(feat_path) else {"openings": [], "counters": []}
locs = meta.get("locations", [])
addr = meta.get("address") or {}
TITLE = config.get("title") or " ".join(filter(None, [addr.get("address_1"), addr.get("city"), addr.get("state"), addr.get("zip")])).upper()
SCAN_DATE = config.get("scanDate") or (meta.get("created") or "")[:10]
floors_by_label = {f["label"]: f for f in bounds["floors"]}
LEVELS = config.get("levels") or [{"floor": f["label"], "title": f["label"].upper(), "roomPrefix": f"F{f['sequence'] + 1}-"}
                                  for f in sorted(bounds["floors"], key=lambda f: -f["sequence"])]


def ftin(m):
    f, i = divmod(round(m / M_PER_IN), 12)
    return f"{f}'{i}\""


def sqft(m2):
    return f"{m2 * SQFT:,.0f}"


def slug(s):
    return "".join(c if c.isalnum() else "-" for c in s.lower()).strip("-")


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


# ---------------------------------------------------------------- geometry ---
def edge_frame(p0, p1):
    L = math.hypot(p1[0] - p0[0], p1[1] - p0[1])
    d = ((p1[0] - p0[0]) / L, (p1[1] - p0[1]) / L)
    return L, d, (-d[1], d[0])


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


def centroid(poly):
    a = cx = cy = 0.0
    for i in range(len(poly)):
        (x0, y0), (x1, y1) = poly[i], poly[(i + 1) % len(poly)]
        c = x0 * y1 - x1 * y0
        a += c; cx += (x0 + x1) * c; cy += (y0 + y1) * c
    a /= 2
    return (cx / (6 * a), cy / (6 * a)) if abs(a) > 1e-9 else poly[0]


def inset_dist(pt, poly):
    best = 1e9
    for i in range(len(poly)):
        (x0, y0), (x1, y1) = poly[i], poly[i - 1]
        dx, dy = x1 - x0, y1 - y0
        L2 = dx * dx + dy * dy or 1e-12
        t = max(0, min(1, ((pt[0] - x0) * dx + (pt[1] - y0) * dy) / L2))
        best = min(best, math.hypot(pt[0] - (x0 + t * dx), pt[1] - (y0 + t * dy)))
    return best


def label_point(poly, room_id, avoid_segs, box):
    """Center for a label block (half-width, up, down in meters): whole block inside the room,
    clear of `avoid_segs`, as close to the centroid as possible."""
    hw, up, dn = box
    cands = [centroid(poly)] + [(l["position"]["x"], l["position"]["y"]) for l in locs if l.get("roomId") == room_id]
    xs, ys = [p[0] for p in poly], [p[1] for p in poly]
    cands += [(min(xs) + (max(xs) - min(xs)) * i / 30, min(ys) + (max(ys) - min(ys)) * j / 30) for i in range(1, 30) for j in range(1, 30)]
    c0, m = centroid(poly), 0.03

    def ok(p):
        x0, x1, y0, y1 = p[0] - hw - m, p[0] + hw + m, p[1] - dn - m, p[1] + up + m
        if not all(inside((x, y), poly) for x in (x0, (x0 + x1) / 2, x1) for y in (y0, (y0 + y1) / 2, y1)):
            return False
        if any(x0 < px < x1 and y0 < py < y1 for px, py in poly):
            return False
        for a, b in avoid_segs:
            for k in range(41):
                qx, qy = a[0] + (b[0] - a[0]) * k / 40, a[1] + (b[1] - a[1]) * k / 40
                if x0 < qx < x1 and y0 < qy < y1:
                    return False
        return True
    good = [p for p in cands if ok(p)]
    if good:
        return min(good, key=lambda p: math.hypot(p[0] - c0[0], p[1] - c0[1]) - 0.5 * inset_dist(p, poly))
    scored = [(inset_dist(p, poly), p) for p in cands if inside(p, poly)]
    return max(scored)[1] if scored else c0


def dominant_angle(f, V):
    bins = {}
    for e in f["edges"]:
        (x0, y0), (x1, y1) = V[e["vertices"][0]["id"]], V[e["vertices"][1]["id"]]
        a = round(math.degrees(math.atan2(y1 - y0, x1 - x0))) % 90
        bins[a] = bins.get(a, 0) + math.hypot(x1 - x0, y1 - y0)
    return math.radians(max(bins, key=bins.get)) if bins else 0.0


def room_faces(poly, eids, V, E):
    """Boundary walls of a room as (p0, p1, normal, distance centerline -> face on the room side)."""
    segs = []
    for i in eids:
        e = E[i]
        p0, p1 = V[e["vertices"][0]["id"]], V[e["vertices"][1]["id"]]
        L, d, n = edge_frame(p0, p1)
        mid = ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2); pr = e["thickness"] / 2 + 0.05
        left = inside((mid[0] + n[0] * pr, mid[1] + n[1] * pr), poly)
        segs.append((p0, p1, n, e["centerLineBias"] * e["thickness"] if left else (1 - e["centerLineBias"]) * e["thickness"]))
    return segs


def clear_lines(poly, segs, axes):
    """Clear room dimensions, wall face to wall face. Along each axis the clear span is constant over
    'bands' of the room (one band for a rectangle, one per leg for an L-shape); one line per band
    at least 40 cm thick and 50 cm long, through the band's middle. Returns {axis: [(a, b, length)]}."""
    def cast(p, u):
        best = None
        for p0, p1, n, face in segs:
            dx, dy = p1[0] - p0[0], p1[1] - p0[1]
            den = u[0] * (-dy) + u[1] * dx
            if abs(den) < 1e-9:
                continue
            s = ((p0[0] - p[0]) * (-dy) + (p0[1] - p[1]) * dx) / den
            t = ((p0[0] - p[0]) * (-u[1]) + (p0[1] - p[1]) * u[0]) / den
            if s > 1e-6 and -1e-6 <= t <= 1 + 1e-6 and (best is None or s < best[0]):
                best = (s, s - face / max(0.3, abs(u[0] * n[0] + u[1] * n[1])))
        return best[1] if best else None
    out = {}
    for k, ax in enumerate(axes):
        perp = (-ax[1], ax[0])
        offs = [p[0] * perp[0] + p[1] * perp[1] for p in poly]
        alongs = [p[0] * ax[0] + p[1] * ax[1] for p in poly]
        bands, active = [], []
        o = min(offs) + 0.0125
        while o < max(offs):
            found, t = [], min(alongs) + 0.03
            while t < max(alongs):
                q = (ax[0] * t + perp[0] * o, ax[1] * t + perp[1] * o)
                if inside(q, poly) and inset_dist(q, poly) > 0.03:
                    f1, b1 = cast(q, ax), cast(q, (-ax[0], -ax[1]))
                    if f1 is not None and b1 is not None and f1 > 0 and b1 > 0:   # <= 0: q is inside a wall
                        found.append((t - b1, t + f1))
                        t += f1 + 0.05
                        continue
                t += 0.05
            nxt = []
            for s_, e_ in found:
                band = next((b for b in active if abs(b["s"] - s_) <= 0.02 and abs(b["e"] - e_) <= 0.02), None)
                if band:
                    band["o1"] = o
                else:
                    band = {"s": s_, "e": e_, "o0": o, "o1": o}; bands.append(band)
                nxt.append(band)
            active = nxt
            o += 0.025
        lines = []
        longest = max((b["e"] - b["s"] for b in bands if b["o1"] - b["o0"] >= 0.4), default=0)
        for b in sorted(bands, key=lambda b: -(b["o1"] - b["o0"])):
            L = b["e"] - b["s"]
            thick = b["o1"] - b["o0"]
            # the room's longest span this way, plus each other leg at least 0.9 m deep (skips slivers)
            if thick < 0.4 or L < 0.5 or (L < longest - 0.03 and thick < 0.9):
                continue
            if any(abs(L - x[2]) < 0.03 for x in lines):
                continue                                   # same span again (past a column/doorway): once is enough
            om = (b["o0"] + b["o1"]) / 2
            pt = lambda t: (ax[0] * t + perp[0] * om, ax[1] * t + perp[1] * om)
            lines.append((pt(b["s"]), pt(b["e"]), L, b["s"]))
        out[k] = [(a, b_, L) for a, b_, L, _ in lines]
    return out


# ------------------------------------------------------------ build levels ---
feat_by_edge = {}
for o in features.get("openings", []):
    feat_by_edge.setdefault(o["edge"], []).append(o)

levels = []
for sheet_no, lc in enumerate(LEVELS, 1):
    f = floors_by_label[lc["floor"]]
    V = {v["id"]: (v["position"]["x"], v["position"]["y"]) for v in f["vertices"]}
    E = {e["id"]: e for e in f["edges"]}
    real = sorted((r for r in f["rooms"] if r["index"] is not None), key=lambda r: r["index"])
    polys = {r["id"]: [V[v] for v in loop([e["id"] for e in r["boundary"]["edges"]], E)] for r in f["rooms"]}
    all_polys = list(polys.values())
    room_polys = [polys[r["id"]] for r in real if not r.get("space")]
    counters = [c for c in features.get("counters", []) if c["level"] == f["label"]]
    th = dominant_angle(f, V)
    axes = [(math.cos(th), math.sin(th)), (-math.sin(th), math.cos(th))]

    walls, faces, glass, jambs, doors, windows, sliders, ext_dims = [], [], [], [], [], [], [], []
    for e in f["edges"]:
        p0, p1 = V[e["vertices"][0]["id"]], V[e["vertices"][1]["id"]]
        L, d, n = edge_frame(p0, p1)
        t, b = e["thickness"], e["centerLineBias"]
        left, right = b * t, -(1 - b) * t
        at = lambda u, off: (p0[0] + d[0] * u + n[0] * off, p0[1] + d[1] * u + n[1] * off)
        gaps = [(o["relativeCenter"] * L - o["width"] / 2, o["relativeCenter"] * L + o["width"] / 2, "door") for o in e["openings"] or []]
        gaps += [(o["from"], o["to"], o["kind"]) for o in feat_by_edge.get(e["id"], [])]
        gaps.sort()
        ext = t / 2
        s = -ext
        for a, bb, kind in gaps:                              # solid wall between the gaps
            if a > s:
                walls.append([at(s, left), at(a, left), at(a, right), at(s, right)])
            s = max(s, bb)
        if L + ext > s:
            walls.append([at(s, left), at(L + ext, left), at(L + ext, right), at(s, right)])
        for a, bb, kind in gaps:
            jambs += [(at(a, left), at(a, right)), (at(bb, left), at(bb, right))]
            c = (a + bb) / 2
            if kind == "door":
                doors.append({"center": at(c, (left + right) / 2), "width": bb - a, "dir": d})
            elif kind == "mirror doors":                      # bypass sliding doors: two offset panels
                q = (left - right) / 4
                mid = (left + right) / 2
                panel = lambda u0, u1, off: [at(u0, off - 0.02), at(u1, off - 0.02), at(u1, off + 0.02), at(u0, off + 0.02)]
                pr = t / 2 + 0.25                             # label goes on the side of a scanned room
                side = 1 if any(inside(at(c, pr), pg) for pg in room_polys) else -1
                sliders.append({"panels": [panel(a, c + 0.05, mid + q), panel(c - 0.05, bb, mid - q)], "width": bb - a,
                                "label_at": at(c, side * (pr - 0.08)), "dir": d})
            else:                                             # glazing: wall faces + double glass line
                faces += [(at(a, left), at(bb, left)), (at(a, right), at(bb, right))]
                mid = (left + right) / 2
                glass += [(at(a, mid - 0.012), at(bb, mid - 0.012)), (at(a, mid + 0.012), at(bb, mid + 0.012))]
                windows.append({"edge": e["id"], "u": c, "width": bb - a, "kind": kind, "p0": p0, "d": d, "n": n,
                                "left": left, "right": right})
        # exterior wall run: a room (or void) on one side only
        if L >= 0.6:
            mid = ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2); pr = t + 0.2
            sl = any(inside((mid[0] + n[0] * pr, mid[1] + n[1] * pr), pg) for pg in all_polys)
            sr = any(inside((mid[0] - n[0] * pr, mid[1] - n[1] * pr), pg) for pg in all_polys)
            if sl != sr:
                sgn = -1 if sl else 1                          # outward normal = sgn * n
                off = (left if sgn > 0 else -right) + 3.2 / SCALE
                ext_dims.append((at(0, sgn * off), at(L, sgn * off), L, (n[0] * sgn, n[1] * sgn)))
                for w in windows:
                    if w["edge"] == e["id"]:
                        w["inward"] = (-n[0] * sgn, -n[1] * sgn)
                        w["inner_face"] = -right if sgn > 0 else left

    rooms = []
    counter_segs = [(c["poly"][i - 1], c["poly"][i]) for c in counters for i in range(len(c["poly"]))]
    for k, rm in enumerate(real):
        poly = polys[rm["id"]]
        est, dim = rm["dimensionEstimates"] or {}, rm["dimensions"] or {}
        eids = [e["id"] for e in rm["boundary"]["edges"]]
        spans = clear_lines(poly, room_faces(poly, eids, V, E), axes)
        lines = [(a, b_) for ax in spans.values() for a, b_, _ in ax]
        # W x D: the largest clear span each way (for a rectangle, simply its width and depth)
        w = max((L for _, _, L in spans[0]), default=None) or est.get("width") or dim.get("width")
        dpt = max((L for _, _, L in spans[1]), default=None) or est.get("depth") or dim.get("depth")
        h = est.get("height") or dim.get("height")
        area = est.get("area")
        if rm.get("space"):                                   # unscanned: centerline area less half the walls
            per = sum(math.hypot(poly[i][0] - poly[i - 1][0], poly[i][1] - poly[i - 1][1]) for i in range(len(poly)))
            area = abs(sum(poly[i - 1][0] * poly[i][1] - poly[i][0] * poly[i - 1][1] for i in range(len(poly)))) / 2 - per * 0.08
        ceil = rm.get("ceiling") or {}
        cmin, cmax = ceil.get("minHeight"), ceil.get("maxHeight")   # FEET in Matterport's API
        if cmin and cmax and cmin > 0 and abs(cmax - cmin) > 0.1:
            ceil_txt = f"{ftin(cmin * 0.3048)}–{ftin(cmax * 0.3048)} (sloped)"
        elif h:
            ceil_txt = ftin(h)
        elif cmax and cmax > 0:
            ceil_txt = ftin(cmax * 0.3048)
        else:
            ceil_txt = "—"
        big = (area or 0) >= 6
        name = " / ".join(c["label"] for c in rm["classifications"]).upper() or "ROOM"
        hw = max(len(name) * 2.7 * 0.64, 13 * 2.3 * 0.56) / 2 / SCALE if big else 2.4 / SCALE
        box = (hw, 4.9 / SCALE, 4.6 / SCALE) if big else (hw, 2.4 / SCALE, 2.4 / SCALE)
        rooms.append({"no": f"{lc['roomPrefix']}{k + 1}", "name": name, "poly": poly, "big": big, "space": rm.get("space", False),
                      "label": label_point(poly, rm["id"], lines + counter_segs, box),
                      "w": w, "d": dpt, "ceil": ceil_txt, "area": area, "lines": [(a, b_, L) for ax in spans.values() for a, b_, L in ax]})
    fe = f["dimensionEstimates"]
    levels.append({"no": sheet_no, "floor": f["label"], "title": lc["title"], "walls": walls, "faces": faces, "glass": glass,
                   "jambs": jambs, "doors": doors, "windows": windows, "sliders": sliders, "counters": counters, "rooms": rooms,
                   "ext": ext_dims, "area": fe["area"], "areaWalls": fe["areaIndoorWithWalls"]})

# shared placement, so the sheets line up when stacked
allx = [p[0] for lv in levels for w in lv["walls"] for p in w]
ally = [p[1] for lv in levels for w in lv["walls"] for p in w]
MINX, MAXX, MINY, MAXY = min(allx), max(allx), min(ally), max(ally)
PLAN_W, PLAN_H = (MAXX - MINX) * SCALE, (MAXY - MINY) * SCALE
OX, OY = (PAGE_W - PLAN_W) / 2, 36.0
TOTAL = sum(lv["area"] for lv in levels)
TOTAL_W = sum(lv["areaWalls"] for lv in levels)


def P(pt):
    return (OX + (pt[0] - MINX) * SCALE, OY + (MAXY - pt[1]) * SCALE)


def text_angle(dx, dy):
    ang = math.degrees(math.atan2(dy, dx))
    return ang - 180 if ang > 90 or ang <= -90 else ang


def dim_line(svg, a, b, text, off_mm=0.0, size=2.1, cls="dim", tcls="dimt", avoid=None, tick=1.1, out_dir=None):
    """Dimension line with 45-degree ticks; text kept clear of `avoid` and on the `out_dir` side."""
    (x0, y0), (x1, y1) = P(a), P(b)
    L = math.hypot(x1 - x0, y1 - y0)
    if L < 1e-6:
        return
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    nx, ny = -uy, ux
    x0, y0, x1, y1 = x0 + nx * off_mm, y0 + ny * off_mm, x1 + nx * off_mm, y1 + ny * off_mm
    svg.append(f'<line class="{cls}" x1="{x0:.2f}" y1="{y0:.2f}" x2="{x1:.2f}" y2="{y1:.2f}"/>')
    for (x, y) in ((x0, y0), (x1, y1)):
        tx, ty = (ux + nx) * tick, (uy + ny) * tick
        svg.append(f'<line class="{cls}" x1="{x - tx:.2f}" y1="{y - ty:.2f}" x2="{x + tx:.2f}" y2="{y + ty:.2f}"/>')
    ang = text_angle(ux, uy)
    t = 0.5
    if avoid:
        t = max((k / 20 for k in range(4, 17)),
                key=lambda k: min(math.hypot(x0 + (x1 - x0) * k - ax, y0 + (y1 - y0) * k - ay) for ax, ay in avoid))
    upx, upy = math.sin(math.radians(ang)), -math.cos(math.radians(ang))
    side = 1 if out_dir is None or upx * out_dir[0] + upy * (-out_dir[1]) >= 0 else -1
    gap = 0.7 if side > 0 else 0.7 + size * 0.75
    mx, my = x0 + (x1 - x0) * t + upx * gap * side, y0 + (y1 - y0) * t + upy * gap * side
    svg.append(f'<text class="{tcls}" font-size="{size}" transform="translate({mx:.2f},{my:.2f}) rotate({ang:.1f})" '
               f'text-anchor="middle">{esc(text)}</text>')


def line_el(cls, a, b):
    (x0, y0), (x1, y1) = P(a), P(b)
    return f'<line class="{cls}" x1="{x0:.2f}" y1="{y0:.2f}" x2="{x1:.2f}" y2="{y1:.2f}"/>'


def sheet_svg(lv):
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{PAGE_W}mm" height="{PAGE_H}mm" viewBox="0 0 {PAGE_W} {PAGE_H}">',
         f'<style>text{{font-family:{FONT};fill:#1a1a1a;stroke:#fff;stroke-width:0.7;stroke-linejoin:round;paint-order:stroke}}'
         ' .wall{fill:#1f1f1f;stroke:none} .jamb{stroke:#1f1f1f;stroke-width:0.25} .face{stroke:#1f1f1f;stroke-width:0.22}'
         ' .glass{stroke:#2a6fb0;stroke-width:0.22} .wint{fill:#2a6fb0} .door{fill:#666}'
         ' .counter{fill:#ececec;stroke:#6b6b6b;stroke-width:0.2} .bar{fill:#d4d4d4;stroke:#555;stroke-width:0.22}'
         ' .ctext{fill:#555} .dim{stroke:#b3261e;stroke-width:0.18} .dimt{fill:#b3261e} .ext{stroke:#333;stroke-width:0.2}'
         ' .extt{fill:#222} .xd{stroke:#777;stroke-width:0.15} .xdt{fill:#555} .grid{stroke:#999;stroke-width:0.15;fill:none}'
         ' .slider{fill:#fff;stroke:#1f1f1f;stroke-width:0.25} .hd{font-weight:bold}</style>',
         f'<rect width="{PAGE_W}" height="{PAGE_H}" fill="#fff"/>',
         f'<rect x="6" y="6" width="{PAGE_W - 12}" height="{PAGE_H - 12}" fill="none" stroke="#222" stroke-width="0.5"/>',
         f'<text x="12" y="15" font-size="5" class="hd">{esc(TITLE)} — {esc(lv["title"])}</text>',
         f'<text x="12" y="20.5" font-size="2.6" fill="#555">Measured floor plan from the Matterport scan of {esc(SCAN_DATE)} · '
         f'Matterport {esc(lv["floor"])} · sheet A-{lv["no"]} of A-{len(levels)}</text>']
    for c in lv["counters"]:
        s.append(f'<polygon class="{"bar" if c["kind"] == "raised bar" else "counter"}" points="'
                 + " ".join(f"{x:.2f},{y:.2f}" for x, y in map(P, c["poly"])) + '"/>')
    for w in lv["walls"]:
        s.append('<polygon class="wall" points="' + " ".join(f"{x:.2f},{y:.2f}" for x, y in map(P, w)) + '"/>')
    s += [line_el("jamb", a, b) for a, b in lv["jambs"]]
    s += [line_el("face", a, b) for a, b in lv["faces"]]
    s += [line_el("glass", a, b) for a, b in lv["glass"]]
    for sl in lv["sliders"]:                                   # mirror sliding doors: two offset panels
        for pnl in sl["panels"]:
            s.append('<polygon class="slider" points="' + " ".join(f"{x:.2f},{y:.2f}" for x, y in map(P, pnl)) + '"/>')
        x, y = P(sl["label_at"])
        s.append(f'<text class="door" font-size="1.5" text-anchor="middle" transform="translate({x:.2f},{y:.2f}) '
                 f'rotate({text_angle(sl["dir"][0], -sl["dir"][1]):.1f}) translate(0,0.5)">MIRROR SLIDING DOORS {ftin(sl["width"])}</text>')
    for c in lv["counters"]:                                   # height label along its longest straight run
        xs, ys = [p[0] for p in c["poly"]], [p[1] for p in c["poly"]]
        cx, cy = P(c.get("labelAt") or ((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2))
        a = math.radians(c.get("labelAngle", 0 if max(xs) - min(xs) >= max(ys) - min(ys) else 90))
        ang = text_angle(math.cos(a), -math.sin(a))
        txt = f'{"RAISED BAR" if c["kind"] == "raised bar" else "COUNTER"} {ftin(c["height"])} H'
        s.append(f'<text class="ctext" font-size="1.5" text-anchor="middle" transform="translate({cx:.2f},{cy:.2f}) '
                 f'rotate({ang:.1f}) translate(0,0.5)">{txt}</text>')
    for dr in lv["doors"]:
        x, y = P(dr["center"])
        s.append(f'<text class="door" font-size="1.6" text-anchor="middle" transform="translate({x:.2f},{y + 0.55:.2f}) '
                 f'rotate({text_angle(dr["dir"][0], -dr["dir"][1]):.1f})">{ftin(dr["width"])}</text>')
    for w in lv["windows"]:                                    # width label just inside the room
        inward = w.get("inward") or (w["n"][0], w["n"][1])
        off = w.get("inner_face", w["left"]) + 1.9 / SCALE
        base = (w["p0"][0] + w["d"][0] * w["u"] + inward[0] * off, w["p0"][1] + w["d"][1] * w["u"] + inward[1] * off)
        x, y = P(base)
        tag = "GD " if w["kind"] == "glass door" else "W "
        s.append(f'<text class="wint" font-size="1.6" text-anchor="middle" transform="translate({x:.2f},{y + 0.55:.2f}) '
                 f'rotate({text_angle(w["d"][0], -w["d"][1]):.1f})">{tag}{ftin(w["width"])}</text>')
    for a, b, L, out in lv["ext"]:
        dim_line(s, a, b, ftin(L), size=1.7, cls="xd", tcls="xdt", tick=0.7, out_dir=out)
    busy = [P(c["labelAt"]) for c in lv["counters"] if c.get("labelAt")]
    for r in lv["rooms"]:                                      # clear room dimensions (red)
        lx, ly = P(r["label"])
        avoid = [(lx + dx, ly + dy) for dx in ((-9, -4.5, 0, 4.5, 9) if r["big"] else (-2.5, 0, 2.5)) for dy in (-3, 0, 3)]
        avoid += [(cx, cy + dy) for cx, cy in busy for dy in (-6, -3, 0, 3, 6)]
        for a, b, L in r["lines"]:
            dim_line(s, a, b, ftin(L), avoid=avoid, size=2.0 if r["big"] else 1.7, tick=1.1 if r["big"] else 0.8)
    for r in lv["rooms"]:
        x, y = P(r["label"])
        if r["big"]:
            s.append(f'<text x="{x:.2f}" y="{y - 2.2:.2f}" font-size="2.7" class="hd" text-anchor="middle">{esc(r["name"])}</text>')
            if r["w"] and r["d"]:
                s.append(f'<text x="{x:.2f}" y="{y + 0.9:.2f}" font-size="2.3" text-anchor="middle">{ftin(r["w"])} × {ftin(r["d"])}</text>')
            s.append(f'<text x="{x:.2f}" y="{y + 3.9:.2f}" font-size="2.1" fill="#555" text-anchor="middle">{r["no"]} · {sqft(r["area"])} sq ft</text>')
        else:
            s.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="2.3" fill="#fff" stroke="#1a1a1a" stroke-width="0.25"/>')
            s.append(f'<text x="{x:.2f}" y="{y + 0.8:.2f}" font-size="1.9" text-anchor="middle" class="hd">{r["no"]}</text>')
    xs = [p[0] for w in lv["walls"] for p in w]; ys = [p[1] for w in lv["walls"] for p in w]
    lx, hx, ly, hy = min(xs), max(xs), min(ys), max(ys)
    dim_line(s, (lx, hy), (hx, hy), f"{ftin(hx - lx)} overall", off_mm=-10, size=2.4, cls="ext", tcls="extt", out_dir=(0, 1))
    dim_line(s, (lx, ly), (lx, hy), f"{ftin(hy - ly)} overall", off_mm=-10, size=2.4, cls="ext", tcls="extt", out_dir=(-1, 0))
    # room schedule
    tx, ty = 12, OY + PLAN_H + 12
    cols = [(0, "#"), (9, "ROOM"), (52, "W × D"), (78, "AREA sq ft"), (98, "CEILING")]
    s.append(f'<text x="{tx}" y="{ty}" font-size="2.6" class="hd">ROOM SCHEDULE</text>')
    s += [f'<text x="{tx + cx}" y="{ty + 4.5}" font-size="2" class="hd" fill="#555">{h}</text>' for cx, h in cols]
    s.append(f'<line class="grid" x1="{tx}" y1="{ty + 5.6}" x2="{tx + 116}" y2="{ty + 5.6}"/>')
    for i, r in enumerate(lv["rooms"]):
        yy = ty + 9 + i * 3.6
        vals = [r["no"], r["name"].title() + (" (not scanned)" if r["space"] else ""),
                f'{ftin(r["w"])} × {ftin(r["d"])}' if r["w"] and r["d"] else "—",
                ("≈" if r["space"] else "") + sqft(r["area"]) if r["area"] else "—", r["ceil"]]
        s += [f'<text x="{tx + cx}" y="{yy:.2f}" font-size="2.1">{esc(v)}</text>' for (cx, _), v in zip(cols, vals)]
    yy = ty + 9 + len(lv["rooms"]) * 3.6
    s.append(f'<line class="grid" x1="{tx}" y1="{yy - 2.4:.2f}" x2="{tx + 116}" y2="{yy - 2.4:.2f}"/>')
    s.append(f'<text x="{tx + 9}" y="{yy + 0.6:.2f}" font-size="2.1" class="hd">Level total, inside walls</text>'
             f'<text x="{tx + 78}" y="{yy + 0.6:.2f}" font-size="2.1" class="hd">{sqft(lv["area"])}</text>')
    s.append(f'<text x="{tx + 9}" y="{yy + 4.2:.2f}" font-size="2.1">Level total, including walls</text>'
             f'<text x="{tx + 78}" y="{yy + 4.2:.2f}" font-size="2.1">{sqft(lv["areaWalls"])}</text>')
    # notes + scale bar
    bx = 140
    notes = [
        ("hd", f"ALL LEVELS: {sqft(TOTAL)} sq ft inside walls · {sqft(TOTAL_W)} sq ft including walls"),
        ("", "(Matterport's estimates; stairs on each level; not an ANSI Z765 / appraisal measurement)"),
        ("", "Scale 3/16\" = 1'-0\" (1:64) when printed on Letter landscape at 100%."),
        ("", "Walls and doorways: Matterport's room-boundary model. Doorway widths in gray."),
        ("", "Red: clear room dimensions, wall face to wall face (each leg of an L-shaped room)."),
        ("", "Blue: windows (W) and glass doors (GD), from the 3D scan, checked against the"),
        ("", "panoramas. Gray fill: kitchen counters / raised bar from the scan, with height."),
        ("", "Gray outside the walls: exterior wall runs, along the wall centerline."),
        ("", "No door swings or sill heights in the data. Accuracy ~1%: verify on site."),
    ] + [("", t) for t in config.get("sheetNotes", [])] + [
        ("", f"Source: {meta.get('source', '')} · listings/tools/matterport"),
    ]
    for i, (cls, t) in enumerate(notes):
        s.append(f'<text x="{bx}" y="{ty + i * 3.3:.2f}" font-size="{2.3 if cls else 1.95}" class="{cls}" '
                 f'fill="{"#1a1a1a" if cls else "#444"}">{esc(t)}</text>')
    sx, sy = bx, ty + len(notes) * 3.3 + 1.5
    ft = 0.3048 * SCALE
    for i in range(0, 20, 5):
        s.append(f'<rect x="{sx + i * ft:.2f}" y="{sy:.2f}" width="{5 * ft:.2f}" height="1.4" '
                 f'fill="{"#222" if (i // 5) % 2 == 0 else "#fff"}" stroke="#222" stroke-width="0.2"/>')
    s += [f'<text x="{sx + i * ft:.2f}" y="{sy + 4.4:.2f}" font-size="2" text-anchor="middle">{i}\'</text>' for i in (0, 5, 10, 15, 20)]
    s.append("</svg>")
    return "\n".join(s)


def dxf(lv):
    IN = 1 / M_PER_IN
    layers = [("A-WALL", 7), ("A-DOOR", 8), ("A-GLAZ", 5), ("A-FLOR-CASE", 9), ("A-AREA-CENTERLINE", 3), ("A-ANNO-TEXT", 7), ("A-ANNO-DIMS", 1)]
    out = ["0", "SECTION", "2", "HEADER", "9", "$ACADVER", "1", "AC1009", "9", "$INSUNITS", "70", "1", "0", "ENDSEC",
           "0", "SECTION", "2", "TABLES", "0", "TABLE", "2", "LAYER", "70", str(len(layers))]
    for name, color in layers:
        out += ["0", "LAYER", "2", name, "70", "0", "62", str(color), "6", "CONTINUOUS"]
    out += ["0", "ENDTAB", "0", "ENDSEC", "0", "SECTION", "2", "ENTITIES"]

    def line(layer, a, b):
        out.extend(["0", "LINE", "8", layer, "10", f"{a[0] * IN:.3f}", "20", f"{a[1] * IN:.3f}", "30", "0",
                    "11", f"{b[0] * IN:.3f}", "21", f"{b[1] * IN:.3f}", "31", "0"])

    def pline(layer, pts):
        out.extend(["0", "POLYLINE", "8", layer, "66", "1", "70", "1"])
        for x, y in pts:
            out.extend(["0", "VERTEX", "8", layer, "10", f"{x * IN:.3f}", "20", f"{y * IN:.3f}", "30", "0"])
        out.extend(["0", "SEQEND", "8", layer])

    def text(layer, p, h_in, t, ang=0.0):
        out.extend(["0", "TEXT", "8", layer, "10", f"{p[0] * IN:.3f}", "20", f"{p[1] * IN:.3f}", "30", "0", "40", f"{h_in:.2f}",
                    "1", t, "50", f"{ang:.1f}", "72", "1", "11", f"{p[0] * IN:.3f}", "21", f"{p[1] * IN:.3f}", "31", "0"])

    for w in lv["walls"]:
        pline("A-WALL", w)
    for a, b in lv["jambs"]:
        line("A-DOOR", a, b)
    for dr in lv["doors"]:
        text("A-DOOR", dr["center"], 2.5, ftin(dr["width"]), math.degrees(math.atan2(dr["dir"][1], dr["dir"][0])))
    for a, b in lv["faces"] + lv["glass"]:
        line("A-GLAZ", a, b)
    for sl in lv["sliders"]:
        for pnl in sl["panels"]:
            pline("A-DOOR", pnl)
        text("A-DOOR", sl["label_at"], 2.5, f"MIRROR SLIDING DOORS {ftin(sl['width'])}", math.degrees(math.atan2(sl["dir"][1], sl["dir"][0])))
    for w in lv["windows"]:
        c = (w["p0"][0] + w["d"][0] * w["u"], w["p0"][1] + w["d"][1] * w["u"])
        text("A-GLAZ", c, 2.5, ("GD " if w["kind"] == "glass door" else "W ") + ftin(w["width"]), math.degrees(math.atan2(w["d"][1], w["d"][0])))
    for c in lv["counters"]:
        pline("A-FLOR-CASE", c["poly"])
        xs, ys = [p[0] for p in c["poly"]], [p[1] for p in c["poly"]]
        text("A-FLOR-CASE", ((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2), 2.5,
             f'{"RAISED BAR" if c["kind"] == "raised bar" else "COUNTER"} {ftin(c["height"])} H')
    for r in lv["rooms"]:
        pline("A-AREA-CENTERLINE", r["poly"])
        x, y = r["label"]
        text("A-ANNO-TEXT", (x, y + 0.12), 5, f'{r["no"]} {r["name"]}')
        if r["w"] and r["d"]:
            text("A-ANNO-TEXT", (x, y - 0.08), 4, f'{ftin(r["w"])} x {ftin(r["d"])}  {sqft(r["area"])} sq ft')
        for a, b, L in r["lines"]:
            line("A-ANNO-DIMS", a, b)
            text("A-ANNO-DIMS", ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), 3, ftin(L), math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])))
    for a, b, L, _ in lv["ext"]:
        line("A-ANNO-DIMS", a, b)
        text("A-ANNO-DIMS", ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), 3, ftin(L), math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])))
    out += ["0", "ENDSEC", "0", "EOF"]
    return "\r\n".join(out) + "\r\n"


for old in glob.glob(os.path.join(PLANS, "A-*.svg")) + glob.glob(os.path.join(PLANS, "A-*.dxf")):
    os.remove(old)                                             # all generated; names follow the sheet order
for lv in levels:
    base = os.path.join(PLANS, f"A-{lv['no']}-{slug(lv['title'])}")
    open(base + ".svg", "w").write(sheet_svg(lv))
    with open(base + ".dxf", "w", newline="") as fh:
        fh.write(dxf(lv))
    print(f"A-{lv['no']} {lv['title']}: {len(lv['rooms'])} rooms, {len(lv['doors'])} doorways, {len(lv['windows'])} windows/glass doors, "
          f"{len(lv['counters'])} counters; {sqft(lv['area'])} sq ft inside walls, {sqft(lv['areaWalls'])} including walls")
