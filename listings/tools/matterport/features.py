"""Step 3: windows, glass doors and kitchen counters, from the textured mesh.

Usage: python3 -I features.py <out-dir> <work-dir>
Reads   <out-dir>/plans/room-bounds.json, model.json, 3d/obj/*, plans/plan-config.json (optional)
Writes  <out-dir>/plans/features.json
        <work-dir>/review/<level>.png   elevation of every exterior wall with the detections boxed
                                        (magenta = window, green = glass door) -- check these
Matterport's room-bounds model has doorways but no windows, and no counters. So:

Windows. Every exterior wall is rendered straight-on from the textured mesh (2.5 cm/px).
  Matterport reconstructs glass as a flat plane set 4-30 cm into the wall, carrying the outdoor
  view; art and plants sit on the wall plane; mirrors produce a deep, uneven 'room'. A column at
  window height (0.95-1.75 m) is glass if it is recessed and textured, or shows bright sky.
  Runs of glass columns (mullions <= 32 cm bridged) wider than 45 cm become windows; glass that
  reaches within 30 cm of the floor becomes a glass door. Matterport doorways are cut out.
Counters. In rooms Matterport classifies as Kitchen: up-facing surfaces at counter height
  (0.84-1.06 m) and raised-bar height (1.10-1.40 m), outlined on a 2.5 cm grid.
Overrides. plan-config.json "openings" add or replace openings on a wall (Matterport edge id,
  distance along the edge from its first vertex), for what the scan textures too poorly to detect.
"""
import json
import math
import os
import statistics as st
import subprocess
import sys

sys.dont_write_bytecode = True                        # no __pycache__ in the repo
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import edits  # noqa: E402  (hand corrections from plan-config.json)

OUT, WORK = sys.argv[1:3]
PX = 0.025
cfg_path = os.path.join(OUT, "plans", "plan-config.json")
config = json.load(open(cfg_path)) if os.path.exists(cfg_path) else {}
bounds = edits.apply(json.load(open(os.path.join(OUT, "plans", "room-bounds.json"))), config)
meta = json.load(open(os.path.join(OUT, "model.json")))
ELEV = {f["label"]: f.get("elevation") or 0.0 for f in meta["floors"]}
OBJ_DIR = os.path.join(OUT, "3d", "obj")
os.makedirs(os.path.join(WORK, "ppm"), exist_ok=True)
os.makedirs(os.path.join(WORK, "review"), exist_ok=True)


# ------------------------------------------------------------------ mesh ---
def load_ppm(path):
    data = open(path, "rb").read()
    parts, pos = [], 0
    while len(parts) < 4:
        while data[pos:pos + 1].isspace():
            pos += 1
        end = pos
        while not data[end:end + 1].isspace():
            end += 1
        parts.append(data[pos:end]); pos = end
    return int(parts[1]), int(parts[2]), bytearray(data[pos + 1:])


V, T, TRIS, mtl, cur = [], [], [], {}, None
for line in open(os.path.join(OBJ_DIR, "model.mtl")):
    p = line.split()
    if p and p[0] == "newmtl":
        m = p[1]
    elif p and p[0] == "map_Kd":
        mtl[m] = p[1]
for line in open(os.path.join(OBJ_DIR, "model.obj")):
    if line.startswith("v "):
        x, y, z = map(float, line.split()[1:4]); V.append((x, -z, y))       # glTF Y-up -> model Z-up
    elif line.startswith("vt "):
        T.append(tuple(map(float, line.split()[1:3])))
    elif line.startswith("usemtl"):
        cur = line.split()[1]
    elif line.startswith("f "):
        TRIS.append(([tuple(int(a) - 1 for a in t.split("/")) for t in line.split()[1:]], cur))
TEX = {}
for m, f in mtl.items():
    ppm = os.path.join(WORK, "ppm", os.path.splitext(f)[0] + ".ppm")
    if not os.path.exists(ppm):
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", os.path.join(OBJ_DIR, f), "-vf", "scale=1024:1024",
                        "-f", "image2", "-vcodec", "ppm", ppm], check=True)
    TEX[m] = load_ppm(ppm)


# -------------------------------------------------------------- geometry ---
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


def exterior_walls(f):
    """Edges with a room on one side only. 'inner' = centerline -> interior face distance."""
    Vx = {v["id"]: (v["position"]["x"], v["position"]["y"]) for v in f["vertices"]}
    E = {e["id"]: e for e in f["edges"]}
    rooms = [(r, [Vx[v] for v in loop([e["id"] for e in r["boundary"]["edges"]], E)]) for r in f["rooms"]]
    walls = []
    for e in f["edges"]:
        p0, p1 = Vx[e["vertices"][0]["id"]], Vx[e["vertices"][1]["id"]]
        L = math.hypot(p1[0] - p0[0], p1[1] - p0[1])
        if L < 0.5:
            continue
        d = ((p1[0] - p0[0]) / L, (p1[1] - p0[1]) / L); n = (-d[1], d[0])
        t, b = e["thickness"], e["centerLineBias"]
        mid = ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2); pr = t + 0.2
        left = [r for r, pg in rooms if inside((mid[0] + n[0] * pr, mid[1] + n[1] * pr), pg)]
        right = [r for r, pg in rooms if inside((mid[0] - n[0] * pr, mid[1] - n[1] * pr), pg)]
        if bool(left) == bool(right):
            continue
        room = (left or right)[0]
        walls.append({"edge": e["id"], "p0": p0, "p1": p1, "L": L, "d": d,
                      "out": (-n[0], -n[1]) if left else n, "inner": b * t if left else (1 - b) * t,
                      "openings": e["openings"] or [],
                      "room": "/".join(c["label"] for c in room["classifications"]) or "Room"})
    return walls, rooms


def elevation(w, fz):
    """Straight-on render of a wall: color + depth (0 = interior face, + = outward), 2.9 m tall."""
    p0, d, out, inner, L = w["p0"], w["d"], w["out"], w["inner"], w["L"]
    W, H = int(L / PX) + 1, int(2.9 / PX) + 1
    zb = [9.0] * (W * H); img = bytearray([40, 40, 40] * (W * H))
    for idx, m in TRIS:
        U = []
        for k in idx:
            x, y, z = V[k[0]]
            rx, ry = x - p0[0], y - p0[1]
            U.append((rx * d[0] + ry * d[1], z - fz, rx * out[0] + ry * out[1] + inner))
        if max(a[0] for a in U) < -0.05 or min(a[0] for a in U) > L + 0.05:
            continue
        if max(a[2] for a in U) < -0.2 or min(a[2] for a in U) > 1.5 or max(a[1] for a in U) < 0 or min(a[1] for a in U) > 2.9:
            continue
        UV = [T[k[1]] for k in idx]; tex = TEX.get(m)
        X = [a[0] / PX for a in U]; Y = [(2.9 - a[1]) / PX for a in U]
        area = (X[1] - X[0]) * (Y[2] - Y[0]) - (X[2] - X[0]) * (Y[1] - Y[0])
        if abs(area) < 1e-6:
            continue
        for py in range(max(int(min(Y)), 0), min(int(max(Y)) + 1, H - 1) + 1):
            for px in range(max(int(min(X)), 0), min(int(max(X)) + 1, W - 1) + 1):
                fx, fy = px + 0.5, py + 0.5
                w0 = ((X[1] - fx) * (Y[2] - fy) - (X[2] - fx) * (Y[1] - fy)) / area
                w1 = ((X[2] - fx) * (Y[0] - fy) - (X[0] - fx) * (Y[2] - fy)) / area
                w2 = 1 - w0 - w1
                if w0 < 0 or w1 < 0 or w2 < 0:
                    continue
                oo = w0 * U[0][2] + w1 * U[1][2] + w2 * U[2][2]
                k = py * W + px
                if oo < -0.2 or oo > 1.5 or oo >= zb[k]:
                    continue
                zb[k] = oo
                if tex:
                    tw, th, td = tex
                    uu = w0 * UV[0][0] + w1 * UV[1][0] + w2 * UV[2][0]
                    vv = w0 * UV[0][1] + w1 * UV[1][1] + w2 * UV[2][1]
                    t = (min(max(int((1 - vv) * th), 0), th - 1) * tw + min(max(int(uu * tw), 0), tw - 1)) * 3
                    img[k * 3:k * 3 + 3] = td[t:t + 3]
    return W, H, img, zb


def is_sky(r, g, b):
    return b - r >= 30 and (r + g + b) / 3 >= 175


def detect(w, W, H, img, dep):
    z_of = lambda py: 2.9 - (py + 0.5) * PX
    band = [py for py in range(H) if 0.95 <= z_of(py) <= 1.75]
    stats = []
    for px in range(W):
        ks = [py * W + px for py in band if dep[py * W + px] < 9]
        if len(ks) < 0.4 * len(band):
            stats.append(None); continue
        br = [sum(img[k * 3:k * 3 + 3]) / 3 for k in ks]
        ds = [dep[k] for k in ks]
        stats.append({"d": st.median(ds), "dsd": st.pstdev(ds), "bsd": st.pstdev(br),
                      "sky": sum(1 for k in ks if dep[k] > -0.05 and is_sky(*img[k * 3:k * 3 + 3])) / len(ks)})
    meds = [s["d"] for s in stats if s]
    if not meds:
        return []
    ref = st.median(meds)                                   # the wall plane
    score = []
    for s in stats:
        if not s:
            score.append(0); continue
        glass = 0.04 <= s["d"] - ref <= 0.30 and s["dsd"] <= 0.04
        if (glass and s["bsd"] >= 15) or s["sky"] >= 0.45:
            score.append(2)                                 # strong: seeds a run
        elif (glass and s["bsd"] >= 8) or s["sky"] >= 0.2:
            score.append(1)                                 # weak: only extends a run
        else:
            score.append(0)
    runs, px = [], 0
    grow = int(0.2 / PX)                                    # weak columns extend a core by <= 20 cm (frame/trim)
    while px < W:
        if score[px] == 2:
            a = px
            b = px
            while b < W - 1 and score[b + 1] == 2:
                b += 1
            px = b + 1
            a_lim, b_lim = max(0, a - grow), min(W - 1, b + grow)
            while a > a_lim and score[a - 1] >= 1:
                a -= 1
            while b < b_lim and score[b + 1] >= 1:
                b += 1
            if runs and a <= runs[-1][1]:
                runs[-1][1] = b + 1
            else:
                runs.append([a, b + 1])
        else:
            px += 1
    merged = []
    for r in runs:
        if merged and (r[0] - merged[-1][1]) * PX <= 0.32:
            merged[-1][1] = r[1]
        else:
            merged.append(r)
    L = w["L"]
    doors = [(o["relativeCenter"] * L - o["width"] / 2, o["relativeCenter"] * L + o["width"] / 2) for o in w["openings"]]
    found = []
    wall_c = wall_color(W, H, img, dep, [(a * PX, b * PX) for a, b in merged])   # paint color, glass excluded
    for a, b in merged:
        pieces = [(a * PX, b * PX)]
        for d0, d1 in doors:                                # cut Matterport doorways out of the glass
            nxt = []
            for u0, u1 in pieces:
                if d1 <= u0 or d0 >= u1:
                    nxt.append((u0, u1)); continue
                if d0 > u0:
                    nxt.append((u0, d0))
                if d1 < u1:
                    nxt.append((d1, u1))
            pieces = nxt
        for u0, u1 in pieces:
            a2, b2 = int(u0 / PX), max(int(u0 / PX) + 1, int(u1 / PX))
            rows = []
            for py in range(H):
                n = g = 0
                for x in range(a2, b2):
                    k = py * W + x
                    if dep[k] >= 9:
                        continue
                    n += 1
                    if 0.03 <= dep[k] - ref <= 0.30 or (dep[k] > -0.05 and is_sky(*img[k * 3:k * 3 + 3])):
                        g += 1
                if n >= 0.3 * (b2 - a2) and g >= 0.5 * n:
                    rows.append(z_of(py))
            sill, head = (min(rows), max(rows)) if rows else (None, None)
            sidelight = any(abs(u0 - d1) < 0.05 or abs(u1 - d0) < 0.05 for d0, d1 in doors)
            # glass door vs window: does the glass plane itself reach the floor? (furniture can't fake that)
            kind = "glass door" if sill is not None and sill <= 0.3 and not sidelight else "window"
            if u1 - u0 < (0.6 if kind == "glass door" else 0.45):
                continue
            sill2, head2 = extent(W, H, img, dep, u0, u1, wall_c)
            found.append({"kind": kind, "from": round(u0, 3), "to": round(u1, 3),
                          "sill": sill2, "head": head2, "source": "detected"})
    return found


def wall_color(W, H, img, dep, spans):
    """Median paint color of a wall elevation (0.5-2.0 m, outside the given (from, to) spans)."""
    z_of = lambda py: 2.9 - (py + 0.5) * PX
    px = [img[(y * W + x) * 3:(y * W + x) * 3 + 3] for x in range(2, W - 2, 2) for y in range(2, H - 2, 2)
          if 0.5 <= z_of(y) <= 2.0 and dep[y * W + x] < 9 and not any(a <= x * PX <= b for a, b in spans)]
    if not px:
        return None
    return tuple(st.median(c[i] for c in px) for i in range(3))


def extent(W, H, img, dep, u0, u1, wall):
    """Sill and head of a window: the contiguous block of rows through window height (~1.35 m)
    where the glass differs from the wall's paint. Stops at the first wall-colored row, so
    furniture below a window is not counted unless it touches the glass."""
    if wall is None:
        return None, None
    a, b = int(u0 / PX) + 2, max(int(u0 / PX) + 3, int(u1 / PX) - 2)
    z_of = lambda py: 2.9 - (py + 0.5) * PX

    def diff(py):
        cols = [img[(py * W + x) * 3:(py * W + x) * 3 + 3] for x in range(a, min(b, W)) if dep[py * W + x] < 9]
        if not cols:
            return None
        return sum(1 for c in cols if sum(abs(c[i] - wall[i]) for i in range(3)) > 75) / len(cols)
    mid = int((2.9 - 1.35) / PX)
    start = next((r for r in sorted(range(int((2.9 - 1.75) / PX), int((2.9 - 0.95) / PX)), key=lambda r: abs(r - mid))
                  if (diff(r) or 0) >= 0.4), None)
    if start is None:
        return None, None
    def grow(r, step, max_gap):
        # walk while rows differ from the paint; white muntins/transom bars up to max_gap rows are skipped
        last, gap = r, 0
        while 0 <= r + step < H:
            r += step
            if (diff(r) or 0) >= 0.2:
                last, gap = r, 0
            else:
                gap += 1
                if gap > max_gap:
                    break
        return last
    top = grow(start, -1, 4)      # up: skip bars up to 10 cm
    bot = grow(start, +1, 0)      # down: stop at the sill board (furniture below is not glass)
    return round(z_of(bot), 2), round(z_of(top), 2)


# --------------------------------------------------------------- counters ---
def dominant_angle(f):
    """Length-weighted dominant wall direction (mod 90 degrees), in radians."""
    Vx = {v["id"]: (v["position"]["x"], v["position"]["y"]) for v in f["vertices"]}
    bins = {}
    for e in f["edges"]:
        (x0, y0), (x1, y1) = Vx[e["vertices"][0]["id"]], Vx[e["vertices"][1]["id"]]
        a = round(math.degrees(math.atan2(y1 - y0, x1 - x0)) % 90)
        bins[a % 90] = bins.get(a % 90, 0) + math.hypot(x1 - x0, y1 - y0)
    return math.radians(max(bins, key=bins.get)) if bins else 0.0


def max_rect(cells):
    """Largest all-filled axis-aligned rectangle in a set of grid cells: (n, i0, i1, j0, j1)."""
    i0, i1 = min(c[0] for c in cells), max(c[0] for c in cells)
    j0, j1 = min(c[1] for c in cells), max(c[1] for c in cells)
    best = (0, 0, 0, 0, 0)
    hist = [0] * (i1 - i0 + 1)
    for j in range(j0, j1 + 1):
        for i in range(i0, i1 + 1):
            hist[i - i0] = hist[i - i0] + 1 if (i, j) in cells else 0
        stack = []
        for k in range(len(hist) + 1):
            h = hist[k] if k < len(hist) else 0
            start = k
            while stack and stack[-1][1] >= h:
                s, hh = stack.pop()
                if hh * (k - s) > best[0]:
                    best = (hh * (k - s), i0 + s, i0 + k - 1, j - hh + 1, j)
                start = s
            stack.append((start, h))
    return best


def counters(f, fz, rooms):
    kitchens = [pg for r, pg in rooms if any("Kitchen" in c["label"] for c in r["classifications"])]
    if not kitchens:
        return []
    C = 0.025
    th = dominant_angle(f)                                   # work in the walls' own axes
    ct, sn = math.cos(th), math.sin(th)
    rot = lambda x, y: (x * ct + y * sn, -x * sn + y * ct)
    unrot = lambda x, y: (x * ct - y * sn, x * sn + y * ct)
    kit_r = [[rot(*p) for p in pg] for pg in kitchens]
    xs = [p[0] for pg in kit_r for p in pg]; ys = [p[1] for pg in kit_r for p in pg]
    X0, Y0 = min(xs), min(ys)
    NX, NY = int((max(xs) - X0) / C) + 1, int((max(ys) - Y0) / C) + 1
    hgt = {}
    for idx, _ in TRIS:
        P = [V[k[0]] for k in idx]
        zs = [p[2] - fz for p in P]
        if min(zs) < 0.80 or max(zs) > 1.42:
            continue
        ux, uy = P[1][0] - P[0][0], P[1][1] - P[0][1]; vx, vy = P[2][0] - P[0][0], P[2][1] - P[0][1]
        uz, vz = P[1][2] - P[0][2], P[2][2] - P[0][2]
        nx, ny, nz = uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx
        nl = math.sqrt(nx * nx + ny * ny + nz * nz) or 1
        if nz / nl < 0.9:                                   # up-facing only
            continue
        R = [rot(p[0], p[1]) for p in P]
        X = [(p[0] - X0) / C for p in R]; Y = [(p[1] - Y0) / C for p in R]
        area = (X[1] - X[0]) * (Y[2] - Y[0]) - (X[2] - X[0]) * (Y[1] - Y[0])
        if abs(area) < 1e-9:
            continue
        for j in range(max(int(min(Y)), 0), min(int(max(Y)) + 1, NY - 1) + 1):
            for i in range(max(int(min(X)), 0), min(int(max(X)) + 1, NX - 1) + 1):
                fx, fy = i + 0.5, j + 0.5
                w0 = ((X[1] - fx) * (Y[2] - fy) - (X[2] - fx) * (Y[1] - fy)) / area
                w1 = ((X[2] - fx) * (Y[0] - fy) - (X[0] - fx) * (Y[2] - fy)) / area
                if w0 < 0 or w1 < 0 or 1 - w0 - w1 < 0:
                    continue
                z = w0 * zs[0] + w1 * zs[1] + (1 - w0 - w1) * zs[2]
                hgt[(i, j)] = max(hgt.get((i, j), 0), z)
    cell_in = lambda i, j: any(inside((X0 + (i + 0.5) * C, Y0 + (j + 0.5) * C), pg) for pg in kit_r)
    nb4 = ((1, 0), (-1, 0), (0, 1), (0, -1))
    grow = lambda s: s | {(i + a, j + b) for i, j in s for a, b in nb4}
    shrink = lambda s: {c for c in s if all((c[0] + a, c[1] + b) in s for a, b in nb4)}
    out = []
    for kind, lo, hi in (("counter", 0.84, 1.06), ("raised bar", 1.10, 1.40)):
        raw = {c for c, z in hgt.items() if lo <= z <= hi and cell_in(*c)}
        cells = shrink(shrink(grow(grow(raw))))              # close 2-cell gaps from mesh noise
        cells = grow(shrink(cells))                          # drop 1-cell spurs
        seen = set()
        for c0 in cells:
            if c0 in seen:
                continue
            comp, stack = set(), [c0]
            while stack:
                c = stack.pop()
                if c in seen or c not in cells:
                    continue
                seen.add(c); comp.add(c)
                stack += [(c[0] + a, c[1] + b) for a, b in nb4]
            # Fit as a union of rectangles (straight runs, L-shapes). The scanned tops have holes
            # (sink basins, stools, noise), so: seed with the largest fully filled block, grow each
            # side while the new row/column is >= 40% filled, keep it if >= 55% filled overall.
            rest, keep, best = set(comp), set(), None
            fill = lambda i0, i1, j0, j1: sum((i, j) in comp for i in range(i0, i1 + 1) for j in range(j0, j1 + 1))
            for _ in range(4):
                if not rest:
                    break
                n, i0, i1, j0, j1 = max_rect(rest)
                if n < 40 or min(i1 - i0, j1 - j0) < 2:
                    break
                grown = True
                while grown:
                    grown = False
                    for side in ("l", "r", "d", "u"):
                        a0, a1, b0, b1 = {"l": (i0 - 1, i0 - 1, j0, j1), "r": (i1 + 1, i1 + 1, j0, j1),
                                          "d": (i0, i1, j0 - 1, j0 - 1), "u": (i0, i1, j1 + 1, j1 + 1)}[side]
                        if fill(a0, a1, b0, b1) >= 0.4 * (a1 - a0 + 1) * (b1 - b0 + 1):
                            i0, i1, j0, j1 = min(i0, a0), max(i1, a1), min(j0, b0), max(j1, b1)
                            grown = True
                block = {(i, j) for i in range(i0, i1 + 1) for j in range(j0, j1 + 1)}
                rest -= block
                w_, h_ = (i1 - i0 + 1) * C, (j1 - j0 + 1) * C
                if min(w_, h_) >= 0.1 and max(w_, h_) >= 0.5 and w_ * h_ >= 0.12 and fill(i0, i1, j0, j1) >= 0.55 * len(block):
                    keep |= block
                    if not best or w_ * h_ > best[0]:
                        best = (w_ * h_, X0 + (i0 + i1 + 1) / 2 * C, Y0 + (j0 + j1 + 1) / 2 * C, w_ >= h_)
            if len(keep) * C * C < 0.2:
                continue
            poly = [unrot(X0 + i * C, Y0 + j * C) for i, j in outline(keep)]
            zs = sorted(hgt[c] for c in keep if c in hgt)
            lx, ly = unrot(best[1], best[2])                  # label: middle of the largest straight run
            out.append({"level": f["label"], "kind": kind, "height": round(zs[len(zs) // 2], 2),
                        "poly": [(round(x, 3), round(y, 3)) for x, y in poly],
                        "labelAt": (round(lx, 3), round(ly, 3)),
                        "labelAngle": round(math.degrees(th) + (0 if best[3] else 90), 1)})
    return out


def outline(comp):
    """Outer boundary of a set of grid cells, as a simplified polygon in grid-corner units."""
    nxt = {}
    for i, j in comp:
        if (i, j - 1) not in comp: nxt.setdefault((i, j), []).append((i + 1, j))
        if (i + 1, j) not in comp: nxt.setdefault((i + 1, j), []).append((i + 1, j + 1))
        if (i, j + 1) not in comp: nxt.setdefault((i + 1, j + 1), []).append((i, j + 1))
        if (i - 1, j) not in comp: nxt.setdefault((i, j + 1), []).append((i, j))
    loops = []
    while nxt:
        start = next(iter(nxt)); p = start; lp = []
        while True:
            lp.append(p)
            q = nxt[p].pop()
            if not nxt[p]:
                del nxt[p]
            p = q
            if p == start:
                break
        loops.append(lp)
    area = lambda lp: abs(sum(lp[k][0] * lp[k - 1][1] - lp[k - 1][0] * lp[k][1] for k in range(len(lp)))) / 2
    lp = max(loops, key=area)
    pts = [p for k, p in enumerate(lp)                       # drop collinear corners
           if (lp[k - 1][0] - p[0]) * (lp[(k + 1) % len(lp)][1] - p[1]) != (lp[k - 1][1] - p[1]) * (lp[(k + 1) % len(lp)][0] - p[0])]

    def dp(seq, eps):
        if len(seq) < 3:
            return seq
        a, b = seq[0], seq[-1]
        L = math.hypot(b[0] - a[0], b[1] - a[1]) or 1e-9
        dists = [abs((b[0] - a[0]) * (a[1] - p[1]) - (a[0] - p[0]) * (b[1] - a[1])) / L for p in seq[1:-1]]
        k = max(range(len(dists)), key=dists.__getitem__)
        if dists[k] > eps:
            return dp(seq[:k + 2], eps)[:-1] + dp(seq[k + 1:], eps)
        return [a, b]
    # closed loop: split at the corner farthest from the start, simplify both halves (1.5 cells = ~4 cm)
    k = max(range(len(pts)), key=lambda i: math.hypot(pts[i][0] - pts[0][0], pts[i][1] - pts[0][1]))
    return dp(pts[:k + 1], 1.5)[:-1] + dp(pts[k:] + [pts[0]], 1.5)[:-1]


# ------------------------------------------------------------------ main ---
openings, counter_list, review, elev_cache = [], [], [], {}
for f in sorted(bounds["floors"], key=lambda f: f["sequence"]):
    fz = ELEV.get(f["label"], 0.0)
    walls, rooms = exterior_walls(f)
    for k, w in enumerate(walls):
        W, H, img, dep = elevation(w, fz)
        elev_cache[w["edge"]] = (W, H, img, dep)
        found = detect(w, W, H, img, dep)
        for o in found:
            openings.append({"level": f["label"], "edge": w["edge"], **o})
        review.append((f["label"], k, w, W, H, img, found))
    counter_list += counters(f, fz, rooms)

# overrides from plan-config.json ("from"/"to" omitted = the whole wall; glazing skips Matterport doorways)
known = {}
for f in bounds["floors"]:
    Vx = {v["id"]: (v["position"]["x"], v["position"]["y"]) for v in f["vertices"]}
    for e in f["edges"]:
        (x0, y0), (x1, y1) = Vx[e["vertices"][0]["id"]], Vx[e["vertices"][1]["id"]]
        known[e["id"]] = (f["label"], math.hypot(x1 - x0, y1 - y0), e["openings"] or [])
for o in config.get("openings", []):
    if o["edge"] not in known:
        print(f"WARNING: override edge {o['edge']} is not in room-bounds.json; skipped")
        continue
    level, L, doors_ = known[o["edge"]]
    lo, hi = o.get("from", 0.0), o.get("to", L)
    openings = [x for x in openings if not (x["edge"] == o["edge"] and x["from"] < hi and lo < x["to"])]
    kind = o.get("kind", "none")
    if kind == "none":
        continue
    pieces = [(lo, hi)]
    if kind in ("window", "glass door"):
        for dd in doors_:
            d0, d1 = dd["relativeCenter"] * L - dd["width"] / 2, dd["relativeCenter"] * L + dd["width"] / 2
            pieces = [p for u0, u1 in pieces for p in ((u0, min(u1, d0)), (max(u0, d1), u1)) if p[1] - p[0] > 0.05]
    for u0, u1 in pieces:
        sill, head = o.get("sill"), o.get("head")
        if sill is None and kind in ("window", "glass door") and o["edge"] in elev_cache:   # measure it like a detection
            W, H, img, dep = elev_cache[o["edge"]]
            glass = pieces + [(x["from"], x["to"]) for x in openings if x["edge"] == o["edge"]]
            sill, head = extent(W, H, img, dep, u0, u1, wall_color(W, H, img, dep, glass))
        openings.append({"level": level, "edge": o["edge"], "kind": kind, "from": round(u0, 3), "to": round(u1, 3),
                         "sill": sill, "head": head, "source": "override", "note": o.get("note", "")})

json.dump({"openings": openings, "counters": counter_list}, open(os.path.join(OUT, "plans", "features.json"), "w"), indent=1)

# review sheets: every exterior wall, detections boxed
for level in sorted({r[0] for r in review}):
    tiles = []
    for lv, k, w, W, H, img, found in review:
        if lv != level:
            continue
        img = bytearray(img)
        for o in [x for x in openings if x["edge"] == w["edge"]]:
            col = {"window": b"\xff\x00\xff", "glass door": b"\x00\xc0\x00"}.get(o["kind"], b"\xff\x80\x00")
            a, b = int(o["from"] / PX), min(int(o["to"] / PX), W - 1)
            for x in range(a, b + 1):
                for py in (0, 1, H - 2, H - 1):
                    img[(py * W + x) * 3:(py * W + x) * 3 + 3] = col
            for py in range(H):
                for x in (a, b):
                    img[(py * W + x) * 3:(py * W + x) * 3 + 3] = col
        p = os.path.join(WORK, "review", f"{level.replace(' ', '')}-{k:02d}.ppm")
        with open(p, "wb") as fh:
            fh.write(b"P6\n%d %d\n255\n" % (W, H)); fh.write(img)
        tiles.append((p, f"{k:02d} {w['room']} L={w['L']:.2f}m edge {w['edge']}"))
    seq = os.path.join(WORK, "review", "seq"); os.makedirs(seq, exist_ok=True)
    for f_ in os.listdir(seq):
        os.remove(os.path.join(seq, f_))
    for n, (p, label) in enumerate(tiles):
        label = label.replace(":", "\\:").replace("'", "")
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", p, "-vf",
                        f"pad=max(iw\\,330):ih+22:2:20:color=white,drawtext=text='{label}':fontsize=11:x=3:y=4:fontcolor=black,"
                        "scale=330:142:force_original_aspect_ratio=decrease,pad=330:142:0:0:color=white",
                        os.path.join(seq, f"{n:03d}.png")], check=True)
    rows = (len(tiles) + 2) // 3
    sheet = os.path.join(WORK, "review", f"{level.replace(' ', '')}.png")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-framerate", "1", "-i", os.path.join(seq, "%03d.png"),
                    "-vf", f"tile=3x{rows}:color=white", "-frames:v", "1", sheet], check=True)
    print(f"review sheet: {sheet}")

for o in openings:
    print(f"  {o['level']}  {o['kind']:10} {o['to'] - o['from']:.2f} m  edge {o['edge']}  [{o['source']}]")
for c in counter_list:
    print(f"  {c['level']}  {c['kind']:10} h={c['height']} m  {len(c['poly'])}-point outline")
