// More locations (2026-12-03). Same contract as locs.js: builder(spec, story) → {group, light, sky, grade, fogSpec, marks, center}.
import * as THREE from 'three';
import * as K from './kit.js';
import { rnd } from './tex.js';
import { OBJ } from './objects.js';
import { DAY, GOLDEN, NIGHT, SKY_DAY, SKY_GOLD, SKY_NIGHT, GRADE_DAY, GRADE_GOLD, GRADE_NIGHT, preset, backdropHills } from './locs.js';
const { M, box, tbox, cyl, sph, plane, label } = K;

// ---------------------------------------------------------------- neutral open lot (also used to preview objects)
function lot(o) {
  const g = new THREE.Group(), [light, sky, grade] = preset(o);
  tbox(g, 400, .2, 400, M('#fff', { tex: ['grass', '#6a9a48'] }), 0, -.35, 0, { tile: 6, cast: false });
  tbox(g, o.w || 80, .2, o.d || 60, M('#fff', { tex: ['slabs', '#cfc8bb'] }), 0, -.2, 0, { tile: 2.4, cast: false });
  if (o.hills !== false) backdropHills(g, -120, '#8ab090');
  return { group: g, light, sky, grade, fogSpec: ['#cfe3f0', 80, 320], marks: {}, center: [0, 0] };
}

// ---------------------------------------------------------------- helpers
const INDOOR = (o = {}) => ({ ...DAY, dirArr: [-.5, .8, .6], sunI: 2.4, hemiI: 1.1, sky: '#fff3e0', ground: '#8a7a6a', toon: 1.12, ...o });
const GRADE_IN = { ...GRADE_DAY, exposure: 1.05, split: .12, highTint: '#ffd8a8', vig: .36 };
const glow = (c, ei = 2) => M(c, { emissive: c, ei });
function room(g, o) {   // floor + back wall (z = -back) + side walls (x = ±w/2), open toward the camera
  const w = o.w || 20, back = o.back || 7, h = o.h || 4.4, depth = back + (o.front || 7);
  tbox(g, w, .2, depth, M('#fff', { tex: o.floor || ['tiles', '#e8e2d6'], bump: .4 }), 0, -.2, -back + depth / 2, { tile: o.floorTile || 2, cast: false });
  tbox(g, w, h, .3, M('#fff', { tex: o.wall || ['plaster', '#efe6d6'] }), 0, 0, -back, { tile: 3 });
  if (o.sides !== false) for (const sx of [-1, 1]) tbox(g, .3, h, depth, M('#fff', { tex: o.side || o.wall || ['plaster', '#efe6d6'] }), sx * w / 2, 0, -back + depth / 2, { tile: 3 });
  if (o.ceiling !== false) plane(g, w, depth, M(o.ceil || '#f4f0e8', { rough: .9 }), 0, h, -back + depth / 2, { rx: Math.PI / 2, cast: false });
  if (o.panels !== false) for (let i = -1; i <= 1; i++) box(g, 2.4, .08, .6, glow('#fff6e0', 2), i * w / 3.4, h - .1, -back / 2, { cast: false });
  const l = new THREE.PointLight(o.lamp || '#ffe8c8', o.lampI || 12, 16, 1.6); l.position.set(0, h - .4, -1); g.add(l);
}
function sign(g, text, w, h, x, y, z, o = {}) { return label(g, text, w, h, x, y, z, { bg: o.bg || '#1d1433', color: o.color || '#ffd23f', font: 'Lucky', lit: o.lit, ry: o.ry }); }
function crowd(g, x0, x1, z, y, n, seed = 3, rows = 1, dz = .8, dy = .5) {   // simple distant spectators: colored capsules
  const r = rnd(seed), cols = ['#ff4f7b', '#ffd23f', '#2fd6a3', '#3b6fd8', '#ff8a3d', '#f3ead8', '#6b4de6', '#c8352b'];
  for (let k = 0; k < rows; k++) for (let i = 0; i < n; i++) { const x = x0 + (x1 - x0) * (i + r() * .6) / n, c = cols[Math.floor(r() * cols.length)];
    cyl(g, .22, .55, M(c, { rough: .8 }), x, y + k * dy, z - k * dz, { cast: false }); sph(g, .16, M(['#f2c4a0', '#c98e64', '#7a4a2c', '#e9b48c'][Math.floor(r() * 4)], { rough: .8 }), x, y + k * dy + .72, z - k * dz, { cast: false }); }
}
const O = (name, g, x, z, o) => OBJ[name](g, x, z, o || {});

// ---------------------------------------------------------------- 1 airport gate (window to the apron with a jet)
function airport(o) {
  const g = new THREE.Group(), [light0, sky, grade] = preset(o), light = { ...light0, dirArr: [-.5, .6, -.6] };
  tbox(g, 30, .2, 16, M('#fff', { tex: ['carpet', '#3f5a8a'] }), 0, -.2, -1, { tile: 2, cast: false });
  for (const sx of [-1, 1]) tbox(g, .3, 5, 16, M('#fff', { tex: ['panel', '#e8e4dc'] }), sx * 15, 0, -1, { tile: 3 });
  plane(g, 30, 16, M('#eef0f2', { rough: .9 }), 0, 5, -1, { rx: Math.PI / 2, cast: false });
  // glass wall with mullions, apron with jet + tug behind
  for (let i = 0; i <= 10; i++) box(g, .14, 5, .14, M('#5b6470', { metal: .7, rough: .35 }), -15 + i * 3, 0, -8.6);
  box(g, 30, .3, .3, M('#5b6470', { metal: .7 }), 0, 4.9, -8.6);
  tbox(g, 200, .2, 120, M('#fff', { tex: ['concrete', '#a9a7a0'] }), 0, -.4, -70, { tile: 6, cast: false });
  for (let i = 0; i < 8; i++) box(g, 3, .01, .25, M('#ffd23f'), -20 + i * 6, -.19, -24, { cast: false });
  K.plane3d(g, -4, 3.0, -30, { ry: Math.PI * .1, col: o.planeCol || '#ffffff', tail: o.tail || '#2f6fd8' });
  O('truck', g, 12, -22, { ry: -1.2, col: '#ffd23f' });
  sign(g, o.sign || ['GATE 12', o.dest || 'NEW YORK'], 4, 1.4, 6, 3.6, -8.3, { bg: '#16223a', lit: 1.2 });
  // rows of seats
  for (const rz of [-1.5, 1.5]) for (let i = 0; i < 6; i++) { box(g, .55, .08, .5, M('#2f3a48', { rough: .5 }), -9 + i * .62, .45, rz); box(g, .55, .55, .06, M('#2f3a48', { rough: .5 }), -9 + i * .62, .5, rz - .25); }
  box(g, 3, 1.1, .8, M('#e8e4dc', { rough: .4 }), 6, 0, -5.4, { r: .05 }); box(g, 3, .06, .9, M('#2f6fd8'), 6, 1.1, -5.4);   // gate desk
  O('vendingMachine', g, -13.5, -6.5, { col: '#c8352b' }); K.pottedPlant(g, 13.5, -7.5, 1.4); O('trashBag', g, -12.2, -7.2);
  for (let i = -1; i <= 1; i++) box(g, 3, .08, .6, glow('#fff6e0', 2), i * 9, 4.9, -2, { cast: false });
  return { group: g, light, sky, grade, fogSpec: ['#d8e8f4', 60, 260], marks: { gate: [6, -4], seats: [-7.5, 0], window: [0, -7.6] }, center: [0, -2] };
}

// ---------------------------------------------------------------- 2 stadium (football / soccer pitch)
function stadium(o) {
  const g = new THREE.Group(), [light, sky, grade] = preset(o), night = !!o.night;
  tbox(g, 140, .2, 100, M('#fff', { tex: ['grass', '#4f9a3c'] }), 0, -.2, -20, { tile: 4, cast: false });
  for (let i = 0; i < 12; i++) box(g, 6, .005, 100, M(i % 2 ? '#5aa646' : '#4c9238', { rough: .9 }), -33 + i * 6, 0, -20, { cast: false });
  const lm = M('#f8f8f0', { rough: .6 }); box(g, .2, .01, 60, lm, 0, .01, -20, { cast: false }); box(g, 70, .01, .2, lm, 0, .01, 6, { cast: false }); box(g, 70, .01, .2, lm, 0, .01, -46, { cast: false });
  K.mesh(g, new THREE.RingGeometry(8.9, 9.1, 48), lm, 0, .02, -20, { rx: -Math.PI / 2, cast: false });
  O('soccerGoal', g, -30, -20, { ry: Math.PI / 2 }); O('soccerGoal', g, 30, -20, { ry: -Math.PI / 2 }); O('soccerBall', g, 1.5, 1.2);
  // stands all around + crowd + floodlights + scoreboard
  for (const [sx, sz, w, ry] of [[0, -56, 90, 0], [-46, -20, 70, Math.PI / 2], [46, -20, 70, -Math.PI / 2]]) {
    const st = new THREE.Group(); for (let k = 0; k < 10; k++) box(st, w, .6, 1.2, M(k % 2 ? '#3b6fd8' : '#2f5dc0', { rough: .7 }), 0, k * .6, -k * 1.2, { cast: false });
    crowd(st, -w / 2 + 1, w / 2 - 1, -.2, .6, Math.floor(w / 1.3), sx + sz | 0, 9, 1.2, .6); box(st, w, 6.5, 1, M('#d8d2c6', { tex: ['concrete', '#d8d2c6'] }), 0, 0, -12.6);
    box(st, w + 4, .5, 14, M('#e8e4dc', { rough: .5, metal: .3 }), 0, 9.5, -6, { rx: .12 }); st.position.set(sx, 0, sz); st.rotation.y = ry; g.add(st);
  }
  for (const fx of [-44, 44]) { cyl(g, .4, 28, M('#c9ccd2', { metal: .7, rough: .35 }), fx, 0, -54); box(g, 6, 3, .6, glow('#fff8e0', night ? 4 : 1.5), fx, 28, -54); }
  O('scoreboard', g, 0, -50, { text: o.score || ['HOME 0 : 0 AWAY'] });
  return { group: g, light, sky, grade: { ...grade, sat: 1.2 }, fogSpec: ['#d0e4f0', 80, 300], marks: { pitch: [0, -4], goal: [-27, -20], center: [0, -20], sideline: [0, 4] }, center: [0, 0] };
}

// ---------------------------------------------------------------- 3 TV newsroom / studio
function newsroom(o) {
  const g = new THREE.Group(), light = INDOOR({ sunI: 1.4, hemiI: 1.0, sky: '#d8e4ff', ground: '#3a3a6a' });
  room(g, { w: 22, back: 8, h: 5, floor: ['panel', '#2b2f45'], wall: ['panel', '#1f2a4a'], lamp: '#cfe0ff', lampI: 10 });
  // big video wall + anchor desk
  box(g, 10.4, 4.0, .2, M('#111'), 0, .7, -7.7, { cast: false }); label(g, o.screen || ['BREAKING', 'NEWS'], 10, 3.6, 0, 2.7, -7.55, { bg: o.screenBg || '#c8352b', color: '#ffffff', font: 'Lucky', lit: 1.3 });
  box(g, 5.2, 1.05, 1.1, M('#e8ecf4', { rough: .2, metal: .4 }), 0, 0, -3.2, { r: .1 }); box(g, 5.4, .06, 1.3, M('#2f6fd8', { emissive: '#2f6fd8', ei: .5 }), 0, 1.05, -3.2);
  label(g, o.sign || 'NEWS 24', 3.2, .55, 0, .55, -2.6, { bg: '#16223a', color: '#ffd23f', font: 'Lucky', lit: 1 });
  K.chair(g, -1, -4.2, 0, '#1d1433'); K.chair(g, 1, -4.2, 0, '#1d1433'); O('laptop3d', g, 1.2, -3.3, { y: 1.08, ry: Math.PI });
  O('tvCamera', g, -3.5, 3.2, { ry: Math.PI * .85 }); O('tvCamera', g, 3.5, 3.4, { ry: -Math.PI * .85 });
  O('studioLight', g, -8, -1, { ry: .8 }); O('studioLight', g, 8, -1, { ry: -.8 }); O('micStand', g, 5.5, -2);
  for (let i = 0; i < 3; i++) { box(g, 1.6, 1.0, .08, M('#111'), -9.5 + i * 0, 2.2, -6 + i * 2.6, { ry: Math.PI / 2, cast: false }); label(g, ['LIVE', 'CAM ' + (i + 1)], 1.4, .8, -10.6, 2.7, -6 + i * 2.6, { bg: '#16223a', color: '#2fd6a3', font: 'Lucky', lit: 1, ry: Math.PI / 2 }); }
  for (const lx of [-5, 5]) { const l = new THREE.PointLight('#9ab8ff', 8, 12, 1.6); l.position.set(lx, 4, -5); g.add(l); }
  return { group: g, light, sky: { ...SKY_NIGHT, clouds: 0 }, grade: { ...GRADE_DAY, exposure: 1.1, sat: 1.15, split: .16, shadowTint: '#2a3a8a', highTint: '#ffd8b0', vig: .4, bloom: .6 }, marks: { desk: [0, -2.2], screen: [0, -6.5], cameras: [0, 3] }, center: [0, -2] };
}

// ---------------------------------------------------------------- 4 science lab
function lab(o) {
  const g = new THREE.Group(), light = INDOOR({ sky: '#e8f4ff', ground: '#7a8a9a' });
  room(g, { w: 20, back: 7, h: 4.2, floor: ['tiles', '#e8eef2'], wall: ['tiles', '#f4f8fa'], lamp: '#e8f4ff' });
  for (const lx of [-4, 4]) { box(g, 3.6, .95, 1.2, M('#f0f2f4', { rough: .3 }), lx, 0, -2.4); box(g, 3.8, .06, 1.3, M('#2b3440', { rough: .3 }), lx, .95, -2.4); }
  O('microscope', g, -5, -2.4, { y: 1.01 }); O('testTubes', g, -3.4, -2.2, { y: 1.01 }); O('laptop3d', g, 3.4, -2.4, { y: 1.01 }); O('globe', g, 5.2, -2.4, { y: 1.01 });
  for (let i = 0; i < 6; i++) { const c = ['#2fd6a3', '#ff4f7b', '#ffd23f', '#3b6fd8'][i % 4]; cyl(g, .07, .26, M(c, { emissive: c, ei: .8, transparent: true, opacity: .8 }), 2.6 + i * .25, 1.01, -2.0, { r2: .03 }); }
  O('whiteboard', g, -4, -6.6, { text: o.board || ['E = MC²', 'TEST #47'] }); K.shelfUnit(g, 4, -6.6, { w: 3.2, h: 2.4, items: ['#f4f8fa', '#2fd6a3', '#3b6fd8', '#f4f8fa'] });
  O('serverRack', g, 8.6, -5.5); O('serverRack', g, 8.6, -4.4); O('robot', g, -8, -4, { col: o.robot || '#c9ccd2' }); O('waterCooler', g, -8.8, -6);
  if (o.sign) sign(g, o.sign, 4, .8, 0, 3.6, -6.8);
  return { group: g, light, sky: { ...SKY_DAY, clouds: 0 }, grade: { ...GRADE_DAY, exposure: 1.06, split: .1, shadowTint: '#3a6a8a', highTint: '#e8f4ff', vig: .34 }, marks: { bench: [-4, -1.2], bench2: [4, -1.2], board: [-4, -5.6], robot: [-8, -3] }, center: [0, -1] };
}

// ---------------------------------------------------------------- 5 factory floor
function factory(o) {
  const g = new THREE.Group(), light = INDOOR({ sunI: 2.6, dirArr: [-.4, .7, .6], sky: '#ffe8c8', ground: '#6a5a48' });
  room(g, { w: 32, back: 12, h: 8, floor: ['concrete', '#a9a39a'], wall: ['brick', '#a8553e', '#d8c8b0', 7], floorTile: 4, lampI: 18 });
  for (let i = 0; i < 4; i++) { box(g, 4, 3.6, .1, K.GLASS(), -12 + i * 8, 3.8, -11.8, { cast: false }); }
  O('conveyor', g, -2, -4, { len: 14 }); for (let i = 0; i < 6; i++) O('cardboardBox', g, -8 + i * 2.2, -4, { y: 1, size: .5 });
  O('robot', g, -6, -6.2, { col: '#ff8a3d' }); O('robot', g, 3, -6.2, { col: '#ff8a3d' });
  O('pallet', g, 10, -2, { load: true }); O('pallet', g, 12, -5, { load: true }); O('forklift', g, 9, 1.5, { ry: -.6 });
  O('pipes', g, 0, -11.4, { len: 30 }); O('oilDrum', g, -13, -9, { col: '#2f6fd8' }); O('oilDrum', g, -12.2, -9.4, { col: '#c8352b' }); O('oilDrum', g, -13.4, -8.2);
  O('gear', g, -14, -11.5, { r: 1.2, y: 3 }); O('container', g, -12, -2, { col: o.col || '#2f6fd8', text: o.text || '' , ry: Math.PI / 2 });
  for (let i = -1; i <= 1; i++) box(g, .3, .3, 24, M('#5b6470', { metal: .7 }), i * 10, 7.6, 0, { cast: false });
  box(g, 24, .1, .1, M('#ffd23f'), 0, 0, 3, { cast: false }); if (o.sign) sign(g, o.sign, 8, 1.4, 0, 6.4, -11.8);
  return { group: g, light, sky: { ...SKY_DAY, clouds: 0 }, grade: { ...GRADE_GOLD, exposure: 1.02, bloom: .4 }, fogSpec: ['#d8c8b0', 25, 90], marks: { line: [-2, -2.4], forklift: [9, 1.5], pallets: [11, -2] }, center: [0, -1] };
}

// ---------------------------------------------------------------- 6 school classroom
function school(o) {
  const g = new THREE.Group(), light = INDOOR({ dirArr: [.6, .6, .5], sky: '#fff3e0' });
  room(g, { w: 18, back: 6.5, h: 3.8, floor: ['wood', '#b8875a', 33, 8], wall: ['plaster', '#f6e7c8'], floorTile: 2.5 });
  O('chalkboard', g, -1, -6.3, { text: o.board || ['2 + 2 = 4', 'HOMEWORK!'] }); box(g, 1.6, .9, .8, M('#a8743f', { tex: ['wood', '#a8743f', 9, 3] }), 4.6, 0, -4.8);   // teacher desk
  O('apple', g, 4.3, -4.8, { y: .9 }); O('bookStack', g, 5.0, -4.9, { y: .9, n: 4 }); O('globe', g, 7.6, -5.6);
  for (let rz = 0; rz < 3; rz++) for (let i = 0; i < 4; i++) { const dx = -5.4 + i * 3, dz = -2 + rz * 2.2; box(g, 1.1, .05, .6, M('#d9b88a', { rough: .5 }), dx, .72, dz); for (const sx of [-1, 1]) box(g, .04, .72, .5, M('#3a6ad0', { metal: .5 }), dx + sx * .5, 0, dz); K.chair(g, dx, dz + .6, Math.PI, '#3a6ad0'); }
  for (let i = 0; i < 3; i++) { box(g, 1.8, 1.8, .08, K.GLASS(), -8.85, 1.2, -4 + i * 3, { ry: Math.PI / 2, cast: false }); }
  K.poster(g, ['ABC'], 6.5, 2.6, -6.3, 1.6, .7, { bg: '#ffd23f', color: '#1d1433' }); K.poster(g, ['READ!'], -6.5, 2.6, -6.3, 1.2, .9, { bg: '#2fd6a3', color: '#1d1433' });
  O('grandClock', g, 8.4, -6); K.pottedPlant(g, -8, -5.8, 1);
  return { group: g, light, sky: SKY_DAY, grade: GRADE_IN, marks: { board: [-1, -5.2], desk: [4.6, -3.8], class: [0, 0] }, center: [0, -1.5] };
}

// ---------------------------------------------------------------- 7 american diner
function diner(o) {
  const g = new THREE.Group(), light = INDOOR({ sky: '#ffe8d8', ground: '#8a5a5a' });
  room(g, { w: 20, back: 6.5, h: 3.8, floor: ['tiles', '#f4f4f0'], wall: ['plaster', '#e8f6f4'], lamp: '#ffe0c0' });
  box(g, 20, .9, .05, M('#c8352b'), 0, 0, -6.3, { cast: false }); box(g, 20, .1, .06, M('#d8dee6', { metal: .9, rough: .2 }), 0, .9, -6.3, { cast: false });
  box(g, 10, 1.05, .8, M('#c8352b', { rough: .4 }), -3, 0, -4.2); box(g, 10.2, .08, 1, M('#e8ecf0', { metal: .6, rough: .25 }), -3, 1.05, -4.2);   // counter
  for (let i = 0; i < 7; i++) { cyl(g, .05, .7, M('#d8dee6', { metal: .9, rough: .2 }), -7.5 + i * 1.5, 0, -3.3); cyl(g, .25, .1, M('#c8352b', { rough: .4 }), -7.5 + i * 1.5, .7, -3.3); }
  O('burger3d', g, -5, -4.2, { y: 1.13 }); O('soda', g, -4.4, -4.1, { y: 1.13 }); O('coffeeCup', g, -1.5, -4.2, { y: 1.13 }); O('donut', g, 0.5, -4.2, { y: 1.13 }); O('cake', g, 1.6, -4.4, { y: 1.13 });
  for (const bx of [5, 8]) { box(g, 1.4, .05, .9, M('#f4f4f0', { rough: .3 }), bx, .74, -2); for (const s of [-1, 1]) { box(g, 1.4, .45, .55, M('#c8352b', { rough: .5 }), bx, 0, -2 + s * .85); box(g, 1.4, .7, .15, M('#c8352b', { rough: .5 }), bx, .45, -2 + s * 1.1); } }
  O('jukebox', g, 9, -5.6); sign(g, o.sign || "MEL'S DINER", 5, 1, -3, 2.9, -6.3, { bg: '#16223a', color: '#ff4f7b', lit: 1.6 });
  K.windowLight(g, 9.85, 1.8, -1, 4, 1.6, -Math.PI / 2, '#fff4dc');
  return { group: g, light, sky: SKY_DAY, grade: { ...GRADE_IN, sat: 1.22 }, marks: { counter: [-3, -2.6], booth: [6.5, -1], jukebox: [9, -4.6] }, center: [0, -1.5] };
}

// ---------------------------------------------------------------- 8 city park
function park(o) {
  const g = new THREE.Group(), [light, sky, grade] = preset(o);
  tbox(g, 300, .2, 300, M('#fff', { tex: ['grass', '#5f9a42'] }), 0, -.2, 0, { tile: 5, cast: false });
  tbox(g, 3, .2, 80, M('#fff', { tex: ['dirt', '#c8b090'] }), 0, -.17, -10, { tile: 2, cast: false }); tbox(g, 80, .2, 3, M('#fff', { tex: ['dirt', '#c8b090'] }), 0, -.16, 2, { tile: 2, cast: false });
  O('pond', g, -10, -8, { r: 5 }); O('fountain', g, 8, -6); O('statue', g, 0, -16); O('kiosk', g, 13, 4, { text: 'ICE CREAM', col: '#ff7eb6' }); O('foodCart', g, -6, 5, { col: '#ffd23f' });
  K.bench(g, -3.5, -1); K.bench(g, 3.5, -1); K.bin(g, 5, -1); K.lampPost(g, -2.2, -2); K.lampPost(g, 2.2, 6);
  const r = rnd(4); for (let i = 0; i < 26; i++) { const a = r() * 6.28, d = 14 + r() * 30; K.tree(g, Math.cos(a) * d, Math.sin(a) * d - 6, { s: .9 + r() * .5, type: r() > .8 ? 'pine' : undefined }); }
  O('flowerBed', g, -5, 0.8, { w: 3 }); O('flowerBed', g, 6, 0.8, { w: 3 }); for (let i = 0; i < 6; i++) K.bush(g, -14 + i * 5.5, -24, 1.4);
  O('balloons', g, 13, 2.6); K.grassTufts(g, -30, 30, -30, 10, 160, '#5c9a3a', 7);
  backdropHills(g, -110, '#7aa86a');
  return { group: g, light, sky, grade, fogSpec: ['#cfe3f0', 60, 260], marks: { bench: [-3.5, -.2], pond: [-10, -2.5], fountain: [8, -3], path: [0, 2] }, center: [0, 0] };
}

// ---------------------------------------------------------------- 9 beach
function beach(o) {
  const g = new THREE.Group(), [light, sky, grade] = preset({ golden: o.golden, night: o.night });
  tbox(g, 300, .2, 120, M('#fff', { tex: ['dirt', '#f0d9a8'] }), 0, -.2, 20, { tile: 3, cast: false });
  const sea = M('#2f9ad0', { rough: .08, metal: .3, env: 1.6 }); box(g, 400, .2, 300, sea, 0, -.3, -190, { cast: false });
  box(g, 400, .04, 1.2, M('#f4fbff', { rough: .3 }), 0, -.12, -40, { cast: false }); box(g, 400, .2, 10, M('#d8c08a', { rough: .3, metal: .1 }), 0, -.25, -36, { cast: false });
  O('umbrellaBeach', g, -4, -2, { col: '#ff4f7b' }); O('beachChair', g, -4.5, -1, { col: '#ffd23f' }); O('umbrellaBeach', g, 6, -4, { col: '#2fd6a3' }); O('beachChair', g, 5.4, -3, { col: '#3b6fd8' });
  O('palm', g, -12, 2); O('palm', g, -15, -4); O('palm', g, 14, 4); O('lifebuoy', g, 9, 1); O('sailboat', g, -20, -70); O('ship', g, 40, -140); O('boat', g, 12, -48, { col: '#ff8a3d' });
  O('kiosk', g, -9, 8, { text: 'SURF SHOP', col: '#2fd6a3' }); O('icecream', g, 2.5, -1.8, { y: .02 });
  const r = rnd(8); for (let i = 0; i < 12; i++) O('rock', g, -40 + r() * 80, -32 + r() * 6, { r: .4 + r() * .6, col: '#8a8078' });
  return { group: g, light, sky: { ...sky, clouds: 8 }, grade: { ...grade, sat: 1.22 }, fogSpec: ['#cfe8f4', 80, 320], marks: { umbrella: [-4, -1], water: [0, -34], shop: [-9, 10] }, center: [0, 0] };
}

// ---------------------------------------------------------------- 10 harbour / docks
function harbour(o) {
  const g = new THREE.Group(), [light, sky, grade] = preset(o);
  tbox(g, 160, .2, 40, M('#fff', { tex: ['concrete', '#b5b0a6'] }), 0, -.2, 10, { tile: 4, cast: false });
  box(g, 400, .2, 300, M('#2a6f9a', { rough: .1, metal: .3, env: 1.4 }), 0, -1.2, -160, { cast: false }); box(g, 160, 1.1, .5, M('#8a8378', { tex: ['concrete', '#8a8378'] }), 0, -1.1, -10, { cast: false });
  O('ship', g, -8, -36, { col: o.shipCol || '#c8352b', ry: 0 }); O('boat', g, 18, -14, { col: '#ffd23f' }); O('sailboat', g, -30, -20);
  for (let i = 0; i < 4; i++) for (let k = 0; k < 2; k++) O('container', g, 14 + i * 3.2, 6 + k * 0, { col: ['#2f6fd8', '#c8352b', '#ff8a3d', '#2fd6a3'][(i + k) % 4], y: k * 2.6, ry: Math.PI / 2 });
  O('constructionCrane', g, 28, -4); O('forklift', g, 8, 3, { ry: .6 }); O('anchor', g, -4, -6); O('lifebuoy', g, -9, -9.5, { y: .2 });
  for (let i = 0; i < 8; i++) cyl(g, .2, .7, M('#2d3238', { metal: .6 }), -24 + i * 7, 0, -9.4);
  O('pallet', g, 2, 4, { load: true }); O('barrier', g, -12, 4); K.lampPost(g, -16, -6);
  return { group: g, light, sky, grade, fogSpec: ['#cfe3f0', 60, 300], marks: { pier: [-4, -7], ship: [-8, -24], containers: [18, 9] }, center: [0, 0] };
}

// ---------------------------------------------------------------- 11 train station platform
function station(o) {
  const g = new THREE.Group(), [light, sky, grade] = preset(o);
  tbox(g, 200, .2, 200, M('#fff', { tex: ['dirt', '#8a8070'] }), 0, -1.4, 0, { tile: 3, cast: false });
  tbox(g, 120, 1.2, 8, M('#fff', { tex: ['slabs', '#cfc8bb'] }), 0, -1.2, 0, { tile: 1.6, cast: false }); box(g, 120, .02, .3, M('#ffd23f'), 0, 0, -3.6, { cast: false });
  O('railTrack', g, 0, -6.2, { len: 200, y: -1.2 }); O('locomotive', g, -6, -6.2, { y: -1.2, col: o.trainCol || '#c8352b' }); O('wagon', g, 10, -6.2, { y: -1.2, col: o.trainCol || '#c8352b' }); O('wagon', g, 26, -6.2, { y: -1.2, col: o.trainCol || '#c8352b' });
  // canopy on posts + clock + signs + benches
  for (let i = 0; i < 6; i++) cyl(g, .12, 4.2, M('#2f4a3a', { metal: .5 }), -20 + i * 8, 0, 1.6);
  box(g, 48, .25, 6, M('#2f4a3a', { metal: .4, rough: .5 }), 0, 4.2, .6); O('grandClock', g, 16, 2.6, { ry: Math.PI });
  sign(g, o.sign || 'PLATFORM 3', 4, .8, -8, 3.4, 1.6, { bg: '#16223a' }); K.bench(g, -4, 2.4, Math.PI); K.bench(g, 6, 2.4, Math.PI); O('vendingMachine', g, 12, 3, { col: '#2f6fd8' }); O('newspaperStack', g, -12, 2.6);
  // station building behind the camera side
  K.building(g, -10, 12, { w: 22, floors: 2, wall: 'brick', col: '#9c5a3c', ry: Math.PI, seed: 5 }); K.tree(g, 30, 10); K.tree(g, -34, 8);
  backdropHills(g, -110, '#8ab07a');
  return { group: g, light, sky, grade, fogSpec: ['#cfe3f0', 60, 280], marks: { platform: [0, 0], train: [-6, -4.5], bench: [-4, 1.6] }, center: [0, 0] };
}

// ---------------------------------------------------------------- 12 desert road
function desert(o) {
  const g = new THREE.Group(), [light0, sky, grade] = preset(o), light = { ...light0, sun: '#fff0d0', sunI: 3.8 };
  tbox(g, 400, .2, 400, M('#fff', { tex: ['dirt', '#e0b880'] }), 0, -.3, 0, { tile: 5, cast: false });
  tbox(g, 8, .2, 400, M('#fff', { tex: ['asphalt', '#55524e'] }), 10, -.2, -100, { tile: 4, cast: false }); for (let i = 0; i < 40; i++) box(g, .2, .01, 3, M('#ffd23f'), 10, -.09, 20 - i * 8, { cast: false });
  const r = rnd(5); for (let i = 0; i < 18; i++) O('cactus', g, -50 + r() * 100, -10 - r() * 60, { s: .8 + r() * .7 }); for (let i = 0; i < 20; i++) O('rock', g, -60 + r() * 120, -5 - r() * 70, { r: .4 + r() * 1.4, col: '#b8784a' });
  O('cactus', g, -3, -3); O('rock', g, 4, -4, { r: 1.2, col: '#b8784a' });
  for (let i = 0; i < 6; i++) O('mountain', g, -180 + i * 70, -180 - r() * 40, { h: 30 + r() * 30, col: '#c0785a' });
  K.streetSign && O('streetSign', g, 14.6, 2, { text: o.sign || 'LAS VEGAS 50', bg: '#2f7a3a' });
  return { group: g, light, sky: { ...SKY_DAY, top: '#2f7fd8', mid: '#9fd0f0', bottom: '#f4e0c0', clouds: 4 }, grade: { ...grade, sat: 1.18, highTint: '#ffd8a0', split: .16 }, fogSpec: ['#f0dcc0', 90, 360], marks: { road: [10, 0], cactus: [-3, -2] }, center: [0, 0] };
}

// ---------------------------------------------------------------- 13 snowy mountain village
function snowvillage(o) {
  const g = new THREE.Group(), [light0, sky, grade] = preset(o), light = { ...light0, sky: '#e8f0ff', ground: '#f0f4ff' };
  const snow = M('#f6f8ff', { rough: .9 }); tbox(g, 300, .2, 300, M('#fff', { tex: ['plaster', '#f2f5fc'] }), 0, -.2, 0, { tile: 6, cast: false });
  tbox(g, 5, .2, 100, M('#fff', { tex: ['cobble', '#9a948c'] }), 0, -.15, -20, { tile: 2, cast: false });
  for (const [bx, bz, c] of [[-9, -8, '#9c4a32'], [9, -9, '#3b6fd8'], [-10, -24, '#2f7a3a'], [10, -26, '#c8352b']]) { K.building(g, bx, bz, { w: 7, d: 7, floors: 2, roof: 'gable', col: '#f0e2c8', roofCol: '#7a4a32', shutters: c, ry: bx < 0 ? Math.PI / 2 : -Math.PI / 2, night: o.night, seed: bx + bz | 0 }); box(g, 8, .4, 8, snow, bx, 6.8, bz, { cast: false }); }
  const r = rnd(6); for (let i = 0; i < 30; i++) { const x = (r() > .5 ? 1 : -1) * (16 + r() * 40), z = -10 - r() * 60; K.tree(g, x, z, { type: 'pine', s: 1 + r() * .8, leaf: '#3a6a4a' }); sph(g, .8, snow, x, 4.2, z, { cast: false }).scale.set(1, .4, 1); }
  O('snowman', g, -3.5, -1); O('snowman', g, 4.5, -3); K.lampPost(g, 3, 1); O('well', g, 0, -14);
  for (let i = 0; i < 5; i++) O('mountain', g, -160 + i * 80, -150, { h: 60 + r() * 30, col: '#8a96a8', snow: true });
  return { group: g, light, sky: { ...sky, bottom: '#e8f0fa', clouds: 10 }, grade: { ...grade, exposure: .96, sat: 1.05, shadowTint: '#4a6aa8', highTint: '#fff0e0' }, fogSpec: ['#e6eef8', 40, 240], marks: { street: [0, 0], snowman: [-3.5, 0], well: [0, -12] }, center: [0, 0] };
}

// ---------------------------------------------------------------- 14 castle courtyard
function castle(o) {
  const g = new THREE.Group(), [light, sky, grade] = preset(o);
  tbox(g, 200, .2, 200, M('#fff', { tex: ['grass', '#6a9a48'] }), 0, -.3, 0, { tile: 5, cast: false });
  tbox(g, 36, .2, 30, M('#fff', { tex: ['cobble', '#a8a094'] }), 0, -.2, -4, { tile: 2, cast: false });
  const stone = M('#fff', { tex: ['brick', '#9a938a', '#c8c0b4', 12], bump: .9 });
  tbox(g, 36, 9, 2, stone, 0, 0, -19, { tile: 2.4 }); for (const sx of [-1, 1]) tbox(g, 2, 9, 30, stone, sx * 18, 0, -4, { tile: 2.4 });
  for (let i = 0; i < 18; i++) box(g, 1, 1, 2, stone, -17 + i * 2, 9, -19);
  for (const [tx, tz] of [[-18, -19], [18, -19]]) O('castleTower', g, tx, tz);
  O('castleTower', g, 0, -24, { s: 1.6 }); box(g, 4, 5, .4, M('#5a3a26', { tex: ['wood', '#5a3a26', 3, 6] }), 0, 0, -17.9);
  for (const bx of [-6, 6]) { O('flagPole', g, bx, -16, { col: o.flag || '#c8352b' }); } O('cannon', g, -10, -8, { ry: .4 }); O('cannon', g, 10, -8, { ry: -.4 }); O('well', g, 7, 0); O('treasureChest', g, -4, -6); O('hayBale', g, -12, 2); K.barrel(g, 13, -2);
  for (let i = 0; i < 4; i++) { box(g, .2, 1.2, .2, M('#3a2a1a'), -16.8, 3, -14 + i * 6); sph(g, .14, glow('#ffb040', 3), -16.6, 4.3, -14 + i * 6, { cast: false }); }
  backdropHills(g, -120, '#7aa86a');
  return { group: g, light, sky, grade: { ...grade, split: .14 }, fogSpec: ['#d8e6f0', 60, 260], marks: { gate: [0, -16], well: [7, 1], chest: [-4, -5], courtyard: [0, 0] }, center: [0, -2] };
}

// ---------------------------------------------------------------- 15 museum hall
function museum(o) {
  const g = new THREE.Group(), light = INDOOR({ dirArr: [-.2, .9, .5], sky: '#fff6e8' });
  room(g, { w: 26, back: 10, h: 7, floor: ['tiles', '#d8cfc0'], wall: ['plaster', '#f2ebdd'], floorTile: 1.6, lampI: 16 });
  O('dinoSkeleton', g, -4, -5, { ry: .3 }); box(g, 9, .3, 4, M('#cfc8bb', { tex: ['concrete', '#cfc8bb'] }), -4, 0, -5);
  O('pyramid', g, 8, -7, { size: 2 }); O('statue', g, 9, -2); for (let i = 0; i < 4; i++) O('column', g, -11 + i * 7.3, -9, { h: 7 });
  for (let i = 0; i < 3; i++) O('paintingFrame', g, -9 + i * 9, -9.7, { y: 3.2, col: '#c8a040', text: o.paintings?.[i] || '' });
  for (const rx of [-7.5, 0.5]) { for (let i = 0; i < 4; i++) cyl(g, .05, .9, M('#c8a040', { metal: .8, rough: .3 }), rx + i * 1.6, 0, -1.5); box(g, 4.8, .04, .04, M('#8a1a2a'), rx + 2.4, .82, -1.5, { cast: false }); }
  O('treasureChest', g, 3, -5); O('globe', g, 12, -6.5); O('telescope', g, -11.5, -3); if (o.sign) sign(g, o.sign, 6, 1, 0, 5.6, -9.8, { bg: '#2a1e14', color: '#ffd98a' });
  return { group: g, light, sky: { ...SKY_DAY, clouds: 0 }, grade: { ...GRADE_IN, highTint: '#ffe0b0' }, marks: { dino: [-4, -1.5], pyramid: [8, -4], hall: [0, 0] }, center: [0, -2] };
}

// ---------------------------------------------------------------- 16 concert stage (night)
function concert(o) {
  const g = new THREE.Group(), light = { ...NIGHT, sunI: 1.1, hemiI: 1.0, sky: '#8070d0', ground: '#3a2a50', dirArr: [.2, .7, .7], toon: 1.0 };
  tbox(g, 200, .2, 200, M('#fff', { tex: ['grass', '#3a5a3a'] }), 0, -.3, 0, { tile: 5, cast: false });
  box(g, 22, 1.4, 10, M('#1d1d24', { rough: .6 }), 0, 0, -8); box(g, 22, 10, .4, M('#111118'), 0, 1.4, -13); box(g, 24, .8, 12, M('#2a2a32', { metal: .6 }), 0, 11, -8);
  for (const sx of [-1, 1]) { box(g, .8, 10.6, .8, M('#2a2a32', { metal: .6 }), sx * 11.6, 1.4, -3.4); box(g, 2.2, 3.2, 1.6, M('#16161c'), sx * 9, 1.4, -5); }
  label(g, o.screen || o.sign || 'LIVE TONIGHT', 12, 3.6, 0, 7.2, -12.75, { bg: '#2a1048', color: '#ffd23f', font: 'Lucky', lit: 1.8 });
  O('drumKit', g, 0, -9.5, { y: 1.4 }); O('guitarAmp', g, -4, -10, { y: 1.4 }); O('guitarAmp', g, 4, -10, { y: 1.4 }); O('micStand', g, 0, -5.5, { y: 1.4 }); O('micStand', g, -3, -6, { y: 1.4 });
  const cols = ['#ff4f7b', '#2fd6a3', '#6b4de6', '#ffd23f']; for (let i = 0; i < 6; i++) { const c = cols[i % 4]; const l = new THREE.SpotLight(c, 160, 30, .35, .6, 1.2); l.position.set(-10 + i * 4, 10.6, -6); l.target.position.set(-6 + i * 2.4, 0, 2); g.add(l); g.add(l.target); sph(g, .3, glow(c, 4), -10 + i * 4, 10.5, -6, { cast: false }); }
  crowd(g, -14, 14, 6, 0, 40, 11, 6, -1.4, 0);
  for (const lx of [-6, 0, 6]) { const l = new THREE.PointLight('#ffd8f0', 30, 18, 1.4); l.position.set(lx, 4, -2); g.add(l); }
  box(g, 22, .05, .08, glow('#ff4f7b', .9), 0, 0, -2.9, { cast: false });
  return { group: g, light, sky: SKY_NIGHT, grade: { ...GRADE_NIGHT, bloom: .55, bloomThr: .95, exposure: 1.35 }, fogSpec: ['#1a1838', 20, 120], marks: { stage: [0, -4.5], crowd: [0, 5], mic: [0, -4.8] }, center: [0, -2] };
}

// ---------------------------------------------------------------- 17 supermarket aisle
function supermarket(o) {
  const g = new THREE.Group(), light = INDOOR({ sky: '#f4fbff', ground: '#9aa8b0' });
  room(g, { w: 24, back: 10, h: 5, floor: ['tiles', '#eef0f2'], wall: ['panel', '#f4f6f8'], lamp: '#f4f8ff', lampI: 14 });
  const prod = [['#c8352b', '#ffd23f', '#2fd6a3', '#ffffff'], ['#ff8a3d', '#3b6fd8', '#f3ead8', '#ff4f7b'], ['#6b4de6', '#ffd23f', '#c8352b', '#2fd6a3']];
  for (let a = 0; a < 3; a++) for (const s of [-1, 1]) K.shelfUnit(g, -8 + a * 8, -5 + s * .35, { w: 6, h: 2.2, items: prod[a], col: '#eceef2', ry: s > 0 ? 0 : Math.PI, seed: 40 + a * 3 + s });
  K.shelfUnit(g, 0, -9.6, { w: 20, h: 2.6, items: prod[1], col: '#eceef2', seed: 60 });
  for (let i = 0; i < 3; i++) sign(g, ['SNACKS', 'DRINKS', 'TOYS'][i], 2.6, .6, -8 + i * 8, 3.6, -5, { bg: '#2f6fd8', color: '#ffffff' });
  K.counter(g, 7, 1.8, { w: 2.6, col: '#2f6fd8', register: true }); O('bananas', g, -3, 0, { y: .9 }); box(g, 2, .9, 1.2, M('#a8743f', { tex: ['wood', '#a8743f', 4, 3] }), -3, 0, 0);
  for (let i = 0; i < 6; i++) O('apple', g, -3.7 + (i % 3) * .3, -.3 + Math.floor(i / 3) * .3, { y: .9 });
  // shopping cart
  const c = new THREE.Group(), wire = M('#c9ccd2', { metal: .8, rough: .3 }); box(c, .9, .5, .55, M('#c9ccd2', { metal: .8, rough: .3, transparent: true, opacity: .55 }), 0, .45, 0); for (const [wx, wz] of [[-.4, -.24], [.4, -.24], [-.4, .24], [.4, .24]]) { cyl(c, .015, .45, wire, wx, 0, wz); sph(c, .06, M('#222'), wx, .06, wz); } box(c, .04, .3, .6, wire, .5, .9, 0); c.position.set(2.5, 0, .5); c.rotation.y = .4; g.add(c);
  O('cardboardBox', g, 10, -7, { size: .8 }); O('pallet', g, 9, -8, { load: true }); if (o.sign) sign(g, o.sign, 6, 1, 0, 4.3, -9.8, { bg: '#c8352b', color: '#ffffff' });
  return { group: g, light, sky: { ...SKY_DAY, clouds: 0 }, grade: { ...GRADE_DAY, exposure: 1.08, split: .08, vig: .32 }, marks: { aisle: [0, -2], checkout: [7, 3], fruit: [-3, 1] }, center: [0, -1] };
}

// ---------------------------------------------------------------- 18 garage workshop (garage-startup vibe)
function garage(o) {
  const g = new THREE.Group(), light = INDOOR({ dirArr: [.2, .5, 1], sunI: 3, sky: '#ffe8c8', ground: '#7a6a58' });
  room(g, { w: 12, back: 6, h: 3.6, floor: ['concrete', '#a9a39a'], wall: ['plaster', '#d8d0c0'], panels: false, lampI: 8 });
  box(g, 1.4, .06, .2, glow('#fff6e0', 2.4), 0, 3.5, -3, { cast: false });
  O('workbench', g, -2.5, -5.4); O('toolbox', g, -3.2, -5.4, { y: .92 }); O('oldComputer', g, -1.8, -5.4, { y: .92 }); O('ladder', g, 5, -5.4, { h: 2.6 }); O('bicycle', g, -4.8, -3.6, { ry: -.4, col: '#3b6fd8' });
  for (let i = 0; i < 9; i++) cyl(g, .03, .3, M(['#c8352b', '#ffd23f', '#2f6fd8'][i % 3], { metal: .5 }), -4.6 + i * .4, 1.6, -5.82, { rz: Math.PI / 2 });   // tools on pegboard
  box(g, 4, 1.6, .04, M('#c8a06a', { rough: .9 }), -2.6, 1.2, -5.84, { cast: false });
  O('cardboardBox', g, -5, -1, { size: .6 }); O('cardboardBox', g, -5, -1.7, { size: .5 }); O('oilDrum', g, 5.2, -1); K.car(g, 3.4, -3.2, { col: o.carCol || '#2f6fd8', ry: Math.PI / 2 + .25 });
  if (o.sign) K.poster(g, o.sign, 2.2, 2.4, -5.82, 1.8, .8, { bg: '#ffd23f', color: '#1d1433' });
  return { group: g, light, sky: SKY_DAY, grade: { ...GRADE_GOLD, exposure: 1.02 }, marks: { bench: [-2.5, -4.2], car: [3.4, -1.2], door: [0, 4] }, center: [0, -1.5] };
}

// ---------------------------------------------------------------- 19 rocket launch site
function launchpad(o) {
  const g = new THREE.Group(), [light, sky, grade] = preset(o);
  tbox(g, 400, .2, 400, M('#fff', { tex: ['grass', '#8aa060'] }), 0, -.3, 0, { tile: 6, cast: false });
  tbox(g, 40, .6, 40, M('#fff', { tex: ['concrete', '#c0bcb4'] }), -8, -.3, -34, { tile: 4, cast: false }); tbox(g, 6, .2, 40, M('#fff', { tex: ['asphalt', '#55524e'] }), 0, -.2, -10, { tile: 4, cast: false });
  const rk = O('rocket', g, -10, -34, { col: o.rocketCol || '#ffffff', s: 4 });
  const steel = M('#c8352b', { metal: .6, rough: .4 }); for (let i = 0; i < 4; i++) for (const sx of [-1, 1]) box(g, .5, 12, .5, steel, -3 + sx * 2, i * 12, -34); box(g, 6, .5, 4, steel, -5, 44, -34);
  box(g, 10, 4, 6, M('#e8e4dc', { tex: ['concrete', '#e8e4dc'] }), -14, 0, 6); sign(g, o.sign || 'MISSION CONTROL', 7, 1, -14, 3.2, 9.05);
  O('satelliteDish', g, 16, 2); O('radioTower', g, 26, -16); O('flagPole', g, 6, 2, { col: '#2f6fd8' }); O('barrier', g, -4, -6); O('barrier', g, 4, -6); O('truck', g, 10, -10, { col: '#ffffff', ry: -.4 });
  for (let i = 0; i < 6; i++) O('mountain', g, -200 + i * 80, -220, { h: 25, col: '#8aa0b0' });
  return { group: g, light, sky, grade, fogSpec: ['#d8e8f4', 100, 420], marks: { rocket: [-10, -28], control: [-14, 10], fence: [0, -5] }, center: [0, 0] };
}

// ---------------------------------------------------------------- 20 courtroom
function courtroom(o) {
  const g = new THREE.Group(), light = INDOOR({ dirArr: [.5, .7, .5], sky: '#fff0d8' });
  room(g, { w: 20, back: 8, h: 5.2, floor: ['wood', '#8a5a36', 12, 8], wall: ['panel', '#a8743f'], floorTile: 2.5, front: 10 });
  const wd = M('#fff', { tex: ['wood', '#6b4a32', 23, 4] });
  tbox(g, 5, 1.8, 1.6, wd, 0, 0, -5.8, { tile: 1 }); box(g, 5.2, .1, 1.8, M('#4a3020'), 0, 1.8, -5.8); K.chair(g, 0, -6.8, 0, '#4a2020');   // judge bench (raised)
  O('flagPole', g, -4.5, -7.2, { col: '#3b6fd8' }); sign(g, o.sign || ['ORDER', 'IN COURT'], 3, .8, 0, 3.6, -7.8, { bg: '#2a1e14', color: '#ffd98a' });
  box(g, .3, .06, .12, M('#6b4a32'), .8, 1.9, -5.4); cyl(g, .05, .1, M('#6b4a32'), .8, 1.96, -5.4, { rz: Math.PI / 2 });   // gavel
  tbox(g, 2, 1.1, 1.2, wd, 5, 0, -4.2, { tile: 1 });   // witness stand
  for (const tx of [-4, 3]) { box(g, 3, .06, 1, wd, tx, .76, -.6); for (const sx of [-1, 1]) box(g, .08, .76, .9, wd, tx + sx * 1.4, 0, -.6); K.chair(g, tx - .7, .3, Math.PI, '#2e3440'); K.chair(g, tx + .7, .3, Math.PI, '#2e3440'); }
  O('bookStack', g, -4.6, -.6, { y: .82, n: 3 }); O('newspaperStack', g, 3.4, -.6, { y: .82 });
  for (let r2 = 0; r2 < 2; r2++) box(g, .45, .9, 6, wd, -9.3 + r2 * 1.2, 0, 0);
  for (let i = 0; i < 4; i++) box(g, 1.4, 2.4, .08, K.GLASS(), -9.85, 1.4, -6 + i * 3, { ry: Math.PI / 2, cast: false });
  return { group: g, light, sky: SKY_DAY, grade: { ...GRADE_IN, highTint: '#ffd8a0', split: .16 }, marks: { judge: [0, -5], witness: [5, -3.2], tables: [0, .4], gallery: [-7.4, 0] }, center: [0, -2] };
}

// ---------------------------------------------------------------- 21 home bathroom (2026-12-08, Super Soaker story): sink + mirror, bathtub, towels; `spray: true` = water jet from the sink across the room
function bathroom(o) {
  const g = new THREE.Group(), light = INDOOR({ sky: '#eaf6ff', ground: '#8a9aa6' });
  room(g, { w: 12, back: 4.6, h: 3.4, floor: ['tiles', '#e8eef2', '#b8c4cc', 6, 6], wall: ['tiles', o.wallCol || '#bfe3f0', '#8fb8c8', 9, 8], floorTile: 1.4, lamp: '#f4fbff', lampI: 9, panels: false, front: 8 });
  const white = M('#ffffff', { rough: .15 }), chrome = M('#d8dde4', { metal: .9, rough: .18 });
  // vanity + basin + faucet + mirror
  box(g, 1.5, .82, .6, M(o.vanity || '#6b4de6', { rough: .5 }), -1.6, 0, -4.15, { r: .04 }); box(g, 1.6, .08, .66, white, -1.6, .82, -4.12, { r: .03 });
  box(g, .7, .06, .42, M('#cfe4ee', { rough: .1, metal: .2 }), -1.6, .86, -4.08, { cast: false });
  cyl(g, .035, .28, chrome, -1.6, .9, -4.32); box(g, .05, .05, .26, chrome, -1.6, 1.16, -4.2);
  cyl(g, .05, .1, M('#ff8a3d', { metal: .4, rough: .3 }), -1.6, 1.06, -4.07, { rx: Math.PI / 2 }).position.set(-1.6, 1.16, -4.06);   // the nozzle
  box(g, 1.3, 1.0, .04, M('#e8f4fa', { rough: .03, metal: .95, env: 1.4 }), -1.6, 1.45, -4.42, { cast: false }); box(g, 1.38, 1.08, .03, M('#f4f0e8'), -1.6, 1.41, -4.45, { cast: false });
  // bathtub, towels, plant, shelf with bottles
  OBJ.bathtub(g, 2.6, -3.9, {});
  box(g, .9, .04, .04, chrome, .4, 1.5, -4.42); for (const [tx, c] of [[.15, '#ff4f7b'], [.6, '#ffd23f']]) box(g, .36, .7, .06, M(c, { rough: .95 }), tx, .85, -4.38, { r: .02 });
  box(g, 1.2, .04, .25, white, 4.2, 1.5, -4.35); for (let i = 0; i < 4; i++) cyl(g, .06, .16 + (i % 2) * .06, M(['#2fd6a3', '#ff8a3d', '#6b4de6', '#ff4f7b'][i], { rough: .3 }), 3.8 + i * .25, 1.54, -4.35);
  OBJ.rubberDuck(g, 2.0, -3.7, { y: .56 }); OBJ.washer(g, -4.4, -4.0, {});
  box(g, .6, .02, .9, M('#2fd6a3', { rough: .95 }), -1.6, -.08, -3.2, { cast: false });   // bath mat
  if (o.spray) {   // jet from the nozzle across the room toward +x, falling onto the floor; splash puddle
    const water = M('#7fd3ff', { rough: .05, metal: .1, transparent: true, opacity: .75, emissive: '#9fe0ff', ei: .35 });
    const x0 = -1.6, y0 = 1.16, z0 = -3.95, x1 = 3.8, z1 = -1.2, N = 46;
    for (let i = 0; i < N; i++) { const u = i / (N - 1), x = x0 + (x1 - x0) * u, z = z0 + (z1 - z0) * u, y = y0 + .55 * Math.sin(u * Math.PI * .8) - 1.1 * u * u; sph(g, .07 + .03 * Math.sin(i * 1.7), water, x, Math.max(.02, y), z, { cast: false }); }
    const r = rnd(9); for (let i = 0; i < 26; i++) sph(g, .03 + r() * .03, water, x1 - .6 + r() * 1.4, r() * .5, z1 - .4 + r() * .8, { cast: false });
    const pd = mesh0(g, new THREE.CircleGeometry(1.1, 28), M('#9fd8f0', { rough: .02, metal: .3, transparent: true, opacity: .55 }), x1, -.08, z1); pd.rotation.x = -Math.PI / 2;
  }
  return { group: g, light, sky: { ...SKY_DAY, clouds: 0 }, grade: { ...GRADE_IN, highTint: '#e8f6ff', split: .1, shadowTint: '#3a6a8a' }, marks: { sink: [-1.6, -3.6], tub: [2.6, -3.4], mirror: [-1.6, -4.2], puddle: [3.8, -1.2] }, center: [0, -2.5] };
}
function mesh0(g, geo, mat, x, y, z) { const m = new THREE.Mesh(geo, mat); m.position.set(x, y, z); m.receiveShadow = true; g.add(m); return m; }


// ---------------------------------------------------------------- wallpaper store (2026-12-09, Bubble Wrap story): back wall with sample panels, center one = bubble wallpaper
function wallshop(o) {
  const g = new THREE.Group(), light = INDOOR({ sky: '#fff6ea', ground: '#9a8a7a' });
  room(g, { w: 16, back: 5, h: 4, floor: ['wood', '#b08050', 21, 6], wall: ['plaster', '#f4ece0'], lampI: 11 });
  const pats = [['#ffd6e0', '#ff4f7b'], ['#d8f4e8', '#2fd6a3'], null, ['#fff2c0', '#ff8a3d'], ['#e4dcff', '#6b4de6']];
  pats.forEach((pc, i) => { const px = (i - 2) * 3; if (!pc) { OBJ.bubbleWall(g, px, -4.8, { w: 2.6, h: 3.0, text: o.sign || 'NEW!', frameCol: '#ffd23f' }); return; }
    box(g, 2.4, 3.0, .04, M(pc[0], { rough: .8 }), px, 0, -4.82, { cast: false }); for (let k = 0; k < 6; k++) box(g, .14, 3.0, .01, M(pc[1], { rough: .8 }), px - 1.0 + k * .4, 0, -4.79, { cast: false }); });
  for (let i = 0; i < 6; i++) OBJ.wallRoll(g, -6.8 + (i % 3) * .26, -3.6 + Math.floor(i / 3) * .3, { col: ['#ff4f7b', '#2fd6a3', '#ff8a3d', '#6b4de6', '#ffd23f', '#3b6fd8'][i] });
  K.counter(g, 5.6, -1.6, { w: 2.4, col: '#6b4de6', register: true });
  if (o.roll !== false) OBJ.bubbleRoll(g, -2.2, -2.6, { r: .3, len: 1.0, sheet: 1.0 });
  return { group: g, light, sky: { ...SKY_DAY, clouds: 0 }, grade: { ...GRADE_IN }, marks: { wall: [0, -4.6], counter: [5.6, -1], roll: [-2.2, -2] }, center: [0, -1.5] };
}

// ---------------------------------------------------------------- moon surface (2027-06 Reserve Batch J, Shepard golf story, own design)
function moon(o) {
  const g = new THREE.Group();
  const light = { sun: '#fffbf0', sunI: 4.2, sky: '#222233', ground: '#444450', hemiI: .45, dirArr: [-.5, .55, .6], toon: 1 };
  const sky = { top: '#000004', mid: '#04040e', bottom: '#0a0a1a', sunGlow: '#ffffff', glow: .05, clouds: 0, stars: true };
  const grade = { exposure: 1.05, sat: .9, contrast: 1.12, split: .08, shadowTint: '#222244', highTint: '#fff4e0', vig: .4, bloom: .3 };
  tbox(g, 500, .2, 500, M('#fff', { tex: ['dirt', '#8c8c92'] }), 0, -.3, 0, { tile: 8, cast: false });
  const r = rnd(9);
  for (let i = 0; i < 14; i++) { const x = -40 + r() * 80, z = -6 - r() * 50, rr = 1.5 + r() * 4; tbox(g, rr * 2, .02, rr * 2, M('#fff', { tex: ['dirt', '#6a6a72'] }), x, -.19, z, { tile: 2, cast: false }); }
  for (let i = 0; i < 26; i++) O('rock', g, -45 + r() * 90, -3 - r() * 60, { r: .3 + r() * 1.2, col: '#8a8a90' });
  O('rock', g, 3.4, -2.6, { r: .5, col: '#8a8a90' }); O('flagPole', g, -9, -9, { col: '#2f6fd8' });
  O('rocket', g, 18, -26, { col: '#d8d8e0', s: 1.2 });
  for (let i = 0; i < 6; i++) O('mountain', g, -200 + i * 80, -200 - r() * 30, { h: 18 + r() * 14, col: '#7a7a82' });
  sph(g, 5, glow('#6fa8ff', 1.1), -40, 70, -180, { cast: false });
  return { group: g, light, sky, grade, fogSpec: ['#05050c', 120, 520], marks: { ball: [3, -2], flag: [-9, -8], lander: [18, -24] }, center: [0, 0] };
}

export const LOCS2 = { moon, lot, airport, stadium, newsroom, lab, factory, school, diner, park, beach, harbour, station, desert, snowvillage, castle, museum, concert, supermarket, garage, launchpad, courtroom, bathroom, wallshop };
