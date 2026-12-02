// Wait, That Happened? – scene renderer.
// three.js sets (toon shaded, ink outlines) + 2D cartoon characters drawn on canvas textures,
// 2D overlay (brand, cards, 1-2 word captions, transitions). Deterministic: renderFrame(t) only depends on t.
import * as THREE from 'three';

let W = 1080, H = 1920, LAND = false; const FPS = 30;
const INK = '#1d1433';
const PAL = {                       // channel palette (own colors)
  grape: '#6b4de6', mint: '#2fd6a3', tang: '#ff8a3d', lemon: '#ffd23f', berry: '#ff4f7b',
  sky: '#7fd3ff', cream: '#fff4e0', ink: INK, slate: '#3a3356', paper: '#fffaf0',
};

let DATA, renderer, scene, camera, out, octx;
const sets = {}, chars = {};
const toonGrad = (() => {
  const d = new Uint8Array([90, 170, 255]);
  const t = new THREE.DataTexture(d, 3, 1, THREE.RedFormat); t.minFilter = t.magFilter = THREE.NearestFilter; t.needsUpdate = true; return t;
})();

// ---------------------------------------------------------------- helpers
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const ease = x => { x = clamp(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
const easeOut = x => 1 - Math.pow(1 - clamp(x), 3);
const backOut = x => { x = clamp(x); const c = 1.9; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
function rnd(seed) { let s = seed >>> 0 || 1; return () => (s = (s * 1664525 + 1013904223) >>> 0) / 4294967296; }
const outlineMat = new THREE.MeshBasicMaterial({ color: INK, side: THREE.BackSide });

function mat(color, opt = {}) { return new THREE.MeshToonMaterial({ color, gradientMap: toonGrad, ...opt }); }
function add(group, geo, color, x, y, z, opt = {}) {
  const m = new THREE.Mesh(geo, opt.basic ? new THREE.MeshBasicMaterial({ color, map: opt.map || null, transparent: !!opt.map }) : mat(color, opt.map ? { map: opt.map } : {}));
  m.position.set(x, y, z);
  if (opt.ry) m.rotation.y = opt.ry; if (opt.rx) m.rotation.x = opt.rx; if (opt.rz) m.rotation.z = opt.rz;
  group.add(m);
  if (opt.outline !== false) {
    const o = new THREE.Mesh(geo, outlineMat); o.position.copy(m.position); o.rotation.copy(m.rotation);
    const k = opt.ow || 0.035; geo.computeBoundingBox(); const s = new THREE.Vector3(); geo.boundingBox.getSize(s);
    o.scale.set(1 + 2 * k / Math.max(s.x, .05), 1 + 2 * k / Math.max(s.y, .05), 1 + 2 * k / Math.max(s.z, .05));
    group.add(o);
  }
  return m;
}
const box = (g, w, h, d, c, x, y, z, o) => add(g, new THREE.BoxGeometry(w, h, d), c, x, y + h / 2, z, o);
const cyl = (g, r, h, c, x, y, z, o) => add(g, new THREE.CylinderGeometry(r, r, h, 20), c, x, y + h / 2, z, o);

function textTex(lines, o = {}) {
  const cw = o.w || 1024, ch = o.h || 256, c = document.createElement('canvas'); c.width = cw; c.height = ch;
  const x = c.getContext('2d');
  if (o.bg) { x.fillStyle = o.bg; x.fillRect(0, 0, cw, ch); }
  if (o.border) { x.strokeStyle = o.border; x.lineWidth = 14; x.strokeRect(7, 7, cw - 14, ch - 14); }
  lines = [].concat(lines); const fs = o.size || ch * 0.6 / lines.length;
  x.font = `${fs}px ${o.font || 'Lucky'}`; x.textAlign = 'center'; x.textBaseline = 'middle';
  lines.forEach((l, i) => {
    let f = fs; x.font = `${f}px ${o.font || 'Lucky'}`;
    while (x.measureText(l).width > cw * .9 && f > 10) { f -= 4; x.font = `${f}px ${o.font || 'Lucky'}`; }
    const y = ch / 2 + (i - (lines.length - 1) / 2) * fs * 1.1;
    if (o.glow) { x.shadowColor = o.glow; x.shadowBlur = 30; }
    if (o.stroke) { x.lineWidth = f * .12; x.strokeStyle = o.stroke; x.lineJoin = 'round'; x.strokeText(l, cw / 2, y); }
    x.fillStyle = o.color || INK; x.fillText(l, cw / 2, y); x.shadowBlur = 0;
  });
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t;
}
function sign(g, lines, w, h, x, y, z, o = {}) {
  const tex = textTex(lines, { w: 1024, h: Math.round(1024 * h / w), ...o });
  return add(g, new THREE.PlaneGeometry(w, h), '#ffffff', x, y, z, { basic: true, map: tex, outline: false, ry: o.ry });
}
function gradTex(top, bot) {
  const c = document.createElement('canvas'); c.width = 4; c.height = 256; const x = c.getContext('2d');
  const g = x.createLinearGradient(0, 0, 0, 256); g.addColorStop(0, top); g.addColorStop(1, bot); x.fillStyle = g; x.fillRect(0, 0, 4, 256);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
}

// ---------------------------------------------------------------- sets
// Every set: floor at y=0, characters stand around z=0.6, back wall at z=-3.
function floorAndWall(g, floorCol, wallCol, o = {}) {
  box(g, 30, 0.2, 14, floorCol, 0, -0.2, -2, { outline: false });
  if (o.tiles) {
    for (let i = -7; i <= 7; i++) for (let j = -2; j <= 4; j++) if ((i + j) % 2 === 0)
      add(g, new THREE.PlaneGeometry(1, 1), o.tiles, i, 0.002, j - 1.5, { rx: -Math.PI / 2, outline: false });
  }
  if (wallCol) box(g, 30, 9, 0.3, wallCol, 0, 0, -3.2, { outline: false });
  if (o.trim) box(g, 30, 0.35, 0.36, o.trim, 0, 0, -3.15, { outline: false });
}
const BUILDERS = {
  boardroom(o) {
    const g = new THREE.Group(); g.userData.bg = gradTex('#8fd8ff', '#d9f3ff');
    floorAndWall(g, '#9a6b4f', o.wall || '#ece2ff', { trim: PAL.grape });
    // big window with skyline
    box(g, 6.4, 3.6, 0.1, '#bfeaff', 0, 1.4, -3.0, { outline: false });
    const r = rnd(7); for (let i = 0; i < 9; i++) { const h = 0.8 + r() * 2.4; box(g, 0.6, h, 0.05, ['#7aa7d9', '#5f8bc4', '#93b9e6'][i % 3], -2.8 + i * 0.7, 1.4, -2.94, { outline: false }); }
    for (const x of [-3.2, 0, 3.2]) box(g, 0.16, 3.8, 0.2, INK, x, 1.3, -2.9, { outline: false });
    box(g, 6.6, 0.16, 0.2, INK, 0, 5.0, -2.9, { outline: false }); box(g, 6.6, 0.16, 0.2, INK, 0, 1.3, -2.9, { outline: false });
    // long table + chairs behind the actors
    box(g, 6.0, 0.18, 1.5, '#5b3a2e', 0, 1.0, -1.7); for (const x of [-2.6, 2.6]) box(g, 0.2, 1.0, 1.2, '#4a2f25', x, 0, -1.7);
    for (const x of [-2.2, -0.8, 0.8, 2.2]) { box(g, 0.8, 1.3, 0.2, PAL.slate, x, 0.9, -2.55); }
    // plant + clock
    cyl(g, 0.35, 0.7, PAL.tang, -4.3, 0, -1.4); add(g, new THREE.SphereGeometry(0.75, 16, 12), PAL.mint, -4.3, 1.5, -1.4);
    add(g, new THREE.CylinderGeometry(0.45, 0.45, 0.1, 24), PAL.paper, 4.2, 4.2, -2.95, { rx: Math.PI / 2 });
    if (o.sign) sign(g, o.sign, 3.2, 0.7, 0, 5.6, -2.9, { color: PAL.grape, font: 'Lucky' });
    return g;
  },
  store(o) {
    const g = new THREE.Group(); g.userData.bg = gradTex('#2b2150', '#463a7a');
    floorAndWall(g, '#f4e9d8', '#3d2f6b', { tiles: '#e2cfe9', trim: PAL.lemon });
    const r = rnd(3), cols = [PAL.berry, PAL.mint, PAL.lemon, PAL.tang, PAL.sky, '#b48cff'];
    for (const sx of [-3.4, 3.4]) {               // shelves full of colored movie boxes
      box(g, 2.6, 3.2, 0.7, '#5a4594', sx, 0, -2.6);
      for (let row = 0; row < 4; row++) for (let i = 0; i < 7; i++)
        box(g, 0.28, 0.6, 0.1, cols[Math.floor(r() * cols.length)], sx - 1.05 + i * 0.35, 0.2 + row * 0.75, -2.22, { ow: 0.02 });
    }
    box(g, 2.2, 1.1, 0.9, PAL.tang, 1.2, 0, -1.4); box(g, 2.3, 0.12, 1.0, PAL.lemon, 1.2, 1.1, -1.4);   // counter
    box(g, 0.6, 0.45, 0.4, PAL.slate, 1.6, 1.22, -1.4);  // register
    if (o.sign) sign(g, o.sign, 4.4, 1.0, 0, 4.2, -3.0, { color: PAL.lemon, glow: PAL.lemon, font: 'Lucky' });
    if (o.poster) sign(g, o.poster, 1.5, 1.0, -0.2, 2.6, -3.0, { bg: PAL.berry, color: '#fff', border: INK });
    for (const x of [-3, 0, 3]) box(g, 1.6, 0.08, 0.3, '#fff8c4', x, 5.6, -1.5, { outline: false, basic: true });
    return g;
  },
  startup(o) {
    const g = new THREE.Group(); g.userData.bg = gradTex('#ffe2b8', '#ffd0a0');
    floorAndWall(g, '#8f8f9c', '#f7d9a8', { trim: PAL.tang });
    box(g, 2.6, 0.12, 1.2, '#c98a4b', 1.8, 1.0, -1.6); for (const x of [0.7, 2.9]) box(g, 0.12, 1.0, 1.0, '#a66f3a', x, 0, -1.6);
    box(g, 0.9, 0.6, 0.06, PAL.slate, 1.8, 1.12, -1.8); box(g, 0.8, 0.5, 0.02, PAL.sky, 1.8, 1.17, -1.76, { outline: false });  // laptop
    const r = rnd(11);
    for (let i = 0; i < 6; i++) box(g, 1.0, 0.7, 0.8, '#d6a565', -3.6 + (i % 3) * 1.05, Math.floor(i / 3) * 0.7, -2.3 + (i % 2) * 0.15, { ow: 0.02 });
    for (let i = 0; i < 9; i++) box(g, 0.5, 0.03, 0.35, i % 2 ? PAL.berry : PAL.paper, 1.1 + r() * 1.4, 1.12 + i * 0.03, -1.3 + r() * 0.2, { ow: 0.01 });
    add(g, new THREE.ConeGeometry(0.35, 0.4, 16), PAL.lemon, -1.0, 3.6, -1.6);  // hanging lamp
    if (o.sign) sign(g, o.sign, 2.2, 1.0, -0.6, 2.6, -3.0, { bg: PAL.paper, color: PAL.grape, border: INK });
    return g;
  },
  street(o) {
    const night = !!o.night, g = new THREE.Group();
    g.userData.bg = night ? gradTex('#140f2e', '#3b2a6e') : gradTex('#6ccaff', '#c9efff');
    box(g, 30, 0.2, 14, night ? '#2e2a40' : '#5d5a6e', 0, -0.2, -2, { outline: false });
    box(g, 30, 0.18, 3.2, night ? '#5b5475' : '#cfc6dd', 0, 0, -1.2, { outline: false });  // sidewalk
    for (let i = -6; i <= 6; i++) add(g, new THREE.PlaneGeometry(0.9, 0.12), '#ffe680', i * 1.8, 0.003, 2.0, { rx: -Math.PI / 2, outline: false, basic: true });
    // the main storefront
    const front = night ? '#4a3f86' : PAL.grape;
    box(g, 5.2, 4.2, 1.2, front, 0, 0.18, -3.2);
    box(g, 3.6, 1.9, 0.05, night ? '#ffe9a6' : '#bfe9ff', -0.4, 0.5, -2.58, { outline: false, basic: night });
    box(g, 1.0, 2.2, 0.05, '#2a1f4d', 1.9, 0.18, -2.58, { outline: false });
    if (o.sign) sign(g, o.sign, 4.6, 0.9, 0, 3.3, -2.55, { color: night ? PAL.lemon : '#fff', glow: night ? PAL.lemon : null, bg: night ? '#231a46' : PAL.berry, font: 'Lucky' });
    if (o.window) sign(g, o.window, 2.2, 0.8, -0.4, 1.5, -2.54, { bg: o.windowBg || '#ffffff', color: PAL.berry, border: PAL.berry, font: 'Lucky' });
    // neighbours + lamps
    const r = rnd(5);
    for (const [x, c] of [[-5.2, '#ff9f7a'], [5.2, '#5fc9b0'], [-9.6, '#ffc861'], [9.6, '#8f7ae8']]) {
      const h = 5 + r() * 3; box(g, 4.0, h, 1.2, night ? '#2f2758' : c, x, 0.18, -3.4);
      for (let i = 0; i < 3; i++) for (let j = 0; j < Math.floor(h / 1.4); j++)
        box(g, 0.6, 0.7, 0.05, night ? (r() > .5 ? '#ffd56b' : '#1a1536') : '#e8f7ff', x - 1.2 + i * 1.2, 0.8 + j * 1.4, -2.78, { outline: false, basic: night });
    }
    for (const x of [-3.2, 3.2]) { cyl(g, 0.07, 3.6, INK, x, 0.18, -0.4, { outline: false }); add(g, new THREE.SphereGeometry(0.25, 12, 10), night ? '#fff3a8' : '#fff', x, 3.9, -0.4, { basic: night }); }
    return g;
  },
  living(o) {
    const g = new THREE.Group(); g.userData.bg = gradTex('#b9a6ff', '#e4dbff');
    floorAndWall(g, '#c48a5a', '#cbe9df', { trim: PAL.mint });
    add(g, new THREE.CylinderGeometry(2.2, 2.2, 0.04, 40), PAL.berry, 0, 0.02, 0.4, { outline: false });   // rug
    box(g, 3.8, 0.7, 1.2, PAL.grape, -0.6, 0, -2.2); box(g, 3.8, 1.0, 0.35, '#5a3fc7', -0.6, 0.6, -2.75);  // couch
    for (const x of [-2.6, 1.4]) box(g, 0.35, 1.0, 1.2, '#5a3fc7', x, 0, -2.2);
    box(g, 1.8, 0.8, 0.7, '#7a5236', 3.3, 0, -1.6);                                       // TV stand + TV
    box(g, 2.6, 1.6, 0.18, INK, 3.3, 0.85, -1.7, { outline: false });
    if (o.screen) sign(g, o.screen, 2.35, 1.35, 3.3, 1.65, -1.6, { bg: '#16112a', color: PAL.lemon, size: 70, font: 'Lucky' });
    box(g, 1.4, 2.0, 0.08, PAL.sky, -3.3, 2.0, -3.0, { outline: false }); box(g, 1.5, 0.1, 0.12, INK, -3.3, 2.95, -2.98, { outline: false });
    cyl(g, 0.05, 2.4, INK, 1.9, 0, -2.6, { outline: false }); add(g, new THREE.ConeGeometry(0.4, 0.5, 18), PAL.lemon, 1.9, 2.55, -2.6);
    return g;
  },
  studio(o) {          // music recording room: foam walls, mic stands, drum kit, control-room window
    const g = new THREE.Group(); g.userData.bg = gradTex('#2a2350', '#4b3d86');
    floorAndWall(g, '#7a5a8c', '#463978', { trim: PAL.tang });
    for (let i = -6; i <= 6; i++) for (let j = 0; j < 5; j++) if ((i + j) % 2 === 0) box(g, 0.9, 0.9, 0.08, '#5a4a96', i * 1.0, 0.3 + j * 1.0, -3.0, { outline: false });
    box(g, 3.4, 1.6, 0.1, '#9fe3ff', 2.6, 2.2, -2.9, { outline: false, basic: true }); box(g, 3.6, 0.15, 0.2, INK, 2.6, 3.8, -2.85, { outline: false }); box(g, 3.6, 0.15, 0.2, INK, 2.6, 2.1, -2.85, { outline: false });
    for (const x of [-2.6, -0.8]) { cyl(g, 0.04, 1.7, INK, x, 0, -0.9, { outline: false }); add(g, new THREE.SphereGeometry(0.14, 12, 10), '#c9c9d9', x, 1.8, -0.9); }
    add(g, new THREE.CylinderGeometry(0.55, 0.55, 0.5, 24), PAL.berry, -3.6, 0.5, -1.9); add(g, new THREE.CylinderGeometry(0.35, 0.35, 0.3, 20), PAL.berry, -2.9, 1.0, -2.1);
    add(g, new THREE.CylinderGeometry(0.4, 0.4, 0.03, 24), PAL.lemon, -3.0, 1.6, -2.3);
    if (o.sign) sign(g, o.sign, 3.0, 0.7, -1.2, 4.3, -2.9, { color: PAL.berry, glow: PAL.berry, font: 'Lucky', bg: '#1d1433' });
    return g;
  },
  stage(o) {           // concert / TV stage: curtains, spotlights, crowd heads in front
    const g = new THREE.Group(); g.userData.bg = gradTex('#130d2b', '#2c1f5c');
    box(g, 30, 0.2, 14, '#2a2147', 0, -0.2, -2, { outline: false });
    box(g, 9, 0.6, 3.6, '#8a5a3c', 0, 0, -1.4);
    for (let i = 0; i < 9; i++) box(g, 0.9, 7, 0.25, i % 2 ? '#c2264f' : '#a81f45', -4 + i * 1.0, 0.6, -3.1, { outline: false });
    for (const x of [-3, 0, 3]) add(g, new THREE.ConeGeometry(1.2, 7, 24, 1, true), '#fff6b0', x, 3.6, -0.8, { basic: true, outline: false, rx: Math.PI });
    g.children.slice(-3).forEach(m => { m.material.transparent = true; m.material.opacity = .13; m.material.depthWrite = false; });
    if (o.sign) sign(g, o.sign, 4.0, 0.8, 0, 4.4, -2.9, { color: PAL.lemon, glow: PAL.lemon, font: 'Lucky' });
    const r = rnd(9);
    if (o.crowd !== false) for (let i = 0; i < 16; i++) { const x = -5.6 + i * 0.75 + r() * .2; add(g, new THREE.SphereGeometry(0.2, 12, 10), '#0d0820', x, 0.05 + r() * .12, 3.0 + (i % 2) * .3, { outline: false, basic: true }); }
    return g;
  },
  phoneshop(o) {       // bright tech store: white tables with phones, big wall screen
    const g = new THREE.Group(); g.userData.bg = gradTex('#e9f6ff', '#ffffff');
    floorAndWall(g, '#d9dbe6', '#f4f6fb', { trim: PAL.mint });
    for (const x of [-3.2, 3.2]) { box(g, 2.4, 0.9, 1.0, '#c9a27a', x, 0, -1.6); for (let i = 0; i < 4; i++) box(g, 0.25, 0.04, 0.45, INK, x - 0.9 + i * 0.6, 0.9, -1.6, { ow: 0.01 }); }
    box(g, 4.6, 2.0, 0.1, INK, 0, 2.75, -2.95, { outline: false });
    if (o.screen) sign(g, o.screen, 4.3, 1.75, 0, 3.75, -2.88, { bg: '#20184a', color: '#fff', size: 120, font: 'Lucky' });
    for (const x of [-3, 0, 3]) box(g, 1.6, 0.08, 0.3, '#ffffff', x, 5.6, -1.5, { outline: false, basic: true });
    return g;
  },
};

// ---------------------------------------------------------------- 2D characters
const POSES = {
  // arms: [upper angle, forearm angle] in degrees, 0 = straight down, positive = outward/up. emo = face.
  idle:   { L: [12, 8], R: [12, 8], emo: 'smile', tilt: 0 },
  talk:   { L: [20, 30], R: [55, 95], emo: 'talk', tilt: 2, wave: 1 },
  point:  { L: [10, 5], R: [95, 95], emo: 'smug', tilt: -2 },
  laugh:  { L: [40, 120], R: [40, 120], emo: 'laugh', tilt: -8, shake: 1 },
  smug:   { L: [30, 150], R: [30, 150], emo: 'smug', tilt: -3 },
  shock:  { L: [130, 160], R: [130, 160], emo: 'shock', tilt: 0, jump: .6 },
  sad:    { L: [4, 2], R: [4, 2], emo: 'sad', tilt: 6, slump: 1 },
  cheer:  { L: [150, 170], R: [150, 170], emo: 'grin', tilt: 0, jump: 1 },
  think:  { L: [15, 10], R: [35, 150], emo: 'think', tilt: 4 },
  facepalm:{ L: [12, 8], R: [40, 165], emo: 'sad', tilt: 8, palm: 1 },
  nervous:{ L: [20, 140], R: [20, 140], emo: 'nervous', tilt: 0, sweat: 1 },
  pitch:  { L: [60, 70], R: [70, 80], emo: 'talk', tilt: 3, wave: 1 },
};
// toon canvas width: wide enough that outstretched arms/hands never get clipped
const TW = 960;
class Toon {
  constructor(id, look) {
    this.id = id; this.look = look;
    this.c = document.createElement('canvas'); this.c.width = TW; this.c.height = 960; this.x = this.c.getContext('2d');
    this.tex = new THREE.CanvasTexture(this.c); this.tex.colorSpace = THREE.SRGBColorSpace;
    const s = look.scale || 1;
    this.mesh = new THREE.Mesh(new THREE.PlaneGeometry(1.75 * TW / 600 * s, 2.8 * s), new THREE.MeshBasicMaterial({ map: this.tex, transparent: true, alphaTest: 0.02 }));
    this.mesh.geometry.translate(0, 1.4 * s, 0);
    this.shadow = new THREE.Mesh(new THREE.CircleGeometry(0.55 * s, 24), new THREE.MeshBasicMaterial({ color: 0x000000, transparent: true, opacity: .22 }));
    this.shadow.rotation.x = -Math.PI / 2; this.shadow.scale.y = .45;
    this.seed = [...id].reduce((a, ch) => a + ch.charCodeAt(0), 0);
  }
  draw(pose, t, mouth, facing, extra = {}) {
    const x = this.x, L = this.look, k = this.seed;
    // blend from the previous pose (smooth, springy transitions instead of snapping)
    const P0 = POSES[pose] || POSES.idle, Pp = POSES[extra.prev] || P0, bk = extra.bk ?? 1;
    const sp = bk >= 1 ? 1 : backOut(bk);
    const mix = (a, b) => [a[0] + (b[0] - a[0]) * sp, a[1] + (b[1] - a[1]) * sp];
    const P = { ...P0, L: mix(Pp.L, P0.L), R: mix(Pp.R, P0.R), tilt: (Pp.tilt || 0) + ((P0.tilt || 0) - (Pp.tilt || 0)) * sp };
    // talking: switch between a few hand gestures every ~1.1 s
    if (P0.wave) {
      const G = [[0, 0, 0, 0], [25, 30, -10, 10], [-8, -10, 35, 40], [40, 50, 30, 45], [10, 70, -5, -30]];
      const ph = (t + k * .13) / 1.1, i = Math.floor(ph), f = ease((ph - i) * 3);
      const g0 = G[(i * 7 + k) % G.length], g1 = G[((i + 1) * 7 + k) % G.length];
      const g = g0.map((v, j) => v + (g1[j] - v) * f);
      P.L = [P.L[0] + g[0], P.L[1] + g[1]]; P.R = [P.R[0] + g[2], P.R[1] + g[3]];
    }
    const walk = extra.walk || 0, walking = extra.walking ? 1 : 0;
    const hop = bk < 1 ? Math.sin(Math.min(1, bk) * Math.PI) * 34 : 0;           // little hop on every pose change
    const talkNod = mouth * 14, lean = Math.sin(t * 1.3 + k) * 2.5 + (walking ? 6 : 0);
    x.clearRect(0, 0, TW, 960); x.save();
    // squash & stretch: stretch on the hop, squash when landing
    const sq = bk < 1 ? 1 + Math.sin(bk * Math.PI * 2) * .06 : 1 + Math.sin(t * 4.4 + k) * .012;
    if (facing < 0) { x.translate(TW, 0); x.scale(-1, 1); }
    const bob = Math.sin(t * 2.2 + k) * 9 + (walking ? -Math.abs(Math.sin(walk)) * 22 : 0), sh = P.shake ? Math.sin(t * 38) * 5 : 0;
    const jump = P.jump ? -Math.abs(Math.sin(t * 7 + k)) * 26 * P.jump : 0;
    const slump = P.slump ? 22 : 0;
    x.translate(TW / 2 + sh, 900 + jump - hop + (walking ? bob * .6 : 0)); x.scale(1 / Math.sqrt(sq), sq); x.rotate(((P.tilt || 0) + lean) * Math.PI / 180);
    x.lineJoin = x.lineCap = 'round';
    const ink = (w) => { x.lineWidth = w; x.strokeStyle = INK; };
    const wide = L.build === 'round' ? 1.25 : L.build === 'slim' ? .88 : 1;
    // legs
    for (const s of [-1, 1]) {
      const sw = walking ? Math.sin(walk + (s > 0 ? Math.PI : 0)) * .45 : 0, lift = walking ? Math.max(0, Math.sin(walk + (s > 0 ? Math.PI : 0))) * 14 : 0;
      x.save(); x.translate(s * 46, -175 - lift); x.rotate(sw);
      x.fillStyle = L.pants || PAL.slate; ink(9);
      rr(x, -30, 0, 60, 150, 24); x.fill(); x.stroke();
      x.fillStyle = L.shoes || INK; ellipse(x, s * 10 + 12, 153, 46, 24); x.fill(); x.stroke();
      x.restore();
    }
    // torso
    const ty = -400 + bob * .3 + slump, tw = 115 * wide;
    x.fillStyle = L.shirt || PAL.mint; ink(10);
    x.beginPath(); x.moveTo(-tw, ty + 50); x.quadraticCurveTo(-tw - 8, ty - 10, -tw + 40, ty - 20); x.lineTo(tw - 40, ty - 20);
    x.quadraticCurveTo(tw + 8, ty - 10, tw, ty + 50); x.lineTo(tw * .92, -160); x.quadraticCurveTo(0, -140, -tw * .92, -160); x.closePath(); x.fill(); x.stroke();
    if (L.tie) { x.fillStyle = L.tie; x.beginPath(); x.moveTo(-16, ty - 18); x.lineTo(16, ty - 18); x.lineTo(24, ty + 120); x.lineTo(0, ty + 150); x.lineTo(-24, ty + 120); x.closePath(); x.fill(); ink(6); x.stroke(); }
    if (L.jacket) { x.fillStyle = L.jacket; for (const s of [-1, 1]) { x.beginPath(); x.moveTo(s * 30, ty - 20); x.lineTo(s * (tw - 30), ty - 20); x.quadraticCurveTo(s * (tw + 8), ty, s * tw, ty + 50); x.lineTo(s * tw * .92, -160); x.lineTo(s * 40, -150); x.lineTo(s * 28, ty + 110); x.closePath(); x.fill(); ink(8); x.stroke(); } }
    // arms
    const arm = (side, [a1, a2]) => {
      a1 = +a1; a2 = +a2;
      const sx = side * (tw - 14), sy = ty + 10;
      if (walking && !P0.wave && P0 === POSES.idle) a1 = 14 + Math.sin(walk + (side > 0 ? 0 : Math.PI)) * 28;
      const w1 = side * ((a1 + Math.sin(t * 6 + k + side) * (P.wave ? 14 : 4)) * Math.PI / 180);
      const w2 = side * ((a2 + Math.sin(t * 6.5 + k) * (P.wave ? 18 : 2)) * Math.PI / 180);
      const ex = sx + Math.sin(w1) * 120, ey = sy + Math.cos(w1) * 120;
      const hx = ex + Math.sin(w2) * 110, hy = ey + Math.cos(w2) * 110;
      ink(54); x.beginPath(); x.moveTo(sx, sy); x.lineTo(ex, ey); x.lineTo(hx, hy); x.stroke();
      x.lineWidth = 38; x.strokeStyle = L.jacket || L.shirt || PAL.mint; x.beginPath(); x.moveTo(sx, sy); x.lineTo(ex, ey); x.lineTo(hx, hy); x.stroke();
      x.fillStyle = L.skin; ink(8); ellipse(x, hx, hy, 28, 28); x.fill(); x.stroke();
      return [hx, hy];
    };
    const arms = () => { arm(-1, P.L); return arm(1, P.R); };
    // head
    const hy = ty - 190 + bob * .6 + talkNod * Math.sin(t * 9), hr = 150 * (L.head || 1);
    const drawHead = () => {
      x.save(); x.translate(0, hy); x.rotate((Math.sin(t * 1.7 + k * .5) * 3 + mouth * Math.sin(t * 7) * 4) * Math.PI / 180);
      if (L.hair && L.hairStyle === 'long') { x.fillStyle = L.hair; ink(10); rr(x, -hr * 1.02, -hr * .6, hr * 2.04, hr * 1.55, 60); x.fill(); x.stroke(); }
      x.fillStyle = L.skin; ink(11); ellipse(x, -hr * .98, 10, 26, 36); x.fill(); x.stroke(); ellipse(x, hr * .98, 10, 26, 36); x.fill(); x.stroke();
      ellipse(x, 0, 0, hr, hr * 1.08); x.fill(); x.stroke();
      hair(x, L, hr);
      face(x, L, P.emo, t, mouth, hr, k, extra);
      if (L.glasses) { ink(8); x.fillStyle = 'rgba(255,255,255,.18)'; for (const s of [-1, 1]) { rr(x, s * 55 - 45, -40, 90, 70, 18); x.fill(); x.stroke(); } x.beginPath(); x.moveTo(-10, -12); x.lineTo(10, -12); x.stroke(); }
      if (P.sweat) { x.fillStyle = '#7fd3ff'; ink(5); const sy = (t * 120) % 80; x.beginPath(); x.moveTo(hr * .8, -60 + sy); x.quadraticCurveTo(hr * .8 + 22, -20 + sy, hr * .8, -10 + sy); x.quadraticCurveTo(hr * .8 - 22, -20 + sy, hr * .8, -60 + sy); x.fill(); x.stroke(); }
      x.restore();
    };
    if (P.palm) { arm(-1, P.L); drawHead(); arm(1, P.R); }
    else if (pose === 'think' || pose === 'smug' || pose === 'laugh') { drawHead(); arms(); }
    else { arms(); drawHead(); }
    x.restore();
    this.tex.needsUpdate = true;
  }
}
function rr(x, a, b, w, h, r) { x.beginPath(); x.roundRect(a, b, w, h, r); }
function ellipse(x, cx, cy, rx, ry) { x.beginPath(); x.ellipse(cx, cy, rx, ry, 0, 0, Math.PI * 2); }
function hair(x, L, hr) {
  if (!L.hair) return;
  x.fillStyle = L.hair; x.lineWidth = 10; x.strokeStyle = INK; const s = L.hairStyle || 'swoop';
  x.beginPath();
  if (s === 'spiky') { x.moveTo(-hr, -hr * .2); for (let i = 0; i <= 8; i++) { const a = Math.PI + i * Math.PI / 8; x.lineTo(Math.cos(a) * hr * (i % 2 ? 1.3 : 1.0), Math.sin(a) * hr * (i % 2 ? 1.3 : 1.02)); } x.lineTo(hr, -hr * .2); x.quadraticCurveTo(0, -hr * .55, -hr, -hr * .2); }
  else if (s === 'bald') { for (const sd of [-1, 1]) { x.moveTo(sd * hr * .99, hr * .05); x.ellipse(sd * hr * .9, -hr * .12, hr * .16, hr * .3, 0, 0, Math.PI * 2); } }
  else if (s === 'slick') { x.ellipse(0, -hr * .35, hr * 1.02, hr * .78, 0, Math.PI, 0); x.quadraticCurveTo(hr * .3, -hr * .62, -hr * 1.02, -hr * .3); }
  else if (s === 'curly') { for (let i = 0; i < 9; i++) { const a = Math.PI * (1.0 + i / 8); x.moveTo(Math.cos(a) * hr * .95 + 40, Math.sin(a) * hr * .95); x.arc(Math.cos(a) * hr * .95, Math.sin(a) * hr * .95, 40, 0, Math.PI * 2); } }
  else { x.moveTo(-hr * 1.02, -hr * .15); x.quadraticCurveTo(-hr * 1.1, -hr * 1.2, 0, -hr * 1.12); x.quadraticCurveTo(hr * 1.15, -hr * 1.05, hr * 1.02, -hr * .1); x.quadraticCurveTo(hr * .5, -hr * .8, -hr * .2, -hr * .55); x.quadraticCurveTo(-hr * .7, -hr * .45, -hr * 1.02, -hr * .15); }
  x.fill(); x.stroke();
  if (L.beard) { x.fillStyle = L.hair; x.beginPath(); x.ellipse(0, hr * .55, hr * .75, hr * .5, 0, 0.1, Math.PI - 0.1); x.closePath(); x.fill(); x.stroke(); }
}
function face(x, L, emo, t, mouth, hr, k, extra) {
  const blink = ((t + k * .37) % 3.7) < .12 && emo !== 'laugh';
  const ey = -18, ex = 55;
  x.lineWidth = 9; x.strokeStyle = INK;
  for (const s of [-1, 1]) {
    if (emo === 'laugh') { x.beginPath(); x.arc(s * ex, ey + 12, 26, Math.PI * 1.1, Math.PI * 1.9); x.stroke(); continue; }
    if (blink) { x.beginPath(); x.moveTo(s * ex - 26, ey); x.lineTo(s * ex + 26, ey); x.stroke(); continue; }
    const big = emo === 'shock' ? 1.3 : 1;
    x.fillStyle = '#fff'; ellipse(x, s * ex, ey, 30 * big, 37 * big); x.fill(); x.stroke();
    const pr = emo === 'shock' ? 8 : 14, look = extra.look || 6;
    x.fillStyle = INK; ellipse(x, s * ex + look, ey + 4, pr, pr * 1.15); x.fill();
    if (emo === 'smug' || emo === 'sad' || emo === 'think') { x.fillStyle = L.skin; x.beginPath(); x.rect(s * ex - 34, ey - 42, 68, emo === 'sad' ? 30 : 36); x.fill(); x.beginPath(); x.moveTo(s * ex - 30, ey - 6 - (emo === 'sad' ? 12 : 6)); x.lineTo(s * ex + 30, ey - 6 - (emo === 'sad' ? 12 : 6)); x.stroke(); }
  }
  // brows
  const bAng = { smug: -.25, sad: .35, shock: -.1, laugh: -.15, nervous: .3, think: .2, grin: -.1 }[emo] || 0, by = emo === 'shock' ? ey - 70 : ey - 55;
  x.lineWidth = 12;
  for (const s of [-1, 1]) { x.save(); x.translate(s * ex, by); x.rotate(s * bAng * (emo === 'smug' && s < 0 ? -1 : 1)); x.beginPath(); x.moveTo(-28, 0); x.lineTo(28, 0); x.stroke(); x.restore(); }
  // cheeks
  x.fillStyle = 'rgba(255,90,110,.28)'; ellipse(x, -95, 45, 24, 14); x.fill(); ellipse(x, 95, 45, 24, 14); x.fill();
  if (L.mustache) { x.fillStyle = L.hair || INK; x.beginPath(); x.ellipse(-26, 58, 30, 13, .2, 0, Math.PI * 2); x.ellipse(26, 58, 30, 13, -.2, 0, Math.PI * 2); x.fill(); }
  // mouth
  const my = 80; x.lineWidth = 9; x.strokeStyle = INK;
  const open = emo === 'laugh' ? .75 + .25 * Math.abs(Math.sin(t * 19)) : emo === 'shock' ? .9 : mouth;
  if (emo === 'laugh' || emo === 'grin' || (open > .12 && emo !== 'sad')) {
    const w = emo === 'laugh' || emo === 'grin' ? 62 : 42, h = 10 + 52 * open;
    x.fillStyle = '#7a1d3a'; x.beginPath();
    if (emo === 'shock') x.ellipse(0, my + 10, 26, 36, 0, 0, Math.PI * 2);
    else { x.moveTo(-w, my - 6); x.quadraticCurveTo(0, my - 4 + (emo === 'laugh' || emo === 'grin' ? 0 : -h * .2), w, my - 6); x.quadraticCurveTo(w * .7, my + h, 0, my + h); x.quadraticCurveTo(-w * .7, my + h, -w, my - 6); }
    x.fill(); x.stroke();
    if (emo !== 'shock') { x.fillStyle = '#fff'; x.beginPath(); x.rect(-w * .6, my - 4, w * 1.2, Math.min(14, h * .3)); x.fill(); }
    if (h > 30 && emo !== 'shock') { x.fillStyle = '#ff6f8a'; ellipse(x, 0, my + h * .72, w * .35, h * .2); x.fill(); }
  } else if (emo === 'sad' || emo === 'nervous') {
    x.beginPath(); if (emo === 'nervous') { x.moveTo(-34, my + 8); for (let i = 1; i <= 6; i++) x.lineTo(-34 + i * 11.3, my + 8 + (i % 2 ? -8 : 0)); } else x.arc(0, my + 34, 34, Math.PI * 1.2, Math.PI * 1.8); x.stroke();
  } else if (emo === 'smug') { x.beginPath(); x.moveTo(-34, my + 4); x.quadraticCurveTo(10, my + 18, 40, my - 10); x.stroke(); }
  else if (emo === 'think') { x.beginPath(); x.moveTo(-24, my + 6); x.lineTo(24, my + 2); x.stroke(); }
  else { x.beginPath(); x.arc(0, my - 18, 38, Math.PI * .2, Math.PI * .8); x.stroke(); }
}

// ---------------------------------------------------------------- timeline
let beats, caps, env, dur, words;
function beatAt(t) { let i = 0; while (i + 1 < beats.length && t >= beats[i + 1].t0) i++; return i; }
function wordTime(bi, needle, fallback) {
  if (typeof needle === 'number') return beats[bi].t0 + (beats[bi].t1 - beats[bi].t0) * needle;
  const n = needle.toLowerCase();
  const w = words.find(w => w.t0 >= beats[bi].t0 - .01 && w.t0 < beats[bi].t1 && w.w.toLowerCase().replace(/[^\w$%]/g, '').startsWith(n));
  return w ? w.t0 : fallback;
}
function camFor(bi, t) {
  const b = DATA.story.beats[bi], T0 = beats[bi].t0, T1 = beats[bi].t1;
  let shot = b.shot || 'wide';
  if (b.cuts) for (const [when, s] of b.cuts) if (t >= wordTime(bi, when, 1e9)) shot = s;
  const castX = id => { const c = (b.cast || []).find(c => c.id === id); return c ? c.x : 0; };
  let [kind, who] = shot.split(':');
  const fx = who ? castX(who) : (b.focus ?? 0);
  const p = ease((t - T0) / Math.max(1, T1 - T0));
  const P = LAND ? {
    // 16:9: whole bodies stay in frame in wide/mid; close = waist up
    wide: [[fx * .3, 2.1, 9.4], [fx * .3, 1.95, 8.5], [fx * .3, 1.6, 0]],
    mid: [[fx, 1.9, 6.5], [fx, 1.8, 5.9], [fx, 1.5, 0]],
    close: [[fx, 2.3, 5.4], [fx, 2.25, 4.8], [fx, 2.0, 0]],
    low: [[fx, 0.8, 7.0], [fx, 0.9, 6.4], [fx, 1.9, 0]],
    high: [[fx, 6.5, 9.5], [fx, 6.0, 8.6], [fx, 1.2, 0]],
  }[kind] : {
    wide: [[fx * .3, 2.3, 9.6], [fx * .3, 2.1, 8.6], [fx * .3, 1.75, 0]],
    mid: [[fx, 2.2, 6.6], [fx, 2.1, 5.9], [fx, 1.9, 0]],
    close: [[fx, 2.3, 5.0], [fx, 2.25, 4.4], [fx, 1.85, 0]],
    low: [[fx, 0.9, 6.0], [fx, 1.0, 5.4], [fx, 2.0, 0]],
    high: [[fx, 6.5, 8.5], [fx, 6.0, 7.6], [fx, 1.2, 0]],
  }[kind] || null;
  const [a, z, look] = P;
  const sway = Math.sin(t * .7) * .12;
  camera.position.set(a[0] + (z[0] - a[0]) * p + sway, a[1] + (z[1] - a[1]) * p, a[2] + (z[2] - a[2]) * p);
  let shake = 0; if (b.fx === 'shake') shake = Math.max(0, 1 - (t - T0) / .6) * .12;
  camera.position.x += Math.sin(t * 70) * shake; camera.position.y += Math.cos(t * 63) * shake;
  camera.lookAt(look[0] + sway * .5, look[1], look[2]);
}

// ---------------------------------------------------------------- overlay
function capText(ctx, text, x, y, size, fill, stroke, scale = 1, rot = 0) {
  ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(scale, scale);
  ctx.font = `${size}px Lucky`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  let f = size; while (ctx.measureText(text).width > W * .85 && f > 40) { f -= 4; ctx.font = `${f}px Lucky`; }
  ctx.lineJoin = 'round'; ctx.lineWidth = f * .26; ctx.strokeStyle = stroke; ctx.strokeText(text, 0, 8);
  ctx.fillStyle = 'rgba(0,0,0,.0)'; ctx.lineWidth = f * .2; ctx.strokeStyle = stroke; ctx.strokeText(text, 0, 0);
  ctx.fillStyle = fill; ctx.fillText(text, 0, 0); ctx.restore();
}
function overlay(t) {
  const c = octx, bi = beatAt(t), b = DATA.story.beats[bi], T0 = beats[bi].t0;
  // vignette
  const g = c.createRadialGradient(W / 2, H * .45, H * .3, W / 2, H * .5, H * .75); g.addColorStop(0, 'rgba(20,10,40,0)'); g.addColorStop(1, 'rgba(20,10,40,.45)');
  c.fillStyle = g; c.fillRect(0, 0, W, H);
  // brand chip (top-left, below the Shorts top bar)
  c.save(); c.translate(LAND ? 40 : 54, LAND ? 34 : 168); c.rotate(-.03); if (LAND) c.scale(.8, .8);
  c.font = '40px Lucky'; const bw = c.measureText('WAIT, THAT HAPPENED?').width + 56;
  c.fillStyle = INK; rr(c, 6, 8, bw, 74, 37); c.fill(); c.fillStyle = PAL.lemon; rr(c, 0, 0, bw, 74, 37); c.fill(); c.lineWidth = 6; c.strokeStyle = INK; c.stroke();
  c.fillStyle = INK; c.textBaseline = 'middle'; c.fillText('WAIT, THAT HAPPENED?', 28, 41); c.restore();
  // fx bubbles near characters ("HA!", "?!", sweat stars)
  for (const cm of (b.cast || [])) {
    const ch = chars[cm.id]; if (!ch || !ch.mesh.visible) continue;
    const pose = poseOf(bi, cm, t);
    const v = new THREE.Vector3(); ch.mesh.getWorldPosition(v); v.y += 2.75 * (ch.look.scale || 1); v.project(camera);
    const sx = (v.x * .5 + .5) * W, sy = (-v.y * .5 + .5) * H;
    if (pose === 'laugh') for (let i = 0; i < 3; i++) {
      const ph = ((t * 1.6 + i / 3) % 1); capText(c, i % 2 ? 'HA!' : 'HAHA', sx + (i - 1) * 150 + Math.sin(ph * 6) * 20, sy - 40 - ph * 160, 64, PAL.lemon, INK, .6 + ph * .5, (i - 1) * .2);
    }
    if (pose === 'shock') capText(c, '?!', sx + 150, sy - 40, 120, PAL.berry, INK, backOut((t - T0) * 4), .2);
  }
  // card (big number / word)
  if (b.card) {
    const ct = wordTime(bi, b.card.at ?? 0, T0) + .05, p = backOut((t - ct) * 3.2);
    if (t >= ct) {
      c.save(); c.translate(W / 2, LAND ? 215 : 470); c.rotate(b.card.rot ?? -.035); c.scale(p, p); if (LAND) c.scale(.85, .85);
      c.font = '150px Lucky'; let f = 150; while (c.measureText(b.card.big).width > 860 && f > 60) { f -= 6; c.font = `${f}px Lucky`; }
      const tw = Math.max(c.measureText(b.card.big).width, 360) + 90, th = f + (b.card.sub ? 120 : 60);
      c.fillStyle = INK; rr(c, -tw / 2 + 12, -th / 2 + 14, tw, th, 34); c.fill();
      c.fillStyle = b.card.color ? PAL[b.card.color] || b.card.color : PAL.paper; rr(c, -tw / 2, -th / 2, tw, th, 34); c.fill(); c.lineWidth = 8; c.strokeStyle = INK; c.stroke();
      c.fillStyle = INK; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(b.card.big, 0, b.card.sub ? -th / 2 + f * .62 + 22 : 8);
      if (b.card.sub) { c.font = '50px Fred'; let s = 50; while (c.measureText(b.card.sub).width > tw - 60) { s -= 2; c.font = `${s}px Fred`; } c.fillStyle = PAL.grape; c.fillText(b.card.sub, 0, th / 2 - 52); }
      if (b.card.stamp) { c.save(); c.translate(tw / 2 - 40, -th / 2 + 10); c.rotate(.25); capText(c, b.card.stamp, 0, 0, 58, PAL.berry, INK); c.restore(); }
      c.restore();
    }
  }
  // escalation counter
  if (b.level) {
    const p = backOut((t - T0) * 4);
    c.save(); c.translate(W - (LAND ? 120 : 150), LAND ? 130 : 300); c.scale(p, p); c.rotate(.08); if (LAND) c.scale(.8, .8);
    c.fillStyle = INK; ellipse(c, 6, 8, 82, 82); c.fill(); c.fillStyle = PAL.berry; ellipse(c, 0, 0, 82, 82); c.fill(); c.lineWidth = 7; c.strokeStyle = INK; c.stroke();
    c.fillStyle = '#fff'; c.font = '44px Lucky'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('LVL', 0, -22); c.font = '64px Lucky'; c.fillText(String(b.level), 0, 28);
    c.restore();
  }
  // captions (1-2 words)
  const cap = caps.find(k => t >= k.t0 && t < k.t1);
  if (cap) {
    const p = backOut((t - cap.t0) * 7);
    capText(c, cap.text, W / 2, LAND ? H - 150 : 1400, LAND ? 104 : 122, cap.hl ? PAL.lemon : '#ffffff', INK, .6 + .4 * p, 0);
  }
  // transition wipe around each beat start
  for (let i = 1; i < beats.length; i++) {
    const d = t - beats[i].t0; if (d < -.16 || d > .16) continue;
    const p = (d + .16) / .32, cols = [PAL.grape, PAL.lemon, PAL.mint];
    cols.forEach((col, j) => {
      const q = clamp(p * 1.25 - j * .08); const x = -W * 1.6 + q * W * 3.4;
      c.save(); c.translate(x, 0); c.rotate(-.18); c.fillStyle = col; c.fillRect(-W * .6, -400, W * 1.0, H + 800); c.restore();
    });
  }
}
function poseOf(bi, cm, t) { return poseInfo(bi, cm, t).pose; }
function poseInfo(bi, cm, t) {
  let pose = cm.pose || 'idle', prev = pose, ts = beats[bi].t0;
  if (cm.then) for (let i = 0; i < cm.then.length; i += 2) { const w = wordTime(bi, cm.then[i + 1], 1e9); if (t >= w) { prev = pose; pose = cm.then[i]; ts = w; } }
  if (ts === beats[bi].t0) { prev = 'idle'; }   // new beat: pop in from idle
  return { pose, prev, bk: (t - ts) / .32 };
}
// position of a cast member: x, plus optional walks  move: [[word, x], ...]
function castPos(bi, cm, t) {
  let x = cm.x, walking = false, dir = 0;
  if (cm.enter) { const e = clamp((t - beats[bi].t0) / .7); x = cm.x + (1 - easeOut(e)) * cm.enter * 6; if (e < 1) { walking = true; dir = -Math.sign(cm.enter); } }
  if (cm.move) for (const [w, nx] of cm.move) {
    const t0 = wordTime(bi, w, 1e9), d = Math.max(.5, Math.abs(nx - x) * .35);
    if (t < t0) break;
    const e = clamp((t - t0) / d);
    if (e < 1) { walking = true; dir = Math.sign(nx - x); x = x + (nx - x) * ease(e); break; }
    x = nx;
  }
  return { x, walking, dir };
}

// ---------------------------------------------------------------- frame
function renderFrame(t) {
  const bi = beatAt(t), b = DATA.story.beats[bi];
  for (const [k, s] of Object.entries(sets)) s.visible = k === (b.setKey);
  scene.background = sets[b.setKey].userData.bg;
  const fr = Math.min(env.length - 1, Math.floor(t * FPS));
  for (const ch of Object.values(chars)) { ch.mesh.visible = ch.shadow.visible = false; }
  for (const cm of (b.cast || [])) {
    const ch = chars[cm.id]; if (!ch) continue;
    const pi = poseInfo(bi, cm, t), pose = pi.pose;
    const speaking = cm.speak || (pose === 'talk' || pose === 'pitch');
    const mouth = speaking ? env[fr] : 0;
    const cp = castPos(bi, cm, t), x = cp.x;
    ch.mesh.position.set(x, 0, cm.z ?? 0.6); ch.shadow.position.set(x, 0.02, (cm.z ?? 0.6) + .05);
    ch.mesh.quaternion.copy(camera.quaternion); ch.mesh.rotation.x = 0; ch.mesh.rotation.z = 0;
    ch.mesh.visible = ch.shadow.visible = true;
    const facing = cp.walking && cp.dir ? cp.dir : (cm.face ?? (x > 0 ? -1 : 1));
    ch.draw(pose, t, mouth, facing, { prev: pi.prev, bk: pi.bk, walking: cp.walking, walk: t * 11 });
  }
  camFor(bi, t);
  for (const cm of (b.cast || [])) { const ch = chars[cm.id]; if (ch) { ch.mesh.lookAt(camera.position.x, ch.mesh.position.y + 1.2, camera.position.z); } }
  renderer.render(scene, camera);
  octx.drawImage(renderer.domElement, 0, 0, W, H);
  overlay(t);
}

async function init() {
  DATA = await (await fetch('data.json')).json();
  ({ beats, captions: caps, env, duration: dur, words } = DATA.timing);
  await document.fonts.load('100px Lucky'); await document.fonts.load('700 50px Fred');
  if (DATA.story.format === 'landscape') { LAND = true; W = 1920; H = 1080; }
  out = document.getElementById('out'); out.width = W; out.height = H; octx = out.getContext('2d');
  renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
  renderer.setSize(W, H, false); renderer.setPixelRatio(1); renderer.outputColorSpace = THREE.SRGBColorSpace;
  scene = new THREE.Scene(); camera = new THREE.PerspectiveCamera(LAND ? 30 : 42, W / H, 0.1, 100);
  scene.add(new THREE.HemisphereLight(0xffffff, 0x8a7bb0, 1.6));
  const sun = new THREE.DirectionalLight(0xffffff, 1.6); sun.position.set(4, 8, 6); scene.add(sun);
  // sets: one instance per distinct (type, options)
  DATA.story.beats.forEach(b => {
    const key = JSON.stringify(b.set); b.setKey = key;
    if (!sets[key]) { const s = BUILDERS[b.set.type](b.set); sets[key] = s; scene.add(s); }
  });
  for (const [id, look] of Object.entries(DATA.story.cast)) { const c = new Toon(id, look); chars[id] = c; scene.add(c.mesh); scene.add(c.shadow); }
  window.DURATION = dur; window.READY = true;
}
window.renderFrame = renderFrame;
window.WTH = { Toon, PAL, INK, POSES };
window.grab = (q = .92) => out.toDataURL('image/jpeg', q);
if (!window.BRAND_ONLY) init().catch(e => { window.ERR = String(e.stack || e); });
