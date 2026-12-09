"""Step: quick renders of the 3D models (a check that they came out right, and a look at them).

Usage: python3 -I preview.py <out-dir> <work-dir>
  3d/obj/model.obj   (scan)  -> 3d/preview.jpg        cutaway per level (ceilings removed)
  3d/clean/model.obj (clean) -> 3d/clean/preview.jpg  each level + the whole house
Tiny software rasterizer (textures or flat material colors); needs ffmpeg.
"""
import json
import math
import os
import subprocess
import sys

OUT, WORK = sys.argv[1:3]
W, H = 960, 640
meta = json.load(open(os.path.join(OUT, "model.json")))
floors = sorted(meta["floors"], key=lambda f: f["sequence"])
os.makedirs(os.path.join(WORK, "ppm"), exist_ok=True)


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
    return int(parts[1]), int(parts[2]), data[pos + 1:]


def load_obj(obj_dir):
    V, T, tris, mats, cur, grp = [], [], [], {}, None, ""
    m = None
    for line in open(os.path.join(obj_dir, "model.mtl")):
        p = line.split()
        if not p:
            continue
        if p[0] == "newmtl":
            m = p[1]; mats[m] = {"Kd": (0.7, 0.7, 0.7), "d": 1.0, "tex": None}
        elif p[0] == "Kd":
            mats[m]["Kd"] = tuple(map(float, p[1:4]))
        elif p[0] == "d":
            mats[m]["d"] = float(p[1])
        elif p[0] == "map_Kd":
            ppm = os.path.join(WORK, "ppm", os.path.splitext(p[1])[0] + ".ppm")
            if not os.path.exists(ppm):
                subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", os.path.join(obj_dir, p[1]), "-vf", "scale=1024:1024",
                                "-f", "image2", "-vcodec", "ppm", ppm], check=True)
            mats[m]["tex"] = load_ppm(ppm)
    for line in open(os.path.join(obj_dir, "model.obj")):
        if line.startswith("v "):
            V.append(tuple(map(float, line.split()[1:4])))
        elif line.startswith("vt "):
            T.append(tuple(map(float, line.split()[1:3])))
        elif line.startswith("usemtl"):
            cur = line.split()[1]
        elif line.startswith("o "):
            grp = line.split()[1]
        elif line.startswith("f "):
            idx = []
            for t in line.split()[1:]:
                parts = t.split("/")
                idx.append((int(parts[0]) - 1, int(parts[1]) - 1 if len(parts) > 1 and parts[1] else None))
            tris.append((idx, cur, grp))
    return V, T, tris, mats


def render(V, T, sel, mats, yaw_deg=210, pitch_deg=50):
    xs = [V[k[0]][0] for i, _, _ in sel for k in i]; ys = [V[k[0]][1] for i, _, _ in sel for k in i]; zs = [V[k[0]][2] for i, _, _ in sel for k in i]
    cx, cy, cz = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2, (min(zs) + max(zs)) / 2
    R = max(max(xs) - min(xs), max(zs) - min(zs)) * 1.05
    yaw, pitch = math.radians(yaw_deg), math.radians(pitch_deg)
    fwd = (math.cos(pitch) * math.sin(yaw), -math.sin(pitch), math.cos(pitch) * math.cos(yaw))
    eye = (cx - fwd[0] * R * 1.6, cy - fwd[1] * R * 1.6, cz - fwd[2] * R * 1.6)
    right = (math.cos(yaw), 0, -math.sin(yaw))
    up = (right[1] * fwd[2] - right[2] * fwd[1], right[2] * fwd[0] - right[0] * fwd[2], right[0] * fwd[1] - right[1] * fwd[0])
    up = tuple(-u for u in up) if up[1] < 0 else up
    light = (0.35, 0.85, 0.40)
    F = W * 0.95

    def proj(p):
        d = (p[0] - eye[0], p[1] - eye[1], p[2] - eye[2])
        z = sum(d[i] * fwd[i] for i in range(3))
        return (W / 2 + F * sum(d[i] * right[i] for i in range(3)) / z, H / 2 - F * sum(d[i] * up[i] for i in range(3)) / z, z)
    img = bytearray([245, 245, 245] * W * H); zb = [1e9] * (W * H)
    for idx, m, _ in sel:
        mat = mats.get(m) or {"Kd": (0.7, 0.7, 0.7), "d": 1.0, "tex": None}
        if mat["d"] < 1:
            continue                                            # glass: leave see-through
        A, B, C = (V[k[0]] for k in idx)
        P = [proj(A), proj(B), proj(C)]
        if min(p[2] for p in P) <= 0.1:
            continue
        tex = mat["tex"]
        if not tex:
            u = [B[i] - A[i] for i in range(3)]; v = [C[i] - A[i] for i in range(3)]
            n = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
            ln = math.sqrt(sum(x * x for x in n)) or 1
            shade = 0.5 + 0.5 * abs(sum(n[i] * light[i] for i in range(3))) / ln
            flat = bytes(min(255, int(255 * c * shade)) for c in mat["Kd"])
        UV = [T[k[1]] if k[1] is not None else (0, 0) for k in idx]
        (x0, y0, z0), (x1, y1, z1), (x2, y2, z2) = P
        area = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)
        if abs(area) < 1e-9:
            continue
        iz = (1 / z0, 1 / z1, 1 / z2)
        for py in range(max(int(min(y0, y1, y2)), 0), min(int(max(y0, y1, y2)) + 1, H - 1) + 1):
            for px in range(max(int(min(x0, x1, x2)), 0), min(int(max(x0, x1, x2)) + 1, W - 1) + 1):
                fx, fy = px + 0.5, py + 0.5
                w0 = ((x1 - fx) * (y2 - fy) - (x2 - fx) * (y1 - fy)) / area
                w1 = ((x2 - fx) * (y0 - fy) - (x0 - fx) * (y2 - fy)) / area
                w2 = 1 - w0 - w1
                if w0 < 0 or w1 < 0 or w2 < 0:
                    continue
                z = 1 / (w0 * iz[0] + w1 * iz[1] + w2 * iz[2])
                o = py * W + px
                if z >= zb[o]:
                    continue
                zb[o] = z
                if tex:
                    uu = (w0 * UV[0][0] * iz[0] + w1 * UV[1][0] * iz[1] + w2 * UV[2][0] * iz[2]) * z
                    vv = (w0 * UV[0][1] * iz[0] + w1 * UV[1][1] * iz[1] + w2 * UV[2][1] * iz[2]) * z
                    tw, th, td = tex
                    t = (min(max(int((1 - vv) * th), 0), th - 1) * tw + min(max(int(uu * tw), 0), tw - 1)) * 3
                    img[o * 3:o * 3 + 3] = td[t:t + 3]
                else:
                    img[o * 3:o * 3 + 3] = flat
    return img


def sheet(panels, dst):
    paths, chains = [], []
    for i, (img, label) in enumerate(panels):
        p = os.path.join(WORK, f"preview-{os.path.basename(os.path.dirname(dst))}-{i}.ppm")
        with open(p, "wb") as fh:
            fh.write(b"P6\n%d %d\n255\n" % (W, H)); fh.write(img)
        paths += ["-i", p]
        chains.append(f"[{i}]drawtext=text='{label}':fontsize=22:x=14:y=12:fontcolor=black[p{i}]")
    graph = ";".join(chains) + ";" + "".join(f"[p{i}]" for i in range(len(panels))) + f"hstack=inputs={len(panels)}" \
        if len(panels) > 1 else chains[0].replace("[p0]", "")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *paths, "-filter_complex", graph, "-q:v", "3", dst], check=True)
    print(os.path.relpath(dst, OUT))


# scan model: cutaway per level, from its floor to just under the next floor
scan_dir = os.path.join(OUT, "3d", "obj")
if os.path.exists(os.path.join(scan_dir, "model.obj")):
    V, T, tris, mats = load_obj(scan_dir)
    panels = []
    for i, f in enumerate(floors):
        lo = f["elevation"] - 0.15
        hi = (floors[i + 1]["elevation"] - 0.65) if i + 1 < len(floors) else f["elevation"] + 2.35
        sel = [t for t in tris if all(lo <= V[k[0]][1] <= hi for k in t[0])]
        panels.append((render(V, T, sel, mats), f"{f['label']} (scan, ceiling removed)"))
    sheet(panels, os.path.join(OUT, "3d", "preview.jpg"))

# clean model: each level on its own, then the whole house
clean_dir = os.path.join(OUT, "3d", "clean")
if os.path.exists(os.path.join(clean_dir, "model.obj")):
    V, T, tris, mats = load_obj(clean_dir)
    levels = []
    for _, _, g in tris:
        lv = g.split(":")[0]
        if lv not in levels:
            levels.append(lv)
    panels = [(render(V, T, [t for t in tris if t[2].split(":")[0] == lv], mats), lv.replace("_", " ")) for lv in levels]
    panels.append((render(V, T, tris, mats), "Whole house"))
    sheet(panels, os.path.join(clean_dir, "preview.jpg"))
