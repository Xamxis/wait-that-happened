// Building kit: PBR materials, primitives, street furniture, interior props and vehicles.
// Units are meters, y is up, every builder puts the object's base at y=0.
import * as THREE from 'three';
import { RoundedBoxGeometry } from './vendor/RoundedBoxGeometry.js';
import { TEX, textTexture, rnd, shade, shopInterior } from './tex.js';

const mcache = new Map();
// M('#hex', {rough, metal, tex: [name, ...args], rep: [u, v], emissive, ei, flat})
export function M(color = '#ffffff', o = {}) {
  const key = JSON.stringify([color, o]); if (mcache.has(key)) return mcache.get(key);
  const p = { color, roughness: o.rough ?? .8, metalness: o.metal ?? 0 };
  if (o.tex) { const t = TEX[o.tex[0]](...o.tex.slice(1)); const rep = o.rep || [1, 1];
    p.map = t.map.clone(); p.map.repeat.set(...rep); p.map.needsUpdate = true; p.color = '#ffffff';
    if (t.bump && o.bump !== 0) { p.bumpMap = t.bump.clone(); p.bumpMap.repeat.set(...rep); p.bumpMap.needsUpdate = true; p.bumpScale = o.bump ?? 1.2; } }
  if (o.emissive) { p.emissive = new THREE.Color(o.emissive); p.emissiveIntensity = o.ei ?? 1; }
  if (o.map) p.map = o.map;
  if (o.transparent) { p.transparent = true; p.opacity = o.opacity ?? 1; p.depthWrite = o.depthWrite ?? false; }
  if (o.side) p.side = o.side;
  const m = new THREE.MeshStandardMaterial(p); if (o.flat) m.flatShading = true; if (o.env != null) m.envMapIntensity = o.env;
  mcache.set(key, m); return m;
}
export const GLASS = () => M('#b8c8d8', { rough: .06, metal: .92, env: 1.3 });
const geo = new Map();
function G(key, mk) { if (!geo.has(key)) geo.set(key, mk()); return geo.get(key); }

export function mesh(parent, g, mat, x = 0, y = 0, z = 0, o = {}) {
  const m = new THREE.Mesh(g, mat); m.position.set(x, y, z);
  if (o.rx) m.rotation.x = o.rx; if (o.ry) m.rotation.y = o.ry; if (o.rz) m.rotation.z = o.rz;
  if (o.s) m.scale.setScalar(o.s);
  m.castShadow = o.cast ?? true; m.receiveShadow = o.recv ?? true; parent.add(m); return m;
}
// box with its base at y
export function box(p, w, h, d, mat, x, y, z, o = {}) {
  const g = o.r ? G(`rb${w},${h},${d},${o.r}`, () => new RoundedBoxGeometry(w, h, d, 2, o.r)) : G(`b${w},${h},${d}`, () => new THREE.BoxGeometry(w, h, d));
  return mesh(p, g, mat, x, y + h / 2, z, o);
}
export function cyl(p, r, h, mat, x, y, z, o = {}) { const g = G(`c${r},${o.r2 ?? r},${h},${o.seg || 20}`, () => new THREE.CylinderGeometry(o.r2 ?? r, r, h, o.seg || 20)); return mesh(p, g, mat, x, y + h / 2, z, o); }
export function sph(p, r, mat, x, y, z, o = {}) { const g = G(`s${r},${o.seg || 16}`, () => new THREE.SphereGeometry(r, o.seg || 16, Math.round((o.seg || 16) * .75))); return mesh(p, g, mat, x, y, z, o); }
export function plane(p, w, h, mat, x, y, z, o = {}) { const g = G(`p${w},${h}`, () => new THREE.PlaneGeometry(w, h)); return mesh(p, g, mat, x, y, z, { cast: false, ...o }); }
// box with UVs scaled to world size (so textures tile at `tile` meters)
export function tbox(p, w, h, d, matOpts, x, y, z, o = {}) {
  const g = new THREE.BoxGeometry(w, h, d), uv = g.attributes.uv, pos = g.attributes.position, n = g.attributes.normal, tile = o.tile || 2;
  for (let i = 0; i < uv.count; i++) {
    const nx = Math.abs(n.getX(i)), ny = Math.abs(n.getY(i));
    const px = pos.getX(i) + w / 2, py = pos.getY(i) + h / 2, pz = pos.getZ(i) + d / 2;
    if (ny > .5) uv.setXY(i, px / tile, pz / tile); else if (nx > .5) uv.setXY(i, pz / tile, py / tile); else uv.setXY(i, px / tile, py / tile);
  }
  return mesh(p, g, matOpts, x, y + h / 2, z, o);
}
export function label(p, lines, w, h, x, y, z, o = {}) {
  const t = textTexture(lines, { w: 1024, h: Math.max(64, Math.round(1024 * h / w)), ...o });
  const mat = new THREE.MeshStandardMaterial({ map: t, roughness: .6, emissive: o.lit ? '#ffffff' : '#000000', emissiveMap: o.lit ? t : null, emissiveIntensity: o.lit ?? 0, transparent: !o.bg });
  return mesh(p, new THREE.PlaneGeometry(w, h), mat, x, y, z, { cast: false, ry: o.ry || 0 });
}

// ------------------------------------------------------------------ nature
export function tree(p, x, z, o = {}) {
  const g = new THREE.Group(), r = rnd(o.seed || Math.floor(x * 13 + z * 7 + 99)), s = o.s || 1;
  const bark = M('#6b4a32', { rough: .95 }); const leaf = [M(o.leaf || '#4e8a3a', { rough: .85, flat: true }), M(shade(o.leaf || '#4e8a3a', .06), { rough: .85, flat: true }), M(shade(o.leaf || '#4e8a3a', -.06), { rough: .85, flat: true })];
  if (o.type === 'pine') { cyl(g, .18 * s, 1.2 * s, bark, 0, 0, 0); for (let i = 0; i < 4; i++) mesh(g, G(`cone${i}`, () => new THREE.ConeGeometry(1.4 - i * .28, 1.6, 9)), leaf[i % 3], 0, (1.6 + i * .9) * s, 0, { s }); }
  else {
    cyl(g, .16 * s, 2.4 * s, bark, 0, 0, 0, { r2: .11 * s });
    const ico = G('ico', () => new THREE.IcosahedronGeometry(1, 1));
    for (let i = 0; i < 9; i++) { const a = r() * 6.28, d = r() * 1.0, m = mesh(g, ico, leaf[i % 3], Math.cos(a) * d * s, (2.7 + r() * 1.4) * s, Math.sin(a) * d * s); m.scale.setScalar((.8 + r() * .6) * s); m.rotation.set(r() * 3, r() * 3, 0); }
  }
  g.position.set(x, 0, z); g.rotation.y = r() * 6; p.add(g); return g;
}
export function bush(p, x, z, s = 1, col = '#55913f') { const g = new THREE.Group(), r = rnd(Math.floor(x * 31 + z * 17)); const ico = G('ico0', () => new THREE.IcosahedronGeometry(1, 1));
  for (let i = 0; i < 4; i++) { const m = mesh(g, ico, M(shade(col, (r() - .5) * .1), { flat: true, rough: .9 }), (r() - .5) * s, .35 * s, (r() - .5) * s * .6); m.scale.setScalar((.4 + r() * .25) * s); }
  g.position.set(x, 0, z); p.add(g); return g; }
export function grassTufts(p, x0, x1, z0, z1, n, col = '#5c9a3a', seed = 3) {
  const r = rnd(seed), g = new THREE.ConeGeometry(.04, .32, 3); g.translate(0, .16, 0);
  const im = new THREE.InstancedMesh(g, M(col, { rough: .9 }), n * 5), d = new THREE.Object3D();
  let k = 0; for (let i = 0; i < n; i++) { const cx = x0 + r() * (x1 - x0), cz = z0 + r() * (z1 - z0);
    for (let j = 0; j < 5; j++) { d.position.set(cx + (r() - .5) * .12, 0, cz + (r() - .5) * .12); d.rotation.set((r() - .5) * .6, r() * 6, (r() - .5) * .6); d.scale.set(1, .6 + r() * .9, 1); d.updateMatrix(); im.setMatrixAt(k++, d.matrix); } }
  im.castShadow = false; im.receiveShadow = true; p.add(im); return im;
}

// ------------------------------------------------------------------ street furniture
export function lampPost(p, x, z, o = {}) { const g = new THREE.Group(), iron = M('#2c3036', { rough: .5, metal: .6 });
  cyl(g, .09, 4.2, iron, 0, 0, 0, { r2: .06 }); cyl(g, .16, .3, iron, 0, 0, 0); box(g, .9, .05, .05, iron, .4, 4.1, 0);
  const lit = o.on ? M('#fff1c4', { emissive: '#ffd58a', ei: 3 }) : M('#f4f1e6', { rough: .3 });
  cyl(g, .22, .22, iron, .8, 3.82, 0, { r2: .05 }); sph(g, .14, lit, .8, 3.8, 0, { cast: false });
  if (o.on) { const l = new THREE.PointLight('#ffcf80', 6, 9, 2); l.position.set(.8, 3.6, 0); g.add(l); }
  g.position.set(x, 0, z); g.rotation.y = o.ry || 0; p.add(g); return g; }
export function bench(p, x, z, ry = 0) { const g = new THREE.Group(), w = M('#9a6a40', { tex: ['wood', '#9a6a40', 5, 4] }), iron = M('#30343a', { metal: .6, rough: .5 });
  for (let i = 0; i < 3; i++) box(g, 1.8, .05, .12, w, 0, .45, -.2 + i * .15); for (let i = 0; i < 2; i++) box(g, 1.8, .12, .04, w, 0, .62 + i * .17, -.3, { rx: -.15 });
  for (const s of [-.75, .75]) { box(g, .06, .45, .5, iron, s, 0, -.05); box(g, .06, .5, .06, iron, s, .45, -.3); }
  g.position.set(x, 0, z); g.rotation.y = ry; p.add(g); return g; }
export function bin(p, x, z) { const g = new THREE.Group(); cyl(g, .28, .9, M('#3f6b4a', { rough: .6, metal: .3 }), 0, 0, 0, { r2: .3 }); cyl(g, .32, .06, M('#2b4a33', { metal: .4, rough: .5 }), 0, .9, 0); g.position.set(x, 0, z); p.add(g); return g; }
export function hydrant(p, x, z) { const g = new THREE.Group(), red = M('#c8352b', { rough: .45, metal: .2 }); cyl(g, .13, .6, red, 0, 0, 0); sph(g, .14, red, 0, .62, 0); cyl(g, .05, .22, red, 0, .4, 0, { rz: Math.PI / 2 }); cyl(g, .18, .06, red, 0, 0, 0); g.position.set(x, 0, z); p.add(g); return g; }
export function trafficLight(p, x, z, ry = 0, state = 'red') { const g = new THREE.Group(), iron = M('#2d3238', { metal: .6, rough: .45 });
  cyl(g, .08, 3.2, iron, 0, 0, 0); box(g, .38, 1.05, .3, M('#22262b', { rough: .5 }), 0, 2.6, .1, { r: .05 });
  ['red', 'amber', 'green'].forEach((c, i) => { const on = c === state, col = { red: '#ff3b2f', amber: '#ffb52e', green: '#3bd46a' }[c];
    sph(g, .11, on ? M(col, { emissive: col, ei: 4 }) : M(shade(col, -.35), { rough: .3 }), 0, 3.42 - i * .32, .27, { cast: false }); box(g, .26, .04, .14, iron, 0, 3.5 - i * .32, .3); });
  g.position.set(x, 0, z); g.rotation.y = ry; p.add(g); return g; }
export function bollard(p, x, z) { cyl(p, .1, .8, M('#2d3238', { metal: .5, rough: .5 }), x, 0, z); }
export function planter(p, x, z, w = 1.2) { const g = new THREE.Group(); box(g, w, .5, .6, M('#b9b1a3', { tex: ['concrete', '#b9b1a3'] }), 0, 0, 0); bush(g, -w / 4, 0, .7); bush(g, w / 4, 0, .6, '#6aa04a'); g.position.set(x, 0, z); p.add(g); return g; }
export function cafeSet(p, x, z, col = '#c8352b') { const g = new THREE.Group(), iron = M('#2c3036', { metal: .6, rough: .45 });
  cyl(g, .4, .04, M('#f3ead8', { rough: .4 }), 0, .74, 0); cyl(g, .03, .74, iron, 0, 0, 0); cyl(g, .22, .03, iron, 0, 0, 0);
  cyl(g, .025, 2.3, iron, 0, .78, 0); mesh(g, G('umb', () => new THREE.ConeGeometry(1.25, .55, 8, 1, true)), M(col, { side: THREE.DoubleSide, rough: .8 }), 0, 2.85, 0);
  for (const a of [0, 2.1, 4.2]) { const cx = Math.cos(a) * .7, cz = Math.sin(a) * .7; cyl(g, .2, .03, M('#2c3036', { metal: .5 }), cx, .45, cz); for (const d of [-1, 1]) cyl(g, .015, .45, iron, cx + d * .12, 0, cz); }
  g.position.set(x, 0, z); p.add(g); return g; }
export function newsBox(p, x, z, col = '#2f6fd8') { box(p, .45, 1.0, .4, M(col, { rough: .4, metal: .3 }), x, 0, z, { r: .03 }); box(p, .36, .3, .02, M('#e8eef4', { rough: .2, metal: .5 }), x, .6, z + .2, { cast: false }); }
export function crate(p, x, z, s = .7, ry = 0, y = 0) { box(p, s, s, s, M('#b0834f', { tex: ['wood', '#b0834f', 21, 4] }), x, y, z, { ry }); }
export function barrel(p, x, z) { const g = new THREE.Group(); cyl(g, .3, .9, M('#7a4f2c', { tex: ['wood', '#7a4f2c', 22, 8], rough: .8 }), 0, 0, 0, { r2: .27 }); for (const y of [.15, .72]) cyl(g, .31, .05, M('#3a3a3a', { metal: .7, rough: .4 }), 0, y, 0); g.position.set(x, 0, z); p.add(g); }
export function awning(p, w, x, y, z, cols = ['#c8352b', '#f3ead8'], ry = 0) {
  const g = new THREE.Group(), n = Math.max(4, Math.round(w / .35));
  for (let i = 0; i < n; i++) box(g, w / n, .04, 1.1, M(cols[i % 2], { rough: .9, side: THREE.DoubleSide }), -w / 2 + (i + .5) * w / n, 0, .55, { rx: .38 });
  for (let i = 0; i < n; i++) box(g, w / n, .22, .02, M(cols[i % 2], { rough: .9 }), -w / 2 + (i + .5) * w / n, -.6, 1.02);
  g.position.set(x, y, z); g.rotation.y = ry; p.add(g); return g;
}

// ------------------------------------------------------------------ buildings
// facade along +z (front at z = d/2). o: {w, floors, fh, d, wall:'brick'|'plaster', col, trim, roof:'flat'|'gable', roofCol, win:{cols, w, h}, shop:{sign, col, signCol, lit, awning}, door}
export function building(p, x, z, o = {}) {
  const g = new THREE.Group(), w = o.w || 8, fl = o.floors || 3, fh = o.fh || 3.2, d = o.d || 8, H = fl * fh, r = rnd(o.seed || 1);
  const wallMat = o.wall === 'brick' ? M('#fff', { tex: ['brick', o.col || '#b5523b', o.mortar || '#d9cbb8', o.seed || 1], rep: [w / 3, H / 3], bump: .9 })
    : M('#fff', { tex: ['plaster', o.col || '#efe6d6', o.seed || 2], rep: [w / 3, H / 3] });
  box(g, w, H, d, wallMat, 0, 0, 0);
  const trim = M(o.trim || '#f2ede2', { rough: .7 });
  // cornice + floor bands
  box(g, w + .3, .35, d + .3, trim, 0, H - .1, 0); box(g, w + .12, .18, d + .12, trim, 0, fh - .1, 0);
  for (let f = 2; f < fl; f++) box(g, w + .06, .1, d + .06, trim, 0, f * fh - .05, 0, { cast: false });
  // roof
  if (o.roof === 'gable') { const rg = new THREE.CylinderGeometry(.01, d * .62, w + .4, 4, 1); rg.rotateZ(Math.PI / 2); rg.rotateX(Math.PI / 4); rg.scale(1, .55, 1);
    const rm = M('#fff', { tex: ['roof', o.roofCol || '#9c4a32', o.seed || 10], rep: [w / 2, 2] }); mesh(g, rg, rm, 0, H + .25 + d * .62 * .55 * .7, 0);
    if (o.chimney !== false) box(g, .6, 1.6, .6, wallMat, w * .28, H + .6, -d * .15); }
  else { box(g, w, .5, .25, trim, 0, H + .2, d / 2 - .12); if (r() > .4) box(g, 1.4, .9, 1.4, M('#8c8f96', { metal: .4, rough: .5 }), (r() - .5) * w * .5, H + .25, -d * .2); }
  // windows (front face)
  const wc = o.win?.cols || Math.max(2, Math.floor(w / 2)), ww = o.win?.w || 1.1, wh = o.win?.h || 1.6, front = d / 2;
  const frame = M(o.frame || '#f6f3ec', { rough: .6 }), glass = GLASS(), lit = M('#ffd98a', { emissive: '#ffc46b', ei: 1.6, rough: .4 });
  for (let f = o.shop ? 1 : 0; f < fl; f++) for (let i = 0; i < wc; i++) {
    const wx = -w / 2 + (i + .5) * w / wc, wy = f * fh + fh * .32;
    box(g, ww + .2, wh + .2, .12, frame, wx, wy - .1, front + .02, { cast: false });
    box(g, ww, wh, .06, (o.night && r() > .45) ? lit : glass, wx, wy, front + .06, { cast: false });
    box(g, .06, wh, .08, frame, wx, wy, front + .1, { cast: false }); box(g, ww, .06, .08, frame, wx, wy + wh * .62, front + .1, { cast: false });
    box(g, ww + .36, .1, .26, trim, wx, wy - .2, front + .1);   // sill
    if (o.shutters) for (const s of [-1, 1]) box(g, .42, wh, .05, M(o.shutters, { rough: .7 }), wx + s * (ww / 2 + .3), wy, front + .05, { cast: false });
    if (o.balcony && f > 0 && i % 2 === 0) { box(g, ww + .8, .1, .7, trim, wx, wy - .25, front + .35); for (let k = 0; k < 7; k++) box(g, .03, .8, .03, M('#2b2f35', { metal: .6 }), wx - (ww + .7) / 2 + k * (ww + .7) / 6, wy - .15, front + .66, { cast: false }); }
  }
  // ground floor: shop front or door
  if (o.shop) {
    const s = o.shop, sw = Math.min(w - 1.2, s.w || w * .8);
    box(g, sw + .3, 2.7, .14, M(s.col || '#2d3a4a', { rough: .5, metal: .3 }), 0, 0, front + .03, { cast: false });
    const it = shopInterior(o.seed || 1, s.kind || 'video');
    box(g, sw - .2, 2.2, .06, s.lit ? new THREE.MeshStandardMaterial({ map: it, emissiveMap: it, emissive: '#ffffff', emissiveIntensity: s.lit, roughness: .15, metalness: .1 }) : GLASS(), -sw * .1, .25, front + .08, { cast: false });
    box(g, .9, 2.25, .08, M(shade(s.col || '#2d3a4a', -.1), { rough: .5 }), sw / 2 - .65, 0, front + .1, { cast: false });
    if (s.sign) label(g, s.sign, sw * .92, .75, 0, 3.0, front + .12, { bg: s.signBg || '#1d1433', color: s.signCol || '#ffd23f', font: 'Lucky', lit: s.signLit ?? (o.night ? 1.4 : 0) });
    if (s.window) label(g, s.window, 1.6, .7, -sw * .25, 1.45, front + .13, { bg: s.windowBg || '#ffffff', color: s.windowCol || '#c8352b', border: s.windowCol || '#c8352b', font: 'Lucky' });
    if (s.awning) awning(g, sw, 0, 2.75, front, s.awning);
  } else if (o.door !== false) {
    box(g, 1.5, 2.6, .14, frame, 0, 0, front + .02, { cast: false }); box(g, 1.2, 2.4, .1, M(o.doorCol || '#5a3a26', { rough: .6 }), 0, 0, front + .06, { cast: false });
    box(g, 2.2, .14, .7, trim, 0, 2.8, front + .3); box(g, 1.9, .16, .5, M('#c9c2b6', { tex: ['concrete'] }), 0, 0, front + .25);
  }
  g.position.set(x, 0, z); g.rotation.y = o.ry || 0; p.add(g); return g;
}
// glass office tower with lobby
export function tower(p, x, z, o = {}) {
  const g = new THREE.Group(), w = o.w || 12, d = o.d || 12, H = o.h || 40;
  const gm = M('#ffffff', { map: TEX.glass(o.sky || '#9fd0f0', o.frame || '#3b4654', 14, 4, 6).map, rough: .08, metal: .7, env: 1.4 });
  gm.map.repeat.set(w / 6, H / 9); gm.map.needsUpdate = true;
  box(g, w, H, d, gm, 0, 0, 0);
  const steel = M('#5b6470', { metal: .8, rough: .35 });
  for (let i = 0; i <= 4; i++) box(g, .3, H, .3, steel, -w / 2 + i * w / 4, 0, d / 2 + .1);
  box(g, w + .6, .8, d + .6, steel, 0, H, 0); box(g, w + .2, 4.2, d + .2, M('#e8e4dc', { tex: ['concrete', '#e8e4dc'] , rep: [w / 3, 1]}), 0, 0, 0);
  box(g, w * .5, 3.4, .1, M('#2a3644', { rough: .05, metal: .9 }), 0, 0, d / 2 + .12, { cast: false });
  if (o.sign) label(g, o.sign, w * .7, 1.0, 0, 5.1, d / 2 + .15, { color: o.signCol || '#1d2b3a', font: 'Lucky', bg: o.signBg });
  box(g, w * .7, .2, 2.4, steel, 0, 3.6, d / 2 + 1.2);
  g.position.set(x, 0, z); g.rotation.y = o.ry || 0; p.add(g); return g;
}

// ------------------------------------------------------------------ interior props
export function desk(p, x, z, o = {}) { const g = new THREE.Group(), top = M(o.col || '#c49a6c', { tex: ['wood', o.col || '#c49a6c', 31, 3], rough: .55 });
  box(g, o.w || 1.6, .05, o.d || .8, top, 0, .74, 0); for (const sx of [-1, 1]) box(g, .05, .74, (o.d || .8) - .1, M('#33373d', { metal: .6, rough: .4 }), sx * ((o.w || 1.6) / 2 - .08), 0, 0);
  if (o.monitor) { box(g, .62, .38, .03, M('#1b1e22', { rough: .3 }), 0, 1.0, -.2); plane(g, .56, .32, M('#9fd4ff', { emissive: '#8cc8ff', ei: .8 }), 0, 1.19, -.18); box(g, .06, .2, .06, M('#1b1e22'), 0, .79, -.22); }
  if (o.laptop) { box(g, .36, .02, .25, M('#c9ccd2', { metal: .7, rough: .3 }), .2, .79, .05); box(g, .36, .24, .02, M('#c9ccd2', { metal: .7, rough: .3 }), .2, .8, -.07, { rx: -.25 }); }
  if (o.papers) for (let i = 0; i < 4; i++) box(g, .24, .01, .32, M('#f7f4ec'), -.4 + i * .05, .77 + i * .01, .1, { ry: i * .2, cast: false });
  if (o.mug) cyl(g, .045, .1, M(o.mug, { rough: .4 }), -.6, .77, -.1);
  if (o.lamp) { cyl(g, .08, .02, M('#2d3238', { metal: .6 }), .6, .77, -.25); cyl(g, .015, .4, M('#2d3238', { metal: .6 }), .6, .78, -.25); mesh(g, G('lampshade', () => new THREE.ConeGeometry(.14, .16, 16, 1, true)), M('#2e7d5b', { side: THREE.DoubleSide }), .6, 1.18, -.25); }
  g.position.set(x, 0, z); g.rotation.y = o.ry || 0; p.add(g); return g; }
export function chair(p, x, z, ry = 0, col = '#2e3440') { const g = new THREE.Group(), c = M(col, { rough: .7 }); box(g, .5, .08, .5, c, 0, .45, 0, { r: .03 }); box(g, .5, .6, .08, c, 0, .52, -.23, { r: .03 }); cyl(g, .03, .45, M('#777', { metal: .8, rough: .3 }), 0, 0, 0); cyl(g, .28, .04, M('#555', { metal: .8, rough: .3 }), 0, 0, 0); g.position.set(x, 0, z); g.rotation.y = ry; p.add(g); return g; }
export function sofa(p, x, z, o = {}) { const g = new THREE.Group(), c = M(o.col || '#5b7c99', { rough: .9 }), w = o.w || 2.2;
  box(g, w, .42, .9, c, 0, .1, 0, { r: .08 }); box(g, w, .5, .22, c, 0, .45, -.36, { r: .08 }); for (const s of [-1, 1]) box(g, .22, .35, .9, c, s * (w / 2 - .11), .45, 0, { r: .08 });
  for (let i = 0; i < 2; i++) box(g, w / 2 - .25, .14, .66, M(shade(o.col || '#5b7c99', .04), { rough: .9 }), -w / 4 + i * w / 2 + (i ? -.06 : .06), .52, .06, { r: .06 });
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) cyl(g, .03, .1, M('#3a2a1a'), sx * (w / 2 - .1), 0, sz * .35);
  g.position.set(x, 0, z); g.rotation.y = o.ry || 0; p.add(g); return g; }
export function tv(p, x, z, o = {}) { const g = new THREE.Group(); box(g, 1.7, .5, .45, M('#6b4a32', { tex: ['wood', '#6b4a32', 41, 3] }), 0, 0, 0); box(g, 1.5, .88, .06, M('#141518', { rough: .3 }), 0, .82, -.05);
  if (o.screen) label(g, o.screen, 1.4, .78, 0, 1.26, -.01, { bg: o.screenBg || '#141a2e', color: o.screenCol || '#ffd23f', font: 'Lucky', lit: 1.2 }); else plane(g, 1.4, .78, M('#1a2440', { emissive: '#3050a0', ei: .5 }), 0, 1.26, -.01);
  g.position.set(x, 0, z); g.rotation.y = o.ry || 0; p.add(g); return g; }
export function rug(p, x, z, w, d, col = '#a8443a') { box(p, w, .015, d, M(col, { tex: ['carpet', col, 51], rep: [w, d] }), x, 0, z, { cast: false }); }
export function shelfUnit(p, x, z, o = {}) {   // shelf with colorful boxes (video cases / books / products)
  const g = new THREE.Group(), w = o.w || 2.2, h = o.h || 2.1, r = rnd(o.seed || 5), wood = M(o.col || '#5a3f8a', { rough: .6 });
  box(g, w, h, .05, M(shade(o.col || '#5a3f8a', -.12), { rough: .7 }), 0, 0, -.2); for (const sx of [-1, 1]) box(g, .05, h, .45, wood, sx * (w / 2 - .025), 0, 0); box(g, w, .06, .45, wood, 0, h - .06, 0); box(g, w, .1, .45, wood, 0, 0, 0);
  const cols = o.items || ['#ff4f7b', '#2fd6a3', '#ffd23f', '#ff8a3d', '#7fd3ff', '#b48cff', '#f5f0e6', '#d94040'];
  const rows = Math.floor((h - .2) / .45);
  for (let j = 0; j < rows; j++) { box(g, w - .1, .03, .42, wood, 0, .1 + j * .45, .03); let px = -w / 2 + .1;
    while (px < w / 2 - .2) { const bw = o.thin ? .05 + r() * .03 : .12 + r() * .04, bh = (o.thin ? .26 : .3) + r() * .06; box(g, bw - .01, bh, .3, M(cols[Math.floor(r() * cols.length)], { rough: .5 }), px + bw / 2, .13 + j * .45, .08, { cast: false }); px += bw; } }
  g.position.set(x, 0, z); g.rotation.y = o.ry || 0; p.add(g); return g; }
export function counter(p, x, z, o = {}) { const g = new THREE.Group(), w = o.w || 2.4; box(g, w, 1.0, .7, M(o.col || '#c8352b', { rough: .5 }), 0, 0, 0, { r: .03 }); box(g, w + .1, .06, .8, M(o.top || '#f3ead8', { rough: .3 }), 0, 1.0, 0);
  if (o.register) { box(g, .42, .22, .36, M('#2d3238', { rough: .4 }), w * .3, 1.06, 0, { r: .03 }); box(g, .3, .2, .03, M('#4cff9a', { emissive: '#2bd47a', ei: .8 }), w * .3, 1.3, -.05, { rx: -.3 }); }
  g.position.set(x, 0, z); g.rotation.y = o.ry || 0; p.add(g); return g; }
export function pottedPlant(p, x, z, s = 1) { const g = new THREE.Group(); cyl(g, .2 * s, .4 * s, M('#c26a3f', { rough: .8 }), 0, 0, 0, { r2: .25 * s }); const leaf = M('#3f8a4a', { rough: .8, side: THREE.DoubleSide });
  for (let i = 0; i < 9; i++) { const m = mesh(g, G('leafg', () => { const q = new THREE.SphereGeometry(.5, 8, 6); q.scale(.22, 1, .06); q.translate(0, .5, 0); return q; }), leaf, 0, .38 * s, 0); m.rotation.set(.5 + (i % 3) * .2, i * .7, 0); m.scale.setScalar(s); }
  g.position.set(x, 0, z); p.add(g); return g; }
export function boxStack(p, x, z, o = {}) { const r = rnd(o.seed || 3), cb = M('#c8a06a', { rough: .85 }); for (let i = 0; i < (o.n || 4); i++) box(p, .55, .4, .45, cb, x + (r() - .5) * .3 + (i % 2) * .6, Math.floor(i / 2) * .4, z + (r() - .5) * .2, { ry: (r() - .5) * .3 }); }
export function poster(p, lines, x, y, z, w = 1.0, h = 1.4, o = {}) { const g = new THREE.Group(); box(g, w + .08, h + .08, .03, M(o.frame || '#2d2a33'), 0, -.04, 0, { cast: false });
  label(g, lines, w, h, 0, h / 2, .02, { bg: o.bg || '#ff4f7b', color: o.color || '#ffffff', font: 'Lucky', border: o.border });
  g.position.set(x, y - h / 2, z); g.rotation.y = o.ry || 0; p.add(g); return g; }
export function windowLight(p, x, y, z, w, h, ry = 0, col = '#fff4dc') { return plane(p, w, h, M(col, { emissive: col, ei: 2.2 }), x, y, z, { ry }); }
export function envelope(p, x, y, z, ry = 0, col = '#d63a3a') { const g = new THREE.Group(); box(g, .32, .01, .22, M(col, { rough: .7 }), 0, 0, 0, { cast: false }); g.position.set(x, y, z); g.rotation.y = ry; p.add(g); return g; }

// ------------------------------------------------------------------ vehicles (front = +x). Each returns a group with userData.wheels for spinning.
function wheel(g, x, y, z, r = .34, w = .24) { const wg = new THREE.Group(); cyl(wg, r, w, M('#1d1e21', { rough: .85 }), 0, -w / 2, 0, { rx: Math.PI / 2 }).position.set(0, 0, 0);
  const hub = cyl(wg, r * .55, w + .02, M('#b9bec6', { metal: .85, rough: .3 }), 0, 0, 0, { rx: Math.PI / 2 }); hub.position.set(0, 0, 0);
  box(wg, r * .9, .04, w + .04, M('#7d838c', { metal: .8, rough: .3 }), 0, -.02, 0, { cast: false });
  wg.children.forEach(m => { m.rotation.x = Math.PI / 2; }); wg.position.set(x, y, z); g.add(wg); g.userData.wheels.push(wg); return wg; }
export function car(p, x, z, o = {}) {
  const g = new THREE.Group(); g.userData.wheels = []; const paint = M(o.col || '#d8452f', { rough: .25, metal: .5, env: 1.3 }), glass = M('#1c2530', { rough: .05, metal: .9, env: 1.5 });
  const L = o.long || 4.1, W = 1.8;
  box(g, L, .62, W, paint, 0, .32, 0, { r: .18 });                               // body
  box(g, L * .52, .55, W - .16, glass, -L * .06, .9, 0, { r: .16 });              // greenhouse
  box(g, L * .5, .5, W - .12, paint, -L * .06, 1.22 - .5 + .26, 0, { r: .14, cast: true }).scale.set(1, .12 / .5 * 1, 1);
  const roof = box(g, L * .46, .08, W - .14, paint, -L * .06, 1.43, 0, { r: .03 });
  for (const s of [-1, 1]) { box(g, .08, .5, .06, paint, L * .2, .92, s * (W / 2 - .1), { rz: -.5 }); box(g, .08, .5, .06, paint, -L * .32, .92, s * (W / 2 - .1), { rz: .45 }); }
  for (const s of [-1, 1]) { sph(g, .11, M('#fffbe8', { emissive: o.lights ? '#fff2c0' : '#000', ei: 2 }), L / 2 - .05, .7, s * .6, { cast: false }); box(g, .05, .1, .3, M('#c01818', { emissive: '#600' }), -L / 2 + .01, .72, s * .6, { cast: false }); }
  box(g, .1, .2, W - .1, M('#22252a', { metal: .6, rough: .4 }), L / 2 + .02, .32, 0); box(g, .1, .2, W - .1, M('#22252a', { metal: .6, rough: .4 }), -L / 2 - .02, .32, 0);
  if (o.taxi) { box(g, .6, .2, .3, M('#ffd23f', { emissive: '#ffcc33', ei: .6 }), -L * .06, 1.47, 0); }
  if (o.text) for (const s of [-1, 1]) label(g, o.text, L * .5, .32, -.1, .62, s * (W / 2 + .01), { color: o.textCol || '#fff', font: 'Lucky', ry: s > 0 ? 0 : Math.PI });
  for (const sx of [L * .32, -L * .3]) for (const s of [-1, 1]) wheel(g, sx, .34, s * (W / 2 - .12));
  g.position.set(x, 0, z); g.rotation.y = o.ry || 0; p.add(g); return g;
}
export function sportscar(p, x, z, o = {}) {   // 2026-12-10: low wedge supercar (Lamborghini story); o.col, o.text, o.lights
  const g = new THREE.Group(); g.userData.wheels = []; const paint = M(o.col || '#f2c230', { rough: .18, metal: .6, env: 1.5 }), glass = M('#141a22', { rough: .04, metal: .95, env: 1.6 }), dark = M('#1d1e21', { rough: .6 });
  const L = 4.4, W = 1.95;
  box(g, L, .5, W, paint, 0, .45, 0, { r: .14 });                                 // low body (.2 – .7)
  const nose = box(g, 1.4, .26, W - .04, paint, L / 2 - .5, .66, 0, { r: .08 }); nose.rotation.z = -.16;   // wedge nose
  const cab = box(g, L * .4, .4, W - .36, glass, -L * .04, .9, 0, { r: .12 }); cab.rotation.z = -.07;   // flat cockpit
  box(g, L * .28, .12, W - .3, paint, -L * .26, .76, 0, { r: .04 });              // engine deck
  box(g, .3, .06, W + .1, dark, -L / 2 + .22, 1.12, 0); for (const s of [-1, 1]) box(g, .08, .3, .06, dark, -L / 2 + .26, .92, s * .7);   // rear wing
  for (const s of [-1, 1]) { box(g, .7, .14, .04, dark, -L * .12, .5, s * (W / 2 + .005), { cast: false });                             // side intake
    box(g, .06, .08, .42, M('#fffbe8', { emissive: o.lights ? '#fff2c0' : '#000', ei: 2 }), L / 2 - .05, .58, s * .6, { cast: false });
    box(g, .05, .08, .5, M('#c01818', { emissive: '#600' }), -L / 2 - .01, .6, s * .55, { cast: false }); }
  if (o.text) for (const s of [-1, 1]) label(g, o.text, L * .4, .22, .2, .45, s * (W / 2 + .01), { color: o.textCol || '#1d1e21', font: 'Lucky', ry: s > 0 ? 0 : Math.PI });
  for (const sx of [L * .33, -L * .3]) for (const s of [-1, 1]) wheel(g, sx, .34, s * (W / 2 - .1), .34, .3);
  g.position.set(x, 0, z); g.rotation.y = o.ry || 0; p.add(g); return g;
}
export function van(p, x, z, o = {}) {      // delivery van / mail truck
  const g = new THREE.Group(); g.userData.wheels = []; const paint = M(o.col || '#f2efe8', { rough: .35, metal: .3, env: 1.2 }), glass = M('#1c2530', { rough: .05, metal: .9 });
  const L = 5.2, W = 2.0;
  box(g, L * .68, 2.3, W, paint, -L * .16, .35, 0, { r: .1 });
  box(g, L * .32, 1.3, W, paint, L * .34, .35, 0, { r: .16 }); box(g, L * .24, .9, W - .1, paint, L * .28, 1.55, 0, { r: .14 });
  box(g, .05, .7, W - .3, glass, L * .41, 1.55, 0, { rz: -.35 }); for (const s of [-1, 1]) box(g, .9, .6, .04, glass, L * .3, 1.6, s * (W / 2 + .005));
  if (o.text) for (const s of [-1, 1]) label(g, o.text, L * .55, .9, -L * .16, 1.55, s * (W / 2 + .01), { color: o.textCol || '#c8352b', font: 'Lucky', ry: s > 0 ? 0 : Math.PI });
  if (o.stripe) for (const s of [-1, 1]) box(g, L * .68, .14, .02, M(o.stripe), -L * .16, .85, s * (W / 2 + .005), { cast: false });
  for (const s of [-1, 1]) sph(g, .12, M('#fffbe8', { emissive: o.lights ? '#fff2c0' : '#000', ei: 2 }), L / 2 - .02, .9, s * .7, { cast: false });
  for (const sx of [L * .33, -L * .3]) for (const s of [-1, 1]) wheel(g, sx, .4, s * (W / 2 - .1), .4, .28);
  g.position.set(x, 0, z); g.rotation.y = o.ry || 0; p.add(g); return g;
}
export function bus(p, x, z, o = {}) {
  const g = new THREE.Group(); g.userData.wheels = []; const paint = M(o.col || '#ffbf2e', { rough: .35, metal: .3 }), glass = M('#1c2530', { rough: .05, metal: .9 }), L = 11, W = 2.5;
  box(g, L, 2.8, W, paint, 0, .4, 0, { r: .18 }); for (const s of [-1, 1]) box(g, L - 1.6, 1.0, .04, glass, -.3, 1.75, s * (W / 2 + .005), { cast: false });
  box(g, .05, 1.4, W - .3, glass, L / 2 + .01, 1.5, 0, { cast: false });
  for (const sx of [L * .34, -L * .3]) for (const s of [-1, 1]) wheel(g, sx, .5, s * (W / 2 - .15), .5, .3);
  g.position.set(x, 0, z); g.rotation.y = o.ry || 0; p.add(g); return g;
}
export function plane3d(p, x, y, z, o = {}) {   // passenger jet, nose = +x
  const g = new THREE.Group(), white = M(o.col || '#f4f6f8', { rough: .3, metal: .3, env: 1.2 }), accent = M(o.accent || '#c8352b', { rough: .35, metal: .3 });
  const body = cyl(g, 1.0, 16, white, 0, 0, 0, { rz: -Math.PI / 2 }); body.position.set(0, 0, 0);
  sph(g, 1.0, white, 8, 0, 0).scale.set(1.8, 1, 1); sph(g, 1.0, white, -8, .15, 0).scale.set(1.6, .8, .9);
  const wingG = G('wing', () => { const s = new THREE.Shape(); s.moveTo(0, 0); s.lineTo(-3.2, 7.5); s.lineTo(-4.6, 7.5); s.lineTo(-3.2, 0); s.closePath(); const e = new THREE.ExtrudeGeometry(s, { depth: .22, bevelEnabled: false }); e.rotateX(Math.PI / 2); return e; });
  for (const sd of [1, -1]) { const w = mesh(g, wingG, white, 1.5, -.3, 0); w.scale.z = sd; cyl(g, .5, 2.2, M('#c9cdd3', { metal: .6, rough: .35 }), 0, -.9, sd * 3.2, { rz: -Math.PI / 2 }).position.set(.6, -.9, sd * 3.2); }
  const tailG = G('tail', () => { const s = new THREE.Shape(); s.moveTo(0, 0); s.lineTo(-2.4, 3.6); s.lineTo(-3.4, 3.6); s.lineTo(-2.6, 0); s.closePath(); return new THREE.ExtrudeGeometry(s, { depth: .2, bevelEnabled: false }); });
  mesh(g, tailG, accent, -6.6, .6, -.1);
  for (const sd of [1, -1]) { const t = mesh(g, wingG, white, -7, .3, 0); t.scale.set(.4, 1, .4 * sd); }
  for (let i = 0; i < 14; i++) for (const sd of [1, -1]) sph(g, .12, M('#20262e', { rough: .1, metal: .8 }), 5.5 - i * .85, .35, sd * .97, { cast: false });
  box(g, 16, .16, .02, accent, 0, -.1, 1.0, { cast: false }); box(g, 16, .16, .02, accent, 0, -.1, -1.0, { cast: false });
  g.position.set(x, y, z); g.rotation.y = o.ry || 0; p.add(g); return g;
}
