// Location library. Each builder returns {group, light, sky, fogSpec, grade, marks, center}.
// Local coordinates: characters usually stand around z = 0, the camera looks from +z toward -z (yaw 0).
import * as THREE from 'three';
import * as K from './kit.js';
import { rnd } from './tex.js';
import { OBJ as _OBJ } from './objects.js';
const TRACTOR_OBJ = { OBJ: _OBJ };
const { M, box, tbox, cyl, sph, plane, label } = K;

const DAY = { sun: '#fff0d8', sunI: 3.4, sky: '#cfe8ff', ground: '#8a7a62', hemiI: .95, dirArr: [-.7, .62, .38], toon: 1.12 };
const GOLDEN = { sun: '#ffc98a', sunI: 3.4, sky: '#ffd9b8', ground: '#7a5a48', hemiI: .9, dirArr: [-.7, .42, .5], toon: 1.1 };
const NIGHT = { sun: '#8fa8ff', sunI: .55, sky: '#3a4a8a', ground: '#1a1428', hemiI: .7, dirArr: [.3, .8, .4], toon: .85 };
const SKY_DAY = { top: '#3f8fe0', mid: '#a9d6f5', bottom: '#d8ecf7', sunGlow: '#fff4d8', glow: .7, clouds: 12 };
const SKY_GOLD = { top: '#4a78c8', mid: '#ffc89a', bottom: '#ffe2c0', sunGlow: '#ffb070', glow: 1.1, clouds: 9, cloudTint: '#ffe3d0' };
const SKY_NIGHT = { top: '#060818', mid: '#1c2350', bottom: '#2a2550', sunGlow: '#6070c0', glow: .15, clouds: 4, cloudTint: '#55608a', stars: true };
const GRADE_DAY = { exposure: 1.0, sat: 1.15, contrast: 1.06, split: .10, shadowTint: '#3a5a7a', highTint: '#ffe0b0', vig: .3, bloom: .3 };
const GRADE_GOLD = { exposure: 1.0, sat: 1.18, contrast: 1.08, split: .16, shadowTint: '#3a4a7a', highTint: '#ffcf90', vig: .36, bloom: .45 };
const GRADE_NIGHT = { exposure: 1.25, sat: 1.1, contrast: 1.1, split: .2, shadowTint: '#2a3a8a', highTint: '#ffd090', vig: .45, bloom: .9, bloomThr: .7 };
const preset = o => o.night ? [NIGHT, SKY_NIGHT, GRADE_NIGHT] : o.golden ? [GOLDEN, SKY_GOLD, GRADE_GOLD] : [DAY, SKY_DAY, GRADE_DAY];

// ---------------------------------------------------------------- shared pieces
function ground(g, size, tex, x = 0, z = 0) { return K.tbox(g, size[0], .2, size[1], M('#fff', { tex, rep: [1, 1], bump: .6 }), x, -.2, z, { tile: 3, cast: false }); }
function streetBase(g, o, x0 = -70, x1 = 70) {
  const len = x1 - x0, cx = (x0 + x1) / 2;
  tbox(g, len, .2, 8, M('#fff', { tex: ['asphalt', '#4a494e'], bump: .4 }), cx, -.2, 5.5, { tile: 4, cast: false });     // road z 1.5..9.5
  tbox(g, len, .2, 6, M('#fff', { tex: ['slabs', o.walk || '#bfb3a2'], bump: .5 }), cx, -.05, -1.5, { tile: 1.6, cast: false }); // sidewalk z -4.5..1.5
  tbox(g, len, .2, 9, M('#fff', { tex: ['slabs', o.walk || '#c9c2b6'], bump: .5 }), cx, -.05, 14, { tile: 2.4, cast: false });
  box(g, len, .17, .22, M('#d6d1c6', { rough: .8 }), cx, -.02, 1.45, { cast: false }); box(g, len, .17, .22, M('#d6d1c6', { rough: .8 }), cx, -.02, 9.55, { cast: false });
  const lm = M('#f3efe2', { rough: .6 });
  for (let x = x0; x < x1; x += 4) box(g, 2.2, .01, .14, lm, x, 0, 5.5, { cast: false });
  for (let i = 0; i < 8; i++) box(g, .5, .012, 3.4, lm, -6 + i * .9, 0, 5.5, { cast: false });   // crosswalk at x≈-3
  tbox(g, 400, .2, 400, M('#fff', { tex: ['grass', '#6a9a48'] }), 0, -.35, 0, { tile: 6, cast: false });
}
function backdropHills(g, z = -80, col = '#7aa86a') {   // distant rolling hills + tree line for depth
  const r = rnd(9);
  for (let i = 0; i < 9; i++) { const s = 30 + r() * 30; const m = K.sph(g, 1, M(col, { rough: 1 }), -120 + i * 30 + r() * 10, -s * .55, z - r() * 30, { cast: false, recv: false }); m.scale.set(s * 1.6, s, s); }
}

// ---------------------------------------------------------------- town main street
function town(o) {
  const g = new THREE.Group(), [light, sky, grade] = preset(o), r = rnd(o.seed || 4), night = !!o.night;
  streetBase(g, o);
  // hero shop (the story's storefront) centered at x = 0, front at z = -4.5
  const hero = o.hero || {};
  K.building(g, 0, -4.5 - 5, { w: 11, floors: 2, fh: 3.6, d: 10, wall: hero.wall || 'plaster', col: hero.col || '#2f3b63', trim: hero.trim || '#ffd23f', night, seed: 41,
    shop: { sign: o.sign || 'VIDEO RENTAL', signBg: hero.signBg || '#1b2a5c', signCol: hero.signCol || '#ffd23f', col: '#14193a', window: o.window, windowBg: o.windowBg, lit: o.closed ? 0 : (night ? 1.6 : .55), signLit: o.closed ? 0 : night ? 2.2 : .25, w: 9.5 } });
  if (o.closed) { for (let i = 0; i < 4; i++) box(g, 2.1, .22, .06, M('#9a7a52', { tex: ['wood', '#9a7a52', 61 + i, 2] }), -1 - (i % 2) * .6, .7 + i * .45, -4.35, { rz: (i % 2 ? .25 : -.2), cast: false }); }
  // neighbours left and right
  const looks = [
    { wall: 'brick', col: '#b5523b', roof: 'gable', roofCol: '#7a3a2a', shutters: '#2f5d4a' }, { wall: 'plaster', col: '#f1d7a8', trim: '#fff7e8', balcony: true },
    { wall: 'brick', col: '#9b4a3a', trim: '#efe6d6' }, { wall: 'plaster', col: '#cfe3e0', roof: 'gable', roofCol: '#3e4a5a' },
    { wall: 'plaster', col: '#f2b8a0', trim: '#fff' }, { wall: 'brick', col: '#c06a4a', shutters: '#3a4a6a', roof: 'gable', roofCol: '#5a3328' },
  ];
  const shops = o.shops || [['DINER', '#c8352b'], ['BOOKS', '#2f5d4a'], ['BAKERY', '#c97a2b'], ['HARDWARE', '#3a4a6a'], ['FLOWERS', '#b8487a'], ['BARBER', '#3b3b3b']];
  let x = -5.5 - .2;
  for (let i = 0; i < 6; i++) { const w = 7 + r() * 3, l = looks[(i + (o.seed || 0)) % looks.length], s = shops[i % shops.length];
    K.building(g, x - w / 2, -4.5 - 5, { w, floors: 2 + Math.floor(r() * 2), d: 10, ...l, night, seed: 50 + i, shop: i % 2 === 0 ? { sign: s[0], signBg: s[1], signCol: '#fff8e8', col: '#2b2b2b', awning: [s[1], '#f3ead8'], w: w * .75 } : null }); x -= w + .15; }
  x = 5.5 + .2;
  for (let i = 0; i < 6; i++) { const w = 7 + r() * 3, l = looks[(i + 3) % looks.length], s = shops[(i + 3) % shops.length];
    K.building(g, x + w / 2, -4.5 - 5, { w, floors: 2 + Math.floor(r() * 2), d: 10, ...l, night, seed: 70 + i, shop: i % 2 === 1 ? { sign: s[0], signBg: s[1], signCol: '#fff8e8', col: '#2b2b2b', awning: [s[1], '#f3ead8'], w: w * .75 } : null }); x += w + .15; }
  // across the street
  x = -40; for (let i = 0; i < 10; i++) { const w = 7 + r() * 2.5, l = looks[(i + 1) % looks.length]; K.building(g, x + w / 2, 18 + 5, { w, floors: 2 + Math.floor(r() * 2), d: 10, ...l, night, seed: 90 + i, ry: Math.PI }); x += w + .2; }
  // street furniture
  for (const lx of [-16, -6.5, 7, 17, 28, -27]) K.lampPost(g, lx, .9, { on: night, ry: Math.PI });
  for (const tx of [-11.5, 12.5, 23, -21.5]) { K.tree(g, tx, .3, { s: .95, seed: tx * 3 }); cyl(g, .7, .06, M('#5a4a3a', { rough: 1 }), tx, -.03, .3, { cast: false }); }
  K.bench(g, 4.2, -.4, 0); K.bin(g, 6.2, .6); K.hydrant(g, -4.6, .9); K.trafficLight(g, -7.8, 1.1, 0, o.light || 'red'); K.planter(g, -2.8, -3.8); K.planter(g, 2.9, -3.8, 1.0);
  for (const bx of [-9.2, 9.6]) K.bollard(g, bx, 1.1);
  K.cafeSet(g, -13.5, -2.6, '#c8352b'); K.cafeSet(g, -16.6, -2.4, '#f3ead8'); K.newsBox(g, 8.4, -.2); K.newsBox(g, 8.9, -.2, '#c8352b');
  K.barrel(g, 11.0, -3.8); K.crate(g, 11.8, -3.9, .6, .3); K.crate(g, 11.7, -3.9, .5, .1, .6); K.pottedPlant(g, -5.3, -3.9, 1.3); K.pottedPlant(g, 5.3, -3.9, 1.3);
  if (!night) K.grassTufts(g, -40, 40, -4.3, -4.05, 160, '#6a9a48', 5);
  // parked cars along the far curb
  const cols = ['#d8452f', '#2f6fd8', '#f0c23a', '#e9e6df', '#3a8a5a', '#8a3ad8'];
  [-24, -14, 14, 25, 33].forEach((cx, i) => K.car(g, cx, 8.3, { col: cols[i % cols.length], ry: Math.PI }));
  backdropHills(g, -110, night ? '#1c2440' : '#7fae74');
  return { group: g, light, sky, grade, fogSpec: night ? ['#1c2350', 30, 140] : ['#cfe3f0', 40, 260], marks: { door: [0, -3.6], curb: [0, 1.2], bench: [4.2, 0], road: [0, 5.5], corner: [-7.5, 0.5] }, center: [0, 0] };
}

// ---------------------------------------------------------------- video store interior
function videostore(o) {
  const g = new THREE.Group(), r = rnd(5), night = !!o.night;
  const light = { ...(night ? NIGHT : DAY), dirArr: [.25, .9, .55], sunI: night ? .4 : 2.2, hemiI: 1.1, sky: '#fff3e0', ground: '#6a5aa0', toon: 1.12 };
  tbox(g, 22, .2, 16, M('#fff', { tex: ['carpet', o.carpet || '#3d3478'] }), 0, -.2, -2, { tile: 2, cast: false });
  tbox(g, 22, 4.6, .3, M('#fff', { tex: ['panel', o.wall || '#4a3c8c'] }), 0, 0, -8, { tile: 2 });
  for (const s of [-1, 1]) tbox(g, .3, 4.6, 16, M('#fff', { tex: ['panel', o.wall || '#4a3c8c'] }), s * 11, 0, -2, { tile: 2 });
  box(g, 22, .45, .35, M(o.trimCol || '#ffd23f', { rough: .4 }), 0, 4.15, -7.8, { cast: false });
  // back wall shelves + free-standing aisles
  for (let i = 0; i < 4; i++) K.shelfUnit(g, -7.5 + i * 5, -7.5, { w: 4.6, h: 2.7, seed: 10 + i });
  for (const ax of [-6.5, 6.5]) for (const s of [-1, 1]) K.shelfUnit(g, ax, -3.2 + s * .28, { w: 3.6, h: 1.9, seed: 20 + ax + s, ry: s > 0 ? 0 : Math.PI });
  K.counter(g, 3.6, -1.2, { w: 3.0, col: o.counterCol || '#c8352b', register: true });
  // posters + sign + category labels
  K.poster(g, o.poster || ['NEW', 'RELEASES'], -3, 3.6, -7.82, 1.6, 1.1, { bg: '#ff4f7b' });
  K.poster(g, o.poster2 || ['LATE', 'FEES'], 3.0, 3.6, -7.82, 1.6, 1.1, { bg: '#2fd6a3', color: '#1d1433' });
  for (const [i, t] of ['ACTION', 'COMEDY', 'DRAMA', 'FAMILY'].entries()) label(g, t, 2.2, .4, -7.5 + i * 5, 2.95, -7.25, { bg: '#1d1433', color: '#ffd23f', font: 'Lucky' });
  if (o.sign) label(g, o.sign, 6, .9, 0, 5.0, -7.82, { color: '#ffd23f', font: 'Lucky', lit: 1.5 });
  // hanging light panels
  for (let i = -1; i <= 1; i++) for (const lz of [-5, -1]) { box(g, 2.4, .08, .5, M('#fff6e0', { emissive: '#fff1d0', ei: 2.2 }), i * 6, 4.4, lz, { cast: false }); }
  for (const lx of [-6, 6]) { const l = new THREE.PointLight('#ffe8c0', 14, 14, 1.6); l.position.set(lx, 4, -2); g.add(l); }
  // front window wall (bright street outside)
  K.windowLight(g, 0, 2.0, 5.9, 18, 3.6, Math.PI, night ? '#202850' : '#fff8e8');
  K.pottedPlant(g, -9.6, -6.8, 1.3); K.boxStack(g, 8.6, -6.2, { n: 4 }); K.rug(g, 0, 1, 4, 2.4, '#c8352b');
  for (let i = 0; i < 6; i++) K.crate(g, -9.5 + (i % 2) * .4, 1 + Math.floor(i / 2) * 0, .5, r(), Math.floor(i / 2) * .5);
  return { group: g, light, sky: { ...SKY_DAY, clouds: 0 }, grade: { ...GRADE_DAY, exposure: 1.05, split: .14, highTint: '#ffd8a8', vig: .38 }, marks: { counter: [3.6, -.2], aisle: [-6.5, -1.5], shelf: [-1, -6.2] }, center: [0, 0] };
}

// ---------------------------------------------------------------- startup office (cluttered, small, sunny)
function startup(o) {
  const g = new THREE.Group(), r = rnd(6);
  const light = { ...DAY, dirArr: [-.6, .55, .55], sunI: 3.0, hemiI: .95, sky: '#ffe9d0', ground: '#8a6a50' };
  tbox(g, 18, .2, 14, M('#fff', { tex: ['wood', '#b8875a', 33, 8], bump: .5 }), 0, -.2, -1, { tile: 3, cast: false });
  tbox(g, 18, 4.2, .3, M('#fff', { tex: ['brick', '#c98a6a', '#e8dccb', 3], bump: .8 }), 0, 0, -7, { tile: 3 });
  tbox(g, .3, 4.2, 14, M('#fff', { tex: ['plaster', '#f0e2c8'] }), -9, 0, -1, { tile: 3 });
  // big factory window in back wall (with light through it)
  for (let i = 0; i < 3; i++) { box(g, 2.2, 2.4, .1, K.GLASS(), -5 + i * 2.6, 1.2, -6.84, { cast: false }); box(g, 2.4, .12, .2, M('#3a3a3a', { metal: .5 }), -5 + i * 2.6, 3.6, -6.8); }
  K.desk(g, -2.5, -2.4, { w: 2.0, laptop: true, papers: true, mug: '#ff4f7b' }); K.desk(g, 1.6, -2.6, { w: 1.8, monitor: true, papers: true, lamp: true }); K.chair(g, -4.2, -3.4, 2.2, '#e0503a'); K.chair(g, 3.2, -3.6, -2.4);
  // stacks of red envelopes and DVD boxes everywhere
  for (let i = 0; i < 14; i++) K.envelope(g, -3.3 + r() * 1.4, .79 + i * .012, -2.5 + r() * .3, r() * .6, '#d63a3a');
  for (let i = 0; i < 4; i++) box(g, .7, .3 + i * .05, .5, M('#c8a06a', { rough: .85 }), 5.5 + (i % 2) * .8, Math.floor(i / 2) * .4, -5.4);
  for (let i = 0; i < 4; i++) { box(g, .6, .4, .45, M('#d63a3a', { rough: .8 }), 6.4, i * .4, -3.2); }
  K.shelfUnit(g, -6.5, -6.4, { w: 2.4, h: 2.2, items: ['#d63a3a', '#f3ead8', '#1d1433', '#d63a3a'], thin: true, col: '#6b4a32' });
  K.pottedPlant(g, 4.2, -6.2, 1.1);
  box(g, 2.6, 1.6, .05, M('#f8f8f4', { rough: .3 }), 1.5, 1.4, -6.82, { cast: false });   // whiteboard
  if (o.board) label(g, o.board, 2.4, 1.4, 1.5, 2.2, -6.78, { color: '#2f5dd8', font: 'Fred', weight: 700 });
  if (o.sign) K.poster(g, o.sign, -1.8, 3.3, -6.82, 2.2, .9, { bg: '#f3ead8', color: '#d63a3a' });
  const l = new THREE.PointLight('#ffd9a0', 6, 10, 1.8); l.position.set(0, 3.4, -1); g.add(l);
  cyl(g, .02, 1.0, M('#222'), 0, 3.2, -1.5); K.mesh(g, new THREE.ConeGeometry(.35, .3, 20, 1, true), M('#ffd23f', { side: THREE.DoubleSide, emissive: '#ffcc55', ei: .4 }), 0, 3.25, -1.5);
  return { group: g, light, sky: { ...SKY_DAY, clouds: 0 }, grade: { ...GRADE_GOLD, exposure: 1.02 }, marks: { desk: [-2.4, -1.2], desk2: [1.6, -1.4], boxes: [6, -2.4] }, center: [0, 0] };
}

// ---------------------------------------------------------------- boardroom high up in a glass tower
function boardroom(o) {
  const g = new THREE.Group(), r = rnd(8), [light0, sky0, grade0] = preset({ golden: o.golden ?? true });
  const light = { ...light0, dirArr: [-.5, .35, -.8], sunI: 3.6, hemiI: .8, toon: 1.08 };
  tbox(g, 20, .2, 16, M('#fff', { tex: ['wood', '#6b4630', 34, 6], bump: .4, rough: .45 }), 0, -.2, -1, { tile: 3, cast: false });
  K.rug(g, 0, -2.6, 9, 4.4, '#3a3a5a');
  // floor-to-ceiling window wall behind (mullions only, sky + skyline visible)
  const steel = M('#2b3038', { metal: .7, rough: .35 });
  for (let i = -4; i <= 4; i++) box(g, .12, 4.2, .14, steel, i * 2.3, 0, -7.2);
  box(g, 20, .2, .3, steel, 0, 4.1, -7.2); box(g, 20, .4, .3, steel, 0, 0, -7.2);
  for (const s of [-1, 1]) tbox(g, .3, 4.4, 16, M('#fff', { tex: ['panel', '#e4dccd'] }), s * 10, 0, -1, { tile: 2 });
  // ceiling slab edge (gives interior feel without blocking the sun)
  box(g, 20, .3, 2, M('#efe9de'), 0, 4.3, -6.2, { cast: false });
  // skyline far below
  for (let i = 0; i < 26; i++) { const bx = -90 + i * 7 + r() * 3, h = 25 + r() * 60, bz = -40 - r() * 60; K.box(g, 5 + r() * 4, h, 5 + r() * 4, M(['#7d93ad', '#9aabc0', '#6b819c', '#b6c1cf'][i % 4], { rough: .4, metal: .3 }), bx, -70, bz, { cast: false }); }
  // long table + leather chairs
  box(g, 7.0, .1, 2.0, M('#2a1a12', { rough: .18, metal: .1, env: 1.2 }), 0, .74, -2.6, { r: .04 });
  for (const s of [-2.6, 2.6]) box(g, .3, .74, 1.4, M('#1a120c', { rough: .3 }), s, 0, -2.6);
  for (let i = 0; i < 4; i++) for (const s of [-1, 1]) K.chair(g, -2.4 + i * 1.6, -2.6 + s * 1.35, s > 0 ? Math.PI : 0, '#3a2a22');

  for (let i = 0; i < 3; i++) { cyl(g, .05, .22, M('#d8eef8', { rough: .05, metal: .2, transparent: true, opacity: .5 }), -1.8 + i * 1.8, .79, -2.2); box(g, .3, .01, .4, M('#f7f4ec'), -1.6 + i * 1.8, .8, -2.9, { cast: false }); }
  K.pottedPlant(g, 8.4, -6.2, 1.6); K.pottedPlant(g, -8.4, -6.2, 1.4);
  if (o.sign) label(g, o.sign, 3.2, .6, 6.5, 2.8, 6.7, { color: '#1d2b3a', font: 'Lucky', ry: Math.PI });
  if (o.screen) { box(g, 2.6, 1.5, .06, M('#111'), 9.8, 1.2, -2.6, { ry: -Math.PI / 2, cast: false }); label(g, o.screen, 2.4, 1.3, 9.75, 1.95, -2.6, { bg: '#16223a', color: '#ffd23f', font: 'Lucky', lit: 1.2, ry: -Math.PI / 2 }); }
  return { group: g, light, sky: { ...sky0, clouds: 14 }, grade: grade0, fogSpec: ['#ffd2a8', 60, 220], marks: { head: [-4.3, -2.6], table: [0, -1.2], window: [0, -6.2] }, center: [0, -1] };
}

// ---------------------------------------------------------------- corporate HQ plaza (exterior establishing)
function hq(o) {
  const g = new THREE.Group(), [light, sky, grade] = preset(o), r = rnd(12);
  tbox(g, 140, .2, 140, M('#fff', { tex: ['slabs', '#d8d2c6'] }), 0, -.2, 0, { tile: 3, cast: false });
  tbox(g, 140, .2, 10, M('#fff', { tex: ['asphalt', '#4a494e'] }), 0, -.15, 14, { tile: 4, cast: false });
  K.tower(g, 0, -16, { w: 18, d: 16, h: 70, sign: o.sign || 'HEADQUARTERS', signCol: '#1d2b3a' });
  K.tower(g, -34, -30, { w: 14, d: 14, h: 48, sky: '#8fc0e0', frame: '#5b6470' }); K.tower(g, 32, -34, { w: 16, d: 14, h: 58, sky: '#a8c8e8' });
  K.tower(g, -60, -50, { w: 14, d: 14, h: 80 }); K.tower(g, 58, -60, { w: 12, d: 12, h: 66 });
  // plaza: fountain, flags, planters, trees
  cyl(g, 3.2, .5, M('#cfc8bb', { tex: ['concrete', '#cfc8bb'] }), 0, 0, 2); cyl(g, 2.9, .05, M('#4aa0d0', { rough: .05, metal: .2, env: 1.5 }), 0, .42, 2, { cast: false });
  cyl(g, .25, 1.4, M('#cfc8bb'), 0, 0, 2); sph(g, .5, M('#cfe8f8', { rough: .1, transparent: true, opacity: .6 }), 0, 1.6, 2);
  for (let i = 0; i < 3; i++) { const fx = -5 + i * 5; cyl(g, .06, 9, M('#c9ccd2', { metal: .8, rough: .3 }), fx, 0, -4.5); box(g, 1.6, 1.0, .02, M(['#ff4f7b', '#ffd23f', '#2fd6a3'][i], { side: THREE.DoubleSide }), fx + .8, 7.8, -4.5, { rz: .02 }); }
  for (const tx of [-12, -7, 7, 12]) { K.tree(g, tx, 4.5, { s: 1.1 }); }
  for (const px of [-9.5, 9.5]) K.planter(g, px, 0, 2.4);
  [[-20, 13, '#1d1d1d'], [-8, 15.5, '#e9e6df'], [12, 13, '#2f6fd8'], [24, 15.5, '#1d1d1d']].forEach(([cx, cz, c], i) => K.car(g, cx, cz, { col: c, ry: i % 2 ? Math.PI : 0 }));
  backdropHills(g, -150, '#9ab8a0');
  return { group: g, light, sky, grade, fogSpec: ['#cfe3f0', 60, 320], marks: { entrance: [0, -6], fountain: [0, 2], street: [0, 13] }, center: [0, 0] };
}

// ---------------------------------------------------------------- cozy living room
function living(o) {
  const g = new THREE.Group(), night = o.night ?? true;
  const light = night ? { ...NIGHT, sunI: .35, hemiI: .6, sky: '#5060a0', toon: .95, dirArr: [.4, .7, .6] } : { ...DAY, sunI: 2.6, dirArr: [.6, .55, .5] };
  tbox(g, 16, .2, 12, M('#fff', { tex: ['wood', '#a8743f', 35, 6], bump: .5 }), 0, -.2, -1, { tile: 2.5, cast: false });
  tbox(g, 16, 3.6, .3, M('#fff', { tex: ['plaster', o.wall || '#d9e6dc'] }), 0, 0, -6, { tile: 3 });
  tbox(g, .3, 3.6, 12, M('#fff', { tex: ['plaster', o.wall || '#d9e6dc'] }), -8, 0, -1, { tile: 3 });
  box(g, 16, .15, .1, M('#fff'), 0, 0, -5.8, { cast: false });
  K.rug(g, 0, -1.6, 4.4, 3, '#b8484a');
  K.sofa(g, 0, -4.6, { w: 3.0, col: o.sofa || '#5b7c99' });
  if (o.tv !== false) K.tv(g, 0, 1.6, { screen: o.screen || ['NOW', 'STREAMING'], ry: Math.PI });   // tv: false = old-time room without TV
  box(g, 1.6, .4, .8, M('#7a5236', { tex: ['wood', '#7a5236', 36, 3] }), 0, 0, -2.6);       // coffee table
  // popcorn bowl
  cyl(g, .22, .14, M('#ff4f7b', { rough: .4 }), .3, .4, -2.6, { r2: .14 }); for (let i = 0; i < 9; i++) K.sph(g, .05, M('#fff4c8'), .3 + Math.cos(i) * .12, .56, -2.6 + Math.sin(i) * .12, { cast: false });
  // window with night city / day light
  box(g, 2.6, 1.8, .08, night ? M('#1a2350', { emissive: '#1a2350', ei: .4 }) : K.GLASS(), -4.6, 1.0, -5.82, { cast: false }); box(g, 2.8, .12, .2, M('#fff'), -4.6, .95, -5.75);
  if (night) for (let i = 0; i < 14; i++) box(g, .08, .1, .02, M('#ffd56b', { emissive: '#ffd56b', ei: 2 }), -5.7 + (i % 7) * .35, 1.2 + Math.floor(i / 7) * .5, -5.76, { cast: false });
  // floor lamp (warm) + shelf
  cyl(g, .02, 1.7, M('#2d3238', { metal: .6 }), 2.8, 0, -5.0); K.mesh(g, new THREE.CylinderGeometry(.22, .32, .4, 20, 1, true), M('#ffe9c0', { emissive: '#ffcf80', ei: 1.5, side: THREE.DoubleSide }), 2.8, 1.85, -5.0);
  const lamp = new THREE.PointLight('#ffc070', night ? 14 : 3, 9, 1.6); lamp.position.set(2.8, 1.8, -4.8); lamp.castShadow = false; g.add(lamp);
  const tvl = new THREE.PointLight('#7ab0ff', night ? 6 : 1, 6, 1.8); tvl.position.set(0, 1.3, 1.0); g.add(tvl);
  K.shelfUnit(g, -5.5, -5.6, { w: 2.2, h: 2.0, thin: true, col: '#7a5236' }); K.pottedPlant(g, 5.0, -5.2, 1.2);
  return { group: g, light, sky: night ? SKY_NIGHT : SKY_DAY, grade: night ? { ...GRADE_NIGHT, exposure: 1.3, bloom: .7 } : GRADE_DAY, marks: { sofa: [0, -4.2], tv: [0, 1.2] }, center: [0, -2.5], yaw: 0 };
}

// ---------------------------------------------------------------- above the clouds (plane flight)
function skyflight(o) {
  const g = new THREE.Group(), light = { ...GOLDEN, dirArr: [-.6, .35, .4], hemiI: 1.1, sky: '#ffe0c0', ground: '#c0b8c8' };
  // sea of clouds below: many soft flattened spheres
  const r = rnd(3), cm = M('#ffffff', { rough: 1, flat: false });
  for (let i = 0; i < 220; i++) { const x = -160 + r() * 320, z = -160 + r() * 260, s = 6 + r() * 14; const m = K.sph(g, 1, cm, x, -8 - r() * 4, z, { cast: false, seg: 12 }); m.scale.set(s * 1.6, s * .55, s); }
  return { group: g, light, sky: { ...SKY_GOLD, clouds: 16, glow: 1.4 }, grade: { ...GRADE_GOLD, bloom: .6 }, fogSpec: ['#ffd8b8', 80, 300], marks: { plane: [0, 0] }, center: [0, 0] };
}

export const LOCS = { town, videostore, startup, boardroom, hq, living, skyflight };

// vehicle factory for beat-level moving vehicles
export function VEH(v) {
  const g = new THREE.Group();
  if (v.type === 'van') K.van(g, 0, 0, v); else if (v.type === 'sports') K.sportscar(g, 0, 0, v); else if (v.type === 'tractor') { const { OBJ } = TRACTOR_OBJ; OBJ.tractor(g, 0, 0, { ...v, ry: 0, s: v.s || 1.3 }); } else if (v.type === 'bus') K.bus(g, 0, 0, v); else if (v.type === 'plane') K.plane3d(g, 0, v.y || 0, 0, v); else K.car(g, 0, 0, v);
  g.userData.wheels = g.children[0]?.userData?.wheels || []; return g;
}

// shared pieces for locs2.js (more locations)
export { DAY, GOLDEN, NIGHT, SKY_DAY, SKY_GOLD, SKY_NIGHT, GRADE_DAY, GRADE_GOLD, GRADE_NIGHT, preset, ground, streetBase, backdropHills };
