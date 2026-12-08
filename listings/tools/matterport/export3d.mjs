// Step 2: merge Matterport's finest-LOD 3D-tile chunks (Draco mesh + KTX2/Basis textures)
// into one plain, textured model: <out-dir>/3d/model.glb and <out-dir>/3d/obj/ (OBJ + MTL + JPEGs).
//
// Usage: node export3d.mjs <work-dir> <out-dir>     (needs `ktx` from KTX-Software and `ffmpeg` on PATH)
// Units: meters. Axes: Y up (glTF convention); Matterport model (x, y, z) = glTF (x, -z, y).
import { spawnSync } from 'node:child_process';
import fs from 'node:fs/promises';
import path from 'node:path';
import { Document, NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { dedup, getBounds, mergeDocuments, prune, unpartition } from '@gltf-transform/functions';
import draco3d from 'draco3dgltf';

const [workDir, outDir] = process.argv.slice(2);
if (!workDir || !outDir) {
  console.error('usage: node export3d.mjs <work-dir> <out-dir>');
  process.exit(2);
}
const tilesDir = path.join(workDir, 'tiles');
const texDir = path.join(workDir, 'tex');
const objDir = path.join(outDir, '3d', 'obj');
await fs.mkdir(texDir, { recursive: true });
await fs.mkdir(objDir, { recursive: true });

const run = (cmd, args) => {
  const r = spawnSync(cmd, args, { stdio: ['ignore', 'ignore', 'pipe'] });
  if (r.status !== 0) throw new Error(`${cmd} ${args.join(' ')} failed:\n${r.stderr}`);
};

// KTX2 (Basis) -> PNG -> JPEG
for (const f of (await fs.readdir(tilesDir)).filter((f) => f.endsWith('.ktx2'))) {
  const base = path.basename(f, '.ktx2');
  const png = path.join(texDir, base + '.png');
  run('ktx', ['extract', '--transcode', 'rgba8', path.join(tilesDir, f), png]);
  run('ffmpeg', ['-loglevel', 'error', '-y', '-i', png, '-q:v', '2', path.join(texDir, base + '.jpg')]);
}

const io = new NodeIO()
  .registerExtensions(ALL_EXTENSIONS)
  .registerDependencies({ 'draco3d.decoder': await draco3d.createDecoderModule() });

const tiles = (await fs.readdir(tilesDir)).filter((f) => f.endsWith('.glb')).sort();
const target = new Document();
target.createBuffer();
for (const tile of tiles) {
  const src = await io.read(path.join(tilesDir, tile));
  for (const tex of src.getRoot().listTextures()) {
    if (tex.getMimeType() !== 'image/ktx2') continue;
    const base = path.basename(tex.getURI() || '', '.ktx2');
    tex.setImage(await fs.readFile(path.join(texDir, base + '.jpg'))).setMimeType('image/jpeg').setURI(base + '.jpg');
  }
  mergeDocuments(target, src);
}
// Plain glTF only: drop the compression extensions carried over by the merge.
for (const ext of target.getRoot().listExtensionsUsed()) {
  if (['KHR_texture_basisu', 'KHR_draco_mesh_compression'].includes(ext.extensionName)) ext.dispose();
}
const scenes = target.getRoot().listScenes();
const scene = target.createScene('model');
for (const s of scenes) {
  for (const n of s.listChildren()) scene.addChild(n);
  s.dispose();
}
target.getRoot().setDefaultScene(scene);
target.getRoot().getAsset().generator = 'oakland-house listings/tools/matterport (glTF Transform)';
await target.transform(unpartition(), prune(), dedup());
await io.write(path.join(outDir, '3d', 'model.glb'), target);

// ---- OBJ (same frame and units as the GLB) ---------------------------------
const mul = (m, p) => [
  m[0] * p[0] + m[4] * p[1] + m[8] * p[2] + m[12],
  m[1] * p[0] + m[5] * p[1] + m[9] * p[2] + m[13],
  m[2] * p[0] + m[6] * p[1] + m[10] * p[2] + m[14],
];
const obj = ['# Matterport finest public mesh. Units: meters. Axes: Y up (glTF convention).', 'mtllib model.mtl'];
const mtl = [];
const matNames = new Map();
let vBase = 1;
let tBase = 1;
let tris = 0;
for (const node of scene.listChildren()) {
  const mesh = node.getMesh();
  if (!mesh) continue;
  const M = node.getWorldMatrix();
  for (const prim of mesh.listPrimitives()) {
    const pos = prim.getAttribute('POSITION');
    const uv = prim.getAttribute('TEXCOORD_0');
    const mat = prim.getMaterial();
    let mname = 'default';
    if (mat) {
      if (!matNames.has(mat)) {
        const tex = mat.getBaseColorTexture();
        const name = `m${matNames.size}`;
        matNames.set(mat, name);
        mtl.push(`newmtl ${name}`, 'Kd 1 1 1', 'Ka 0 0 0', 'Ks 0 0 0', 'illum 1');
        if (tex) {
          const file = path.basename(tex.getURI() || `tex_${matNames.size}.jpg`);
          mtl.push(`map_Kd ${file}`);
          await fs.writeFile(path.join(objDir, file), tex.getImage());
        }
        mtl.push('');
      }
      mname = matNames.get(mat);
    }
    obj.push(`o chunk_${vBase}`, `usemtl ${mname}`);
    const n = pos.getCount();
    const e = [0, 0, 0];
    for (let i = 0; i < n; i++) {
      const p = mul(M, pos.getElement(i, e));
      obj.push(`v ${p[0].toFixed(5)} ${p[1].toFixed(5)} ${p[2].toFixed(5)}`);
    }
    const t = [0, 0];
    if (uv) for (let i = 0; i < n; i++) {
      uv.getElement(i, t);
      obj.push(`vt ${t[0].toFixed(5)} ${(1 - t[1]).toFixed(5)}`);
    }
    const ia = prim.getIndices().getArray();
    for (let i = 0; i < ia.length; i += 3) {
      const [a, b, c] = [ia[i], ia[i + 1], ia[i + 2]];
      obj.push(uv ? `f ${a + vBase}/${a + tBase} ${b + vBase}/${b + tBase} ${c + vBase}/${c + tBase}`
        : `f ${a + vBase} ${b + vBase} ${c + vBase}`);
      tris++;
    }
    vBase += n;
    if (uv) tBase += n;
  }
}
await fs.writeFile(path.join(objDir, 'model.obj'), obj.join('\n') + '\n');
await fs.writeFile(path.join(objDir, 'model.mtl'), mtl.join('\n'));
const b = getBounds(scene);
console.log(`3d: ${tiles.length} chunks, ${vBase - 1} vertices, ${tris} triangles, ${matNames.size} textures; ` +
  `bounds ${b.min.map((x) => x.toFixed(2))} .. ${b.max.map((x) => x.toFixed(2))} m`);
