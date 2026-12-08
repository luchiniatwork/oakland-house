"""Step 6: textured cutaway render of each level from the exported OBJ -> <out-dir>/3d/preview.jpg.

A check that geometry and textures survived the export (and a quick look at the model).
Usage: python3 -I preview.py <out-dir> <work-dir>      (tiny software rasterizer; needs ffmpeg)
"""
import json
import math
import os
import subprocess
import sys

OUT, WORK = sys.argv[1:3]
OBJ_DIR = os.path.join(OUT, "3d", "obj")
W, H = 960, 640
meta = json.load(open(os.path.join(OUT, "model.json")))
floors = sorted(meta["floors"], key=lambda f: f["sequence"])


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


V, T, tris, mtl, cur = [], [], [], {}, None
for line in open(os.path.join(OBJ_DIR, "model.mtl")):
    p = line.split()
    if p and p[0] == "newmtl":
        m = p[1]
    elif p and p[0] == "map_Kd":
        mtl[m] = p[1]
for line in open(os.path.join(OBJ_DIR, "model.obj")):
    if line.startswith("v "):
        V.append(tuple(map(float, line.split()[1:4])))
    elif line.startswith("vt "):
        T.append(tuple(map(float, line.split()[1:3])))
    elif line.startswith("usemtl"):
        cur = line.split()[1]
    elif line.startswith("f "):
        tris.append(([tuple(int(x) - 1 for x in t.split("/")) for t in line.split()[1:]], cur))
os.makedirs(os.path.join(WORK, "ppm"), exist_ok=True)
TEX = {}
for m, f in mtl.items():
    ppm = os.path.join(WORK, "ppm", os.path.splitext(f)[0] + ".ppm")
    if not os.path.exists(ppm):
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", os.path.join(OBJ_DIR, f), "-vf", "scale=1024:1024",
                        "-f", "image2", "-vcodec", "ppm", ppm], check=True)
    TEX[m] = load_ppm(ppm)


def render(ymin, ymax, yaw_deg=210, pitch_deg=50):
    sel = [(i, m) for i, m in tris if all(ymin <= V[k[0]][1] <= ymax for k in i)]
    xs = [V[k[0]][0] for i, _ in sel for k in i]; ys = [V[k[0]][1] for i, _ in sel for k in i]; zs = [V[k[0]][2] for i, _ in sel for k in i]
    cx, cy, cz = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2, (min(zs) + max(zs)) / 2
    R = max(max(xs) - min(xs), max(zs) - min(zs)) * 1.05
    yaw, pitch = math.radians(yaw_deg), math.radians(pitch_deg)
    fwd = (math.cos(pitch) * math.sin(yaw), -math.sin(pitch), math.cos(pitch) * math.cos(yaw))
    eye = (cx - fwd[0] * R * 1.6, cy - fwd[1] * R * 1.6, cz - fwd[2] * R * 1.6)
    right = (math.cos(yaw), 0, -math.sin(yaw))
    up = (right[1] * fwd[2] - right[2] * fwd[1], right[2] * fwd[0] - right[0] * fwd[2], right[0] * fwd[1] - right[1] * fwd[0])
    up = tuple(-u for u in up) if up[1] < 0 else up
    F = W * 0.95

    def proj(p):
        d = (p[0] - eye[0], p[1] - eye[1], p[2] - eye[2])
        z = sum(d[i] * fwd[i] for i in range(3))
        return (W / 2 + F * sum(d[i] * right[i] for i in range(3)) / z, H / 2 - F * sum(d[i] * up[i] for i in range(3)) / z, z)
    img = bytearray([245, 245, 245] * W * H); zb = [1e9] * (W * H)
    for idx, m in sel:
        P = [proj(V[k[0]]) for k in idx]
        if min(p[2] for p in P) <= 0.1:
            continue
        UV = [T[k[1]] for k in idx]; tex = TEX.get(m)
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
                    u = (w0 * UV[0][0] * iz[0] + w1 * UV[1][0] * iz[1] + w2 * UV[2][0] * iz[2]) * z
                    v = (w0 * UV[0][1] * iz[0] + w1 * UV[1][1] * iz[1] + w2 * UV[2][1] * iz[2]) * z
                    tw, th, td = tex
                    t = (min(max(int((1 - v) * th), 0), th - 1) * tw + min(max(int(u * tw), 0), tw - 1)) * 3
                    img[o * 3:o * 3 + 3] = td[t:t + 3]
    return img


panels = []
for i, f in enumerate(floors):                     # each level from its floor to just under its ceiling
    lo = f["elevation"] - 0.15
    hi = (floors[i + 1]["elevation"] - 0.65) if i + 1 < len(floors) else f["elevation"] + 2.35
    p = os.path.join(WORK, f"preview-{i}.ppm")
    with open(p, "wb") as fh:
        fh.write(b"P6\n%d %d\n255\n" % (W, H)); fh.write(render(lo, hi))
    panels.append((p, f["label"]))
inputs, chains = [], []
for i, (p, label) in enumerate(panels):
    inputs += ["-i", p]
    chains.append(f"[{i}]drawtext=text='{label} (ceiling removed)':fontsize=22:x=14:y=12:fontcolor=black[p{i}]")
graph = ";".join(chains) + ";" + "".join(f"[p{i}]" for i in range(len(panels))) + f"hstack=inputs={len(panels)}" if len(panels) > 1 \
    else chains[0].replace("[p0]", "")
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *inputs, "-filter_complex", graph, "-q:v", "3",
                os.path.join(OUT, "3d", "preview.jpg")], check=True)
print("3d/preview.jpg")
