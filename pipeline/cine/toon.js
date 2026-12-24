// Cartoon characters (drawn on canvas each frame, shown as billboards that cast real shadows in the 3D world).
// Fixed proportions, 24 expressions, a library of moves. Own channel design.
import * as THREE from 'three';
export const INK = '#1d1433';
export const PAL = { grape: '#6b4de6', mint: '#2fd6a3', tang: '#ff8a3d', lemon: '#ffd23f', berry: '#ff4f7b', sky: '#7fd3ff', cream: '#fff4e0', ink: INK, slate: '#3a3356', paper: '#fffaf0' };
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const ease = x => { x = clamp(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
const backOut = x => { x = clamp(x); const c = 1.9; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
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
  // acting poses (props: see PROP_OF / cast.prop)
  phone:  { L: [12, 8], R: [160, 178], emo: 'talk', tilt: 3, prop: 'phone' },
  write:  { L: [18, -55], R: [22, -70], emo: 'think', tilt: 5, scribble: 1, prop: 'contract' },
  count:  { L: [20, -70], R: [25, -60], emo: 'grin', tilt: 2, flick: 1, prop: 'money' },
  type:   { L: [22, -45], R: [22, -45], emo: 'think', tilt: 3, typing: 1, prop: 'laptop' },
  present:{ L: [12, 8], R: [85, 75], emo: 'grin', tilt: -3 },
  wave:   { L: [12, 8], R: [150, 165], emo: 'grin', tilt: -2, waveHand: 1 },
  angry:  { L: [25, 40], R: [25, 40], emo: 'angry', tilt: 0, shake: 1 },
  slam:   { L: [15, 10], R: [150, 160], emo: 'angry', tilt: 6, slam: 1 },
  fall:   { L: [120, 150], R: [120, 150], emo: 'shock', fall: 1 },
  dance:  { L: [100, 160], R: [60, 20], emo: 'grin', dance: 1 },
  cry:    { L: [35, 150], R: [35, 150], emo: 'cry', tilt: 8, slump: 1, shake: 1 },
  sleep:  { L: [8, 4], R: [8, 4], emo: 'sleep', tilt: 12, slump: 1 },
  // extended move library
  shrug:  { L: [30, 105], R: [30, 105], emo: 'confused', tilt: 4, shrug: 1 },
  clap:   { L: [35, -75], R: [35, -75], emo: 'excited', tilt: -2, clap: 1 },
  cross:  { L: [22, -118], R: [22, -112], emo: 'suspicious', tilt: -2 },
  hips:   { L: [48, -105], R: [48, -105], emo: 'proud', tilt: -4 },
  thumbs: { L: [12, 8], R: [70, 160], emo: 'grin', tilt: -3, thumb: 1 },
  scared: { L: [60, 150], R: [60, 150], emo: 'scared', tilt: 6, shake: 1 },
  bored:  { L: [6, 3], R: [6, 3], emo: 'bored', tilt: 7, slump: 1 },
  excited:{ L: [160, 175], R: [160, 175], emo: 'excited', jump: 1.2 },
  dizzy:  { L: [40, 30], R: [40, 30], emo: 'dizzy', tilt: 0, sway: 1 },
  wink:   { L: [12, 8], R: [70, 160], emo: 'wink', tilt: -4, thumb: 1 },
  suspicious: { L: [22, -118], R: [35, 150], emo: 'suspicious', tilt: 3 },
  determined: { L: [30, 70], R: [30, 70], emo: 'determined', tilt: -2 },
  proud:  { L: [48, -105], R: [48, -105], emo: 'proud', tilt: -6 },
  confused: { L: [12, 8], R: [40, 160], emo: 'confused', tilt: 7 },
  embarrassed: { L: [30, 150], R: [30, 150], emo: 'embarrassed', tilt: 8 },
  disgust:{ L: [20, 60], R: [60, 30], emo: 'disgust', tilt: 8 },
  surprised: { L: [40, 80], R: [40, 80], emo: 'surprised', jump: .3 },
  drive:  { L: [55, -40], R: [55, -40], emo: 'smile', tilt: 0, steer: 1 },
  sit:    { L: [18, -40], R: [18, -40], emo: 'smile', tilt: 0, sit: 1 },
  run:    { L: [12, 8], R: [12, 8], emo: 'determined', tilt: 0 },
};
// toon canvas width: wide enough that outstretched arms/hands never get clipped
const TW = 960, RES = 2;
export class Toon {
  constructor(id, look) {
    this.id = id; this.look = look;
    this.c = document.createElement('canvas'); this.c.width = TW * RES; this.c.height = 960 * RES; this.x = this.c.getContext('2d');
    this.tex = new THREE.CanvasTexture(this.c); this.tex.colorSpace = THREE.SRGBColorSpace;
    const s = (look.scale || 1) * 2.25;   // ~1.75 m tall character
    const geo = new THREE.PlaneGeometry(s * TW / 960, s); geo.translate(0, s / 2 - .06 * s, 0);
    this.mat = new THREE.MeshBasicMaterial({ map: this.tex, transparent: true, alphaTest: 0.03, depthWrite: true });
    this.mesh = new THREE.Mesh(geo, this.mat);
    this.mesh.customDepthMaterial = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, map: this.tex, alphaTest: .5 });
    // invisible twin that always faces the sun, so the character casts a full silhouette shadow
    this.caster = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ colorWrite: false, depthWrite: false, transparent: true, opacity: 0 }));
    this.caster.customDepthMaterial = this.mesh.customDepthMaterial; this.caster.castShadow = true;
    this.shadow = new THREE.Mesh(new THREE.CircleGeometry(0.42 * s / 2.25, 24), new THREE.MeshBasicMaterial({ color: 0x000000, transparent: true, opacity: .28, depthWrite: false }));
    this.shadow.rotation.x = -Math.PI / 2; this.shadow.scale.y = .42;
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
    if (P0.slam) { const a = 150 - 135 * Math.abs(Math.sin(t * 6.5)); P.R = [a, a + 12]; }
    if (P0.waveHand) P.R = [P.R[0], P.R[1] + Math.sin(t * 12) * 28];
    if (P0.dance) { const d = Math.sin(t * 8 + k); P.L = [100 + d * 50, 160 - d * 40]; P.R = [100 - d * 50, 160 + d * 40]; P.tilt = d * 8; }
    if (P0.typing || P0.scribble) { P.R = [P.R[0] + Math.sin(t * 17) * 5, P.R[1] + Math.sin(t * 23) * 9]; if (P0.typing) P.L = [P.L[0] + Math.cos(t * 19) * 5, P.L[1] + Math.cos(t * 21) * 9]; }
    if (P0.flick) P.R = [P.R[0] + Math.sin(t * 14) * 10, P.R[1] + Math.abs(Math.sin(t * 14)) * 25];
    if (P0.clap) { const c = Math.abs(Math.sin(t * 9)); P.L = [P.L[0] + c * 12, P.L[1] - 20 + c * 40]; P.R = [P.R[0] + c * 12, P.R[1] - 20 + c * 40]; }
    if (P0.shrug) { const c = Math.sin(Math.min(1, bk) * Math.PI); P.L = [P.L[0] + c * 10, P.L[1] + c * 15]; P.R = [P.R[0] + c * 10, P.R[1] + c * 15]; }
    if (P0.steer) { const c = Math.sin(t * 1.7 + k) * 8; P.L = [P.L[0] + c, P.L[1] - c]; P.R = [P.R[0] - c, P.R[1] + c]; }
    if (P0.sway) P.tilt = Math.sin(t * 3) * 10;
    const fp = P0.fall ? (bk < 1 ? ease(bk * 1.4) : 1) : 0;   // falling over backwards
    const walk = extra.walk || 0, walking = extra.walking ? 1 : 0;
    const hop = bk < 1 ? Math.sin(Math.min(1, bk) * Math.PI) * 34 : 0;           // little hop on every pose change
    const talkNod = mouth * 14, lean = Math.sin(t * 1.3 + k) * 2.5 + (walking ? 6 : 0);
    x.clearRect(0, 0, TW * RES, 960 * RES); x.save(); x.scale(RES, RES);
    // squash & stretch: stretch on the hop, squash when landing
    const sq = bk < 1 ? 1 + Math.sin(bk * Math.PI * 2) * .06 : 1 + Math.sin(t * 4.4 + k) * .012;
    if (facing < 0) { x.translate(TW, 0); x.scale(-1, 1); }
    const bob = Math.sin(t * 2.2 + k) * 9 + (walking ? -Math.abs(Math.sin(walk)) * 22 : 0), sh = P.shake ? Math.sin(t * 38) * 5 : 0;
    const jump = P.jump ? -Math.abs(Math.sin(t * 7 + k)) * 26 * P.jump : 0;
    const slump = P.slump ? 22 : 0;
    x.translate(TW / 2 + sh + 330 * fp, 900 + jump - hop * (1 - fp) + (walking ? bob * .6 : 0)); x.scale(1 / Math.sqrt(sq), sq); x.rotate(((P.tilt || 0) * (1 - fp) + lean * (1 - fp) - 80 * fp) * Math.PI / 180);
    x.lineJoin = x.lineCap = 'round';
    const ink = (w) => { x.lineWidth = w; x.strokeStyle = INK; };
    const wide = L.build === 'round' ? 1.25 : L.build === 'slim' ? .88 : 1;
    // legs
    const sit = P0.sit || extra.legs === false;
    for (const s of [-1, 1]) {
      if (extra.legs === false) break;
      const sw = walking ? Math.sin(walk + (s > 0 ? Math.PI : 0)) * .45 : 0, lift = walking ? Math.max(0, Math.sin(walk + (s > 0 ? Math.PI : 0))) * 14 : 0;
      x.save(); x.translate(s * 46, -175 - lift); x.rotate(sw); if (P0.sit) { x.rotate(-s * 0); x.translate(0, -30); x.scale(1, .55); }
      x.fillStyle = L.pants || PAL.slate; ink(9);
      rr(x, -30, 0, 60, 150, 24); x.fill(); x.stroke();
      x.fillStyle = L.shoes || INK; ellipse(x, s * 10 + 12, 153, 46, 24); x.fill(); x.stroke();
      x.restore();
    }
    // cape (behind the torso)
    if (L.cape) { x.fillStyle = L.cape; ink(9); x.beginPath(); x.moveTo(-100 * wide, -390 + bob * .3); x.lineTo(100 * wide, -390 + bob * .3); x.quadraticCurveTo(170 * wide, -150, 150 * wide + Math.sin(t * 3 + k) * 12, -40); x.lineTo(-150 * wide + Math.sin(t * 3 + k + 1) * 12, -40); x.quadraticCurveTo(-170 * wide, -150, -100 * wide, -390 + bob * .3); x.closePath(); x.fill(); x.stroke(); }
    // torso
    const ty = -400 + bob * .3 + slump, tw = 115 * wide;
    const O = L.outfit || '';
    if (O === 'dress' || O === 'skirt') { x.fillStyle = L.dress || L.shirt || PAL.berry; ink(9); x.beginPath(); x.moveTo(-tw * .9, -200); x.lineTo(tw * .9, -200); x.lineTo(tw * 1.12, -70); x.quadraticCurveTo(0, -55, -tw * 1.12, -70); x.closePath(); x.fill(); x.stroke(); }
    if (O === 'labcoat' || O === 'trench' || O === 'robe') { x.fillStyle = O === 'labcoat' ? '#f6f6f6' : (L.coat || (O === 'robe' ? '#23202c' : '#c9a27a')); ink(9); x.beginPath(); x.moveTo(-tw * .95, -200); x.lineTo(tw * .95, -200); x.lineTo(tw * 1.05, -80); x.lineTo(-tw * 1.05, -80); x.closePath(); x.fill(); x.stroke(); }
    x.fillStyle = L.shirt || PAL.mint; ink(10);
    x.beginPath(); x.moveTo(-tw, ty + 50); x.quadraticCurveTo(-tw - 8, ty - 10, -tw + 40, ty - 20); x.lineTo(tw - 40, ty - 20);
    x.quadraticCurveTo(tw + 8, ty - 10, tw, ty + 50); x.lineTo(tw * .92, -160); x.quadraticCurveTo(0, -140, -tw * .92, -160); x.closePath(); x.fill(); x.stroke();
    if (L.tie) { x.fillStyle = L.tie; x.beginPath(); x.moveTo(-16, ty - 18); x.lineTo(16, ty - 18); x.lineTo(24, ty + 120); x.lineTo(0, ty + 150); x.lineTo(-24, ty + 120); x.closePath(); x.fill(); ink(6); x.stroke(); }
    if (O === 'labcoat' || O === 'trench' || O === 'robe') { x.fillStyle = O === 'labcoat' ? '#f6f6f6' : (L.coat || (O === 'robe' ? '#23202c' : '#c9a27a')); for (const s of [-1, 1]) { x.beginPath(); x.moveTo(s * 26, ty - 20); x.lineTo(s * (tw - 30), ty - 20); x.quadraticCurveTo(s * (tw + 10), ty, s * (tw + 4), ty + 50); x.lineTo(s * tw * 1.02, -150); x.lineTo(s * 30, -150); x.lineTo(s * 20, ty + 120); x.closePath(); x.fill(); ink(8); x.stroke(); }
      if (O === 'labcoat') { x.fillStyle = '#7fd3ff'; rr(x, tw * .35, ty + 70, 40, 12, 4); x.fill(); x.fillStyle = PAL.berry; rr(x, tw * .42, ty + 50, 8, 30, 3); x.fill(); } }
    if (O === 'jersey') { x.fillStyle = L.stripe || '#fff'; for (const s of [-1, 1]) { x.fillRect(s > 0 ? tw - 46 : -tw + 6, ty + 5, 40, 14); } x.save(); if (facing < 0) x.scale(-1, 1); x.font = '110px Lucky'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.lineWidth = 10; x.strokeStyle = INK; x.strokeText(String(L.number ?? 10), 0, ty + 150); x.fillStyle = L.stripe || '#fff'; x.fillText(String(L.number ?? 10), 0, ty + 150); x.restore(); }
    if (O === 'apron') { x.fillStyle = L.apron || '#fff'; ink(7); rr(x, -tw * .6, ty + 40, tw * 1.2, (-110) - (ty + 40), 20); x.fill(); x.stroke(); x.beginPath(); x.moveTo(-tw * .45, ty + 40); x.lineTo(-30, ty - 18); x.moveTo(tw * .45, ty + 40); x.lineTo(30, ty - 18); x.stroke(); }
    if (O === 'uniform') { x.fillStyle = PAL.lemon; ink(6); star(x, -tw * .45, ty + 70, 22); x.fill(); x.stroke(); x.fillStyle = INK; x.fillRect(-tw * .92, -205, tw * 1.84, 22); x.fillStyle = PAL.lemon; x.fillRect(-14, -207, 28, 26); for (const s of [-1, 1]) { x.fillStyle = PAL.lemon; rr(x, s * (tw - 40) - 22, ty - 26, 44, 16, 5); x.fill(); } }
    if (O === 'hoodie') { x.fillStyle = 'rgba(0,0,0,.12)'; rr(x, -tw * .5, -260, tw, 60, 18); x.fill(); ink(5); x.beginPath(); x.moveTo(-18, ty - 10); x.lineTo(-22, ty + 70); x.moveTo(18, ty - 10); x.lineTo(22, ty + 70); x.stroke(); }
    if (O === 'overalls') { const oc = L.overalls || '#3b6fd8'; x.fillStyle = oc; ink(7); rr(x, -tw * .55, ty + 90, tw * 1.1, (-150) - (ty + 90), 14); x.fill(); x.stroke(); for (const s of [-1, 1]) { x.beginPath(); x.moveTo(s * tw * .45, ty + 95); x.lineTo(s * tw * .62, ty - 18); x.lineWidth = 22; x.strokeStyle = oc; x.stroke(); } x.fillStyle = PAL.lemon; for (const s of [-1, 1]) { ellipse(x, s * tw * .42, ty + 104, 9, 9); x.fill(); } }
    if (O === 'stripes') { x.save(); x.beginPath(); x.moveTo(-tw, ty + 50); x.lineTo(-tw + 40, ty - 20); x.lineTo(tw - 40, ty - 20); x.lineTo(tw, ty + 50); x.lineTo(tw * .92, -160); x.lineTo(-tw * .92, -160); x.closePath(); x.clip(); x.fillStyle = INK; for (let i = -3; i <= 3; i++) x.fillRect(i * 40 - 10, ty - 30, 20, 300); x.restore(); }
    if (O === 'spacesuit') { x.fillStyle = '#d8dee8'; ink(6); rr(x, -tw * .45, ty + 50, tw * .9, 80, 12); x.fill(); x.stroke(); x.fillStyle = PAL.berry; rr(x, -tw * .3, ty + 70, 26, 26, 6); x.fill(); x.fillStyle = PAL.sky; rr(x, -tw * .05, ty + 70, 26, 26, 6); x.fill(); x.fillStyle = PAL.lemon; rr(x, tw * .2, ty + 70, 26, 26, 6); x.fill(); }
    if (L.vest) { x.fillStyle = L.vest; for (const s of [-1, 1]) { x.beginPath(); x.moveTo(s * 24, ty - 18); x.lineTo(s * (tw - 26), ty - 18); x.lineTo(s * tw * .93, -165); x.lineTo(s * 8, -150); x.closePath(); x.fill(); ink(7); x.stroke(); } }
    if (L.bowtie) { x.fillStyle = L.bowtie; ink(6); x.beginPath(); x.moveTo(0, ty - 8); x.lineTo(-34, ty - 26); x.lineTo(-34, ty + 10); x.closePath(); x.moveTo(0, ty - 8); x.lineTo(34, ty - 26); x.lineTo(34, ty + 10); x.closePath(); x.fill(); x.stroke(); }
    if (L.scarf) { x.fillStyle = L.scarf; ink(7); rr(x, -tw * .55, ty - 34, tw * 1.1, 40, 20); x.fill(); x.stroke(); rr(x, tw * .2, ty - 10, 34, 110, 12); x.fill(); x.stroke(); }
    if (L.necklace) { x.strokeStyle = L.necklace; x.lineWidth = 7; x.beginPath(); x.arc(0, ty - 40, 60, Math.PI * .2, Math.PI * .8); x.stroke(); }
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
      x.lineWidth = 38; x.strokeStyle = O === 'labcoat' ? '#f6f6f6' : (O === 'trench' || O === 'robe') ? (L.coat || (O === 'robe' ? '#23202c' : '#c9a27a')) : (L.jacket || L.shirt || PAL.mint); x.beginPath(); x.moveTo(sx, sy); x.lineTo(ex, ey); x.lineTo(hx, hy); x.stroke();
      x.fillStyle = L.skin; ink(8); ellipse(x, hx, hy, 28, 28); x.fill(); x.stroke();
      if (P0.thumb && side > 0) { x.save(); x.translate(hx, hy); rr(x, -9, -62, 18, 42, 9); x.fill(); x.stroke(); x.restore(); }
      hands[side] = [hx, hy];
      return [hx, hy];
    };
    const hands = {};
    const arms = () => { arm(-1, P.L); return arm(1, P.R); };
    // head
    const hy = ty - 190 + bob * .6 + talkNod * Math.sin(t * 9), hr = 150 * (L.head || 1);
    const drawHead = () => {
      x.save(); x.translate(0, hy); x.rotate((Math.sin(t * 1.7 + k * .5) * 3 + mouth * Math.sin(t * 7) * 4) * Math.PI / 180);
      if (L.hair && L.hairStyle === 'long') { x.fillStyle = L.hair; ink(10); rr(x, -hr * 1.02, -hr * .6, hr * 2.04, hr * 1.55, 60); x.fill(); x.stroke(); }
      if (L.hair && L.hairStyle === 'afro') { x.fillStyle = L.hair; ink(10); ellipse(x, 0, -hr * .25, hr * 1.42, hr * 1.25); x.fill(); x.stroke(); }
      if (L.hair && L.hairStyle === 'bob') { x.fillStyle = L.hair; ink(10); rr(x, -hr * 1.12, -hr * 1.1, hr * 2.24, hr * 1.85, 90); x.fill(); x.stroke(); }
      if (L.hair && L.hairStyle === 'ponytail') { x.fillStyle = L.hair; ink(10); x.beginPath(); x.ellipse(hr * 1.05, hr * .1 + Math.sin(t * 5) * 6, hr * .28, hr * .62, .35 + Math.sin(t * 4) * .08, 0, Math.PI * 2); x.fill(); x.stroke(); }
      x.fillStyle = L.skin; ink(11); ellipse(x, -hr * .98, 10, 26, 36); x.fill(); x.stroke(); ellipse(x, hr * .98, 10, 26, 36); x.fill(); x.stroke();
      ellipse(x, 0, 0, hr, hr * 1.08); x.fill(); x.stroke();
      hair(x, L, hr);
      face(x, L, extra.emo || P.emo, t, mouth, hr, k, extra);
      if (L.hat) hat(x, typeof L.hat === 'string' ? { type: L.hat } : L.hat, hr);
      if (L.earrings) { x.fillStyle = L.earrings; ink(5); ellipse(x, -hr * .98, 52, 11, 11); x.fill(); x.stroke(); ellipse(x, hr * .98, 52, 11, 11); x.fill(); x.stroke(); }
      if (L.glasses) { ink(8); x.fillStyle = 'rgba(255,255,255,.18)'; for (const s of [-1, 1]) { rr(x, s * 55 - 45, -40, 90, 70, 18); x.fill(); x.stroke(); } x.beginPath(); x.moveTo(-10, -12); x.lineTo(10, -12); x.stroke(); }
      if (P.sweat) { x.fillStyle = '#7fd3ff'; ink(5); const sy = (t * 120) % 80; x.beginPath(); x.moveTo(hr * .8, -60 + sy); x.quadraticCurveTo(hr * .8 + 22, -20 + sy, hr * .8, -10 + sy); x.quadraticCurveTo(hr * .8 - 22, -20 + sy, hr * .8, -60 + sy); x.fill(); x.stroke(); }
      x.restore();
    };
    const pr = extra.prop || P0.prop;
    if (pr === 'guitar' || pr === 'laptop' || pr === 'popcorn') { arms(); drawHead(); drawProp(x, pr, 0, ty + (pr === 'guitar' ? 170 : 175), t, hands, facing); }
    else if (P.palm) { arm(-1, P.L); drawHead(); arm(1, P.R); }
    else if (pose === 'think' || pose === 'smug' || pose === 'laugh' || pose === 'phone' || pose === 'cry') { drawHead(); arms(); }
    else { arms(); drawHead(); }
    if (pr && pr !== 'guitar' && pr !== 'laptop' && pr !== 'popcorn' && hands[1]) {
      const [hx, hy] = hands[1];
      if (pr === 'contract' || pr === 'paper') { const [lx, ly] = hands[-1] || [hx, hy]; drawProp(x, pr, (hx + lx) / 2, (hy + ly) / 2 + 30, t, hands, facing); }
      else drawProp(x, pr, hx, hy, t, hands, facing);
    }
    if ((extra.emo || P.emo) === 'sleep') { x.font = '70px Lucky'; x.fillStyle = PAL.sky; x.strokeStyle = INK; x.lineWidth = 8; const z = (t * .8) % 1; x.strokeText('Z', 140 + z * 60, hy - 180 - z * 90); x.fillText('Z', 140 + z * 60, hy - 180 - z * 90); }
    if (fp > .9) { for (let i = 0; i < 3; i++) { const a = t * 4 + i * 2.1; x.fillStyle = PAL.lemon; ink(5); star(x, Math.cos(a) * 110, hy - 40 + Math.sin(a) * 30, 18); x.fill(); x.stroke(); } }
    x.restore();
    this.tex.needsUpdate = true;
  }
}
function rr(x, a, b, w, h, r) { x.beginPath(); x.roundRect(a, b, w, h, r); }
function star(x, cx, cy, r) { x.beginPath(); for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, q = i % 2 ? r * .45 : r; x.lineTo(cx + Math.cos(a) * q, cy + Math.sin(a) * q); } x.closePath(); }
function hat(x, H, hr) {
  const c = H.color || PAL.berry, top = -hr * 1.0; x.lineWidth = 9; x.strokeStyle = INK; x.fillStyle = c;
  const T = H.type;
  if (T === 'cap') { x.beginPath(); x.ellipse(0, top + hr * .38, hr * 1.02, hr * .62, 0, Math.PI, 0); x.closePath(); x.fill(); x.stroke(); x.beginPath(); x.ellipse(hr * .75, top + hr * .38, hr * .62, hr * .14, 0, 0, Math.PI * 2); x.fill(); x.stroke(); }
  else if (T === 'top') { x.fillStyle = H.color || INK; rr(x, -hr * .62, top - hr * .95, hr * 1.24, hr * 1.1, 10); x.fill(); x.stroke(); x.beginPath(); x.ellipse(0, top + hr * .15, hr * 1.05, hr * .16, 0, 0, Math.PI * 2); x.fill(); x.stroke(); x.fillStyle = PAL.berry; x.fillRect(-hr * .6, top - hr * .12, hr * 1.2, hr * .2); }
  else if (T === 'chef') { x.fillStyle = '#fff'; rr(x, -hr * .7, top - hr * .2, hr * 1.4, hr * .5, 10); x.fill(); x.stroke(); for (const d of [-.45, 0, .45]) { ellipse(x, d * hr, top - hr * .45, hr * .38, hr * .36); x.fill(); x.stroke(); } x.fillStyle = '#fff'; x.fillRect(-hr * .66, top - hr * .35, hr * 1.32, hr * .4); }
  else if (T === 'beanie') { x.beginPath(); x.ellipse(0, top + hr * .4, hr * 1.04, hr * .8, 0, Math.PI, 0); x.closePath(); x.fill(); x.stroke(); rr(x, -hr * 1.05, top + hr * .25, hr * 2.1, hr * .3, 14); x.fill(); x.stroke(); x.fillStyle = '#fff'; ellipse(x, 0, top - hr * .45, hr * .2, hr * .2); x.fill(); x.stroke(); }
  else if (T === 'cowboy') { x.fillStyle = H.color || '#a0703f'; x.beginPath(); x.ellipse(0, top + hr * .25, hr * 1.6, hr * .25, 0, 0, Math.PI * 2); x.fill(); x.stroke(); rr(x, -hr * .6, top - hr * .6, hr * 1.2, hr * .9, 40); x.fill(); x.stroke(); }
  else if (T === 'hardhat') { x.fillStyle = H.color || PAL.lemon; x.beginPath(); x.ellipse(0, top + hr * .4, hr * .98, hr * .85, 0, Math.PI, 0); x.closePath(); x.fill(); x.stroke(); rr(x, -hr * 1.2, top + hr * .32, hr * 2.4, hr * .18, 8); x.fill(); x.stroke(); }
  else if (T === 'crown') { x.fillStyle = H.color || PAL.lemon; x.beginPath(); x.moveTo(-hr * .7, top + hr * .1); for (let i = 0; i <= 4; i++) { x.lineTo(-hr * .7 + i * hr * .35, top - hr * (i % 2 ? .1 : .55)); } x.lineTo(hr * .7, top + hr * .1); x.closePath(); x.fill(); x.stroke(); }
  else if (T === 'beret') { x.beginPath(); x.ellipse(-hr * .15, top + hr * .05, hr * .95, hr * .3, -.15, 0, Math.PI * 2); x.fill(); x.stroke(); }
  else if (T === 'party') { x.beginPath(); x.moveTo(-hr * .45, top + hr * .2); x.lineTo(0, top - hr * .9); x.lineTo(hr * .45, top + hr * .2); x.closePath(); x.fill(); x.stroke(); x.fillStyle = PAL.lemon; ellipse(x, 0, top - hr * .95, 18, 18); x.fill(); x.stroke(); }
  else if (T === 'headset') { x.strokeStyle = INK; x.lineWidth = 16; x.beginPath(); x.arc(0, 0, hr * 1.06, Math.PI * 1.05, Math.PI * 1.95); x.stroke(); x.fillStyle = H.color || INK; rr(x, hr * .9, -30, 40, 70, 12); x.fill(); x.lineWidth = 8; x.beginPath(); x.moveTo(hr * .95, 30); x.quadraticCurveTo(hr * .8, 100, hr * .35, 95); x.stroke(); }
  else if (T === 'police' || T === 'pilot' || T === 'captain') { x.fillStyle = H.color || (T === 'police' ? '#1f2a4a' : T === 'pilot' ? '#1d1d24' : '#ffffff'); rr(x, -hr * .95, top - hr * .3, hr * 1.9, hr * .55, 14); x.fill(); x.stroke(); x.fillStyle = INK; x.beginPath(); x.ellipse(hr * .2, top + hr * .25, hr * 1.0, hr * .16, 0, 0, Math.PI); x.fill(); x.stroke(); x.fillStyle = PAL.lemon; ellipse(x, 0, top - hr * .05, 16, 16); x.fill(); x.stroke(); if (T === 'captain') { x.fillStyle = '#1d1d24'; x.fillRect(-hr * .95, top + hr * .1, hr * 1.9, 14); } }
  else if (T === 'straw') { x.fillStyle = H.color || '#e8c870'; x.beginPath(); x.ellipse(0, top + hr * .2, hr * 1.7, hr * .3, 0, 0, Math.PI * 2); x.fill(); x.stroke(); x.beginPath(); x.ellipse(0, top + hr * .05, hr * .8, hr * .6, 0, Math.PI, 0); x.closePath(); x.fill(); x.stroke(); x.fillStyle = PAL.berry; x.fillRect(-hr * .78, top - hr * .05, hr * 1.56, 16); }
  else if (T === 'grad') { x.fillStyle = H.color || INK; x.beginPath(); x.moveTo(-hr * 1.2, top - hr * .2); x.lineTo(0, top - hr * .55); x.lineTo(hr * 1.2, top - hr * .2); x.lineTo(0, top + hr * .15); x.closePath(); x.fill(); x.stroke(); rr(x, -hr * .6, top - hr * .1, hr * 1.2, hr * .45, 8); x.fill(); x.stroke(); x.strokeStyle = PAL.lemon; x.lineWidth = 8; x.beginPath(); x.moveTo(0, top - hr * .2); x.lineTo(hr * 1.0, top); x.lineTo(hr * 1.0, top + hr * .5); x.stroke(); }
  else if (T === 'wizard') { x.fillStyle = H.color || '#4a3aa8'; x.beginPath(); x.moveTo(-hr * .75, top + hr * .25); x.quadraticCurveTo(0, top - hr * .5, hr * .35, top - hr * 1.5); x.lineTo(hr * .75, top + hr * .25); x.closePath(); x.fill(); x.stroke(); x.beginPath(); x.ellipse(0, top + hr * .28, hr * 1.25, hr * .2, 0, 0, Math.PI * 2); x.fill(); x.stroke(); x.fillStyle = PAL.lemon; star(x, 0, top - hr * .3, 18); x.fill(); }
  else if (T === 'bubble') { x.fillStyle = 'rgba(190,225,255,.28)'; x.lineWidth = 10; ellipse(x, 0, 0, hr * 1.35, hr * 1.35); x.fill(); x.stroke(); x.strokeStyle = 'rgba(255,255,255,.8)'; x.lineWidth = 12; x.beginPath(); x.arc(0, 0, hr * 1.12, Math.PI * 1.15, Math.PI * 1.45); x.stroke(); x.fillStyle = '#d8dee8'; x.strokeStyle = INK; x.lineWidth = 9; rr(x, -hr * 1.0, hr * 1.15, hr * 2.0, hr * .35, 14); x.fill(); x.stroke(); }
  else if (T === 'bow') { x.fillStyle = H.color || PAL.berry; x.beginPath(); x.moveTo(hr * .5, top + hr * .1); x.lineTo(hr * .1, top - hr * .2); x.lineTo(hr * .1, top + hr * .35); x.closePath(); x.moveTo(hr * .5, top + hr * .1); x.lineTo(hr * .9, top - hr * .2); x.lineTo(hr * .9, top + hr * .35); x.closePath(); x.fill(); x.stroke(); }
  else if (T === 'bandana') { x.fillStyle = H.color || PAL.berry; x.beginPath(); x.ellipse(0, top + hr * .45, hr * 1.04, hr * .7, 0, Math.PI, 0); x.closePath(); x.fill(); x.stroke(); x.beginPath(); x.moveTo(-hr * .95, top + hr * .4); x.lineTo(-hr * 1.35, top + hr * .75); x.lineTo(-hr * 1.1, top + hr * .2); x.fill(); x.stroke(); x.fillStyle = '#fff'; for (const d of [-.5, 0, .5]) { ellipse(x, d * hr, top + hr * .05, 7, 7); x.fill(); } }
  else if (T === 'earmuffs') {   // 2027-02 Vorrat (earmuffs story): wire band over the head + two fluffy fur pads on the ears
    x.strokeStyle = INK; x.lineWidth = 14; x.beginPath(); x.arc(0, 0, hr * 1.08, Math.PI * 1.02, Math.PI * 1.98); x.stroke(); x.strokeStyle = '#9aa0a8'; x.lineWidth = 7; x.beginPath(); x.arc(0, 0, hr * 1.08, Math.PI * 1.02, Math.PI * 1.98); x.stroke();
    x.strokeStyle = INK; x.lineWidth = 8; x.fillStyle = H.color || '#8a5a32'; for (const s of [-1, 1]) { ellipse(x, s * hr * 1.0, hr * .05, hr * .34, hr * .42); x.fill(); x.stroke(); x.strokeStyle = 'rgba(255,255,255,.35)'; x.lineWidth = 5; for (let i = -1; i <= 1; i++) { x.beginPath(); x.moveTo(s * hr * 1.0 - 12, hr * .05 + i * 18); x.lineTo(s * hr * 1.0 + 6, hr * .05 + i * 18 - 6); x.stroke(); } x.strokeStyle = INK; x.lineWidth = 8; } }
  else if (T === 'helmet') { x.beginPath(); x.ellipse(0, top + hr * .55, hr * 1.1, hr * 1.0, 0, Math.PI, 0); x.closePath(); x.fill(); x.stroke(); x.fillStyle = '#fff'; x.fillRect(-10, top - hr * .42, 20, hr * .95); }
}
function drawProp(x, pr, px, py, t, hands, facing = 1) {
  x.save(); x.translate(px, py); x.lineWidth = 7; x.strokeStyle = INK; x.lineJoin = 'round';
  const label = (txt, w, h, bg, fg) => { x.fillStyle = bg; rr(x, -w / 2, -h / 2, w, h, 10); x.fill(); x.stroke(); if (facing < 0) x.scale(-1, 1); x.fillStyle = fg; x.font = `${Math.min(h * .5, 60)}px Lucky`; x.textAlign = 'center'; x.textBaseline = 'middle'; let f = Math.min(h * .5, 60); while (x.measureText(txt).width > w * .86 && f > 14) { f -= 2; x.font = `${f}px Lucky`; } x.fillText(txt, 0, 3); };
  const [name, arg, arg2] = pr.split(':');
  if (name === 'phone') { x.rotate(-.2); x.fillStyle = INK; rr(x, -26, -50, 52, 100, 12); x.fill(); x.fillStyle = PAL.sky; rr(x, -19, -40, 38, 72, 6); x.fill(); }
  else if (name === 'money') { for (let i = 0; i < 4; i++) { x.fillStyle = '#7ccf7a'; rr(x, -60 + i * 3, -30 - i * 8, 120, 56, 6); x.fill(); x.stroke(); } x.fillStyle = '#2e7d32'; x.font = '44px Lucky'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText('$', 9, -52); }
  else if (name === 'contract' || name === 'paper') { x.rotate(-.08); x.fillStyle = '#fff'; rr(x, -75, -95, 150, 190, 8); x.fill(); x.stroke(); x.strokeStyle = '#b7b0c9'; x.lineWidth = 5; for (let i = 0; i < 5; i++) { x.beginPath(); x.moveTo(-55, -65 + i * 26); x.lineTo(55, -65 + i * 26); x.stroke(); } if (name === 'contract') { x.strokeStyle = PAL.berry; x.beginPath(); x.moveTo(-50, 70); for (let i = 0; i < 6; i++) x.lineTo(-50 + i * 18, 70 + (i % 2 ? -10 : 6)); x.stroke(); } }
  else if (name === 'cheque') { x.rotate(-.1); label(arg || '$$$', 230, 100, '#d8f5d0', '#2e7d32'); }
  else if (name === 'sign') { x.fillStyle = '#8a5a3c'; x.fillRect(-8, -20, 16, 160); x.translate(0, -110); label(arg || '!', 300, 160, '#fff', INK); }
  else if (name === 'mic') { x.fillStyle = INK; rr(x, -12, -10, 24, 90, 8); x.fill(); x.fillStyle = '#c9c9d6'; ellipse(x, 0, -30, 30, 30); x.fill(); x.stroke(); }
  else if (name === 'trophy') { x.fillStyle = PAL.lemon; x.beginPath(); x.moveTo(-55, -120); x.lineTo(55, -120); x.quadraticCurveTo(50, -40, 0, -30); x.quadraticCurveTo(-50, -40, -55, -120); x.fill(); x.stroke(); rr(x, -12, -32, 24, 40, 4); x.fill(); x.stroke(); rr(x, -45, 6, 90, 26, 6); x.fill(); x.stroke(); }
  else if (name === 'briefcase') { x.fillStyle = '#7a4a2a'; rr(x, -80, 20, 160, 110, 14); x.fill(); x.stroke(); x.lineWidth = 9; x.beginPath(); x.moveTo(-25, 22); x.lineTo(-25, 0); x.lineTo(25, 0); x.lineTo(25, 22); x.stroke(); }
  else if (name === 'coffee') { x.fillStyle = '#fff'; rr(x, -32, -70, 64, 80, 10); x.fill(); x.stroke(); x.fillStyle = PAL.tang; x.fillRect(-32, -45, 64, 22); x.strokeStyle = 'rgba(255,255,255,.8)'; x.lineWidth = 6; const w = Math.sin(t * 4) * 8; x.beginPath(); x.moveTo(-8, -85); x.quadraticCurveTo(-18 + w, -110, -6, -135); x.moveTo(10, -85); x.quadraticCurveTo(0 - w, -110, 12, -135); x.stroke(); }
  else if (name === 'ball') { x.fillStyle = PAL.tang; ellipse(x, 0, -50, 50, 50); x.fill(); x.stroke(); x.beginPath(); x.moveTo(-50, -50); x.lineTo(50, -50); x.moveTo(0, -100); x.lineTo(0, 0); x.stroke(); }
  else if (name === 'foamball') {   // 2026-12-23 (Nerf long video, own drawing): soft foam ball with tiny pores that squishes; arg = color, 'rock' = grey-brown lumpy foam rock (Caveman game)
    const rock = arg === 'rock', c = rock ? '#a39484' : (arg || PAL.tang), sq = 1 + Math.sin(t * 5) * .05; x.save(); x.translate(0, -50); x.scale(1 / sq, sq); x.fillStyle = c; x.beginPath();
    if (rock) { for (let i = 0; i < 11; i++) { const a = i / 11 * Math.PI * 2, r = 50 + (i % 3 - 1) * 8; x.lineTo(Math.cos(a) * r, Math.sin(a) * r * .85); } x.closePath(); } else x.arc(0, 0, 52, 0, Math.PI * 2);
    x.fill(); x.stroke(); x.fillStyle = 'rgba(0,0,0,.18)'; for (const [dx, dy, r] of [[-22, -18, 5], [10, -30, 4], [26, 6, 6], [-8, 14, 5], [-30, 18, 4], [8, 32, 4], [34, -16, 3], [-4, -4, 3]]) { ellipse(x, dx, dy, r, r * .8); x.fill(); } x.fillStyle = 'rgba(255,255,255,.4)'; ellipse(x, -20, -28, 14, 8); x.fill(); x.restore(); }
  else if (name === 'book') { x.rotate(-.15); x.fillStyle = arg || PAL.grape; rr(x, -60, -80, 120, 150, 8); x.fill(); x.stroke(); x.fillStyle = '#fff'; x.fillRect(-50, 62, 106, 8); }
  else if (name === 'bag') { x.fillStyle = '#c9a27a'; x.beginPath(); x.ellipse(0, 70, 75, 70, 0, 0, Math.PI * 2); x.fill(); x.stroke(); x.fillStyle = '#2e7d32'; x.font = '70px Lucky'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText('$', 0, 78); }
  else if (name === 'clapper') { x.rotate(-.2); x.fillStyle = INK; rr(x, -80, -40, 160, 100, 8); x.fill(); x.save(); x.translate(-80, -40); x.rotate(-.25 - Math.abs(Math.sin(t * 6)) * .3); x.fillStyle = '#fff'; x.fillRect(0, -24, 160, 24); x.fillStyle = INK; for (let i = 0; i < 4; i++) x.fillRect(10 + i * 40, -24, 20, 24); x.restore(); }
  else if (name === 'golfclub') {   // 2027-06 Reserve Batch J (Shepard moon golf story, own drawing): 6-iron on a stick, grip in hand, head swings; arg 'swing' = swings back and forth
    const a = arg === 'swing' ? Math.sin(t * 5) * .7 : Math.sin(t * 2) * .05; x.rotate(a);
    x.lineCap = 'round'; x.strokeStyle = INK; x.lineWidth = 15; x.beginPath(); x.moveTo(-6, -40); x.lineTo(34, 150); x.stroke();
    x.strokeStyle = '#c9ced6'; x.lineWidth = 7; x.beginPath(); x.moveTo(-6, -40); x.lineTo(34, 150); x.stroke();
    x.strokeStyle = INK; x.lineWidth = 20; x.beginPath(); x.moveTo(-6, -40); x.lineTo(2, -2); x.stroke(); x.strokeStyle = '#2a2a2e'; x.lineWidth = 12; x.beginPath(); x.moveTo(-6, -40); x.lineTo(2, -2); x.stroke();
    x.fillStyle = '#c9ced6'; x.strokeStyle = INK; x.lineWidth = 6; x.beginPath(); x.moveTo(26, 142); x.lineTo(84, 160); x.lineTo(80, 188); x.lineTo(24, 176); x.closePath(); x.fill(); x.stroke(); x.lineCap = 'butt'; }
  else if (name === 'camera') {   // 2027-06 Reserve Batch J (monkey selfie story, own drawing): chunky black camera with big lens, flash blinks
    x.rotate(-.05); x.fillStyle = '#2a2a30'; rr(x, -78, -105, 156, 92, 14); x.fill(); x.stroke(); x.fillStyle = '#44444c'; rr(x, -42, -128, 52, 26, 8); x.fill(); x.stroke();
    x.fillStyle = '#1d1433'; ellipse(x, 0, -58, 42, 42); x.fill(); x.stroke(); x.fillStyle = '#4a6fb0'; ellipse(x, 0, -58, 30, 30); x.fill(); x.fillStyle = 'rgba(255,255,255,.7)'; ellipse(x, -10, -68, 8, 8); x.fill();
    x.fillStyle = (t * 2 % 1) < .15 ? '#ffffff' : '#ffd23f'; ellipse(x, 56, -88, 9, 9); x.fill(); x.stroke(); }
  else if (name === 'monkey') {   // 2027-06 Reserve Batch J (monkey selfie story, own drawing): crested black macaque held up, big toothy grin, blinks, crest bobs
    const bl = (t % 3.2) < .12, bob = Math.sin(t * 4) * 4; x.rotate(Math.sin(t * 2.2) * .06);
    x.fillStyle = '#2b2222'; ellipse(x, 0, -66, 52, 62); x.fill(); x.stroke();
    x.fillStyle = '#4a3a34'; ellipse(x, 0, -52, 32, 40); x.fill();
    for (const s of [-1, 1]) { x.fillStyle = '#2b2222'; ellipse(x, s * 52, -138, 17, 17); x.fill(); x.stroke(); x.fillStyle = '#d9a07a'; ellipse(x, s * 52, -138, 9, 9); x.fill(); }
    x.fillStyle = '#2b2222'; ellipse(x, 0, -134, 44, 40); x.fill(); x.stroke();
    x.fillStyle = '#1b1414'; x.beginPath(); x.moveTo(-18, -166); x.lineTo(-8, -196 + bob); x.lineTo(0, -168); x.lineTo(10, -200 - bob); x.lineTo(20, -166); x.closePath(); x.fill(); x.stroke();
    x.fillStyle = '#d9a07a'; ellipse(x, 0, -124, 29, 26); x.fill(); x.stroke();
    x.fillStyle = '#fff'; if (bl) { x.fillStyle = INK; x.fillRect(-22, -140, 14, 3); x.fillRect(8, -140, 14, 3); } else { for (const s of [-1, 1]) { x.fillStyle = '#fff'; ellipse(x, s * 14, -140, 9, 10); x.fill(); x.stroke(); x.fillStyle = INK; ellipse(x, s * 14 + 1, -139, 4, 5); x.fill(); } }
    x.fillStyle = '#7a4a3a'; ellipse(x, 0, -128, 6, 4); x.fill(); x.fillStyle = '#fff'; x.beginPath(); x.moveTo(-22, -116); x.quadraticCurveTo(0, -92, 22, -116); x.closePath(); x.fill(); x.stroke();
    x.strokeStyle = INK; x.lineWidth = 3; for (const d of [-9, 0, 9]) { x.beginPath(); x.moveTo(d, -113); x.lineTo(d, -103); x.stroke(); } x.lineWidth = 7;
    x.fillStyle = '#2b2222'; for (const s of [-1, 1]) { ellipse(x, s * 44, -76, 12, 22); x.fill(); x.stroke(); } }
  else if (name === 'pencil') {   // 2027-06 Reserve Batch J (eraser story, own drawing): yellow pencil with pink eraser in a metal band; arg 'loose' = separate eraser lying beside it
    x.rotate(.35 + Math.sin(t * 2.4) * .06);
    x.fillStyle = '#ffd23f'; rr(x, -13, -150, 26, 140, 3); x.fill(); x.stroke(); x.fillStyle = '#e8b800'; x.fillRect(-4, -146, 8, 132);
    x.fillStyle = '#f2d8b0'; x.beginPath(); x.moveTo(-13, -10); x.lineTo(13, -10); x.lineTo(0, 24); x.closePath(); x.fill(); x.stroke(); x.fillStyle = INK; x.beginPath(); x.moveTo(-4, 8); x.lineTo(4, 8); x.lineTo(0, 24); x.closePath(); x.fill();
    if (arg !== 'noeraser') { x.fillStyle = '#c9ced6'; rr(x, -14, -172, 28, 24, 3); x.fill(); x.stroke(); x.fillStyle = '#ff7fa0'; rr(x, -13, -200, 26, 30, 8); x.fill(); x.stroke(); } }
  else if (name === 'pen') { x.rotate(.5); x.fillStyle = PAL.grape; rr(x, -8, -60, 16, 80, 5); x.fill(); x.stroke(); }
  else if (name === 'tablet') { x.fillStyle = INK; rr(x, -70, -100, 140, 190, 14); x.fill(); x.fillStyle = PAL.sky; rr(x, -58, -86, 116, 162, 6); x.fill(); }
  else if (name === 'laptop') { x.fillStyle = '#c9c9d6'; x.beginPath(); x.moveTo(-150, 0); x.lineTo(150, 0); x.lineTo(170, 30); x.lineTo(-170, 30); x.closePath(); x.fill(); x.stroke(); x.fillStyle = '#9a9ab0'; rr(x, -140, -170, 280, 172, 12); x.fill(); x.stroke(); x.fillStyle = '#fff'; ellipse(x, 0, -85, 18, 18); x.fill(); }
  else if (name === 'guitar') { x.rotate(-.6); x.fillStyle = PAL.tang; ellipse(x, 0, 40, 85, 75); x.fill(); x.stroke(); ellipse(x, 0, -45, 65, 55); x.fill(); x.stroke(); x.fillStyle = INK; ellipse(x, 0, 10, 22, 22); x.fill(); x.fillStyle = '#7a4a2a'; rr(x, -12, -250, 24, 200, 6); x.fill(); x.stroke(); }
  else if (name === 'popcorn') { x.fillStyle = '#fff'; x.beginPath(); x.moveTo(-70, -60); x.lineTo(70, -60); x.lineTo(55, 60); x.lineTo(-55, 60); x.closePath(); x.fill(); x.stroke(); x.fillStyle = PAL.berry; for (const d of [-40, 0, 40]) x.fillRect(d - 10, -58, 20, 116); x.fillStyle = '#fff3c4'; for (let i = 0; i < 7; i++) { ellipse(x, -55 + i * 18, -70 - (i % 2) * 14, 18, 16); x.fill(); x.stroke(); } }
  else if (name === 'potato') { x.rotate(-.1); x.fillStyle = '#c8955a'; x.beginPath(); x.ellipse(0, -55, 62, 78, .15, 0, Math.PI * 2); x.fill(); x.stroke(); x.fillStyle = '#a8743f'; for (const [dx, dy] of [[-30, -100], [28, -20], [-22, -10], [35, -95]]) { ellipse(x, dx, dy, 6, 4); x.fill(); }
    if (arg !== 'plain') { for (const s of [-1, 1]) { x.fillStyle = '#fff'; ellipse(x, s * 22, -78, 16, 16); x.fill(); x.stroke(); x.fillStyle = INK; ellipse(x, s * 22 + 3, -76, 7, 7); x.fill(); } x.fillStyle = PAL.tang; ellipse(x, 0, -52, 14, 12); x.fill(); x.stroke(); x.fillStyle = PAL.berry; x.beginPath(); x.ellipse(0, -24, 24, 11, 0, 0, Math.PI); x.fill(); x.stroke(); } }
  else if (name === 'gamebox') { x.rotate(-.06); x.fillStyle = arg || '#f4f0e0'; rr(x, -95, -120, 190, 120, 8); x.fill(); x.stroke(); x.fillStyle = '#e03a3a'; rr(x, -80, -95, 160, 50, 6); x.fill(); x.fillStyle = '#fff'; x.font = '30px Lucky'; x.textAlign = 'center'; x.textBaseline = 'middle'; if (facing < 0) x.scale(-1, 1); x.fillText('GAME', 0, -69); }
  else if (name === 'spinner') { x.rotate(-.08); x.fillStyle = '#fbfbf6'; rr(x, -85, -170, 170, 170, 12); x.fill(); x.stroke(); const C = ['#e03a3a', '#2a6fd8', '#ffd23f', '#2fa050']; for (let q = 0; q < 4; q++) { const cx = q % 2 ? 40 : -40, cy = q < 2 ? -125 : -45; for (let k = 0; k < 4; k++) { x.fillStyle = C[k]; ellipse(x, cx + (k % 2 ? 13 : -13), cy + (k < 2 ? -13 : 13), 10, 10); x.fill(); } } x.strokeStyle = INK; x.lineWidth = 8; const a = t * 6; x.beginPath(); x.moveTo(0, -85); x.lineTo(Math.cos(a) * 70, -85 + Math.sin(a) * 70); x.stroke(); x.fillStyle = INK; ellipse(x, 0, -85, 9, 9); x.fill(); }
  else if (name === 'cereal') { x.rotate(-.08); x.fillStyle = arg || PAL.lemon; rr(x, -62, -150, 124, 170, 8); x.fill(); x.stroke(); x.fillStyle = '#fff'; ellipse(x, 0, -40, 40, 26); x.fill(); x.stroke(); x.fillStyle = '#e0a050'; for (const [dx, dy] of [[-14, -48], [10, -44], [0, -34], [-4, -52]]) { ellipse(x, dx, dy, 9, 7); x.fill(); } x.fillStyle = PAL.berry; x.font = '40px Lucky'; x.textAlign = 'center'; x.textBaseline = 'middle'; if (facing < 0) x.scale(-1, 1); x.fillText('PRIZE', 0, -115); }
  else if (name === 'envelope') { x.rotate(-.12); for (let i = 0; i < 3; i++) { x.fillStyle = i ? '#b82e2e' : '#d63a3a'; rr(x, -70 + i * 6, -45 - i * 10, 140, 90, 6); x.fill(); x.stroke(); } x.strokeStyle = '#ffffff'; x.lineWidth = 5; x.beginPath(); x.moveTo(-58, -63); x.lineTo(0, -30); x.lineTo(58, -63); x.stroke(); }
  else if (name === 'gamepad') { x.rotate(-.12 + Math.sin(t * 7) * .08); x.fillStyle = arg || '#c9c9d2'; x.beginPath(); x.ellipse(-62, -60, 52, 46, 0, 0, Math.PI * 2); x.ellipse(62, -60, 52, 46, 0, 0, Math.PI * 2); x.fill(); x.stroke(); x.fillRect(-62, -104, 124, 88); x.beginPath(); x.moveTo(-62, -104); x.lineTo(62, -104); x.moveTo(-62, -16); x.lineTo(62, -16); x.stroke(); x.fillStyle = '#3a3a44'; x.fillRect(-84, -66, 44, 13); x.fillRect(-68, -82, 13, 44); const BC = ['#e03a3a', '#ffd23f', '#2fa050', '#2a6fd8']; [[70, -78], [92, -58], [70, -40], [48, -58]].forEach(([a, b], i) => { x.fillStyle = BC[i]; ellipse(x, a, b, 10, 10); x.fill(); }); x.fillStyle = '#8a8a96'; for (const a of [-14, 14]) { rr(x, a - 9, -64, 18, 7, 3); x.fill(); } }
  else if (name === 'disc') { x.rotate(t * 2); const gr = x.createLinearGradient(-70, -150, 70, -10); gr.addColorStop(0, '#e8f6ff'); gr.addColorStop(.3, '#ff9fd8'); gr.addColorStop(.5, '#fff6a8'); gr.addColorStop(.7, '#8ff0ff'); gr.addColorStop(1, '#d8d8ee'); x.fillStyle = gr; ellipse(x, 0, -80, 72, 72); x.fill(); x.stroke(); x.fillStyle = '#ffffff'; ellipse(x, 0, -80, 22, 22); x.fill(); x.stroke(); x.fillStyle = '#1d1433'; ellipse(x, 0, -80, 9, 9); x.fill(); }
  else if (name === 'cube') { // puzzle cube (2026-12-23 Rubik story): arg solved | wood | (default) mixed + twisting
    x.rotate(-.05); const S = 46, C6 = ['#ffffff', '#e03a3a', '#2a6fd8', '#ffd23f', '#2fa050', '#ff8a3d'], cy = -95;
    const faces = [[[0, -1], [1, -.5], [-1, -.5]], [[-1, -.5], [1, .5], [0, 1]], [[1, -.5], [0, 1], [-1, .5]]]; // top, left, right: origin + 2 axes (in S units, iso)
    const org = [[0, cy - 2 * S], [-1.732 * S, cy - S], [0, cy]];
    const ax = [[[1.732 * S, S], [-1.732 * S, S]], [[1.732 * S, S], [0, 2 * S]], [[1.732 * S, -S], [0, 2 * S]]];
    const step = Math.floor(t * 3);
    for (let f = 0; f < 3; f++) for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) {
      let col; if (arg === 'wood') col = ['#d9a868', '#c8955a', '#b8844a'][f]; else if (arg === 'solved') col = C6[[0, 1, 2][f]]; else { let h = (f * 7 + i * 5 + j * 3 + (j === 0 ? step : 0) * 11) % 6; col = C6[h]; }
      const o = org[f], a = ax[f][0], b = ax[f][1];
      const P = (u, v) => [o[0] + a[0] * u / 3 + b[0] * v / 3, o[1] + a[1] * u / 3 + b[1] * v / 3];
      const g = .08, p1 = P(i + g, j + g), p2 = P(i + 1 - g, j + g), p3 = P(i + 1 - g, j + 1 - g), p4 = P(i + g, j + 1 - g);
      x.fillStyle = arg === 'wood' ? col : '#1d1d24'; const q1 = P(i, j), q2 = P(i + 1, j), q3 = P(i + 1, j + 1), q4 = P(i, j + 1);
      x.beginPath(); x.moveTo(...q1); x.lineTo(...q2); x.lineTo(...q3); x.lineTo(...q4); x.closePath(); x.fill();
      x.fillStyle = col; x.beginPath(); x.moveTo(...p1); x.lineTo(...p2); x.lineTo(...p3); x.lineTo(...p4); x.closePath(); x.fill();
      if (f) { x.fillStyle = 'rgba(0,0,0,' + (f === 1 ? .12 : .25) + ')'; x.fill(); }
    }
    x.lineWidth = 6; x.strokeStyle = INK; x.beginPath(); x.moveTo(0, cy - 2 * S - 0); x.lineTo(1.732 * S * 1, cy - S); x.lineTo(1.732 * S, cy + S); x.lineTo(0, cy + 2 * S); x.lineTo(-1.732 * S, cy + S); x.lineTo(-1.732 * S, cy - S); x.closePath(); x.stroke();
  }
  else if (name === 'brick') { // toy brick 2x4 with studs (2026-12-30 LEGO story): arg = color or 'wood' (plain wooden block)
    x.rotate(-.06); const wd = arg === 'wood', col = wd ? '#d9a868' : (arg || '#e03a3a');
    x.fillStyle = col; rr(x, -90, -110, 180, 70, 6); x.fill(); x.stroke();
    x.fillStyle = 'rgba(0,0,0,.18)'; rr(x, -90, -58, 180, 18, 4); x.fill();
    if (wd) { x.strokeStyle = 'rgba(90,55,20,.5)'; x.lineWidth = 3; for (let k = 0; k < 4; k++) { x.beginPath(); x.moveTo(-80, -100 + k * 15); x.bezierCurveTo(-20, -96 + k * 15, 20, -104 + k * 15, 80, -98 + k * 15); x.stroke(); } x.strokeStyle = INK; x.lineWidth = 6; }
    else for (let k = 0; k < 4; k++) { const sx = -67 + k * 45; x.fillStyle = col; rr(x, sx - 16, -132, 32, 24, 5); x.fill(); x.stroke(); x.fillStyle = 'rgba(255,255,255,.45)'; rr(x, sx - 10, -128, 8, 14, 3); x.fill(); }
  }
  else if (name === 'dough') { x.rotate(-.06); const c = arg || PAL.berry, sq = 1 + Math.sin(t * 5) * .06; x.fillStyle = PAL.lemon; rr(x, -58, -110, 116, 120, 10); x.fill(); x.stroke(); x.fillStyle = '#ffffff'; rr(x, -58, -62, 116, 34, 4); x.fill(); x.stroke(); x.fillStyle = PAL.berry; x.font = '26px Lucky'; x.textAlign = 'center'; x.textBaseline = 'middle'; if (facing < 0) x.scale(-1, 1); x.fillText('DOUGH', 0, -44); if (facing < 0) x.scale(-1, 1); x.fillStyle = c; x.beginPath(); x.ellipse(0, -112, 60, 30 * sq, 0, Math.PI, 0); x.closePath(); x.fill(); x.stroke(); x.fillStyle = 'rgba(255,255,255,.35)'; ellipse(x, -20, -124, 14, 7); x.fill(); }
  else if (name === 'candybar') { x.rotate(-.15); const melt = arg === 'melt', dr = melt ? (Math.sin(t * 2) * .5 + .5) : 0; x.fillStyle = '#6b3a1f'; rr(x, -36, -150, 72, 150, 10); x.fill(); x.stroke(); x.fillStyle = '#e03a3a'; rr(x, -40, -70, 80, 78, 6); x.fill(); x.stroke(); x.fillStyle = '#fff'; x.font = '24px Lucky'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.save(); if (facing < 0) x.scale(-1, 1); x.fillText('CHOCO', 0, -32); x.restore(); x.strokeStyle = 'rgba(0,0,0,.25)'; x.lineWidth = 4; for (let i = 0; i < 3; i++) { x.beginPath(); x.moveTo(-36, -128 + i * 20); x.lineTo(36, -128 + i * 20); x.stroke(); }
    if (melt) { x.fillStyle = '#5a2e16'; x.strokeStyle = INK; x.lineWidth = 5; for (const [dx, len] of [[-22, 50], [4, 80], [24, 36]]) { const L = len * (.6 + dr * .4); x.beginPath(); x.moveTo(dx - 9, -80); x.lineTo(dx - 7, -80 + L); x.arc(dx, -80 + L, 8, Math.PI, 0, true); x.lineTo(dx + 9, -80); x.closePath(); x.fill(); x.stroke(); } x.beginPath(); x.moveTo(-36, -150); x.quadraticCurveTo(-20, -170, 0, -150); x.quadraticCurveTo(20, -132, 36, -150); x.lineTo(36, -120); x.lineTo(-36, -120); x.closePath(); x.fill(); x.stroke(); } }
  else if (name === 'burr' && arg === 'strip') { x.rotate(-.2 + Math.sin(t * 3) * .1); for (const [dy, c, hooks] of [[-118, '#3a3356', 1], [-70, '#3a3356', 0]]) { x.fillStyle = c; rr(x, -95, dy, 190, 40, 6); x.fill(); x.stroke(); x.strokeStyle = hooks ? '#9a92c0' : '#7a72a0'; x.lineWidth = 4; for (let i = -84; i <= 84; i += 14) { x.beginPath(); if (hooks) { x.moveTo(i, dy + 40); x.lineTo(i, dy + 50); x.arc(i + 4, dy + 50, 4, Math.PI, 0, true); } else { x.arc(i, dy, 6, Math.PI, 0); } x.stroke(); } x.strokeStyle = INK; x.lineWidth = 7; } }
  else if (name === 'burr') { x.rotate(t * .8); x.fillStyle = '#7a5a2a'; x.strokeStyle = '#4a3418'; x.lineWidth = 5; for (let i = 0; i < 18; i++) { const a = i / 18 * Math.PI * 2; x.beginPath(); x.moveTo(Math.cos(a) * 40, -60 + Math.sin(a) * 40); x.lineTo(Math.cos(a) * 66, -60 + Math.sin(a) * 66); x.arc(Math.cos(a) * 66 + Math.cos(a + 1.6) * 5, -60 + Math.sin(a) * 66 + Math.sin(a + 1.6) * 5, 5, a + Math.PI + 1.6, a + 1.6, true); x.stroke(); } x.strokeStyle = INK; x.lineWidth = 7; ellipse(x, 0, -60, 44, 44); x.fill(); x.stroke(); x.fillStyle = '#5a4018'; for (const [dx, dy] of [[-14, -70], [12, -52], [4, -78], [-8, -46]]) { ellipse(x, dx, dy, 7, 7); x.fill(); } }
  else if (name === 'slinky') { const st = 1 + Math.sin(t * 3.2) * .35, n = 14; x.rotate(-.05); for (let i = n - 1; i >= 0; i--) { const yy = -20 - i * 7 * st, sw = Math.sin(t * 3.2 + i * .25) * 6 * (st - .6); x.fillStyle = 'rgba(0,0,0,0)'; x.strokeStyle = INK; x.lineWidth = 11; ellipse(x, sw, yy, 58, 16); x.stroke(); x.strokeStyle = arg || '#b9c3cf'; x.lineWidth = 6; ellipse(x, sw, yy, 58, 16); x.stroke(); } x.strokeStyle = INK; x.lineWidth = 7; }
  else if (name === 'grabber') { const ext = .55 + .45 * (Math.sin(t * 2.4) * .5 + .5), n = 5, seg = 46 * ext, w = 26 * (1.25 - ext * .5); x.rotate(-1.1); x.strokeStyle = INK; x.lineWidth = 12; const pts = []; for (let i = 0; i <= n; i++) pts.push(i * seg); for (const col of [INK, arg || '#ffd23f']) { x.strokeStyle = col; x.lineWidth = col === INK ? 14 : 7; x.beginPath(); for (let i = 0; i < n; i++) { x.moveTo(-w, -pts[i]); x.lineTo(w, -pts[i + 1]); x.moveTo(w, -pts[i]); x.lineTo(-w, -pts[i + 1]); } x.stroke(); } x.lineWidth = 7; x.strokeStyle = INK; x.fillStyle = PAL.berry; for (const sx of [-1, 1]) { ellipse(x, sx * (w + 14), -pts[n] - 14, 18, 22); x.fill(); x.stroke(); } x.fillStyle = arg || '#ffd23f'; for (const sx of [-1, 1]) { rr(x, sx * 30 - 12, 0, 24, 46, 8); x.fill(); x.stroke(); } }
  else if (name === 'airbed') {   // 2026-12-24 (Airbnb long video): inflatable air mattress held upright, 4 tube chambers, little valve; arg = color
    const wob = Math.sin(t * 3) * .03; x.rotate(-.12 + wob); x.fillStyle = arg || '#3b8de6'; rr(x, -66, -190, 132, 200, 26); x.fill(); x.stroke();
    x.strokeStyle = 'rgba(255,255,255,.55)'; x.lineWidth = 6; for (let i = 1; i < 4; i++) { x.beginPath(); x.moveTo(-58, -190 + i * 50); x.lineTo(58, -190 + i * 50); x.stroke(); }
    x.strokeStyle = INK; x.lineWidth = 7; x.fillStyle = '#f2f2f2'; rr(x, 50, -150, 30, 18, 5); x.fill(); x.stroke(); }
  else if (name === 'cbox') {   // 2026-12-24 (Airbnb long video): cereal box with own name; cbox:<color>:<TEXT>
    x.rotate(-.08); x.fillStyle = arg || PAL.lemon; rr(x, -64, -190, 128, 190, 8); x.fill(); x.stroke(); x.fillStyle = '#fff'; ellipse(x, 0, -88, 40, 26); x.fill(); x.stroke(); x.fillStyle = '#e0a050'; for (const [dx, dy] of [[-14, -96], [10, -92], [0, -82], [-4, -100]]) { ellipse(x, dx, dy, 9, 7); x.fill(); }
    x.save(); if (facing < 0) x.scale(-1, 1); x.fillStyle = INK; x.textAlign = 'center'; x.textBaseline = 'middle'; const txt = (arg2 || 'O\'S'); let f = 44; x.font = `${f}px Lucky`; while (x.measureText(txt).width > 112 && f > 14) { f -= 2; x.font = `${f}px Lucky`; } x.fillText(txt, 0, -158); x.fillStyle = PAL.berry; x.font = '22px Lucky'; x.fillText('LIMITED', 0, -28); x.restore(); }
  else if (name === 'calc') {   // 2027-02 (Game Boy long video): pocket calculator, grey body, grey LCD, button grid, buttons blink
    x.rotate(-.08); x.fillStyle = arg || '#d8d2c0'; rr(x, -52, -170, 104, 176, 12); x.fill(); x.stroke(); x.fillStyle = '#a9b7a0'; rr(x, -40, -156, 80, 30, 4); x.fill(); x.stroke(); x.fillStyle = INK; x.font = 'bold 22px monospace'; x.textAlign = 'right'; x.fillText('8008', 34, -133);
    const BCc = ['#3a3a44', '#3a3a44', '#e8453c', '#3a3a44', '#3a3a44', '#ffd23f']; for (let r = 0; r < 4; r++) for (let q = 0; q < 3; q++) { x.fillStyle = BCc[(r * 3 + q) % 6]; if (Math.floor(t * 4) % 12 === r * 3 + q) x.fillStyle = '#ffffff'; rr(x, -36 + q * 26, -112 + r * 28, 20, 20, 4); x.fill(); } }
  else if (name === 'handheld') { x.rotate(-.1); x.fillStyle = arg || '#c9c9c2'; rr(x, -62, -170, 124, 196, 14); x.fill(); x.stroke(); x.fillStyle = '#5a5a66'; rr(x, -48, -154, 96, 78, 6); x.fill(); if (arg2 === 'color') { const g = x.createLinearGradient(-38, -146, 38, -84); g.addColorStop(0, '#ff5a5a'); g.addColorStop(.35, '#ffd23f'); g.addColorStop(.7, '#3bd16f'); g.addColorStop(1, '#3b8de6'); x.fillStyle = g; } else x.fillStyle = arg2 || '#9bbc0f'; rr(x, -38, -146, 76, 62, 4); x.fill(); x.fillStyle = INK; x.fillRect(-42, -50, 30, 10); x.fillRect(-32, -60, 10, 30); x.fillStyle = PAL.berry; for (const [dx, dy] of [[22, -42], [40, -54]]) { ellipse(x, dx, dy, 9, 9); x.fill(); x.stroke(); } }
  else if (name === 'egg') { x.rotate(-.08); x.fillStyle = arg || '#f26b9a'; x.beginPath(); x.ellipse(0, -92, 58, 78, 0, 0, Math.PI * 2); x.fill(); x.stroke(); x.fillStyle = '#f8f4ea'; x.beginPath(); x.ellipse(0, -92, 46, 66, 0, 0, Math.PI * 2); x.fill(); x.stroke(); x.fillStyle = '#9bbc0f'; rr(x, -32, -134, 64, 52, 5); x.fill(); x.stroke(); x.fillStyle = INK; const hop = Math.abs(Math.sin(t * 4)) * 8; for (const [a, b] of [[-12, -112], [-4, -112], [4, -112], [12, -112], [-12, -104], [-4, -104], [4, -104], [12, -104], [-4, -120], [4, -120], [-4, -96], [4, -96]]) x.fillRect(a - 3, b - 3 - hop, 7, 7); x.fillStyle = arg || '#f26b9a'; for (const dx of [-24, 0, 24]) { ellipse(x, dx, -50 + (dx === 0 ? 8 : 0), 7, 7); x.fill(); x.stroke(); } x.strokeStyle = '#9a9aa6'; x.lineWidth = 6; x.beginPath(); x.ellipse(0, -182, 14, 18, 0, 0, Math.PI * 2); x.stroke(); }
  else if (name === 'cookie') { x.rotate(Math.sin(t * 2) * .08); const plate = arg === 'plate'; if (plate) { x.fillStyle = '#fff'; ellipse(x, 0, -20, 95, 26); x.fill(); x.stroke(); } const P = plate ? [[-40, -48], [38, -50], [0, -78]] : [[0, -60]]; for (const [cx, cy] of P) { x.fillStyle = '#d9a35a'; x.beginPath(); for (let i = 0; i < 16; i++) { const a = i / 16 * Math.PI * 2, r = 48 + (i % 3 - 1) * 3; x.lineTo(cx + Math.cos(a) * r, cy + Math.sin(a) * r * .92); } x.closePath(); x.fill(); x.stroke(); x.fillStyle = '#4a2a14'; for (const [dx, dy] of [[-20, -14], [14, -22], [22, 8], [-8, 14], [4, -2], [-26, 6]]) { ellipse(x, cx + dx, cy + dy, 7, 6); x.fill(); } } }
  else if (name === 'chips' && arg === 'tortilla') { x.rotate(Math.sin(t * 2) * .1); for (let i = 3; i >= 0; i--) { x.fillStyle = i ? '#e8c98a' : '#f2d9a0'; ellipse(x, i * 3, -60 - i * 8, 70, 66); x.fill(); x.stroke(); } x.fillStyle = 'rgba(150,100,40,.5)'; for (const [dx, dy] of [[-22, -70], [18, -48], [26, -82], [-6, -40]]) { ellipse(x, dx, dy, 7, 5); x.fill(); } }
  else if (name === 'chips' && arg === 'one') { x.rotate(-.3 + Math.sin(t * 3) * .15); x.fillStyle = '#f0a020'; x.beginPath(); x.moveTo(0, -130); x.lineTo(55, -20); x.lineTo(-55, -20); x.closePath(); x.fill(); x.stroke(); x.fillStyle = '#e07010'; for (const [dx, dy] of [[-10, -60], [12, -45], [0, -90], [-22, -35]]) { ellipse(x, dx, dy, 6, 5); x.fill(); } }
  else if (name === 'chips') { x.rotate(-.06); x.fillStyle = arg || '#e03a3a'; x.beginPath(); x.moveTo(-70, -150); x.lineTo(70, -150); x.lineTo(78, 10); x.lineTo(-78, 10); x.closePath(); x.fill(); x.stroke(); x.fillStyle = '#f0a020'; for (const [dx, dy, r] of [[-30, -70, 0], [10, -60, .6], [34, -80, -.4]]) { x.save(); x.translate(dx, dy); x.rotate(r); x.beginPath(); x.moveTo(0, -26); x.lineTo(24, 18); x.lineTo(-24, 18); x.closePath(); x.fill(); x.stroke(); x.restore(); } x.fillStyle = '#fff'; x.font = '28px Lucky'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.save(); if (facing < 0) x.scale(-1, 1); x.fillText('CHIPS', 0, -122); x.restore(); }
  else if (name === 'pietin') { x.rotate(-.25 + Math.sin(t * 3) * .12); const plastic = arg && arg[0] === '#', col = plastic ? arg : '#c9ccd2'; x.fillStyle = plastic ? col : '#9aa0a8'; ellipse(x, 0, -52, 92, 30); x.fill(); x.stroke(); x.fillStyle = col; ellipse(x, 0, -60, 80, 24); x.fill(); x.stroke(); if (arg === 'pie') { x.fillStyle = '#e0a860'; ellipse(x, 0, -66, 74, 22); x.fill(); x.stroke(); x.strokeStyle = '#b07838'; x.lineWidth = 4; for (const d of [-40, 0, 40]) { x.beginPath(); x.moveTo(d - 10, -78); x.lineTo(d + 10, -56); x.stroke(); } x.strokeStyle = INK; x.lineWidth = 7; } else if (plastic) { x.strokeStyle = 'rgba(255,255,255,.6)'; x.lineWidth = 5; ellipse(x, 0, -60, 56, 15); x.stroke(); x.strokeStyle = INK; x.lineWidth = 7; } else { x.strokeStyle = 'rgba(255,255,255,.7)'; x.lineWidth = 4; ellipse(x, -10, -62, 40, 10); x.stroke(); x.strokeStyle = INK; x.lineWidth = 7; } }
  else if (name === 'putty') { const sq = Math.sin(t * 4); x.rotate(-.1); x.fillStyle = arg || '#efe6cf'; x.beginPath(); x.ellipse(0, -55, 62 + sq * 8, 46 - sq * 6, .2, 0, Math.PI * 2); x.fill(); x.stroke(); x.fillStyle = '#4a4458'; for (const [dx, dy, r] of [[-24, -66, 10], [8, -40, 7], [26, -70, 8], [-6, -78, 5]]) { ellipse(x, dx, dy, r, r * .7); x.fill(); } x.strokeStyle = 'rgba(0,0,0,.15)'; x.lineWidth = 4; x.beginPath(); x.moveTo(-40, -50); x.quadraticCurveTo(0, -30 + sq * 6, 40, -48); x.stroke(); }
  else if (name === 'walkman') { // 2026-12-23 (Walkman long video, own drawing): blue + silver cassette player, window with two spinning reels, buttons, cord
    x.rotate(-.06); x.fillStyle = arg || '#bfc4cc'; rr(x, -85, -125, 170, 112, 12); x.fill(); x.stroke();
    x.fillStyle = '#2f6fd8'; rr(x, -85, -125, 170, 40, 12); x.fill(); x.stroke();
    x.fillStyle = '#1d1e22'; rr(x, -60, -78, 120, 46, 8); x.fill(); x.stroke();
    x.fillStyle = '#e8e2d0'; ellipse(x, -28, -55, 17, 17); x.fill(); ellipse(x, 28, -55, 17, 17); x.fill();
    x.strokeStyle = '#6a6a74'; x.lineWidth = 4; for (const cx of [-28, 28]) { for (let k = 0; k < 3; k++) { const a = t * 3 + k * 2.094; x.beginPath(); x.moveTo(cx, -55); x.lineTo(cx + Math.cos(a) * 13, -55 + Math.sin(a) * 13); x.stroke(); } }
    x.strokeStyle = INK; x.lineWidth = 6; x.fillStyle = '#ffd23f'; for (const bx of [-60, -30, 0, 30]) { rr(x, bx - 11, -30, 22, 12, 3); x.fill(); x.stroke(); }
    x.fillStyle = '#ff8a3d'; ellipse(x, 66, -24, 9, 9); x.fill(); x.stroke();
    x.beginPath(); x.moveTo(-70, -125); x.quadraticCurveTo(-96, -176, -44, -160); x.stroke(); }
  else if (name === 'chess') {   // 2026-12-24 (Deep Blue long video, own drawing): chessboard held tilted, 6x6 checker squares, a few simple pieces (pawn dots + king with cross) that wobble; arg = dark square color
    x.rotate(-.06 + Math.sin(t * 2) * .02); const D = arg || '#8b5a3a', n = 6, sq = 28, o = -n * sq / 2;
    x.fillStyle = '#5a3a24'; rr(x, o - 8, -176, n * sq + 16, n * sq + 16, 6); x.fill(); x.stroke();
    for (let r = 0; r < n; r++) for (let q = 0; q < n; q++) { x.fillStyle = (r + q) % 2 ? D : '#f2e2c0'; x.fillRect(o + q * sq, -168 + r * sq, sq, sq); }
    x.fillStyle = '#fff'; x.strokeStyle = INK; x.lineWidth = 3; for (const [q, r] of [[1, 4], [3, 4], [4, 3]]) { ellipse(x, o + q * sq + sq / 2, -168 + r * sq + sq / 2 + Math.sin(t * 3 + q) * 1.5, 8, 9); x.fill(); x.stroke(); }
    x.fillStyle = '#2a2a33'; for (const [q, r] of [[2, 1], [4, 1]]) { ellipse(x, o + q * sq + sq / 2, -168 + r * sq + sq / 2, 8, 9); x.fill(); x.stroke(); }
    const kx = o + 2 * sq + sq / 2, ky = -168 + 3 * sq + sq / 2; x.fillStyle = '#fff'; rr(x, kx - 8, ky - 8, 16, 20, 4); x.fill(); x.stroke(); x.beginPath(); x.moveTo(kx, ky - 22); x.lineTo(kx, ky - 8); x.moveTo(kx - 5, ky - 16); x.lineTo(kx + 5, ky - 16); x.stroke(); x.lineWidth = 6; }
  else if (name === 'console') { x.rotate(-.05); x.fillStyle = arg || '#d9d9de'; rr(x, -110, -110, 220, 100, 14); x.fill(); x.stroke(); x.fillStyle = '#b4b4be'; ellipse(x, 10, -64, 52, 30); x.fill(); x.stroke(); x.fillStyle = '#8a8a96'; ellipse(x, 10, -64, 12, 7); x.fill(); x.fillStyle = '#6b4de6'; rr(x, -100, -40, 36, 16, 4); x.fill(); x.fillStyle = '#e03a3a'; ellipse(x, 82, -30, 8, 8); x.fill(); }
  else if (name === 'remote') { x.rotate(-.25 + Math.sin(t * 9) * .25); x.fillStyle = '#f4f4f8'; rr(x, -24, -130, 48, 170, 16); x.fill(); x.stroke(); x.fillStyle = '#b9b9c8'; for (const [a, b, c, d] of [[-6, -112, 12, 34], [-17, -101, 34, 12]]) { x.fillRect(a, b, c, d); } x.fillStyle = arg || PAL.sky; ellipse(x, 0, -60, 13, 13); x.fill(); x.stroke(); x.fillStyle = '#b9b9c8'; for (const dy of [-10, 6]) { ellipse(x, 0, dy, 6, 6); x.fill(); } }
  else if (name === 'notes') { x.rotate(-.1); const c = arg || PAL.lemon; for (let i = 3; i >= 0; i--) { x.fillStyle = i ? shade2(c, -.12 * i) : c; rr(x, -62 + i * 3, -120 + i * 5, 124, 120, 4); x.fill(); x.stroke(); } x.fillStyle = 'rgba(0,0,0,.12)'; x.fillRect(-60, -118, 120, 22); x.strokeStyle = '#8a7a2a'; x.lineWidth = 4; for (let i = 0; i < 3; i++) { x.beginPath(); x.moveTo(-42, -80 + i * 22); x.lineTo(40 - i * 18, -80 + i * 22); x.stroke(); } const fl = Math.sin(t * 3) * .12; x.save(); x.translate(62, -120); x.rotate(.35 + fl); x.fillStyle = c; x.beginPath(); x.moveTo(0, 0); x.lineTo(-38, 0); x.lineTo(0, 38); x.closePath(); x.fill(); x.stroke(); x.restore(); }
  else if (name === 'hymnal') { x.rotate(-.12); x.fillStyle = PAL.lemon; rr(x, -20, -128, 36, 60, 3); x.fill(); x.stroke(); x.fillStyle = arg || '#7a1f2a'; rr(x, -62, -90, 124, 160, 8); x.fill(); x.stroke(); x.strokeStyle = '#e8c870'; x.lineWidth = 6; rr(x, -50, -78, 100, 136, 6); x.stroke(); x.fillStyle = '#e8c870'; x.fillRect(-4, -55, 8, 50); x.fillRect(-18, -42, 36, 8); x.fillStyle = '#fff'; x.fillRect(-56, 62, 112, 8); }
  else if (name === 'greeneggs') { x.rotate(-.06); x.fillStyle = '#f4f4f8'; ellipse(x, 0, -40, 105, 40); x.fill(); x.stroke(); x.fillStyle = '#dcdce6'; ellipse(x, 0, -42, 78, 28); x.fill(); x.fillStyle = '#e88a8a'; x.save(); x.translate(38, -48); x.rotate(.2); ellipse(x, 0, 0, 36, 20); x.fill(); x.stroke(); x.strokeStyle = '#f6c6c6'; x.lineWidth = 5; ellipse(x, 0, 0, 22, 11); x.stroke(); x.fillStyle = '#f6f0e0'; ellipse(x, 0, 0, 6, 4); x.fill(); x.restore(); x.lineWidth = 7; x.strokeStyle = INK; for (const [ex, ey] of [[-42, -50], [-8, -34]]) { x.fillStyle = '#7ad66a'; x.beginPath(); x.ellipse(ex, ey, 30, 16, 0, 0, Math.PI * 2); x.fill(); x.stroke(); x.fillStyle = '#2f9a3a'; ellipse(x, ex + 2, ey - 3, 11, 9); x.fill(); x.stroke(); } if (Math.sin(t * 2) > 0) { x.strokeStyle = 'rgba(255,255,255,.7)'; x.lineWidth = 4; for (let i = 0; i < 3; i++) { x.beginPath(); x.moveTo(-30 + i * 20, -78); x.quadraticCurveTo(-40 + i * 20, -98, -30 + i * 20, -118); x.stroke(); } } }
  else if (name === 'furby') {   // 2026-12-10: fluffy owl-like talking toy: big blinking eyes, beak that talks, tall ears, fur tufts
    const c = arg || '#7a5cc8', bob = Math.sin(t * 6) * 3; x.rotate(-.05); x.translate(0, bob);
    x.fillStyle = c; x.beginPath(); x.ellipse(0, -70, 62, 72, 0, 0, Math.PI * 2); x.fill(); x.stroke();
    for (const s of [-1, 1]) { x.save(); x.translate(s * 34, -132); x.rotate(s * (.35 + Math.sin(t * 3 + s) * .12)); x.fillStyle = c; x.beginPath(); x.ellipse(0, -30, 14, 38, 0, 0, Math.PI * 2); x.fill(); x.stroke(); x.fillStyle = '#ffb6d0'; x.beginPath(); x.ellipse(0, -28, 6, 24, 0, 0, Math.PI * 2); x.fill(); x.restore(); }
    x.strokeStyle = shade2(c, -.3); x.lineWidth = 4; for (let i = 0; i < 9; i++) { const a = -2.6 + i * .3; x.beginPath(); x.moveTo(Math.cos(a) * 55, -70 + Math.sin(a) * 66); x.lineTo(Math.cos(a) * 68, -70 + Math.sin(a) * 78); x.stroke(); } x.strokeStyle = INK; x.lineWidth = 6;
    x.fillStyle = '#f6e6c8'; x.beginPath(); x.ellipse(0, -40, 40, 36, 0, 0, Math.PI * 2); x.fill();
    const blink = (t % 3) < .15 ? .15 : 1;
    for (const s of [-1, 1]) { x.fillStyle = '#fff'; x.beginPath(); x.ellipse(s * 24, -86, 22, 25 * blink, 0, 0, Math.PI * 2); x.fill(); x.stroke(); if (blink > .5) { x.fillStyle = '#2a7ad8'; ellipse(x, s * 24 + 3, -84, 12, 13); x.fill(); x.fillStyle = INK; ellipse(x, s * 24 + 3, -84, 6, 7); x.fill(); x.fillStyle = '#fff'; ellipse(x, s * 24 - 1, -89, 3, 3); x.fill(); } }
    const m = Math.abs(Math.sin(t * 9)) * 8; x.fillStyle = PAL.tang; x.beginPath(); x.moveTo(-12, -60); x.lineTo(12, -60); x.lineTo(0, -48); x.closePath(); x.fill(); x.stroke(); x.beginPath(); x.moveTo(-9, -46 + m * .2); x.lineTo(9, -46 + m * .2); x.lineTo(0, -40 + m); x.closePath(); x.fill(); x.stroke();
    x.fillStyle = PAL.tang; for (const s of [-1, 1]) { x.beginPath(); x.ellipse(s * 22, 0, 18, 9, 0, 0, Math.PI * 2); x.fill(); x.stroke(); }
  }
  else if (name === 'comic') {   // 2026-12-10: 1960s comic book, title band, spider web + cartoon spider on the cover (spider legs wiggle)
    x.rotate(-.12); const c = arg || '#ffd23f'; x.fillStyle = c; rr(x, -72, -190, 144, 200, 6); x.fill(); x.stroke();
    x.fillStyle = '#e03a3a'; rr(x, -72, -190, 144, 44, 6); x.fill(); x.stroke();
    x.strokeStyle = 'rgba(30,30,40,.7)'; x.lineWidth = 3; const cx = 0, cy = -90;
    for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4; x.beginPath(); x.moveTo(cx, cy); x.lineTo(cx + Math.cos(a) * 70, cy + Math.sin(a) * 52); x.stroke(); }
    for (const r of [18, 34, 50]) { x.beginPath(); for (let i = 0; i <= 8; i++) { const a = i * Math.PI / 4; const px = cx + Math.cos(a) * r * 1.35, py = cy + Math.sin(a) * r; i ? x.lineTo(px, py) : x.moveTo(px, py); } x.stroke(); }
    x.strokeStyle = INK; x.lineWidth = 5; const wg = Math.sin(t * 8) * .25;
    for (const s of [-1, 1]) for (let k = 0; k < 4; k++) { const a = (-.7 + k * .45) + (k % 2 ? wg : -wg); x.beginPath(); x.moveTo(cx, cy); x.quadraticCurveTo(cx + s * 26, cy - 18 + k * 12, cx + s * (40 + Math.cos(a) * 6), cy + Math.sin(a) * 34); x.stroke(); }
    x.fillStyle = INK; ellipse(x, cx, cy, 16, 14); x.fill(); x.fillStyle = '#fff'; for (const s of [-1, 1]) { ellipse(x, cx + s * 6, cy - 3, 4, 5); x.fill(); }
    x.strokeStyle = INK; x.lineWidth = 7; x.fillStyle = '#fff'; x.font = '26px Lucky'; x.textAlign = 'center'; x.textBaseline = 'middle'; if (facing < 0) x.scale(-1, 1); x.fillText('AMAZING', 0, -167);
  }
  else if (name === 'puttyegg') {   // 2026-12-10: red plastic egg, top half lifted, pink bouncy putty stretching out of it
    x.rotate(-.08); const c = arg || '#e0302a', st = Math.abs(Math.sin(t * 2.5));
    x.fillStyle = c; x.beginPath(); x.ellipse(0, -40, 48, 40, 0, 0, Math.PI); x.closePath(); x.fill(); x.stroke();
    x.fillStyle = '#ff9fc4'; x.beginPath(); x.moveTo(-30, -42); x.quadraticCurveTo(-24, -70 - st * 50, 0, -78 - st * 60); x.quadraticCurveTo(24, -70 - st * 50, 30, -42); x.closePath(); x.fill(); x.stroke();
    x.fillStyle = 'rgba(255,255,255,.5)'; ellipse(x, -8, -60 - st * 40, 6, 10); x.fill();
    x.save(); x.translate(26, -108 - st * 60); x.rotate(.5); x.fillStyle = c; x.beginPath(); x.ellipse(0, 0, 46, 40, 0, Math.PI, 0); x.closePath(); x.fill(); x.stroke(); x.restore();
  }
  else if (name === 'glue') {   // 2026-12-10 (Vorrat 09.-16.01.): small silver super-glue tube with red cap; arg 'drop' = a drop forms at the nozzle
    x.rotate(-.35); x.fillStyle = '#c9ccd4'; x.beginPath(); x.moveTo(-34, -20); x.lineTo(34, -20); x.lineTo(26, -120); x.lineTo(-26, -120); x.closePath(); x.fill(); x.stroke();
    x.fillStyle = '#e8e8ee'; x.fillRect(-36, -26, 72, 10); x.fillStyle = '#ffd23f'; rr(x, -24, -98, 48, 52, 5); x.fill(); x.stroke();
    x.fillStyle = '#e03a3a'; x.font = '18px Lucky'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.save(); if (facing < 0) x.scale(-1, 1); x.fillText('GLUE', 0, -72); x.restore();
    x.fillStyle = '#9aa0a8'; x.beginPath(); x.moveTo(-12, -120); x.lineTo(12, -120); x.lineTo(4, -150); x.lineTo(-4, -150); x.closePath(); x.fill(); x.stroke();
    if (arg === 'drop') { const d = (t * .8) % 1; x.fillStyle = 'rgba(220,240,255,.95)'; ellipse(x, 0, -158 - d * 4, 6 + d * 6, 7 + d * 8); x.fill(); x.lineWidth = 4; x.stroke(); }
    else { x.fillStyle = '#e03a3a'; rr(x, -14, -178, 28, 30, 6); x.fill(); x.stroke(); }
  }
  else if (name === 'cart') {   // 2026-12-23 (Atari story): game cartridge, dark grey case with colored label; arg = label text (default E.T.) or text|#color
    const [lt, lc] = (arg || 'E.T.').split('|'); x.rotate(-.06); x.fillStyle = '#3a3a44'; rr(x, -70, -150, 140, 150, 10); x.fill(); x.stroke();
    x.fillStyle = '#25252d'; for (let i = 0; i < 4; i++) x.fillRect(-52, -138 + i * 7, 104, 3);
    x.fillStyle = lc || '#e8a33a'; rr(x, -54, -100, 108, 70, 6); x.fill(); x.stroke(); x.fillStyle = '#1d1d24'; x.fillRect(-46, -18, 92, 12);
    if (facing < 0) x.scale(-1, 1); x.fillStyle = INK; x.font = '36px Lucky'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(lt, 0, -65); }
  else if (name === 'shovel') {   // 2026-12-23 (Atari story): digging shovel, swings with a dig motion
    x.rotate(-.35 + Math.sin(t * 5) * .18); x.fillStyle = '#8a5a3c'; rr(x, -7, -175, 14, 150, 5); x.fill(); x.stroke(); x.fillStyle = '#b9bcc6'; x.beginPath(); x.moveTo(-34, -30); x.lineTo(34, -30); x.lineTo(24, 40); x.lineTo(0, 56); x.lineTo(-24, 40); x.closePath(); x.fill(); x.stroke(); }
  else if (name === 'tape') {   // 2026-12-10: roll of tape; arg 'masking' (beige paper tape, strip hangs down) | 'clear' (see-through) | color
    x.rotate(Math.sin(t * 2.5) * .12); const mask = !arg || arg === 'masking', clr = arg === 'clear', col = mask ? '#e6d29a' : clr ? 'rgba(210,235,255,.55)' : arg;
    const sw = Math.sin(t * 3) * 10; x.fillStyle = col; x.beginPath(); x.moveTo(40, -50); x.lineTo(56, -50); x.lineTo(60 + sw, 40); x.lineTo(44 + sw, 40); x.closePath(); x.fill(); x.lineWidth = 4; x.stroke(); x.lineWidth = 7;
    x.fillStyle = col; ellipse(x, 0, -70, 62, 62); x.fill(); x.stroke(); x.fillStyle = clr ? 'rgba(170,200,230,.8)' : '#c9b37a'; ellipse(x, 0, -70, 46, 46); x.fill();
    x.fillStyle = '#d9b98a'; ellipse(x, 0, -70, 34, 34); x.fill(); x.stroke(); x.fillStyle = PAL.paper; ellipse(x, 0, -70, 24, 24); x.fill(); x.stroke();
  }
  else if (name === 'gum') {   // 2026-12-10: pink bubble gum; default = wrapped piece, arg 'bubble' = pink bubble that grows and pops, 'box' = box of gum pieces
    if (arg === 'bubble') { const c = (t * .45) % 1, r = c < .9 ? 20 + c * 90 : 0; if (r) { x.fillStyle = '#ff8ac0'; ellipse(x, 0, -40 - r, r, r * .95); x.fill(); x.stroke(); x.fillStyle = 'rgba(255,255,255,.6)'; ellipse(x, -r * .35, -40 - r * 1.35, r * .22, r * .14); x.fill(); } else { x.fillStyle = '#ff8ac0'; for (const [dx, dy] of [[-30, -60], [25, -50], [0, -90], [-20, -20], [30, -100]]) { ellipse(x, dx, dy, 10, 8); x.fill(); x.stroke(); } } }
    else if (arg === 'box') { x.rotate(-.06); x.fillStyle = '#fff'; rr(x, -85, -110, 170, 100, 8); x.fill(); x.stroke(); for (let i = 0; i < 6; i++) { const cx = -55 + (i % 3) * 55, cy = -92 + Math.floor(i / 3) * 30; x.fillStyle = '#ff8ac0'; rr(x, cx - 22, cy, 44, 24, 6); x.fill(); x.lineWidth = 4; x.stroke(); } x.lineWidth = 7; x.fillStyle = '#e03a3a'; rr(x, -85, -40, 170, 30, 4); x.fill(); x.stroke(); x.fillStyle = '#fff'; x.font = '20px Lucky'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.save(); if (facing < 0) x.scale(-1, 1); x.fillText('BUBBLE GUM', 0, -24); x.restore(); }
    else { x.rotate(-.2 + Math.sin(t * 3) * .1); x.fillStyle = '#ffffff'; rr(x, -60, -70, 120, 56, 8); x.fill(); x.stroke(); x.fillStyle = '#ff8ac0'; rr(x, -36, -64, 72, 44, 8); x.fill(); x.lineWidth = 4; x.stroke(); x.lineWidth = 7; x.fillStyle = '#e03a3a'; for (const s of [-1, 1]) { x.beginPath(); x.moveTo(s * 60, -70); x.lineTo(s * 84, -84); x.lineTo(s * 84, -0); x.lineTo(s * 60, -14); x.closePath(); x.fill(); x.stroke(); } }
  }
  else if (name === 'tissues') {   // 2026-12-10: tissue box with a tissue fluttering out; arg 'one' = single tissue held up, 'cream' = jar of cold cream
    if (arg === 'one') { x.rotate(-.1); const f = Math.sin(t * 4) * 10; x.fillStyle = '#ffffff'; x.beginPath(); x.moveTo(-50, -20); x.quadraticCurveTo(-60 + f, -90, -40, -150); x.quadraticCurveTo(0, -165 + f, 45, -148); x.quadraticCurveTo(60 - f, -80, 50, -20); x.quadraticCurveTo(0, -5, -50, -20); x.fill(); x.stroke(); }
    else if (arg === 'cream') { x.fillStyle = '#ff9fc8'; rr(x, -50, -60, 100, 60, 10); x.fill(); x.stroke(); x.fillStyle = '#fff4f8'; rr(x, -44, -88, 88, 30, 8); x.fill(); x.stroke(); x.fillStyle = '#fff'; ellipse(x, 0, -92, 34, 14); x.fill(); x.lineWidth = 4; x.stroke(); x.lineWidth = 7; x.fillStyle = INK; x.font = '18px Lucky'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.save(); if (facing < 0) x.scale(-1, 1); x.fillText('CREAM', 0, -30); x.restore(); }
    else { x.rotate(-.06); x.fillStyle = arg || '#7fb8ff'; rr(x, -90, -90, 180, 90, 8); x.fill(); x.stroke(); x.fillStyle = 'rgba(255,255,255,.5)'; for (let i = 0; i < 3; i++) { ellipse(x, -50 + i * 50, -40, 16, 16); x.fill(); } x.fillStyle = 'rgba(0,0,0,.2)'; rr(x, -40, -94, 80, 14, 7); x.fill();
      const f = Math.sin(t * 5) * 14; x.fillStyle = '#fff'; x.beginPath(); x.moveTo(-26, -90); x.quadraticCurveTo(-40 + f, -140, -10 + f, -180); x.quadraticCurveTo(10, -150, 30 + f * .6, -175); x.quadraticCurveTo(30, -130, 26, -90); x.closePath(); x.fill(); x.stroke(); }
  }
  else if (name === 'candies') {   // 2026-12-23 (Mars vs Hershey story): small paper bag full of round button candies (arg 'reese' = orange/yellow/brown peanut-butter pieces, default = rainbow chocolate buttons); candies bounce a little
    const cols = arg === 'reese' ? ['#f08a1c', '#f2c230', '#8a4a1f'] : ['#e03a3a', '#2f6fd8', '#3fae5a', '#f2c230', '#f08a1c', '#7a4a2a'];
    x.fillStyle = '#d8b88a'; x.beginPath(); x.moveTo(-62, 0); x.lineTo(-50, -118); x.lineTo(50, -118); x.lineTo(62, 0); x.closePath(); x.fill(); x.stroke();
    x.fillStyle = '#fff'; x.save(); if (facing < 0) x.scale(-1, 1); x.font = '26px Lucky'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillStyle = arg === 'reese' ? '#f08a1c' : '#e03a3a'; x.fillText(arg === 'reese' ? 'PIECES' : 'CANDY', 0, -48); x.restore();
    x.lineWidth = 5; for (let i = 0; i < 9; i++) { const cx = -40 + (i % 5) * 20 + (i > 4 ? 10 : 0), cy = -128 - (i > 4 ? 18 : 0) - Math.abs(Math.sin(t * 4 + i)) * 4; x.fillStyle = cols[i % cols.length]; ellipse(x, cx, cy, 13, 13); x.fill(); x.stroke(); }
  }
  else if (name === 'jelly') {   // 2026-12-10: wobbly gelatin dessert on a plate (wobbles); arg = color (default red)
    const c = arg || '#e8283c', w = Math.sin(t * 9) * .08; x.fillStyle = '#fff'; ellipse(x, 0, -14, 100, 26); x.fill(); x.stroke();
    x.save(); x.translate(0, -24); x.transform(1, 0, w, 1, 0, 0); x.scale(1 - w * .5, 1 + w * .5);
    x.fillStyle = c; x.globalAlpha = .9; x.beginPath(); x.moveTo(-70, 0); x.lineTo(-58, -110); x.quadraticCurveTo(0, -130, 58, -110); x.lineTo(70, 0); x.quadraticCurveTo(0, 14, -70, 0); x.fill(); x.globalAlpha = 1; x.stroke();
    x.strokeStyle = 'rgba(0,0,0,.18)'; x.lineWidth = 5; for (const dx of [-30, 0, 30]) { x.beginPath(); x.moveTo(dx * 1.15, 4); x.lineTo(dx, -118); x.stroke(); }
    x.fillStyle = 'rgba(255,255,255,.55)'; rr(x, -46, -100, 14, 70, 7); x.fill(); x.restore();
  }
  else if (name === 'cottoncandy') {   // 2026-12-10: fluffy cotton candy on a paper cone/stick (fluff wobbles); arg = color (default pink)
    const c = arg || '#ffa6d2'; x.rotate(-.15 + Math.sin(t * 2.4) * .06); x.fillStyle = '#fffaf0'; x.beginPath(); x.moveTo(-10, 40); x.lineTo(10, 40); x.lineTo(16, -60); x.lineTo(-16, -60); x.closePath(); x.fill(); x.stroke();
    const P = [[0, -120, 62], [-44, -100, 42], [44, -104, 44], [-26, -160, 40], [28, -160, 42], [0, -190, 34], [-50, -140, 32], [52, -138, 32]];
    x.fillStyle = c; for (const [cx, cy, r] of P) { ellipse(x, cx + Math.sin(t * 3 + cx) * 3, cy, r, r * .9); x.fill(); x.stroke(); }
    for (const [cx, cy, r] of P) { ellipse(x, cx + Math.sin(t * 3 + cx) * 3, cy, r - 4, r * .9 - 4); x.fill(); }
    x.fillStyle = 'rgba(255,255,255,.45)'; for (const [cx, cy, r] of P.slice(0, 5)) { ellipse(x, cx - r * .3, cy - r * .35, r * .3, r * .2); x.fill(); }
  }
  else if (name === 'ketchup') {   // 2026-12-10: red squeeze bottle with white cap and KETCHUP label (squeezes)
    const sq = 1 - Math.abs(Math.sin(t * 3)) * .06; x.rotate(-.1); x.scale(sq, 1);
    x.fillStyle = '#d8281e'; rr(x, -34, -150, 68, 150, 22); x.fill(); x.stroke(); x.fillStyle = '#fff'; rr(x, -20, -176, 40, 30, 6); x.fill(); x.stroke(); x.fillStyle = '#fff'; x.beginPath(); x.moveTo(-6, -176); x.lineTo(0, -196); x.lineTo(6, -176); x.closePath(); x.fill(); x.stroke();
    x.fillStyle = '#fff8e0'; rr(x, -30, -110, 60, 52, 6); x.fill(); x.fillStyle = '#2f9a3a'; ellipse(x, 0, -96, 9, 6); x.fill(); x.fillStyle = '#d8281e'; x.font = '15px Lucky'; x.textAlign = 'center'; x.textBaseline = 'middle'; if (facing < 0) x.scale(-1, 1); x.fillText('KETCHUP', 0, -72);
  }
  else if (name === 'pills') {   // 2026-12-10: old brown medicine bottle with a tomato on the label, pills jump out
    x.rotate(-.1); const c = arg || '#7a4a2a';
    x.fillStyle = c; rr(x, -40, -130, 80, 130, 12); x.fill(); x.stroke(); x.fillStyle = INK; rr(x, -22, -158, 44, 30, 5); x.fill();
    x.fillStyle = '#f4ead0'; rr(x, -34, -104, 68, 70, 6); x.fill(); x.stroke(); x.fillStyle = '#e0302a'; ellipse(x, 0, -80, 16, 14); x.fill(); x.stroke(); x.fillStyle = '#2f9a3a'; x.fillRect(-6, -98, 12, 6);
    x.fillStyle = INK; x.font = '13px Lucky'; x.textAlign = 'center'; x.textBaseline = 'middle'; if (facing < 0) x.scale(-1, 1); x.fillText('PILLS', 0, -50); if (facing < 0) x.scale(-1, 1);
    for (let i = 0; i < 3; i++) { const ph = (t * 1.6 + i / 3) % 1; x.fillStyle = '#e8e0f0'; ellipse(x, -10 + i * 10 + ph * 20 * (i - 1), -165 - Math.sin(ph * Math.PI) * 50, 9, 6); x.fill(); x.stroke(); }
  }
  else if (name === 'cards') {   // 2026-12-10: fan of small flower playing cards (red/black/white), fan opens and closes a bit
    const sp = .22 + Math.sin(t * 2) * .05; x.rotate(-.1); const UNO = arg === 'uno'; const C = UNO ? ['#e03a3a', '#ffd23f', '#2f9a3a', '#2f6ad6', '#e03a3a'] : ['#e03a3a', '#fbfbf6', '#1d1d24', '#fbfbf6', '#e03a3a'];
    for (let i = 0; i < 5; i++) { x.save(); x.rotate((i - 2) * sp); x.fillStyle = C[i]; rr(x, -26, -120, 52, 84, 6); x.fill(); x.stroke();
      if (UNO) { x.fillStyle = '#fbfbf6'; ellipse(x, 0, -78, 17, 24); x.fill(); x.stroke(); x.fillStyle = INK; x.font = '26px Lucky'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(String(i + 1), 0, -76); x.restore(); continue; } x.fillStyle = i % 2 ? '#e03a3a' : '#ffd23f'; ellipse(x, 0, -90, 11, 11); x.fill(); x.fillStyle = '#2f9a3a'; x.fillRect(-3, -78, 6, 22); x.restore(); }
  }
  else if (name === 'ricebowl') {   // 2026-12-10: bowl of instant rice with steam + chopsticks
    x.rotate(-.06); x.fillStyle = '#fbfbf6'; x.beginPath(); x.ellipse(0, -60, 54, 34, 0, Math.PI, 0); x.closePath(); x.fill(); x.stroke();
    for (const [dx, dy] of [[-30, -64], [-14, -72], [2, -70], [18, -66], [32, -62], [-22, -58], [10, -60]]) { ellipse(x, dx, dy, 9, 6); x.fill(); x.stroke(); }
    x.fillStyle = arg || '#e03a3a'; x.beginPath(); x.moveTo(-56, -60); x.lineTo(56, -60); x.quadraticCurveTo(50, -6, 0, -4); x.quadraticCurveTo(-50, -6, -56, -60); x.fill(); x.stroke();
    x.fillStyle = '#8a5a3c'; x.save(); x.translate(20, -80); x.rotate(.5); x.fillRect(-4, -70, 8, 80); x.fillRect(10, -70, 8, 80); x.restore();
    x.strokeStyle = 'rgba(255,255,255,.8)'; x.lineWidth = 5; const w = Math.sin(t * 4) * 7; x.beginPath(); x.moveTo(-14, -85); x.quadraticCurveTo(-24 + w, -110, -12, -135); x.moveTo(6, -85); x.quadraticCurveTo(-4 - w, -110, 8, -135); x.stroke();
  }
  else if (name === 'noodles') {   // 2026-12-24 (ramen story): bowl of instant noodles, steam, chopsticks (arg = bowl color)
    x.rotate(-.05); x.fillStyle = '#f2c94c'; x.strokeStyle = '#b8892a'; x.lineWidth = 4;
    for (let i = 0; i < 6; i++) { x.beginPath(); x.moveTo(-42 + i * 15, -70); x.quadraticCurveTo(-30 + i * 15, -92 - (i % 2) * 8, -20 + i * 15, -68); x.stroke(); }
    x.strokeStyle = '#2a2438'; x.lineWidth = 5; x.fillStyle = arg || '#e03a3a'; x.beginPath(); x.moveTo(-56, -66); x.lineTo(56, -66); x.quadraticCurveTo(50, -6, 0, -4); x.quadraticCurveTo(-50, -6, -56, -66); x.fill(); x.stroke();
    x.fillStyle = '#fff'; x.beginPath(); x.ellipse(0, -66, 56, 10, 0, 0, Math.PI * 2); x.fill(); x.stroke();
    x.fillStyle = '#8a5a3c'; x.save(); x.translate(18, -80); x.rotate(.5); x.fillRect(-4, -70, 8, 80); x.fillRect(10, -70, 8, 80); x.restore();
    x.strokeStyle = 'rgba(255,255,255,.8)'; x.lineWidth = 5; const w = Math.sin(t * 4) * 7; x.beginPath(); x.moveTo(-14, -95); x.quadraticCurveTo(-24 + w, -120, -12, -145); x.moveTo(6, -95); x.quadraticCurveTo(-4 - w, -120, 8, -145); x.stroke();
  }
  else if (name === 'sstring') {   // 2026-12-24 (Silly String story): spray can shooting wavy colorful strings forward; arg = can color
    x.rotate(-.05); const c = arg || '#2f8fe0'; x.fillStyle = c; rr(x, -34, -140, 68, 130, 12); x.fill(); x.stroke();
    x.fillStyle = '#e8e8ee'; rr(x, -26, -166, 52, 30, 8); x.fill(); x.stroke(); x.fillStyle = '#ff4f7b'; rr(x, 8, -180, 30, 14, 5); x.fill(); x.stroke();
    x.fillStyle = '#ffffff'; rr(x, -28, -108, 56, 56, 6); x.fill(); x.lineWidth = 4; x.stroke(); x.lineWidth = 7;
    x.save(); if (facing < 0) x.scale(-1, 1); x.fillStyle = INK; x.font = '18px Lucky'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText('SILLY', 0, -88); x.fillText('STRING', 0, -68); x.restore();
    const cols = ['#ff4f7b', '#ffd23f', '#2fd6a3', '#6b4de6', '#ff8a3d']; x.lineCap = 'round'; x.lineWidth = 9;
    for (let i = 0; i < 5; i++) { x.strokeStyle = cols[i]; x.beginPath(); for (let k = 0; k <= 16; k++) { const px = 30 + k * 17 + i * 4, py = -176 - k * 2.5 + Math.sin(k * .9 + t * 9 + i * 1.3) * (6 + k * 1.3) + (i - 2) * 9; k ? x.lineTo(px, py) : x.moveTo(px, py); } x.stroke(); }
    x.lineWidth = 7; x.strokeStyle = INK; }
  else if (name === 'crystal') {   // 2026-12-24 (Magic 8 Ball story): glass crystal ball on a wooden stand
    x.rotate(Math.sin(t * 2) * .04); x.fillStyle = '#7a5a3c'; x.beginPath(); x.moveTo(-40, 0); x.lineTo(40, 0); x.lineTo(26, -26); x.lineTo(-26, -26); x.closePath(); x.fill(); x.stroke(); x.fillStyle = 'rgba(170,215,255,.75)'; ellipse(x, 0, -100, 70, 70); x.fill(); x.stroke(); x.fillStyle = 'rgba(255,255,255,.7)'; ellipse(x, -24, -126, 18, 11); x.fill(); const sp = (t * 2) % 1; x.fillStyle = '#fff'; ellipse(x, 20, -90, 6 * sp, 6 * sp); x.fill(); }
  else if (name === 'eightball') {   // 2026-12-24 (Magic 8 Ball story): black 8 ball, wobbles; arg = answer text (shows the blue window with a white triangle instead of the 8)
    x.rotate(Math.sin(t * 7) * .12); x.fillStyle = '#17171d'; ellipse(x, 0, -80, 78, 78); x.fill(); x.stroke();
    x.fillStyle = 'rgba(255,255,255,.28)'; ellipse(x, -28, -112, 22, 14); x.fill();
    if (arg) { x.fillStyle = '#2a4fd8'; ellipse(x, 0, -80, 38, 38); x.fill(); x.lineWidth = 4; x.stroke(); x.fillStyle = '#dfe9ff'; x.beginPath(); x.moveTo(-26, -92); x.lineTo(26, -92); x.lineTo(0, -52); x.closePath(); x.fill(); x.lineWidth = 7;
      x.save(); if (facing < 0) x.scale(-1, 1); x.fillStyle = '#1d3fa8'; x.font = '15px Lucky'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(arg.slice(0, 7).toUpperCase(), 0, -80); x.restore(); }
    else { x.fillStyle = '#ffffff'; ellipse(x, 0, -88, 32, 32); x.fill(); x.lineWidth = 4; x.stroke(); x.lineWidth = 7; x.save(); if (facing < 0) x.scale(-1, 1); x.fillStyle = INK; x.font = '46px Lucky'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText('8', 0, -86); x.restore(); } }
  else if (name === 'tots') {   // 2026-12-24 (Tater Tots story): red paper tray of golden potato barrels with steam; arg 'one' = a single big tot
    x.rotate(-.04); const f = (cx, cy, r) => { x.fillStyle = '#e0a23c'; rr(x, cx - 16 * r, cy - 22 * r, 32 * r, 44 * r, 14 * r); x.fill(); x.stroke(); x.fillStyle = '#9a5f1e'; for (const [dx, dy] of [[-5, -8], [6, 2], [-4, 10]]) { ellipse(x, cx + dx * r, cy + dy * r, 3 * r, 3 * r); x.fill(); } };
    if (arg === 'one') { x.rotate(.25); f(0, -80, 2.2); }
    else { for (const [cx, cy, rot] of [[-40, -78, -.3], [-10, -92, .1], [24, -80, .35], [44, -64, -.15], [-24, -58, .25], [8, -62, -.4]]) { x.save(); x.translate(cx, cy); x.rotate(rot); f(0, 0, 1); x.restore(); }
      x.fillStyle = '#e8402f'; x.beginPath(); x.moveTo(-70, -60); x.lineTo(70, -60); x.lineTo(54, 0); x.lineTo(-54, 0); x.closePath(); x.fill(); x.stroke(); x.fillStyle = '#fff'; for (let i = 0; i < 3; i++) { x.beginPath(); x.moveTo(-40 + i * 38, -58); x.lineTo(-28 + i * 38, -58); x.lineTo(-24 + i * 33, -4); x.lineTo(-34 + i * 33, -4); x.closePath(); x.fill(); } }
    x.strokeStyle = 'rgba(255,255,255,.85)'; x.lineWidth = 6; x.lineCap = 'round'; for (const sx of [-30, 5, 38]) { x.beginPath(); x.moveTo(sx, -130); x.quadraticCurveTo(sx + 12 + Math.sin(t * 3 + sx) * 6, -150, sx - 4, -172 - ((t * 20 + sx) % 14)); x.stroke(); } x.strokeStyle = INK; x.lineWidth = 7; }
  else if (name === 'moth') {   // 2026-12-24 (first computer bug story): logbook page with a big moth taped on it, wings flutter; arg 'live' = just the fluttering moth
    const live = arg === 'live', fl = Math.sin(t * 14) * .35; x.rotate(-.05);
    if (!live) { x.fillStyle = '#f4efe2'; rr(x, -85, -185, 170, 190, 6); x.fill(); x.stroke(); x.lineWidth = 3; x.strokeStyle = 'rgba(60,70,120,.6)'; for (let y = -165; y < -10; y += 22) { x.beginPath(); x.moveTo(-70, y); x.lineTo(70, y); x.stroke(); } x.strokeStyle = INK; x.lineWidth = 7; x.fillStyle = 'rgba(255,240,170,.9)'; x.fillRect(-26, -128, 52, 16); x.strokeRect(-26, -128, 52, 16); }
    x.save(); x.translate(0, live ? -90 : -70);
    x.fillStyle = '#b89a78'; for (const s of [-1, 1]) { x.save(); x.rotate(s * (.25 + fl)); x.beginPath(); x.ellipse(s * 34, -14, 38, 22, s * -.4, 0, Math.PI * 2); x.fill(); x.stroke(); x.beginPath(); x.ellipse(s * 28, 22, 26, 16, s * .5, 0, Math.PI * 2); x.fill(); x.stroke(); x.restore(); }
    x.fillStyle = '#6e5a44'; ellipse(x, 0, 4, 9, 34); x.fill(); x.stroke(); ellipse(x, 0, -30, 9, 9); x.fill(); x.stroke();
    x.lineWidth = 4; for (const s of [-1, 1]) { x.beginPath(); x.moveTo(s * 4, -38); x.quadraticCurveTo(s * 18, -62, s * 28, -58); x.stroke(); } x.restore();
  }
  else if (name === 'penguin') {   // 2026-12-24 (Sir Nils Olav story): held king penguin (black back, white belly, orange cheek patches, yellow beak); arg 'medal' = gold medals on chest, 'hat' = red guard cap
    const fl = Math.sin(t * 3) * .18; x.rotate(Math.sin(t * 2) * .04);
    x.fillStyle = '#1f2430'; ellipse(x, 0, -80, 46, 82); x.fill(); x.stroke();
    x.fillStyle = '#f4f1e8'; ellipse(x, 0, -70, 30, 64); x.fill();
    for (const s of [-1, 1]) { x.fillStyle = '#1f2430'; x.save(); x.translate(s * 44, -100); x.rotate(s * (.35 + fl)); ellipse(x, 0, 20, 12, 36); x.fill(); x.stroke(); x.restore(); }
    x.fillStyle = '#ffb02e'; ellipse(x, -16, -150, 10, 12); x.fill(); ellipse(x, 16, -150, 10, 12); x.fill();
    x.fillStyle = '#ffb02e'; ellipse(x, 0, 6, 28, 10); x.fill(); x.stroke();
    x.fillStyle = '#fff'; ellipse(x, -12, -158, 6, 6); x.fill(); ellipse(x, 12, -158, 6, 6); x.fill(); x.fillStyle = INK; ellipse(x, -11, -157, 3, 3); x.fill(); ellipse(x, 13, -157, 3, 3); x.fill();
    x.fillStyle = '#ffd23f'; x.beginPath(); x.moveTo(-8, -148); x.lineTo(0, -126); x.lineTo(8, -148); x.closePath(); x.fill(); x.stroke();
    if (arg === 'medal') { x.fillStyle = '#ffd23f'; for (const [dx, dy] of [[-12, -94], [6, -88], [-2, -72]]) { ellipse(x, dx, dy, 7, 7); x.fill(); x.stroke(); } }
    if (arg === 'hat') { x.fillStyle = '#c0392b'; rr(x, -26, -196, 52, 26, 6); x.fill(); x.stroke(); x.fillStyle = '#1f2430'; x.fillRect(-26, -176, 52, 8); }
  }
  else if (name === 'bread') {   // 2026-12-24 (sliced bread story): loaf of bread; arg 'sliced' = cut into slices
    x.rotate(-.04); const sl = arg === 'sliced';
    x.fillStyle = '#e9c27a'; rr(x, -70, -70, 140, 62, 10); x.fill(); x.stroke();
    x.fillStyle = '#c98a3a'; x.beginPath(); x.moveTo(-76, -64); x.quadraticCurveTo(-78, -112, -40, -112); x.lineTo(40, -112); x.quadraticCurveTo(78, -112, 76, -64); x.closePath(); x.fill(); x.stroke();
    if (sl) { x.lineWidth = 3; for (const sx of [-42, -14, 14, 42]) { x.beginPath(); x.moveTo(sx, -108); x.lineTo(sx, -10); x.stroke(); } }
    else { x.fillStyle = '#b87a2e'; for (const sx of [-34, 0, 34]) { x.beginPath(); x.moveTo(sx - 8, -104); x.lineTo(sx + 8, -92); x.lineTo(sx + 2, -92); x.closePath(); x.fill(); } }
  }
  else if (name === 'poptart') {   // 2026-12-24 (Pop-Tarts story): toaster pastry, frosting + sprinkles (arg = frosting color)
    x.rotate(Math.sin(t * 2.5) * .06 - .05);
    x.fillStyle = '#e0a85a'; rr(x, -50, -120, 100, 120, 16); x.fill(); x.stroke();
    x.fillStyle = arg || '#ff6fa0'; rr(x, -40, -110, 80, 100, 12); x.fill(); x.stroke();
    x.fillStyle = '#fff'; for (const [dx, dy, r] of [[-22, -92, .5], [10, -88, 1.2], [24, -66, .2], [-12, -60, .9], [14, -36, 1.5], [-26, -30, .1], [0, -18, .7]]) { x.save(); x.translate(dx, dy); x.rotate(r); x.fillRect(-7, -2, 14, 4); x.restore(); }
    x.fillStyle = '#e0a85a'; for (const dx of [-30, -15, 0, 15, 30]) { x.fillRect(dx - 2, -118, 4, 8); x.fillRect(dx - 2, -10, 4, 8); }
  }
  else if (name === 'zipper') {   // 2026-12-24 (zipper story): two cloth strips closed by a zipper with a metal pull (arg = cloth color)
    x.rotate(.03 + Math.sin(t * 2) * .03); const c = arg || '#3a6ff0';
    x.fillStyle = c; x.beginPath(); x.moveTo(-60, -150); x.lineTo(-4, -150); x.lineTo(-4, 0); x.lineTo(-60, 0); x.closePath(); x.fill(); x.stroke();
    x.beginPath(); x.moveTo(4, -150); x.lineTo(60, -150); x.lineTo(60, 0); x.lineTo(4, 0); x.closePath(); x.fill(); x.stroke();
    x.fillStyle = '#d6d6de'; x.lineWidth = 2; for (let y = -144; y < 0; y += 10) { x.fillRect(-9, y, 8, 6); x.strokeRect(-9, y, 8, 6); x.fillRect(1, y + 5, 8, 6); x.strokeRect(1, y + 5, 8, 6); }
    x.lineWidth = 4; x.fillStyle = '#c9c9d6'; rr(x, -14, -112, 28, 30, 6); x.fill(); x.stroke(); x.fillStyle = '#f4d35e'; rr(x, -8, -78, 16, 36, 6); x.fill(); x.stroke();
  }
  else if (name === 'twinkie') {   // 2026-12-24 (Twinkies story, Batch F): golden sponge cake log with 3 filling holes; arg 'banana' = yellow banana-cream peek + banana slice, default white cream
    x.rotate(-.06 + Math.sin(t * 2) * .03); x.fillStyle = '#f2c46a'; rr(x, -78, -70, 156, 62, 30); x.fill(); x.stroke();
    x.fillStyle = '#d99a3c'; rr(x, -70, -26, 140, 14, 7); x.fill(); x.fillStyle = arg === 'banana' ? '#ffe45c' : '#fff6e0';
    for (const dx of [-38, 0, 38]) { ellipse(x, dx, -38, 10, 6); x.fill(); x.stroke(); }
    if (arg === 'banana') { x.fillStyle = '#ffe45c'; ellipse(x, 90, -30, 18, 18); x.fill(); x.stroke(); x.fillStyle = '#e8b830'; ellipse(x, 90, -30, 7, 7); x.fill(); } }
  else if (name === 'sandwich') {   // 2026-12-24 (Oreo vs Hydrox story, Batch F): round cream-sandwich cookie, two dark wafers with white cream; arg = label text on top wafer (default none)
    x.rotate(-.1 + Math.sin(t * 2) * .03); x.fillStyle = '#3b2a24'; ellipse(x, 0, -78, 62, 26); x.fill(); x.stroke(); x.fillStyle = '#fff8ea'; rr(x, -58, -66, 116, 18, 6); x.fill(); x.stroke();
    x.fillStyle = '#3b2a24'; ellipse(x, 0, -34, 62, 26); x.fill(); x.stroke(); x.strokeStyle = 'rgba(255,255,255,.35)'; x.lineWidth = 3; x.beginPath(); x.ellipse(0, -80, 40, 14, 0, 0, Math.PI * 2); x.stroke();
    if (arg) { x.save(); if (facing < 0) x.scale(-1, 1); x.fillStyle = '#fff8ea'; x.font = '20px Lucky'; x.textAlign = 'center'; x.fillText(arg, 0, -73); x.restore(); } }
  else if (name === 'tomato') {   // 2026-12-24 (tomato legal case story, Batch F): red tomato with green star-leaf top; arg 'slice' = cut half with seeds
    x.rotate(-.06 + Math.sin(t * 2) * .03); const cut = arg === 'slice'; x.fillStyle = '#e53935'; ellipse(x, 0, -58, 62, 54); x.fill(); x.stroke();
    if (cut) { x.fillStyle = '#ff8a80'; ellipse(x, 0, -58, 48, 40); x.fill(); x.fillStyle = '#ffe082'; for (const [dx, dy] of [[-18, -66], [0, -50], [16, -68], [-6, -76], [20, -48]]) { ellipse(x, dx, dy, 5, 7); x.fill(); } }
    else { x.fillStyle = 'rgba(255,255,255,.4)'; ellipse(x, -22, -80, 12, 7); x.fill(); }
    x.fillStyle = '#43a047'; x.beginPath(); for (let i = 0; i < 10; i++) { const a = i / 10 * Math.PI * 2, r = i % 2 ? 10 : 26; x.lineTo(Math.cos(a) * r, -108 + Math.sin(a) * r * .5); } x.closePath(); x.fill(); x.stroke(); }
  else if (name === 'icee') {   // 2026-12-24 (ICEE story, Batch F): tall clear cup with swirly frozen slush dome, straw and sparkles; arg = slush color
    x.rotate(-.05 + Math.sin(t * 2.5) * .03); const c = arg || '#ff4f7b'; x.fillStyle = 'rgba(210,235,255,.85)'; x.beginPath(); x.moveTo(-44, -118); x.lineTo(44, -118); x.lineTo(34, 0); x.lineTo(-34, 0); x.closePath(); x.fill(); x.stroke();
    x.fillStyle = c; x.beginPath(); x.moveTo(-41, -96); x.lineTo(41, -96); x.lineTo(33, -6); x.lineTo(-33, -6); x.closePath(); x.fill(); ellipse(x, 0, -126, 48, 28); x.fill(); x.stroke();
    x.fillStyle = 'rgba(255,255,255,.6)'; for (const [dx, dy] of [[-18, -60], [8, -40], [20, -78], [-8, -90]]) { ellipse(x, dx, dy, 5, 5); x.fill(); }
    x.strokeStyle = '#fff'; x.lineWidth = 9; x.beginPath(); x.moveTo(14, -130); x.lineTo(30, -200); x.stroke(); x.strokeStyle = INK; x.lineWidth = 3; x.beginPath(); x.moveTo(14, -130); x.lineTo(30, -200); x.stroke(); x.lineWidth = 7;
    const s = Math.floor(t * 6) % 3; x.fillStyle = '#fff'; ellipse(x, -50 + s * 20, -150 + s * 8, 4, 4); x.fill(); }
  else if (name === 'popsicle') {   // 2026-12-10: ice pop on a wooden stick (arg color; 'twin' = double stick; 'glass' = frozen glass of soda with the stick in it)
    x.rotate(-.12 + Math.sin(t * 2.5) * .08); const c = (arg && arg[0] === '#') ? arg : '#ff4f7b';
    if (arg === 'glass') { x.fillStyle = 'rgba(200,230,255,.55)'; rr(x, -38, -120, 76, 120, 8); x.fill(); x.stroke(); x.fillStyle = '#c05a2a'; rr(x, -32, -90, 64, 84, 6); x.fill(); x.fillStyle = 'rgba(255,255,255,.7)'; for (const [dx, dy] of [[-18, -80], [10, -60], [-6, -30], [16, -24]]) { ellipse(x, dx, dy, 5, 3); x.fill(); } x.fillStyle = '#e0b878'; rr(x, -6, -190, 12, 110, 4); x.fill(); x.stroke(); }
    else { const tw = arg === 'twin'; x.fillStyle = '#e0b878'; for (const dx of (tw ? [-22, 22] : [0])) { rr(x, dx - 7, -50, 14, 60, 5); x.fill(); x.stroke(); }
      x.fillStyle = tw ? '#ff8a3d' : c; rr(x, tw ? -56 : -38, -170, tw ? 112 : 76, 128, 30); x.fill(); x.stroke(); x.fillStyle = 'rgba(255,255,255,.45)'; rr(x, tw ? -44 : -26, -156, 12, 80, 6); x.fill();
      const d = (Math.sin(t * 2) * .5 + .5) * 10; x.fillStyle = tw ? '#ff8a3d' : c; ellipse(x, 20, -40 + d, 5, 8); x.fill(); }
  }
  else if (name === 'teddy') {   // 2026-12-10: held stuffed teddy bear (arg fur color), waves an arm
    const f = arg || '#b07a48', w = Math.sin(t * 3) * .3; x.rotate(Math.sin(t * 2) * .06); x.fillStyle = f;
    ellipse(x, 0, -60, 46, 54); x.fill(); x.stroke(); x.save(); x.translate(-40, -80); x.rotate(-.5 + w); ellipse(x, 0, -20, 15, 26); x.fill(); x.stroke(); x.restore(); ellipse(x, 40, -66, 15, 24); x.fill(); x.stroke();
    ellipse(x, -24, -10, 18, 14); x.fill(); x.stroke(); ellipse(x, 24, -10, 18, 14); x.fill(); x.stroke();
    for (const s of [-1, 1]) { ellipse(x, s * 30, -176, 16, 16); x.fill(); x.stroke(); } ellipse(x, 0, -140, 44, 40); x.fill(); x.stroke();
    x.fillStyle = '#ecd2a8'; ellipse(x, 0, -60, 26, 32); x.fill(); ellipse(x, 0, -126, 18, 13); x.fill(); x.stroke(); x.fillStyle = INK; ellipse(x, 0, -132, 7, 5); x.fill(); ellipse(x, -15, -150, 5, 6); x.fill(); ellipse(x, 15, -150, 5, 6); x.fill();
    x.fillStyle = '#e03a3a'; x.beginPath(); x.moveTo(0, -104); x.lineTo(-22, -114); x.lineTo(-22, -94); x.closePath(); x.moveTo(0, -104); x.lineTo(22, -114); x.lineTo(22, -94); x.closePath(); x.fill(); x.stroke();
  }
  else if (name === 'toycar') { // toy car (2027-01 Hot Wheels story): arg = body color (hot rod: flame stripe, wide wheels spin) or 'old[:#color]' (plain boxy 1950s car, thin slow wheels)
    const old = arg && arg.startsWith('old'), col = (old ? (arg.slice(3) || '#6b8fb8') : (arg || '#ff8a1c')), spin = t * (old ? 3 : 14);
    x.rotate(-.12); x.fillStyle = col; x.lineWidth = 7;
    x.beginPath(); if (old) { x.moveTo(-84, -34); x.lineTo(-84, -64); x.lineTo(-50, -68); x.lineTo(-34, -102); x.lineTo(34, -102); x.lineTo(52, -68); x.lineTo(84, -62); x.lineTo(84, -34); }
    else { x.moveTo(-90, -34); x.lineTo(-92, -58); x.lineTo(-30, -66); x.lineTo(-6, -92); x.lineTo(40, -92); x.lineTo(62, -64); x.lineTo(92, -58); x.lineTo(90, -34); }
    x.closePath(); x.fill(); x.stroke();
    x.fillStyle = '#cfe9ff'; x.beginPath(); if (old) { x.moveTo(-28, -70); x.lineTo(-14, -94); x.lineTo(28, -94); x.lineTo(42, -70); } else { x.moveTo(-20, -68); x.lineTo(-2, -86); x.lineTo(34, -86); x.lineTo(50, -68); } x.closePath(); x.fill(); x.stroke();
    if (!old) { x.fillStyle = '#ffd23f'; x.beginPath(); x.moveTo(-88, -44); x.quadraticCurveTo(-40, -52, -10, -44); x.quadraticCurveTo(-40, -38, -88, -38); x.closePath(); x.fill(); }
    for (const wx of [-50, 52]) { const R = old ? 15 : 24; x.fillStyle = INK; ellipse(x, wx, -30, R, R); x.fill(); x.fillStyle = old ? '#8a8a96' : '#e8e8ee'; ellipse(x, wx, -30, R * .5, R * .5); x.fill();
      x.strokeStyle = old ? '#555' : '#e03a3a'; x.lineWidth = 4; ellipse(x, wx, -30, R * .78, R * .78); x.stroke(); x.beginPath(); x.moveTo(wx, -30); x.lineTo(wx + Math.cos(spin) * R * .5, -30 + Math.sin(spin) * R * .5); x.strokeStyle = INK; x.stroke(); }
  }
  else if (name === 'matchbox') { // matchbox (2027-01 Hot Wheels story): little drawer box with a toy car peeking out; arg = car color
    x.rotate(-.1); x.fillStyle = '#e8c98a'; rr(x, -80, -70, 160, 62, 6); x.fill(); x.stroke(); x.fillStyle = '#d63a3a'; rr(x, -80, -70, 160, 20, 6); x.fill(); x.stroke();
    x.fillStyle = arg || '#6b8fb8'; rr(x, -50, -100, 90, 34, 8); x.fill(); x.stroke(); x.fillStyle = '#fff'; x.font = '24px Lucky'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.save(); if (facing < 0) x.scale(-1, 1); x.fillText('MATCHES', 0, -28); x.restore();
  }
  else if (name === 'hedgetoy') {   // 2026-12-23: held round blue spiky hedgehog toy (arg: 'ugly' = small eyes + big human teeth; else big cute eyes; or a color)
    const ugly = arg === 'ugly', f = (arg && arg[0] === '#') ? arg : '#2f6fd8'; x.rotate(Math.sin(t * 2.2) * .07);
    x.fillStyle = f; for (const [a, b, ang] of [[-40, -128, -.9], [-18, -150, -.3], [14, -152, .25], [38, -130, .8], [-52, -90, -1.3]]) { x.save(); x.translate(a, b); x.rotate(ang); x.beginPath(); x.moveTo(-14, 6); x.lineTo(0, -44); x.lineTo(14, 6); x.closePath(); x.fill(); x.stroke(); x.restore(); }
    ellipse(x, 0, -96, 46, 50); x.fill(); x.stroke(); x.fillStyle = '#f4d3a8'; ellipse(x, 6, -78, 28, 30); x.fill(); x.stroke();
    x.fillStyle = f; for (const s of [-1, 1]) { ellipse(x, s * 22, -4, 14, 10); x.fill(); x.stroke(); }
    if (ugly) { x.fillStyle = '#fff'; ellipse(x, -12, -110, 8, 10); x.fill(); x.stroke(); ellipse(x, 12, -110, 8, 10); x.fill(); x.stroke(); x.fillStyle = INK; ellipse(x, -12, -108, 3, 4); x.fill(); ellipse(x, 12, -108, 3, 4); x.fill(); x.fillStyle = '#fff'; rr(x, -18, -84, 36, 14, 3); x.fill(); x.stroke(); x.lineWidth = 2; for (let i = -2; i <= 2; i++) { x.beginPath(); x.moveTo(i * 7, -84); x.lineTo(i * 7, -70); x.stroke(); } x.lineWidth = 7; }
    else { x.fillStyle = '#fff'; for (const s of [-1, 1]) { ellipse(x, s * 16, -112, 15, 19); x.fill(); x.stroke(); } x.fillStyle = '#1d6a3a'; for (const s of [-1, 1]) { ellipse(x, s * 16 + 2, -110, 7, 10); x.fill(); } x.fillStyle = INK; ellipse(x, 4, -92, 8, 6); x.fill(); x.lineWidth = 3; x.beginPath(); x.arc(4, -84, 10, .3, Math.PI - .3); x.stroke(); x.lineWidth = 7; }
  }
  else if (name === 'mouse') {   // 2026-12-23: held cartoon mouse toy/drawing (arg 'sketch' = pencil-sketch paper look; else color), round ears, tail, waves
    const sk = arg === 'sketch', f = sk ? '#fffaf0' : (arg || '#3a3356'); x.rotate(Math.sin(t * 2) * .06); x.fillStyle = f;
    x.beginPath(); x.moveTo(30, -16); x.quadraticCurveTo(70, -30, 64, -70); x.stroke(); ellipse(x, 0, -58, 34, 44); x.fill(); x.stroke();
    for (const s of [-1, 1]) { ellipse(x, s * 34, -128, 22, 22); x.fill(); x.stroke(); } ellipse(x, 0, -104, 34, 32); x.fill(); x.stroke();
    x.fillStyle = sk ? '#fffaf0' : '#f4d3a8'; ellipse(x, 0, -96, 22, 20); x.fill(); x.fillStyle = INK; ellipse(x, 0, -104, 6, 5); x.fill(); ellipse(x, -11, -116, 4, 6); x.fill(); ellipse(x, 11, -116, 4, 6); x.fill();
    x.lineWidth = 3; x.beginPath(); x.arc(0, -96, 10, .2, Math.PI - .2); x.stroke(); x.lineWidth = 7;
    x.fillStyle = sk ? '#fffaf0' : '#e03a3a'; rr(x, -26, -38, 52, 26, 8); x.fill(); x.stroke(); ellipse(x, -22, -4, 14, 9); x.fillStyle = f; x.fill(); x.stroke(); ellipse(x, 22, -4, 14, 9); x.fill(); x.stroke();
  }
  else if (name === 'snowflake') {   // 2026-12-23: held glowing ice snowflake crystal (arg: ice color), slowly spins + sparkles
    const f = arg || '#9fe3ff'; x.translate(0, -90); x.rotate(t * .6); x.fillStyle = f;
    for (let i = 0; i < 6; i++) { x.save(); x.rotate(i * Math.PI / 3); x.beginPath(); x.moveTo(-9, 0); x.lineTo(0, -62); x.lineTo(9, 0); x.closePath(); x.fill(); x.stroke(); x.beginPath(); x.moveTo(0, -36); x.lineTo(-20, -52); x.lineTo(0, -46); x.lineTo(20, -52); x.closePath(); x.fill(); x.stroke(); x.restore(); }
    x.fillStyle = '#fff'; ellipse(x, 0, 0, 12, 12); x.fill(); x.stroke();
  }
  else if (name === 'crewmate') {   // 2026-12-23: held bean-shaped astronaut toy with visor + backpack (arg: body color)
    const f = arg || '#e03a3a'; x.rotate(Math.sin(t * 2.4) * .06); x.fillStyle = f;
    rr(x, -62, -112, 22, 66, 8); x.fill(); x.stroke(); rr(x, -40, -164, 80, 116, 36); x.fill(); x.stroke();
    for (const s of [-1, 1]) { rr(x, s * 22 - 14, -50, 28, 42, 10); x.fill(); x.stroke(); }
    x.fillStyle = '#9fe3ff'; rr(x, -8, -146, 56, 36, 16); x.fill(); x.stroke(); x.fillStyle = 'rgba(255,255,255,.7)'; rr(x, 12, -140, 26, 8, 4); x.fill();
  }
  else if (name === 'pez') {   // 2026-12-10: candy dispenser (arg: 'plain' = lighter-like adult dispenser, else head color); head tips back, candy pops out
    const op = (Math.sin(t * 2.5) * .5 + .5); x.rotate(-.1); const plain = arg === 'plain';
    x.fillStyle = plain ? '#9aa0a8' : '#2fd6a3'; rr(x, -20, -150, 40, 150, 6); x.fill(); x.stroke(); x.fillStyle = '#fff'; x.font = '16px Lucky'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.save(); if (facing < 0) x.scale(-1, 1); x.save(); x.translate(0, -70); x.rotate(-Math.PI / 2); x.fillText('CANDY', 0, 0); x.restore(); x.restore();
    x.save(); x.translate(-20, -150); x.rotate(-op * .7);
    if (plain) { x.fillStyle = '#c8ccd2'; rr(x, 0, -24, 40, 24, 4); x.fill(); x.stroke(); }
    else { const hc = arg || '#ffd23f'; x.fillStyle = hc; ellipse(x, 22, -36, 30, 32); x.fill(); x.stroke(); x.fillStyle = INK; ellipse(x, 12, -42, 4, 5); x.fill(); ellipse(x, 32, -42, 4, 5); x.fill(); x.lineWidth = 3; x.beginPath(); x.arc(22, -30, 10, .2, Math.PI - .2); x.stroke(); x.lineWidth = 7; x.fillStyle = '#e03a3a'; rr(x, -8, -70, 60, 12, 5); x.fill(); x.stroke(); }
    x.restore(); if (op > .5) { x.fillStyle = '#ff8acb'; rr(x, -12, -164 - op * 16, 24, 12, 4); x.fill(); x.stroke(); }
  }
  else if (name === 'groundhog') {   // 2026-12-10: held chubby brown groundhog, blinking, whiskers twitch (arg 'hat' = tiny top hat)
    const bl = (t % 3) < .12, w = Math.sin(t * 6) * 3; x.rotate(Math.sin(t * 2) * .05);
    x.fillStyle = '#8a5a32'; ellipse(x, 0, -70, 54, 66); x.fill(); x.stroke(); for (const s of [-1, 1]) { ellipse(x, s * 34, -138, 10, 9); x.fill(); x.stroke(); }
    ellipse(x, 0, -130, 40, 36); x.fill(); x.stroke(); x.fillStyle = '#c89a6a'; ellipse(x, 0, -60, 34, 46); x.fill(); ellipse(x, 0, -116, 22, 16); x.fill();
    x.fillStyle = INK; if (bl) { x.fillRect(-20, -140, 12, 3); x.fillRect(8, -140, 12, 3); } else { ellipse(x, -14, -138, 5, 6); x.fill(); ellipse(x, 14, -138, 5, 6); x.fill(); } ellipse(x, 0, -122, 7, 5); x.fill();
    x.fillStyle = '#fff'; x.fillRect(-7, -112, 6, 10); x.fillRect(1, -112, 6, 10); x.strokeStyle = INK; x.lineWidth = 2; for (const s of [-1, 1]) for (const k of [-4, 4]) { x.beginPath(); x.moveTo(s * 10, -118); x.lineTo(s * 40, -120 + k + w * s * .3); x.stroke(); }
    x.lineWidth = 5; x.fillStyle = '#6a4222'; for (const s of [-1, 1]) { ellipse(x, s * 30, -84, 12, 16); x.fill(); x.stroke(); }
    if (arg === 'hat') { x.fillStyle = INK; rr(x, -30, -166, 60, 8, 3); x.fill(); rr(x, -20, -206, 40, 42, 4); x.fill(); x.fillStyle = '#e03a3a'; x.fillRect(-20, -176, 40, 7); }
  }
  else if (name === 'petrock') {   // 2026-12-10: pet carrier cardboard box with air holes + straw, a plain grey rock sitting on top (arg 'nobox' = rock only)
    x.rotate(-.06); const b = Math.abs(Math.sin(t * 3)) * 4;
    if (arg !== 'nobox') { x.fillStyle = '#d8a865'; rr(x, -78, -92, 156, 96, 6); x.fill(); x.stroke(); x.fillStyle = '#5a3a1a'; for (let i = 0; i < 4; i++) { ellipse(x, -48 + i * 32, -60, 7, 7); x.fill(); }
      x.fillStyle = '#e8c860'; for (let i = 0; i < 9; i++) { x.save(); x.translate(-64 + i * 16, -94); x.rotate(-.6 + (i % 3) * .5); x.fillRect(-2, -16, 4, 22); x.restore(); }
      x.fillStyle = '#fff'; rr(x, -50, -36, 100, 26, 4); x.fill(); x.stroke(); x.fillStyle = INK; x.font = '18px Lucky'; x.textAlign = 'center'; x.textBaseline = 'middle'; if (facing < 0) x.scale(-1, 1); x.fillText('PET ROCK', 0, -22); if (facing < 0) x.scale(-1, 1); }
    const y0 = arg === 'nobox' ? -40 : -118; x.fillStyle = '#8a8a92'; x.beginPath(); x.ellipse(0, y0 - b, 46, 32, -.1, 0, Math.PI * 2); x.fill(); x.stroke();
    x.fillStyle = '#a6a6ae'; ellipse(x, -14, y0 - 10 - b, 14, 8); x.fill(); x.fillStyle = '#6a6a72'; ellipse(x, 18, y0 + 8 - b, 6, 4); x.fill(); ellipse(x, -22, y0 + 12 - b, 4, 3); x.fill();
  }
  else if (name === 'herocomic') {   // 2026-12-10: 1930s comic book, ACTION title band, generic caped hero silhouette flying (no logo)
    x.rotate(-.12); const c = arg || '#ffd23f', f = Math.sin(t * 3) * 4; x.fillStyle = c; rr(x, -72, -190, 144, 200, 6); x.fill(); x.stroke();
    x.fillStyle = '#2a6fd8'; rr(x, -72, -190, 144, 44, 6); x.fill(); x.stroke();
    x.save(); x.translate(4, -95 + f); x.rotate(-.35); x.fillStyle = '#e03a3a'; x.beginPath(); x.moveTo(-6, -10); x.quadraticCurveTo(-46, 0 + f, -52, 26); x.lineTo(-10, 12); x.closePath(); x.fill(); x.stroke();
    x.fillStyle = '#2a6fd8'; rr(x, -14, -16, 50, 26, 10); x.fill(); x.stroke(); x.fillStyle = '#f2c4a0'; ellipse(x, 44, -6, 12, 12); x.fill(); x.stroke(); x.fillStyle = INK; x.fillRect(34, -20, 20, 6);
    x.fillStyle = '#2a6fd8'; rr(x, 30, -28, 30, 10, 4); x.fill(); x.stroke(); x.restore();
    x.strokeStyle = 'rgba(255,255,255,.8)'; x.lineWidth = 4; for (let i = 0; i < 3; i++) { x.beginPath(); x.moveTo(-60, -60 + i * 14); x.lineTo(-30, -66 + i * 14); x.stroke(); }
    x.strokeStyle = INK; x.lineWidth = 7; x.fillStyle = '#fff'; x.font = '28px Lucky'; x.textAlign = 'center'; x.textBaseline = 'middle'; if (facing < 0) x.scale(-1, 1); x.fillText('ACTION', 0, -167);
  }
  else if (name === 'waffleiron') {   // 2026-12-10: round 1930s waffle iron, lid opens and closes, grid inside, steam; arg 'stuck' = lid glued shut + goo, 'rust' = old rusty
    x.rotate(-.06); const rust = arg === 'rust', stuck = arg === 'stuck' || rust, body = rust ? '#8a5a3c' : '#c9ccd2', op = stuck ? 0 : .35 + Math.abs(Math.sin(t * 1.6)) * .5;
    x.fillStyle = body; x.beginPath(); x.ellipse(0, -30, 70, 26, 0, 0, Math.PI * 2); x.fill(); x.stroke(); x.fillStyle = '#1d1d24'; rr(x, 64, -40, 46, 14, 6); x.fill();
    if (!stuck) { x.fillStyle = '#e8b860'; x.beginPath(); x.ellipse(0, -36, 58, 18, 0, 0, Math.PI * 2); x.fill(); x.strokeStyle = '#b8863a'; x.lineWidth = 3; for (let i = -4; i <= 4; i++) { x.beginPath(); x.moveTo(i * 12, -52); x.lineTo(i * 12, -20); x.stroke(); x.beginPath(); x.moveTo(-56, -36 + i * 4); x.lineTo(56, -36 + i * 4); x.stroke(); } x.strokeStyle = INK; x.lineWidth = 7; }
    x.save(); x.translate(-62, -36); x.rotate(-op * 1.4); x.fillStyle = body; x.beginPath(); x.ellipse(62, -6, 70, 24, 0, Math.PI, 0); x.closePath(); x.fill(); x.stroke(); x.fillStyle = '#1d1d24'; ellipse(x, 62, -26, 10, 6); x.fill(); x.restore();
    if (stuck) { x.fillStyle = rust ? '#6a3a1a' : '#f0ead8'; for (const dx of [-40, -10, 22, 48]) { x.beginPath(); x.ellipse(dx, -20, 9, 14, 0, 0, Math.PI * 2); x.fill(); x.stroke(); } }
    if (rust) { x.fillStyle = 'rgba(120,60,20,.7)'; for (const [a, b] of [[-30, -40], [20, -28], [40, -46], [-50, -24]]) { ellipse(x, a, b, 9, 5); x.fill(); } }
    else { x.strokeStyle = 'rgba(255,255,255,.8)'; x.lineWidth = 5; const w = Math.sin(t * 4) * 7; x.beginPath(); x.moveTo(-10, -70); x.quadraticCurveTo(-20 + w, -95, -8, -120); x.moveTo(12, -70); x.quadraticCurveTo(2 - w, -95, 14, -120); x.stroke(); }
  }
  else if (name === 'sneaker') {   // 2026-12-10: 1970s running shoe, held sole-out so the waffle grid shows; arg = upper color
    x.rotate(-.25 + Math.sin(t * 2) * .06); const c = arg || '#2a6fd8';
    x.fillStyle = c; x.beginPath(); x.moveTo(-80, -40); x.quadraticCurveTo(-82, -90, -40, -96); x.lineTo(-10, -78); x.quadraticCurveTo(40, -70, 80, -48); x.quadraticCurveTo(92, -34, 80, -24); x.lineTo(-80, -24); x.closePath(); x.fill(); x.stroke();
    x.strokeStyle = '#fff'; x.lineWidth = 8; x.beginPath(); x.moveTo(-50, -40); x.quadraticCurveTo(0, -36, 40, -62); x.stroke(); x.strokeStyle = INK; x.lineWidth = 7;
    x.fillStyle = '#f4f0e0'; rr(x, -86, -26, 176, 22, 8); x.fill(); x.stroke(); x.fillStyle = INK; for (let i = 0; i < 10; i++) { x.fillRect(-78 + i * 17, -2, 8, 10); }
  }
  else if (name === 'turtle') {   // 2026-12-10: simple masked cartoon turtle; arg 'paper' = pencil sketch on a sheet, else a green toy figure that wiggles; mask color via 'toy:#hex' not needed
    const paper = arg === 'paper', w = paper ? 0 : Math.sin(t * 5) * .12; x.rotate(-.08 + w);
    if (paper) { x.fillStyle = '#fff'; rr(x, -80, -190, 160, 200, 6); x.fill(); x.stroke(); x.strokeStyle = 'rgba(40,40,60,.85)'; x.lineWidth = 4; }
    const G = paper ? 'rgba(0,0,0,0)' : '#4caf50', S = paper ? 'rgba(0,0,0,0)' : '#a8743f', M = paper ? 'rgba(0,0,0,0)' : (arg && arg[0] === '#' ? arg : '#2a6fd8');
    x.fillStyle = S; x.beginPath(); x.ellipse(0, -60, 40, 48, 0, 0, Math.PI * 2); x.fill(); x.stroke();
    x.beginPath(); x.moveTo(-30, -70); x.lineTo(30, -70); x.moveTo(-34, -46); x.lineTo(34, -46); x.stroke();
    x.fillStyle = G; ellipse(x, 0, -128, 32, 28); x.fill(); x.stroke();
    x.fillStyle = M; x.fillRect(-33, -138, 66, 14); x.strokeRect(-33, -138, 66, 14); x.beginPath(); x.moveTo(30, -134); x.lineTo(50, -146 + Math.sin(t * 6) * 6); x.lineTo(48, -126); x.closePath(); x.fill(); x.stroke();
    x.fillStyle = paper ? 'rgba(0,0,0,0)' : '#fff'; for (const sx of [-1, 1]) { ellipse(x, sx * 12, -131, 6, 5); x.fill(); if (paper) x.stroke(); }
    x.beginPath(); x.arc(0, -116, 12, .2, Math.PI - .2); x.stroke();
    x.fillStyle = G; for (const sx of [-1, 1]) { x.beginPath(); x.ellipse(sx * 48, -72, 12, 26, sx * .6, 0, Math.PI * 2); x.fill(); x.stroke(); x.beginPath(); x.ellipse(sx * 22, -6, 12, 22, 0, 0, Math.PI * 2); x.fill(); x.stroke(); }
    x.save(); x.translate(60, -96); x.rotate(Math.sin(t * 7) * .8); x.fillStyle = paper ? 'rgba(0,0,0,0)' : '#7a4a2a'; rr(x, -5, -30, 10, 30, 3); x.fill(); x.stroke(); x.beginPath(); x.moveTo(0, -30); x.lineTo(12, -44); x.stroke(); rr(x, 8, -74, 10, 30, 3); x.fill(); x.stroke(); x.restore();
    x.strokeStyle = INK; x.lineWidth = 7;
  }
  else if (name === 'rudolph') {   // 2026-12-10: Christmas storybook, reindeer face on the cover, glowing red nose (pulses)
    x.rotate(-.1); x.fillStyle = arg || '#2a7a4a'; rr(x, -78, -175, 156, 190, 10); x.fill(); x.stroke(); x.fillStyle = '#fff'; x.fillRect(-72, 6, 148, 8);
    x.strokeStyle = '#7a4a2a'; x.lineWidth = 9; for (const s of [-1, 1]) { x.beginPath(); x.moveTo(s * 22, -128); x.lineTo(s * 40, -160); x.lineTo(s * 58, -158); x.moveTo(s * 38, -150); x.lineTo(s * 30, -170); x.stroke(); }
    x.strokeStyle = INK; x.lineWidth = 6; x.fillStyle = '#a8703f'; x.beginPath(); x.ellipse(0, -95, 40, 46, 0, 0, Math.PI * 2); x.fill(); x.stroke();
    for (const s of [-1, 1]) { x.fillStyle = '#a8703f'; x.beginPath(); x.ellipse(s * 46, -118, 16, 8, s * .5, 0, Math.PI * 2); x.fill(); x.stroke(); x.fillStyle = '#fff'; ellipse(x, s * 15, -108, 10, 11); x.fill(); x.stroke(); x.fillStyle = INK; ellipse(x, s * 15 + 2, -106, 5, 5); x.fill(); }
    x.fillStyle = '#d9b08a'; ellipse(x, 0, -72, 24, 18); x.fill(); x.stroke();
    const g = .6 + .4 * Math.abs(Math.sin(t * 3)); x.fillStyle = `rgba(255,60,60,${.35 * g})`; ellipse(x, 0, -80, 30 * g + 10, 30 * g + 10); x.fill();
    x.fillStyle = '#ff2a2a'; ellipse(x, 0, -80, 15, 13); x.fill(); x.stroke(); x.fillStyle = '#fff'; ellipse(x, -5, -85, 4, 3); x.fill();
    x.fillStyle = PAL.lemon; x.font = '24px Lucky'; x.textAlign = 'center'; x.textBaseline = 'middle'; if (facing < 0) x.scale(-1, 1); x.fillText('RUDOLPH', 0, -20);
  }
  else if (name === 'bubblewrap') {   // 2026-12-09: sheet of bubble wrap held up, bubbles pop one by one (little star)
    x.rotate(-.08 + Math.sin(t * 2) * .04); const c = arg || '#cfe9ff';
    x.fillStyle = c; x.globalAlpha = .8; rr(x, -95, -175, 190, 165, 14); x.fill(); x.globalAlpha = 1; x.stroke();
    const pop = Math.floor(t * 2.5) % 20;
    for (let j = 0; j < 5; j++) for (let i = 0; i < 6; i++) { const bx = -75 + i * 30 + (j % 2) * 10, by = -155 + j * 32, k = j * 6 + i;
      if (k === pop) { x.strokeStyle = PAL.lemon; x.lineWidth = 5; for (let a = 0; a < 6; a++) { x.beginPath(); x.moveTo(bx + Math.cos(a) * 6, by + Math.sin(a) * 6); x.lineTo(bx + Math.cos(a) * 16, by + Math.sin(a) * 16); x.stroke(); } x.strokeStyle = INK; x.lineWidth = 6; continue; }
      x.fillStyle = 'rgba(255,255,255,.95)'; ellipse(x, bx, by, 12, 12); x.fill(); x.lineWidth = 3; x.strokeStyle = 'rgba(60,100,140,.8)'; x.stroke(); x.fillStyle = '#ffffff'; ellipse(x, bx - 4, by - 4, 4, 4); x.fill(); x.strokeStyle = INK; x.lineWidth = 6; }
  }
  else if (name === 'soaker' || name === 'soakerfire') {   // 2026-12-08: big pump water blaster with a soda-bottle tank on top; soakerfire = shooting a water jet forward
    x.rotate(-.12); const c = arg || PAL.lemon;
    x.fillStyle = c; rr(x, -70, -40, 190, 46, 18); x.fill(); x.stroke();                     // barrel body
    x.fillStyle = PAL.tang; rr(x, 112, -32, 34, 30, 6); x.fill(); x.stroke();                  // nozzle
    x.fillStyle = PAL.grape; rr(x, -40, 0, 36, 70, 10); x.fill(); x.stroke();                  // grip
    x.fillStyle = PAL.mint; rr(x, 40, 2, 60, 24, 10); x.fill(); x.stroke();                     // pump handle
    x.fillStyle = 'rgba(127,211,255,.85)'; rr(x, -50, -118, 120, 74, 26); x.fill(); x.stroke(); // bottle tank
    x.fillStyle = '#4fb8ec'; x.fillRect(-46, -84, 112, 36); x.fillStyle = PAL.berry; rr(x, 66, -96, 22, 30, 6); x.fill(); x.stroke(); // water + cap
    x.strokeStyle = 'rgba(255,255,255,.8)'; x.lineWidth = 6; x.beginPath(); x.moveTo(-34, -104); x.lineTo(30, -104); x.stroke();
    if (name === 'soakerfire') {
      const w = Math.sin(t * 18) * 6; x.strokeStyle = '#4fb8ec'; x.lineWidth = 26; x.lineCap = 'round'; x.beginPath(); x.moveTo(150, -17); x.quadraticCurveTo(240, -30 + w, 330, -8 - w); x.stroke();
      x.strokeStyle = '#bfeaff'; x.lineWidth = 10; x.beginPath(); x.moveTo(152, -20); x.quadraticCurveTo(240, -33 + w, 326, -12 - w); x.stroke();
      x.fillStyle = '#7fd3ff'; x.strokeStyle = INK; x.lineWidth = 4; for (let i = 0; i < 6; i++) { const ph = (t * 3 + i / 6) % 1; ellipse(x, 300 + ph * 60 + (i % 2) * 10, -30 + (i % 3) * 18 + ph * 20, 10 - ph * 5, 10 - ph * 5); x.fill(); x.stroke(); }
    }
  }
  else if (name === 'can' || name === 'bluecan') {   // 2026-12-10 (New Coke story): soda can, red (can) or blue (bluecan), plain text label (no logos), bubbles
    x.rotate(-.08 + Math.sin(t * 3) * .03); const body = name === 'can' ? '#d8302a' : '#2a5bd8', txt = (arg || 'COLA').slice(0, 8);
    x.fillStyle = body; rr(x, -44, -150, 88, 150, 14); x.fill(); x.stroke();
    x.fillStyle = '#d6d6de'; rr(x, -40, -164, 80, 20, 8); x.fill(); x.stroke(); x.fillStyle = '#9a9aa6'; rr(x, -12, -162, 24, 8, 3); x.fill();
    x.fillStyle = '#ffffff'; rr(x, -44, -98, 88, 40, 4); x.fill(); x.stroke();
    x.fillStyle = body; let f = 30; x.font = f + 'px Lucky'; x.textAlign = 'center'; x.textBaseline = 'middle'; while (x.measureText(txt).width > 80 && f > 12) { f -= 2; x.font = f + 'px Lucky'; }
    if (facing < 0) x.scale(-1, 1); x.fillText(txt, 0, -76); if (facing < 0) x.scale(-1, 1);
    x.strokeStyle = 'rgba(255,255,255,.55)'; x.lineWidth = 8; x.beginPath(); x.moveTo(-28, -138); x.lineTo(-28, -108); x.moveTo(-28, -50); x.lineTo(-28, -16); x.stroke();
    x.fillStyle = 'rgba(255,255,255,.85)'; x.strokeStyle = INK; x.lineWidth = 3; for (let i = 0; i < 4; i++) { const ph = (t * 1.3 + i / 4) % 1; ellipse(x, -6 + (i % 2) * 14 + Math.sin(ph * 9) * 4, -172 - ph * 70, 6 - ph * 3, 6 - ph * 3); x.fill(); x.stroke(); }
  }
  else if (name === 'peachbasket') {   // 2026-12-23 (Basketball story): wicker peach basket with fuzzy peaches, one peach pops up (arg 'empty' = no peaches)
    x.rotate(-.06); const bob = Math.sin(t * 3) * 4;
    if (arg !== 'empty') for (const [dx, dy, c] of [[-26, -92, '#ffb27a'], [8, -100 + bob, '#ff9a5c'], [30, -86, '#ffc08a']]) { x.fillStyle = c; ellipse(x, dx, dy, 24, 22); x.fill(); x.stroke(); x.strokeStyle = '#3f9a3a'; x.lineWidth = 5; x.beginPath(); x.moveTo(dx, dy - 20); x.lineTo(dx + 8, dy - 32); x.stroke(); x.strokeStyle = INK; x.lineWidth = 7; }
    x.fillStyle = '#c99a5a'; x.beginPath(); x.moveTo(-62, -84); x.lineTo(62, -84); x.lineTo(46, 0); x.lineTo(-46, 0); x.closePath(); x.fill(); x.stroke();
    x.strokeStyle = '#8a6430'; x.lineWidth = 4; for (let i = 1; i < 4; i++) { x.beginPath(); x.moveTo(-60 + i * 4, -84 + i * 21); x.lineTo(60 - i * 4, -84 + i * 21); x.stroke(); } for (let i = -2; i <= 2; i++) { x.beginPath(); x.moveTo(i * 22, -84); x.lineTo(i * 16, 0); x.stroke(); } x.strokeStyle = INK; x.lineWidth = 7;
    x.fillStyle = '#b4854a'; rr(x, -68, -92, 136, 14, 6); x.fill(); x.stroke();
  }
  else if (name === 'tube') {   // 2026-12-23 (Pringles story): tall snack tube (plain text label, no logo), a saddle-shaped chip sticks out; arg = label text
    x.rotate(-.05 + Math.sin(t * 2) * .02); const txt = (arg || 'CRISPS').slice(0, 8);
    x.fillStyle = '#d8302a'; rr(x, -38, -190, 76, 190, 10); x.fill(); x.stroke();
    x.fillStyle = '#e6e6ee'; rr(x, -42, -204, 84, 18, 8); x.fill(); x.stroke();
    x.fillStyle = '#f6d98a'; x.beginPath(); x.moveTo(-34, -206); x.quadraticCurveTo(0, -250 + Math.sin(t * 3) * 6, 34, -206); x.quadraticCurveTo(0, -222, -34, -206); x.fill(); x.stroke();
    x.fillStyle = '#fff'; rr(x, -38, -140, 76, 56, 4); x.fill(); x.stroke(); x.fillStyle = '#d8302a'; let f = 30; x.font = f + 'px Lucky'; x.textAlign = 'center'; x.textBaseline = 'middle'; while (x.measureText(txt).width > 70 && f > 12) { f -= 2; x.font = f + 'px Lucky'; }
    x.save(); if (facing < 0) x.scale(-1, 1); x.fillText(txt, 0, -112); x.restore();
    x.strokeStyle = 'rgba(255,255,255,.5)'; x.lineWidth = 7; x.beginPath(); x.moveTo(-26, -70); x.lineTo(-26, -14); x.stroke();
  }
  else if (name === 'jug') {   // 2026-12-23 (Gatorade story): plain sports-drink bottle with colored liquid (arg color), sloshes; label SPORT
    x.rotate(-.08); const c = arg || '#ffd23f', sl = Math.sin(t * 4) * 4;
    x.fillStyle = '#e9f2ff'; rr(x, -22, -208, 44, 24, 6); x.fill(); x.stroke();
    x.fillStyle = 'rgba(235,245,255,.9)'; x.beginPath(); x.moveTo(-20, -186); x.lineTo(20, -186); x.quadraticCurveTo(46, -160, 46, -120); x.lineTo(46, -14); x.quadraticCurveTo(46, 0, 30, 0); x.lineTo(-30, 0); x.quadraticCurveTo(-46, 0, -46, -14); x.lineTo(-46, -120); x.quadraticCurveTo(-46, -160, -20, -186); x.fill(); x.stroke();
    x.fillStyle = c; x.beginPath(); x.moveTo(-42, -128 + sl); x.quadraticCurveTo(0, -140 - sl, 42, -128 + sl); x.lineTo(42, -14); x.quadraticCurveTo(42, -4, 30, -4); x.lineTo(-30, -4); x.quadraticCurveTo(-42, -4, -42, -14); x.closePath(); x.fill();
    x.fillStyle = '#fff'; rr(x, -46, -96, 92, 46, 4); x.fill(); x.stroke(); x.fillStyle = '#2a5bd8'; x.font = '28px Lucky'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.save(); if (facing < 0) x.scale(-1, 1); x.fillText('SPORT', 0, -72); x.restore();
  }
  else if (name === 'jar') {   // 2027-04 (Nutella story): glass jar of brown hazelnut spread, red lid, label text (arg, default SPREAD), spoon dip wobbles
    x.rotate(-.05); x.scale(1.3, 1.3); const txt = (arg || 'SPREAD').toUpperCase(), wb = Math.sin(t * 3) * 3;
    x.fillStyle = '#d8302a'; rr(x, -44, -128, 88, 26, 7); x.fill(); x.stroke();
    x.fillStyle = 'rgba(235,245,255,.92)'; rr(x, -52, -104, 104, 104, 16); x.fill(); x.stroke();
    x.fillStyle = '#6b3a1e'; rr(x, -48, -92 + wb * .3, 96, 88, 14); x.fill();
    x.fillStyle = '#8a5230'; ellipse(x, 14, -90 + wb * .3, 26, 5); x.fill();
    x.fillStyle = '#fff'; rr(x, -46, -78, 92, 50, 5); x.fill(); x.stroke(); x.fillStyle = '#d8302a'; x.textAlign = 'center'; x.textBaseline = 'middle';
    x.save(); if (facing < 0) x.scale(-1, 1); let f = 24; x.font = f + 'px Lucky'; while (x.measureText(txt).width > 82 && f > 12) { f -= 2; x.font = f + 'px Lucky'; } x.fillText(txt, 0, -52); x.restore();
    x.fillStyle = '#c89a5a'; for (const hx of [-30, 0, 30]) { ellipse(x, hx, -20, 6, 5); x.fill(); }
  }
  else if (name === 'pan') {   // 2027-05 (Teflon story): black frying pan, handle to the right; arg 'egg' = fried egg slides around
    x.rotate(-.08); x.scale(1.3, 1.3); const sl = Math.sin(t * 3) * 14;
    x.fillStyle = '#3a3a40'; rr(x, 40, -76, 70, 12, 6); x.fill(); x.stroke();
    x.fillStyle = '#4a4a52'; x.beginPath(); x.ellipse(0, -70, 58, 24, 0, 0, Math.PI * 2); x.fill(); x.stroke();
    x.fillStyle = '#2b2b30'; x.beginPath(); x.ellipse(0, -74, 48, 17, 0, 0, Math.PI * 2); x.fill();
    if (arg === 'egg') { x.fillStyle = '#fff'; x.beginPath(); x.ellipse(sl, -74, 30, 11, 0, 0, Math.PI * 2); x.fill(); x.stroke(); x.fillStyle = '#ffc21a'; x.beginPath(); x.ellipse(sl + 3, -76, 9, 6, 0, 0, Math.PI * 2); x.fill(); }
  }
  else if (name === 'cylinder') {   // 2027-05 (Teflon story): grey gas cylinder with valve; arg 'powder' = white powder puffs out of the top
    x.rotate(-.04); x.scale(1.3, 1.3);
    x.fillStyle = '#9aa6b2'; rr(x, -28, -130, 56, 130, 16); x.fill(); x.stroke();
    x.fillStyle = '#d8302a'; rr(x, -28, -80, 56, 16, 3); x.fill(); x.stroke();
    x.fillStyle = '#6b7480'; rr(x, -10, -150, 20, 22, 4); x.fill(); x.stroke(); rr(x, -22, -158, 44, 10, 4); x.fill(); x.stroke();
    if (arg === 'powder') { x.fillStyle = '#f6f2e8'; for (let i = 0; i < 6; i++) { const a = (t * 1.5 + i * 1.1) % 3; ellipse(x, Math.sin(i * 2) * 22, -165 - a * 14, 9 - a * 2, 7 - a * 1.5); x.fill(); x.stroke(); } }
  }
  else if (name === 'segway') {   // 2027-05 (Segway story): two-wheeled self-balancing scooter, tall handlebar; arg = body color; sways
    x.rotate(Math.sin(t * 2) * .05); x.scale(1.2, 1.2); x.fillStyle = '#2d2d33';
    for (const wx of [-62, 62]) { x.beginPath(); x.ellipse(wx, -38, 16, 38, 0, 0, Math.PI * 2); x.fill(); x.stroke(); }
    x.fillStyle = arg || '#c9ccd4'; rr(x, -58, -52, 116, 16, 6); x.fill(); x.stroke();
    rr(x, -8, -160, 16, 112, 6); x.fill(); x.stroke(); x.fillStyle = '#2d2d33'; rr(x, -34, -172, 68, 14, 7); x.fill(); x.stroke();
  }
  else if (name === 'ezoven') {   // 2027-05 (Easy-Bake story): toy oven with glowing bulb window and a cake; arg = body color
    x.rotate(-.04); x.scale(1.3, 1.3); const gl = .75 + Math.sin(t * 6) * .2;
    x.fillStyle = arg || '#3fc7c1'; rr(x, -62, -100, 124, 100, 12); x.fill(); x.stroke();
    x.fillStyle = '#f8f4ea'; rr(x, -46, -86, 70, 56, 8); x.fill(); x.stroke();
    x.fillStyle = 'rgba(255,214,90,' + gl + ')'; rr(x, -40, -80, 58, 44, 6); x.fill();
    x.fillStyle = '#d99a52'; rr(x, -30, -62, 38, 20, 6); x.fill(); x.stroke(); x.fillStyle = '#ff4f7b'; ellipse(x, -11, -66, 6, 5); x.fill();
    x.fillStyle = '#ffd23f'; for (const ky of [-76, -52]) { ellipse(x, 42, ky, 8, 8); x.fill(); x.stroke(); }
  }
  else if (name === 'beanjar') {   // 2027-05 (Jelly Belly story): glass jar full of colorful jelly beans, blue lid
    x.rotate(-.05); x.scale(1.3, 1.3);
    x.fillStyle = '#3a6fd8'; rr(x, -40, -128, 80, 24, 7); x.fill(); x.stroke();
    x.fillStyle = 'rgba(235,245,255,.92)'; rr(x, -52, -106, 104, 106, 16); x.fill(); x.stroke();
    const cols = ['#e63946', '#ffffff', '#3a6fd8', '#ffd23f', '#2fd6a3', '#ff8a3d', '#ff4f7b', '#6b4de6'];
    for (let r = 0; r < 5; r++) for (let c = 0; c < 4; c++) { x.fillStyle = cols[(r * 3 + c * 2 + (r > 2 ? 1 : 0)) % cols.length]; x.beginPath(); x.ellipse(-33 + c * 22 + (r % 2) * 8, -14 - r * 18 + Math.sin(t * 3 + c) * .8, 9, 6.5, (r + c) * .6, 0, Math.PI * 2); x.fill(); x.stroke(); }
  }
  else if (name === 'soldier') {   // 2026-12-10 (G.I. Joe story): 12-inch toy soldier action figure, jointed arms/legs wiggle, helmet; arg = uniform color
    const c = arg || '#5f7a3a', w = Math.sin(t * 5) * .35; x.rotate(-.05); x.scale(1.45, 1.45);
    const limb = (ax, ay, len, ang, col) => { x.save(); x.translate(ax, ay); x.rotate(ang); x.fillStyle = col; rr(x, -9, 0, 18, len, 8); x.fill(); x.stroke(); x.restore(); };
    limb(-14, -40, 70, .15 - w * .3, c); limb(14, -40, 70, -.15 + w * .3, c);   // legs
    x.fillStyle = '#3a2a1a'; rr(x, -28, 22, 24, 14, 5); x.fill(); x.stroke(); rr(x, 4, 22, 24, 14, 5); x.fill(); x.stroke();
    x.fillStyle = c; rr(x, -24, -112, 48, 76, 12); x.fill(); x.stroke(); x.fillStyle = '#3a3a2a'; x.fillRect(-24, -46, 48, 8);
    limb(-26, -108, 62, .5 + w, c); limb(26, -108, 62, -.5 - w, c);
    x.fillStyle = '#f0c09a'; ellipse(x, 0, -134, 22, 24); x.fill(); x.stroke(); x.fillStyle = INK; ellipse(x, -7, -134, 3, 4); x.fill(); ellipse(x, 7, -134, 3, 4); x.fill();
    x.fillStyle = '#4a6a2a'; x.beginPath(); x.ellipse(0, -146, 28, 18, 0, Math.PI, 0); x.fill(); x.stroke(); x.fillRect(-30, -148, 60, 6);
  }
  else if (name === 'cat') {   // 2026-12-10 (Kitty Litter story): cartoon cat held in the arms, tail swishes, blinks; arg = fur color
    const c = arg || '#ff8a3d', sw = Math.sin(t * 3.4); x.rotate(-.04);
    x.strokeStyle = INK; x.lineWidth = 16; x.lineCap = 'round'; x.beginPath(); x.moveTo(40, -40); x.quadraticCurveTo(95, -50 + sw * 20, 80 + sw * 25, -120); x.stroke(); x.strokeStyle = c; x.lineWidth = 9; x.stroke(); x.strokeStyle = INK; x.lineWidth = 7;
    x.fillStyle = c; ellipse(x, 0, -45, 62, 44); x.fill(); x.stroke();
    x.beginPath(); x.moveTo(-50, -118); x.lineTo(-40, -160); x.lineTo(-14, -128); x.moveTo(50, -118); x.lineTo(40, -160); x.lineTo(14, -128); x.fill(); x.stroke();
    ellipse(x, 0, -110, 50, 40); x.fill(); x.stroke();
    const bl = (t % 3.2) < .15; x.fillStyle = INK; if (bl) { x.fillRect(-26, -114, 16, 4); x.fillRect(10, -114, 16, 4); } else { ellipse(x, -18, -112, 7, 9); x.fill(); ellipse(x, 18, -112, 7, 9); x.fill(); }
    x.fillStyle = '#ff9ec4'; x.beginPath(); x.moveTo(-6, -100); x.lineTo(6, -100); x.lineTo(0, -93); x.fill();
    x.lineWidth = 3; x.beginPath(); for (const s of [-1, 1]) { x.moveTo(s * 14, -96); x.lineTo(s * 48, -102); x.moveTo(s * 14, -92); x.lineTo(s * 46, -88); } x.stroke(); x.lineWidth = 7;
    x.fillStyle = c; for (const s of [-1, 1]) { ellipse(x, s * 30, -10, 16, 11); x.fill(); x.stroke(); }
  }
  else if (name === 'litter') {   // 2026-12-10 (Kitty Litter story): brown paper sack with grey clay granules on top, label (arg, default KITTY LITTER)
    x.rotate(-.05); x.scale(1.35, 1.35); const txt = (arg || 'KITTY LITTER').toUpperCase();
    x.fillStyle = '#9a9aa2'; for (let i = 0; i < 14; i++) { ellipse(x, -50 + (i * 37) % 100, -168 + (i % 3) * 6 - Math.abs(Math.sin(t * 2 + i)) * 3, 9, 7); x.fill(); x.stroke(); }
    x.fillStyle = '#c89a5a'; x.beginPath(); x.moveTo(-62, -160); x.lineTo(62, -160); x.lineTo(68, 10); x.lineTo(-68, 10); x.closePath(); x.fill(); x.stroke();
    x.strokeStyle = '#8a6430'; x.lineWidth = 4; x.beginPath(); x.moveTo(-58, -146); x.lineTo(58, -146); x.stroke(); x.strokeStyle = INK; x.lineWidth = 7;
    x.fillStyle = '#fff'; rr(x, -54, -110, 108, 64, 8); x.fill(); x.stroke(); x.fillStyle = INK; x.textAlign = 'center'; x.textBaseline = 'middle'; if (facing < 0) x.scale(-1, 1);
    const ws = txt.split(' '); let f = 24; x.font = f + 'px Lucky'; while (Math.max(...ws.map(w => x.measureText(w).width)) > 96 && f > 12) { f -= 2; x.font = f + 'px Lucky'; }
    ws.slice(0, 2).forEach((w, i) => x.fillText(w, 0, ws.length > 1 ? -90 + i * 26 : -78)); if (facing < 0) x.scale(-1, 1);
  }
  else if (name === 'doorbell') {   // 2026-12-10 (Ring story): video doorbell, dark body, camera lens, glowing ring button (pulses)
    x.rotate(-.08); const pu = .5 + .5 * Math.sin(t * 5);
    x.fillStyle = '#2a2c34'; rr(x, -36, -170, 72, 170, 26); x.fill(); x.stroke(); x.fillStyle = '#d6d6de'; rr(x, -28, -160, 56, 60, 18); x.fill(); x.stroke();
    x.fillStyle = INK; ellipse(x, 0, -130, 16, 16); x.fill(); x.fillStyle = '#5b8de0'; ellipse(x, -4, -134, 5, 5); x.fill();
    x.lineWidth = 10; x.strokeStyle = `rgba(90,200,255,${.55 + .45 * pu})`; ellipse(x, 0, -50, 24, 24); x.stroke(); x.lineWidth = 5; x.strokeStyle = INK; ellipse(x, 0, -50, 30, 30); x.stroke(); x.fillStyle = '#e8e8f0'; ellipse(x, 0, -50, 16, 16); x.fill(); x.stroke(); x.lineWidth = 7;
  }
  else if (name === 'etch') {   // 2026-12-10 (Etch A Sketch story): red drawing toy, grey screen, two white knobs that turn; a line drawing grows over time; arg 'shake' = shaking + erasing, 'blank' = empty screen
    const sh = arg === 'shake' ? Math.sin(t * 40) * 10 : 0; x.translate(sh, Math.cos(t * 37) * (sh ? 5 : 0)); x.rotate(-.05 + (sh ? Math.sin(t * 30) * .05 : 0));
    x.fillStyle = '#d8302a'; rr(x, -120, -170, 240, 180, 22); x.fill(); x.stroke();
    x.fillStyle = '#c4c6c8'; rr(x, -98, -152, 196, 122, 8); x.fill(); x.stroke();
    if (arg !== 'blank') { const pts = [[-80, -50], [-80, -90], [-40, -90], [-40, -130], [0, -130], [0, -90], [40, -90], [40, -130], [80, -130]]; const k = arg === 'shake' ? Math.max(0, 1 - (t % 2.5) / 1.2) : Math.min(1, (t % 6) / 4);
      let tot = 0; const seg = []; for (let i = 1; i < pts.length; i++) { const l = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); seg.push(l); tot += l; }
      x.strokeStyle = arg === 'shake' ? `rgba(60,60,64,${k})` : '#3c3c40'; x.lineWidth = 4; x.beginPath(); x.moveTo(...pts[0]); let left = (arg === 'shake' ? 1 : k) * tot;
      for (let i = 1; i < pts.length && left > 0; i++) { const f = Math.min(1, left / seg[i - 1]); x.lineTo(pts[i - 1][0] + (pts[i][0] - pts[i - 1][0]) * f, pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * f); left -= seg[i - 1]; } x.stroke(); x.strokeStyle = INK; x.lineWidth = 7; }
    for (const s of [-1, 1]) { x.save(); x.translate(s * 92, -12); x.fillStyle = '#f4f4f0'; ellipse(x, 0, 0, 18, 18); x.fill(); x.stroke(); x.rotate(t * 3 * s); x.lineWidth = 4; x.beginPath(); x.moveTo(0, -14); x.lineTo(0, 14); x.stroke(); x.restore(); }
    x.lineWidth = 7;
  }
  else if (name === 'sponge') {   // 2026-12-23 (SpongeBob story, own drawing): yellow kitchen sponge with holes + green scrub side, squishes; arg = color
    const sq = 1 + Math.sin(t * 5) * .04; x.scale(1 / sq, sq); const c = arg || '#ffd23f';
    x.fillStyle = '#3fae5a'; rr(x, -62, -48, 124, 26, 8); x.fill(); x.stroke();
    x.fillStyle = c; rr(x, -62, -128, 124, 84, 14); x.fill(); x.stroke();
    x.fillStyle = 'rgba(120,80,0,.55)'; for (const [hx, hy, r] of [[-34, -100, 9], [10, -112, 7], [38, -84, 10], [-12, -76, 8], [-44, -70, 5]]) { ellipse(x, hx, hy, r, r * .8); x.fill(); }
  }
  else if (name === 'mop') {   // 2026-12-23 (SpongeBob story, own drawing): mop with long handle and floppy grey strands
    x.rotate(.08); x.fillStyle = '#c9a063'; rr(x, -7, -250, 14, 250, 5); x.fill(); x.stroke();
    x.fillStyle = '#3a6fd8'; rr(x, -34, -2, 68, 20, 8); x.fill(); x.stroke();
    x.strokeStyle = '#d8d8d2'; x.lineWidth = 9; x.lineCap = 'round'; for (let i = -4; i <= 4; i++) { x.beginPath(); x.moveTo(i * 7, 18); x.quadraticCurveTo(i * 10 + Math.sin(t * 4 + i) * 6, 50, i * 13 + Math.sin(t * 3 + i) * 8, 84); x.stroke(); }
  }
  else if (name === 'vacuum') {   // 2026-12-10 (Dyson story): upright bagless cyclone vacuum, clear bin with spinning dust; arg = body color
    x.rotate(.12); const c = arg || '#ffd23f';
    x.fillStyle = '#7a7a86'; rr(x, -10, -230, 20, 120, 6); x.fill(); x.stroke();                  // handle tube
    x.fillStyle = INK; rr(x, -34, -260, 68, 34, 14); x.fill();                                        // grip
    x.fillStyle = 'rgba(200,225,255,.75)'; rr(x, -46, -120, 92, 120, 30); x.fill(); x.stroke();       // clear bin
    x.strokeStyle = '#8a7a6a'; x.lineWidth = 5; for (let i = 0; i < 3; i++) { const a = t * 9 + i * 2.1; x.beginPath(); x.ellipse(0, -60 + i * 18, 30 - i * 6, 8, 0, a, a + 3.6); x.stroke(); }
    x.strokeStyle = INK; x.lineWidth = 7; x.fillStyle = c; rr(x, -30, -136, 60, 24, 8); x.fill(); x.stroke(); // cyclone top
    x.fillStyle = c; rr(x, -70, 0, 140, 46, 16); x.fill(); x.stroke();                               // floor head
    x.fillStyle = PAL.grape; ellipse(x, -48, 48, 14, 14); x.fill(); x.stroke(); ellipse(x, 48, 48, 14, 14); x.fill(); x.stroke();
  }
  else if (name === 'clutch') {   // 2026-12-10: car clutch disc (Lamborghini story): grey metal disc, friction ring, springs, center hub; wobbles
    x.rotate(Math.sin(t * 3) * .15); const c = arg || '#b9bec6'; x.fillStyle = '#5a5048'; ellipse(x, 0, -70, 78, 78); x.fill(); x.stroke();
    x.fillStyle = c; ellipse(x, 0, -70, 56, 56); x.fill(); x.stroke(); x.lineWidth = 5;
    for (let i = 0; i < 6; i++) { const a = i * Math.PI / 3 + t; x.fillStyle = '#7d838c'; rr(x, Math.cos(a) * 34 - 9, -70 + Math.sin(a) * 34 - 6, 18, 12, 4); x.fill(); x.stroke(); }
    x.fillStyle = '#4a4f57'; ellipse(x, 0, -70, 18, 18); x.fill(); x.stroke(); x.fillStyle = '#1d1e21'; ellipse(x, 0, -70, 7, 7); x.fill(); }
  else if (name === 'shoe') {   // 2026-12-10: sports shoe / sneaker (Adidas vs Puma story): colored upper (arg), white sole, laces, studs if arg2 = 'studs'; bobs a little
    const [col, kind] = (arg || '#2f6fd8').split('|'); x.rotate(-.12 + Math.sin(t * 4) * .06); x.fillStyle = col; x.beginPath();
    x.moveTo(-95, -20); x.quadraticCurveTo(-100, -95, -55, -105); x.lineTo(-20, -100); x.quadraticCurveTo(10, -60, 60, -50); x.quadraticCurveTo(105, -42, 100, -12); x.closePath(); x.fill(); x.stroke();
    x.fillStyle = '#f4f4f0'; rr(x, -102, -22, 208, 26, 12); x.fill(); x.stroke();
    x.strokeStyle = '#f4f4f0'; x.lineWidth = 6; for (let i = 0; i < 4; i++) { x.beginPath(); x.moveTo(-40 + i * 16, -92 + i * 9); x.lineTo(-20 + i * 16, -98 + i * 9); x.stroke(); }
    x.strokeStyle = INK; x.lineWidth = 7; x.fillStyle = shade2(col, -.25); rr(x, -98, -98, 30, 70, 10); x.fill(); x.stroke();
    if (kind === 'studs') { x.fillStyle = '#d9d9de'; for (const sx of [-80, -45, 30, 70]) { rr(x, sx, 2, 16, 16, 4); x.fill(); x.stroke(); } } }
  else if (name === 'bird') {   // 2026-12-10: round angry bird (Angry Birds story; own drawing): ball body (arg color), thick angry brows, beak, tuft; wobbles
    const col = arg || '#d8302a'; x.rotate(Math.sin(t * 5) * .1); x.fillStyle = col; ellipse(x, 0, -70, 72, 68); x.fill(); x.stroke();
    x.fillStyle = shade2(col, -.25); x.beginPath(); x.moveTo(-10, -136); x.quadraticCurveTo(-22, -170, 6, -160); x.quadraticCurveTo(18, -175, 22, -138); x.closePath(); x.fill(); x.stroke();
    x.fillStyle = '#f4e6cf'; ellipse(x, 8, -38, 46, 28); x.fill();
    x.fillStyle = '#fff'; ellipse(x, -22, -84, 17, 19); x.fill(); x.stroke(); ellipse(x, 22, -84, 17, 19); x.fill(); x.stroke();
    x.fillStyle = INK; ellipse(x, -18, -82, 6, 7); x.fill(); ellipse(x, 18, -82, 6, 7); x.fill();
    x.lineWidth = 14; x.beginPath(); x.moveTo(-46, -112); x.lineTo(-6, -96); x.moveTo(46, -112); x.lineTo(6, -96); x.stroke(); x.lineWidth = 7;
    x.fillStyle = '#f2b230'; x.beginPath(); x.moveTo(-16, -66); x.lineTo(16, -66); x.lineTo(0, -44); x.closePath(); x.fill(); x.stroke(); }
  else if (name === 'hedgehog') {   // 2026-12-23 (Sega vs Nintendo story): round blue hedgehog mascot (own drawing, not a copy): spiky back quills, peach face, big eyes, red shoes; bobs
    const col = arg || '#2f6fd8'; x.translate(0, Math.sin(t * 6) * 4); x.rotate(Math.sin(t * 4) * .06); x.fillStyle = shade2(col, -.2);
    for (let i = 0; i < 5; i++) { const a = -2.9 + i * .42; x.beginPath(); x.moveTo(Math.cos(a) * 55, -78 + Math.sin(a) * 55); x.lineTo(Math.cos(a + .1) * 112, -78 + Math.sin(a + .1) * 112); x.lineTo(Math.cos(a + .36) * 55, -78 + Math.sin(a + .36) * 55); x.closePath(); x.fill(); x.stroke(); }
    x.fillStyle = col; ellipse(x, 0, -78, 62, 60); x.fill(); x.stroke();
    x.fillStyle = '#f4d3a8'; ellipse(x, 12, -56, 40, 32); x.fill(); x.stroke();
    x.fillStyle = '#fff'; ellipse(x, -4, -96, 18, 22); x.fill(); x.stroke(); ellipse(x, 28, -96, 18, 22); x.fill(); x.stroke();
    x.fillStyle = INK; ellipse(x, 0, -94, 6, 9); x.fill(); ellipse(x, 32, -94, 6, 9); x.fill();
    x.beginPath(); x.arc(14, -58, 14, .2, Math.PI - .2); x.stroke();
    x.fillStyle = '#e53935'; rr(x, -40, -22, 46, 22, 9); x.fill(); x.stroke(); rr(x, 14, -22, 46, 22, 9); x.fill(); x.stroke(); }
  else if (name === 'redcap') {   // 2026-12-23 (Sega vs Nintendo story): plain red plumber-style cap with a white circle (no logo)
    const col = arg || '#e53935'; x.rotate(Math.sin(t * 3) * .05); x.fillStyle = col; x.beginPath(); x.arc(0, -50, 62, Math.PI, 0); x.closePath(); x.fill(); x.stroke();
    x.beginPath(); x.moveTo(-8, -50); x.quadraticCurveTo(70, -52, 100, -34); x.quadraticCurveTo(50, -26, -8, -30); x.closePath(); x.fill(); x.stroke();
    x.fillStyle = '#fff'; ellipse(x, 0, -86, 20, 20); x.fill(); x.stroke(); }
  else if (name === 'pig') {   // 2026-12-10: round green pig (Angry Birds story; own drawing): snout, small ears, grin; wobbles
    const col = arg || '#7fc94a'; x.rotate(Math.sin(t * 4) * .08); x.fillStyle = col; ellipse(x, 0, -70, 70, 64); x.fill(); x.stroke();
    for (const s of [-1, 1]) { x.beginPath(); x.ellipse(s * 46, -124, 14, 12, 0, 0, Math.PI * 2); x.fill(); x.stroke(); }
    x.fillStyle = shade2(col, .18); ellipse(x, 0, -62, 26, 19); x.fill(); x.stroke(); x.fillStyle = shade2(col, -.45); ellipse(x, -9, -62, 5, 7); x.fill(); ellipse(x, 9, -62, 5, 7); x.fill();
    x.fillStyle = '#fff'; ellipse(x, -32, -94, 11, 12); x.fill(); x.stroke(); ellipse(x, 32, -94, 11, 12); x.fill(); x.stroke();
    x.fillStyle = INK; ellipse(x, -30, -93, 4, 5); x.fill(); ellipse(x, 30, -93, 4, 5); x.fill();
    x.beginPath(); x.arc(0, -40, 26, .2, Math.PI - .2); x.stroke(); }
  else if (name === 'sodaglass') {   // 2027-02 Vorrat (Coca-Cola story): old soda-fountain glass with dark cola, foam and rising bubbles; arg = drink color
    x.rotate(-.06 + Math.sin(t * 3) * .03); const c = arg || '#4a2414';
    x.fillStyle = 'rgba(220,240,255,.55)'; x.beginPath(); x.moveTo(-46, -170); x.lineTo(46, -170); x.lineTo(26, -20); x.lineTo(-26, -20); x.closePath(); x.fill(); x.stroke();
    x.fillStyle = c; x.beginPath(); x.moveTo(-41, -150); x.lineTo(41, -150); x.lineTo(25, -26); x.lineTo(-25, -26); x.closePath(); x.fill();
    x.fillStyle = '#f2e6cf'; rr(x, -43, -162, 86, 16, 8); x.fill(); x.lineWidth = 4; x.stroke(); x.lineWidth = 7;
    x.fillStyle = 'rgba(220,240,255,.7)'; rr(x, -30, -22, 60, 14, 5); x.fill(); x.stroke(); rr(x, -8, -8, 16, 8, 3); x.fill(); rr(x, -36, 0, 72, 12, 6); x.fill(); x.stroke();
    x.fillStyle = 'rgba(255,255,255,.8)'; for (let i = 0; i < 5; i++) { const ph = (t * .9 + i / 5) % 1; ellipse(x, -18 + (i * 9) % 36, -40 - ph * 100, 4, 4); x.fill(); }
    x.strokeStyle = 'rgba(255,255,255,.6)'; x.lineWidth = 6; x.beginPath(); x.moveTo(-34, -140); x.lineTo(-22, -40); x.stroke(); }
  else if (name === 'sodabottle') {   // 2027-01-25 Vorrat (Pepsi story): glass cola bottle with dark cola, blue cap + plain-text label (arg 'big' = 12-oz, taller and wider; 'small' = short 6-oz bottle); bubbles rise
    const big = arg === 'big', k = big ? 1.35 : .92; x.rotate(-.08 + Math.sin(t * 3) * .03); x.scale(k, k);
    const body = (d) => { x.beginPath(); x.moveTo(-12 + d, -196); x.lineTo(-12 + d, -156); x.quadraticCurveTo(-40 + d, -136, -38 + d, -100); x.lineTo(-36 + d, -22); x.quadraticCurveTo(-34, -4, -18, -4); x.lineTo(18, -4); x.quadraticCurveTo(34, -4, 36 - d, -22); x.lineTo(38 - d, -100); x.quadraticCurveTo(40 - d, -136, 12 - d, -156); x.lineTo(12 - d, -196); x.closePath(); };
    x.fillStyle = 'rgba(210,235,245,.6)'; body(0); x.fill(); x.stroke();
    x.fillStyle = '#4a2414'; body(7); x.save(); x.clip(); x.fillRect(-60, -140, 120, 140); x.restore();
    x.fillStyle = '#2a5bd8'; rr(x, -16, -212, 32, 18, 4); x.fill(); x.stroke();
    x.fillStyle = '#2a5bd8'; rr(x, -37, -100, 74, 50, 6); x.fill(); x.stroke();
    x.fillStyle = '#fff'; x.font = '19px Lucky'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.save(); if (facing < 0) x.scale(-1, 1); x.fillText('COLA', 0, -75); x.restore();
    x.fillStyle = 'rgba(255,255,255,.8)'; for (let i = 0; i < 4; i++) { const ph = (t * .8 + i / 4) % 1; ellipse(x, -10 + (i * 7) % 24, -20 - ph * 70, 3, 3); x.fill(); }
    x.strokeStyle = 'rgba(255,255,255,.6)'; x.lineWidth = 5; x.beginPath(); x.moveTo(-28, -128); x.lineTo(-30, -108); x.stroke(); }
  else if (name === 'cone') {   // 2027-02 Vorrat (ice cream cone story): waffle cone with a scoop (arg = scoop color), 'empty' = rolled waffle only, 'waffle' = flat round waffle pastry
    x.rotate(Math.sin(t * 3) * .06); const waf = '#d9a352', dark = '#a8742e';
    if (arg === 'waffle') { x.fillStyle = waf; ellipse(x, 0, -80, 70, 70); x.fill(); x.stroke(); x.strokeStyle = dark; x.lineWidth = 4; for (let i = -2; i <= 2; i++) { x.beginPath(); x.moveTo(-55 + i * 0, -80 + i * 24); x.lineTo(55, -80 + i * 24); x.moveTo(i * 24, -140); x.lineTo(i * 24, -20); x.stroke(); } x.strokeStyle = INK; x.lineWidth = 7; ellipse(x, 0, -80, 70, 70); x.stroke(); }
    else { x.fillStyle = waf; x.beginPath(); x.moveTo(-44, -120); x.lineTo(44, -120); x.lineTo(0, 10); x.closePath(); x.fill(); x.stroke();
      x.save(); x.clip(); x.strokeStyle = dark; x.lineWidth = 4; for (let i = -4; i <= 4; i++) { x.beginPath(); x.moveTo(i * 20 - 60, -120); x.lineTo(i * 20 + 60, 10); x.moveTo(i * 20 + 60, -120); x.lineTo(i * 20 - 60, 10); x.stroke(); } x.restore(); x.strokeStyle = INK; x.lineWidth = 7;
      if (arg !== 'empty') { const c = arg || '#f6e7c8'; x.fillStyle = c; ellipse(x, 0, -150, 50, 44); x.fill(); x.stroke(); x.beginPath(); for (let i = 0; i <= 6; i++) x.lineTo(-48 + i * 16, -124 + (i % 2) * 12); x.lineTo(48, -118); x.lineTo(-48, -118); x.closePath(); x.fill(); x.fillStyle = '#d8302a'; ellipse(x, 6, -198, 12, 12); x.fill(); x.stroke(); x.fillStyle = 'rgba(255,255,255,.6)'; ellipse(x, -18, -165, 12, 8); x.fill(); } } }
  else if (name === 'chicken') {   // 2027-02 Vorrat (KFC long video): arg '' = fried drumstick, 'bucket' = striped bucket full of drumsticks (no logo), 'cooker' = grey pressure cooker with steaming valve
    x.rotate(Math.sin(t * 3) * .06);
    const leg = (cx, cy, rot, sc) => { x.save(); x.translate(cx, cy); x.rotate(rot); x.scale(sc, sc); x.fillStyle = '#f3ead6'; x.beginPath(); x.moveTo(-6, 40); x.lineTo(-10, 60); x.arc(-16, 64, 8, 0, Math.PI * 2); x.arc(2, 62, 8, 0, Math.PI * 2); x.lineTo(6, 40); x.closePath(); x.fill(); x.stroke();
      x.fillStyle = '#d58a2c'; x.beginPath(); x.moveTo(-8, 44); x.bezierCurveTo(-60, 30, -62, -50, -10, -70); x.bezierCurveTo(40, -86, 70, -30, 40, 20); x.bezierCurveTo(28, 40, 10, 46, -8, 44); x.closePath(); x.fill(); x.stroke();
      x.fillStyle = '#e8a444'; x.beginPath(); x.ellipse(-8, -22, 18, 28, .3, 0, Math.PI * 2); x.fill(); x.fillStyle = '#9a5a16'; for (const [px, py] of [[10, -4], [22, 12], [-26, 6], [-4, 16], [14, -40]]) { x.beginPath(); x.arc(px, py, 4, 0, Math.PI * 2); x.fill(); } x.restore(); };
    if (arg === 'bucket') { leg(-30, -150, -.35, .8); leg(30, -154, .3, .8); leg(0, -166, 0, .8);
      x.beginPath(); x.moveTo(-62, -92); x.lineTo(62, -92); x.lineTo(48, 0); x.lineTo(-48, 0); x.closePath(); x.fillStyle = '#fff'; x.fill();
      x.save(); x.clip(); x.fillStyle = '#d8302a'; for (let i = -3; i <= 3; i++) { x.fillRect(i * 28 - 7, -100, 14, 110); } x.restore();
      x.beginPath(); x.moveTo(-62, -92); x.lineTo(62, -92); x.lineTo(48, 0); x.lineTo(-48, 0); x.closePath(); x.stroke(); x.fillStyle = '#d8302a'; ellipse(x, 0, -92, 66, 10); x.fill(); x.stroke(); }
    else if (arg === 'cooker') { x.fillStyle = '#aab2bc'; rr(x, -60, -86, 120, 80, 14); x.fill(); x.stroke(); x.fillStyle = '#c9d0d8'; x.beginPath(); x.ellipse(0, -90, 66, 16, 0, 0, Math.PI * 2); x.fill(); x.stroke();
      x.fillStyle = '#222'; rr(x, -92, -64, 34, 12, 5); x.fill(); x.stroke(); rr(x, 58, -64, 34, 12, 5); x.fill(); x.stroke(); x.fillStyle = '#d8302a'; rr(x, -8, -118, 16, 26, 4); x.fill(); x.stroke();
      x.strokeStyle = 'rgba(255,255,255,.8)'; x.lineWidth = 6; for (let i = 0; i < 3; i++) { const ph = (t * .9 + i / 3) % 1; x.globalAlpha = 1 - ph; ellipse(x, Math.sin(ph * 6 + i) * 10, -130 - ph * 70, 8 + ph * 8, 8 + ph * 8); x.stroke(); } x.globalAlpha = 1; x.strokeStyle = INK; x.lineWidth = 7; }
    else leg(0, -100, -.2, 1.2); }
  else if (name === 'pizza') {   // 2027-02 Vorrat (Pac-Man story): round pizza held up flat-on, one slice missing (arg 'full' = whole pizza); the gap 'chomps'
    x.rotate(Math.sin(t * 3) * .05); const gap = (arg === 'full' || arg === 'hawaii') ? 0 : .42 + Math.sin(t * 7) * .08; const cy = -90;
    x.fillStyle = '#e0a050'; x.beginPath(); x.moveTo(0, cy); x.arc(0, cy, 86, gap, Math.PI * 2 - gap); x.closePath(); x.fill(); x.stroke();
    x.fillStyle = '#ffd23f'; x.beginPath(); x.moveTo(0, cy); x.arc(0, cy, 70, gap + .04, Math.PI * 2 - gap - .04); x.closePath(); x.fill();
    let hi = 0; x.fillStyle = '#d8302a'; for (const [a, r] of [[1, 40], [2.2, 50], [3.1, 30], [3.9, 52], [4.9, 42], [5.6, 24], [1.8, 16]]) { if (gap && (a < gap + .2 || a > Math.PI * 2 - gap - .2)) continue; if (arg === 'hawaii') { x.fillStyle = (hi++ % 2) ? '#f58a9e' : '#ffc61a'; ellipse(x, Math.cos(a) * r, cy + Math.sin(a) * r, 13, 13); } else ellipse(x, Math.cos(a) * r, cy + Math.sin(a) * r, 11, 11); x.fill(); x.lineWidth = 3; x.stroke(); x.lineWidth = 7; } }
  else if (name === 'earmuffs') {   // 2027-02 Vorrat (earmuffs story): wire band with two fur pads, held up; arg = fur color
    x.rotate(Math.sin(t * 3) * .1); x.strokeStyle = INK; x.lineWidth = 12; x.beginPath(); x.arc(0, -60, 62, Math.PI * 1.05, Math.PI * 1.95); x.stroke(); x.strokeStyle = '#9aa0a8'; x.lineWidth = 6; x.beginPath(); x.arc(0, -60, 62, Math.PI * 1.05, Math.PI * 1.95); x.stroke();
    x.strokeStyle = INK; x.lineWidth = 7; x.fillStyle = arg || '#8a5a32'; for (const s of [-1, 1]) { ellipse(x, s * 62, -52, 30, 36); x.fill(); x.stroke(); } }
  else if (name === 'tetro') {   // 2027-02 Vorrat (Tetris story): falling-block puzzle pieces (own colors); arg 'I' = one long 4-block bar, default = small stack of pieces, top piece wiggles down
    const B = 34, cell = (cx, cy, c) => { x.fillStyle = c; rr(x, cx, cy, B, B, 5); x.fill(); x.stroke(); x.fillStyle = 'rgba(255,255,255,.35)'; x.fillRect(cx + 5, cy + 5, B - 10, 6); };
    x.lineWidth = 5; if (arg === 'I') { x.rotate(-.2 + Math.sin(t * 3) * .1); for (let i = 0; i < 4; i++) cell(-B * 2 + i * B, -B * 2.5, '#2fd6e8'); }
    else { x.rotate(-.05); for (const [cx, cy, c] of [[-2, 0, PAL.berry], [-1, 0, PAL.berry], [0, 0, PAL.lemon], [1, 0, PAL.lemon], [-2, -1, PAL.berry], [0, -1, PAL.lemon], [1, -1, PAL.mint], [1, -2, PAL.mint]]) cell(cx * B, -B + cy * B - 10, c);
      const dy = ((t * 1.2) % 1) * 30; for (const [cx, cy] of [[-1, -3], [0, -3], [-1, -4], [-2, -4]]) cell(cx * B, -B + cy * B - 40 + dy, PAL.grape); } x.lineWidth = 7; }
  else if (name === 'clog') {   // 2027-02 Vorrat (Crocs story): chunky foam clog with round holes and a heel strap (own drawing, no logo); arg = color
    const c = arg || '#2fd6a3'; x.rotate(-.1 + Math.sin(t * 4) * .06); x.fillStyle = c;
    x.beginPath(); x.moveTo(-100, -10); x.quadraticCurveTo(-104, -80, -60, -86); x.quadraticCurveTo(10, -96, 70, -60); x.quadraticCurveTo(108, -40, 102, -8); x.closePath(); x.fill(); x.stroke();
    x.fillStyle = shade2(c, -.2); rr(x, -104, -14, 210, 24, 12); x.fill(); x.stroke();
    x.fillStyle = shade2(c, -.45); for (const [hx, hy] of [[-10, -70], [18, -66], [46, -56], [4, -48], [32, -40], [60, -34], [-22, -52]]) { ellipse(x, hx, hy, 6, 6); x.fill(); }
    x.strokeStyle = shade2(c, -.15); x.lineWidth = 12; x.beginPath(); x.arc(-70, -60, 32, Math.PI * .55, Math.PI * 1.35); x.stroke(); x.strokeStyle = INK; x.lineWidth = 7; ellipse(x, -40, -64, 8, 8); x.fillStyle = shade2(c, -.15); x.fill(); x.stroke(); }
  else if (name === 'fidget') {   // 2027-04 Vorrat Batch C (fidget spinner story, own drawing): three-lobed spinner that spins fast; arg = color
    const c = (arg && arg[0] === '#') ? arg : '#2fd6a3'; x.translate(0, -100); x.rotate(t * 9);
    x.fillStyle = c; x.lineWidth = 7; for (let k = 0; k < 3; k++) { const a = k * Math.PI * 2 / 3; x.beginPath(); x.moveTo(0, 0); x.lineTo(Math.cos(a) * 52, Math.sin(a) * 52); x.strokeStyle = c; x.lineWidth = 40; x.stroke(); }
    x.strokeStyle = INK; x.lineWidth = 7; for (let k = 0; k < 3; k++) { const a = k * Math.PI * 2 / 3; ellipse(x, Math.cos(a) * 52, Math.sin(a) * 52, 30, 30); x.fillStyle = c; x.fill(); x.stroke(); ellipse(x, Math.cos(a) * 52, Math.sin(a) * 52, 12, 12); x.fillStyle = '#e8e8f0'; x.fill(); x.stroke(); }
    ellipse(x, 0, 0, 22, 22); x.fillStyle = '#c9c9d2'; x.fill(); x.stroke(); ellipse(x, 0, 0, 7, 7); x.fillStyle = INK; x.fill(); }
  else if (name === 'cmouse') {   // 2027-04 Vorrat Batch C (computer mouse story, own drawing): chunky wooden block with a red button and a wiggly cord tail
    x.rotate(-.04); const w = Math.sin(t * 3) * 10;
    x.strokeStyle = INK; x.lineWidth = 14; x.beginPath(); x.moveTo(60, -50); x.bezierCurveTo(100, -50 + w, 90, -110 - w, 135, -100); x.stroke();
    x.strokeStyle = '#d8d8e0'; x.lineWidth = 6; x.stroke(); x.strokeStyle = INK; x.lineWidth = 7;
    x.fillStyle = '#b8844a'; rr(x, -66, -82, 132, 76, 14); x.fill(); x.stroke();
    x.fillStyle = '#d9a868'; rr(x, -66, -82, 132, 36, 14); x.fill(); x.stroke();
    x.fillStyle = '#e03a3a'; rr(x, -16, -80, 32, 22, 6); x.fill(); x.lineWidth = 5; x.stroke(); x.lineWidth = 7; }
  else if (name === 'hoop') {   // 2027-03 Vorrat Batch 2 (hula hoop story, own drawing): big plastic ring with moving stripes, wobbles; arg = color
    const c = (arg && arg[0] === '#') ? arg : '#ff4f7b'; x.rotate(Math.sin(t * 3) * .08);
    x.strokeStyle = INK; x.lineWidth = 36; ellipse(x, 0, -118, 108, 108); x.stroke();
    x.strokeStyle = c; x.lineWidth = 22; ellipse(x, 0, -118, 108, 108); x.stroke();
    x.strokeStyle = '#fff'; x.lineWidth = 22; x.setLineDash([34, 66]); x.lineDashOffset = -t * 90; ellipse(x, 0, -118, 108, 108); x.stroke(); x.setLineDash([]);
    x.strokeStyle = INK; x.lineWidth = 7; }
  else if (name === 'bandaid') {   // 2027-04 Vorrat Reserve Batch B (Band-Aid story, own drawing): sticky bandage strip with gauze pad, no logo; wobbles
    x.rotate(-.35 + Math.sin(t * 3) * .07); x.fillStyle = '#f2c28c';
    x.beginPath(); x.roundRect(-70, -78, 140, 44, 20); x.fill(); x.stroke();
    x.fillStyle = '#fbe6c8'; x.beginPath(); x.roundRect(-22, -78, 44, 44, 4); x.fill(); x.stroke();
    x.fillStyle = 'rgba(160,100,50,.55)'; for (const dx of [-50, -38, 38, 50]) for (const dy of [-64, -48]) { x.beginPath(); x.arc(dx, dy, 3, 0, 7); x.fill(); } }
  else if (name === 'safetypin') {   // 2027-04 Vorrat Reserve Batch B (safety pin story, own drawing): big silver pin with coil and cap; arg = color
    const c = (arg && arg[0] === '#') ? arg : '#c9ced6'; x.rotate(-.5 + Math.sin(t * 2.6) * .08);
    x.strokeStyle = INK; x.lineWidth = 17; x.lineCap = 'round';
    x.beginPath(); x.moveTo(-70, -50); x.lineTo(60, -50); x.moveTo(-70, -78); x.lineTo(60, -78); x.moveTo(-70, -50); x.arc(-70, -64, 14, Math.PI / 2, -Math.PI / 2, true); x.stroke();
    x.beginPath(); x.arc(-70, -64, 14, Math.PI / 2, 3 * Math.PI / 2); x.stroke();
    x.strokeStyle = c; x.lineWidth = 8;
    x.beginPath(); x.moveTo(-70, -50); x.lineTo(60, -50); x.moveTo(-70, -78); x.lineTo(60, -78); x.stroke();
    x.beginPath(); x.arc(-70, -64, 14, Math.PI / 2, 3 * Math.PI / 2); x.stroke();
    x.fillStyle = c; x.strokeStyle = INK; x.lineWidth = 7; x.beginPath(); x.roundRect(48, -92, 30, 56, 8); x.fill(); x.stroke(); x.lineCap = 'butt'; }
  else if (name === 'yoyo') {   // 2027-04 Vorrat Reserve Batch B (yo-yo story, own drawing): wooden yo-yo bobbing on a string; arg = color
    const c = (arg && arg[0] === '#') ? arg : '#e04a4a'; const d = Math.abs(Math.sin(t * 3.2)) * 70;
    x.strokeStyle = '#f4efe2'; x.lineWidth = 4; x.beginPath(); x.moveTo(0, -150); x.lineTo(0, -60 + d); x.stroke(); x.strokeStyle = INK; x.lineWidth = 7;
    x.fillStyle = c; ellipse(x, 0, -48 + d, 44, 44); x.fill(); x.stroke();
    x.fillStyle = '#f4efe2'; ellipse(x, 0, -48 + d, 18, 18); x.fill(); x.stroke();
    x.strokeStyle = 'rgba(255,255,255,.6)'; x.lineWidth = 5; x.beginPath(); x.arc(0, -48 + d, 32, 3.6, 4.6); x.stroke(); x.strokeStyle = INK; x.lineWidth = 7; }
  else if (name === 'grassblock') {   // 2027-03 Vorrat Batch 2 (Minecraft story, own drawing): chunky grass-and-dirt cube, no logo; wobbles
    x.rotate(Math.sin(t * 2.5) * .06); const top = '#5fbf4a', l = '#8a5a32', r = '#6e4626';
    x.fillStyle = l; x.beginPath(); x.moveTo(-70, -125); x.lineTo(0, -90); x.lineTo(0, -10); x.lineTo(-70, -45); x.closePath(); x.fill(); x.stroke();
    x.fillStyle = r; x.beginPath(); x.moveTo(0, -90); x.lineTo(70, -125); x.lineTo(70, -45); x.lineTo(0, -10); x.closePath(); x.fill(); x.stroke();
    x.fillStyle = '#4aa63a'; x.beginPath(); x.moveTo(-70, -125); x.lineTo(0, -90); x.lineTo(0, -68); x.lineTo(-70, -103); x.closePath(); x.fill(); x.beginPath(); x.moveTo(0, -90); x.lineTo(70, -125); x.lineTo(70, -103); x.lineTo(0, -68); x.closePath(); x.fill();
    x.fillStyle = 'rgba(0,0,0,.22)'; for (const [dx, dy] of [[-50, -70], [-30, -40], [-52, -48], [-18, -66], [20, -50], [44, -78], [30, -28], [52, -58]]) x.fillRect(dx, dy, 12, 12);
    x.fillStyle = top; x.beginPath(); x.moveTo(0, -160); x.lineTo(70, -125); x.lineTo(0, -90); x.lineTo(-70, -125); x.closePath(); x.fill(); x.stroke();
    x.fillStyle = 'rgba(255,255,255,.28)'; x.beginPath(); x.moveTo(0, -150); x.lineTo(34, -133); x.lineTo(0, -116); x.lineTo(-34, -133); x.closePath(); x.fill(); }
  else if (name === 'crayon') {   // 2027-03 Vorrat (Crayola story, own drawing, no logo): wax crayon with paper wrapper + pointed tip; arg = color
    const c = (arg && arg[0] === '#') ? arg : '#ff4f7b'; x.rotate(-.35 + Math.sin(t * 3) * .06);
    x.fillStyle = c; rr(x, -22, -140, 44, 150, 6); x.fill(); x.stroke();
    x.beginPath(); x.moveTo(-22, -140); x.lineTo(0, -185); x.lineTo(22, -140); x.closePath(); x.fill(); x.stroke();
    x.fillStyle = '#fff4e0'; rr(x, -22, -115, 44, 85, 4); x.fill(); x.stroke();
    x.fillStyle = c; rr(x, -22, -88, 44, 12, 2); x.fill(); x.fillRect(-22, -62, 44, 8); }
  else if (name === 'wiffle') {   // 2027-03 Vorrat (Wiffle ball story, own drawing): hollow white plastic ball with oblong holes on one half
    x.rotate(Math.sin(t * 2.2) * .12); x.fillStyle = '#fffdf6'; ellipse(x, 0, -55, 55, 55); x.fill(); x.stroke();
    x.fillStyle = INK; for (const [dx, dy] of [[-28, -78], [-10, -88], [10, -88], [28, -78], [-34, -52], [-14, -60], [14, -60], [34, -52]]) { x.save(); x.translate(dx, dy); x.rotate(dx * .01); ellipse(x, 0, 0, 5, 11); x.fill(); x.restore(); }
    x.fillStyle = 'rgba(0,0,0,.08)'; ellipse(x, 14, -30, 34, 24); x.fill(); }
  else if (name === 'superball') {   // 2027-03 Vorrat (Super Ball story, own drawing, no logo): glossy bouncy ball that hops in the hand; arg = color
    const c = (arg && arg[0] === '#') ? arg : '#2fd6a3'; const b = Math.abs(Math.sin(t * 4)) * 40;
    x.fillStyle = c; ellipse(x, 0, -55 - b, 52, 52); x.fill(); x.stroke();
    x.fillStyle = 'rgba(255,255,255,.65)'; ellipse(x, -18, -78 - b, 14, 9); x.fill(); x.fillStyle = 'rgba(0,0,0,.14)'; ellipse(x, 14, -38 - b, 30, 20); x.fill(); }
  else if (name === 'lavalamp') {   // 2027-04 Vorrat Batch D (lava lamp story, own drawing): rocket-shaped lamp, glowing liquid, wax blobs rise and sink; arg = wax/glow color
    const c = (arg && arg[0] === '#') ? arg : '#ff4f7b'; x.rotate(Math.sin(t * 2) * .03);
    x.fillStyle = '#c9a23a'; x.beginPath(); x.moveTo(-34, 10); x.lineTo(34, 10); x.lineTo(24, -26); x.lineTo(-24, -26); x.closePath(); x.fill(); x.stroke();
    x.fillStyle = '#8fd8ff'; x.beginPath(); x.moveTo(-24, -26); x.lineTo(24, -26); x.quadraticCurveTo(34, -110, 8, -190); x.lineTo(-8, -190); x.quadraticCurveTo(-34, -110, -24, -26); x.closePath(); x.fill(); x.stroke();
    x.save(); x.clip(); for (let i = 0; i < 4; i++) { const ph = (t * .5 + i / 4) % 1, yy = -34 - ph * 140, r = 11 + Math.sin(ph * Math.PI) * 9; x.fillStyle = c; ellipse(x, Math.sin(ph * 6 + i) * 6, yy, r, r * 1.25); x.fill(); } x.fillStyle = c; ellipse(x, 0, -34, 22, 12); x.fill(); x.restore();
    x.fillStyle = '#c9a23a'; x.beginPath(); x.moveTo(-9, -190); x.lineTo(9, -190); x.lineTo(0, -214); x.closePath(); x.fill(); x.stroke();
    x.fillStyle = 'rgba(255,255,255,.55)'; ellipse(x, -13, -110, 4, 28); x.fill(); x.strokeStyle = INK; x.lineWidth = 7; }
  else if (name === 'coffeepot') {   // 2027-04 Vorrat Batch D (coffee-cam story, own drawing): glass coffee pot with black handle, coffee level, steam; arg 'empty' = empty pot
    const emp = arg === 'empty'; x.rotate(Math.sin(t * 2.5) * .03);
    x.fillStyle = INK; rr(x, 34, -92, 22, 70, 9); x.fill(); x.fillStyle = '#cfeaf5'; x.beginPath(); x.moveTo(-40, 0); x.lineTo(40, 0); x.lineTo(46, -120); x.lineTo(-46, -120); x.closePath(); x.fill(); x.stroke();
    if (!emp) { x.fillStyle = '#4a2a14'; x.beginPath(); x.moveTo(-40, 0); x.lineTo(40, 0); x.lineTo(43, -78); x.lineTo(-43, -78); x.closePath(); x.fill(); }
    x.fillStyle = INK; rr(x, -52, -134, 104, 18, 8); x.fill();
    x.fillStyle = 'rgba(255,255,255,.6)'; rr(x, -30, -108, 8, 70, 4); x.fill();
    if (!emp) { x.strokeStyle = 'rgba(255,255,255,.8)'; x.lineWidth = 6; for (let i = 0; i < 2; i++) { const ph = (t * .8 + i * .5) % 1; x.beginPath(); x.moveTo(-14 + i * 28, -140 - ph * 30); x.quadraticCurveTo(-4 + i * 28, -160 - ph * 30, -14 + i * 28, -180 - ph * 30); x.stroke(); } x.strokeStyle = INK; x.lineWidth = 7; } }
  else if (name === 'jenga') {   // 2027-04 Vorrat Batch D (Jenga story, own drawing): wobbly tower of wooden blocks, layers cross; arg 'fall' = lopsided tower with loose block
    const fall = arg === 'fall'; x.rotate(Math.sin(t * 5) * (fall ? .06 : .02)); const W = 100, Hh = 22;
    for (let i = 0; i < 9; i++) { const y = -i * Hh - Hh; x.fillStyle = i % 2 ? '#d9a05a' : '#c58a3e'; const off = fall ? Math.sin(i * 2.1) * 10 : 0;
      if (i % 2) { rr(x, -W / 2 + off, y, W, Hh, 3); x.fill(); x.stroke(); } else { for (let k = -1; k <= 1; k++) { rr(x, -W / 2 + off + (k + 1) * (W / 3) , y, W / 3 - 3, Hh, 3); x.fill(); x.stroke(); } } }
    if (fall) { x.fillStyle = '#c58a3e'; x.save(); x.translate(70, -40 - Math.abs(Math.sin(t * 4)) * 30); x.rotate(.5); rr(x, -26, -8, 52, 16, 3); x.fill(); x.stroke(); x.restore(); } }
  else if (name === 'lollipop') {   // 2027-03 Vorrat Batch 2 (Chupa Chups story, own drawing, no logo): round swirl candy on a white stick; arg = candy color
    const c = (arg && arg[0] === '#') ? arg : '#ff4f7b'; x.rotate(-.12 + Math.sin(t * 2.5) * .06);
    x.fillStyle = '#fff'; rr(x, -6, -110, 12, 130, 5); x.fill(); x.stroke();
    x.fillStyle = c; ellipse(x, 0, -160, 56, 56); x.fill(); x.stroke();
    x.strokeStyle = '#fff'; x.lineWidth = 9; x.beginPath(); for (let a = 0; a < 15; a += .25) { const rad = 4 + a * 3.3; x.lineTo(Math.cos(a) * rad, -160 + Math.sin(a) * rad); } x.stroke();
    x.fillStyle = 'rgba(255,255,255,.55)'; ellipse(x, -22, -184, 10, 7); x.fill(); x.strokeStyle = INK; x.lineWidth = 7; }
  else if (name === 'gummy') {   // 2027-06 Batch K (Haribo story, own drawing): translucent gummy bear, bobs; arg = color
    const c = (arg && arg[0] === '#') ? arg : '#ff4f3d'; x.rotate(Math.sin(t * 3) * .08); x.lineWidth = 6; x.translate(0, Math.abs(Math.sin(t * 3)) * -6); x.scale(1.5, 1.5);
    x.fillStyle = c; ellipse(x, -22, -112, 11, 11); x.fill(); x.stroke(); ellipse(x, 22, -112, 11, 11); x.fill(); x.stroke();
    rr(x, -30, -36, 18, 30, 8); x.fill(); x.stroke(); rr(x, 12, -36, 18, 30, 8); x.fill(); x.stroke();
    rr(x, -36, -96, 72, 66, 26); x.fill(); x.stroke(); ellipse(x, 0, -104, 30, 26); x.fill(); x.stroke();
    rr(x, -48, -92, 14, 34, 7); x.fill(); x.stroke(); rr(x, 34, -92, 14, 34, 7); x.fill(); x.stroke();
    x.fillStyle = 'rgba(255,255,255,.55)'; ellipse(x, -14, -112, 8, 5); x.fill(); ellipse(x, -18, -78, 6, 10); x.fill();
    x.fillStyle = INK; ellipse(x, -10, -106, 3, 4); x.fill(); ellipse(x, 10, -106, 3, 4); x.fill(); ellipse(x, 0, -96, 5, 3.5); x.fill(); }
  else if (name === 'whoopee') {   // 2027-06 Batch K (whoopee cushion story, own drawing): round tan rubber cushion with small mouthpiece; arg 'big' = puffed up and wobbling
    const big = arg === 'big', k = big ? 1 + Math.sin(t * 9) * .06 : 1; x.rotate(-.1); x.lineWidth = 6; x.scale(1.3, 1.3);
    x.fillStyle = '#d9a35c'; ellipse(x, 0, -40, 62 * k, (big ? 40 : 22) * k); x.fill(); x.stroke();
    x.fillStyle = 'rgba(255,255,255,.4)'; ellipse(x, -20, -(big ? 52 : 46), 20, 6); x.fill();
    x.fillStyle = '#b87a35'; rr(x, 56, -46, 30, 14, 5); x.fill(); x.stroke();
    x.strokeStyle = '#8a5a22'; x.lineWidth = 3; for (const a of [-.9, 0, .9]) { x.beginPath(); x.moveTo(a * 38, -40 - (big ? 30 : 14)); x.lineTo(a * 30, -40 + (big ? 30 : 14)); x.stroke(); } x.strokeStyle = INK; x.lineWidth = 7; }
  else if (name === 'wrap') {   // 2027-06 Batch K (Saran story, own drawing): roll of clingy film on a cardboard tube; arg 'green' = dark green goo-film, default clear; a sheet flutters
    const g = arg === 'green'; x.rotate(-.1 + Math.sin(t * 2) * .03); x.lineWidth = 6;
    x.fillStyle = '#d8b88a'; rr(x, -70, -62, 140, 44, 8); x.fill(); x.stroke();
    x.fillStyle = g ? 'rgba(38,120,60,.85)' : 'rgba(200,235,255,.65)'; ellipse(x, 70, -40, 22, 30); x.fill(); x.stroke(); x.fillStyle = '#d8b88a'; ellipse(x, 70, -40, 8, 12); x.fill();
    x.fillStyle = g ? 'rgba(38,120,60,.8)' : 'rgba(200,235,255,.6)'; x.beginPath(); x.moveTo(-70, -60); x.quadraticCurveTo(-110, -90 + Math.sin(t * 4) * 12, -130, -40 + Math.sin(t * 5) * 10); x.lineTo(-120, -10); x.quadraticCurveTo(-90, -30, -70, -20); x.closePath(); x.fill(); x.stroke(); }
  else if (name === 'kindeg') {   // 2027-06 Batch K (Kinder Surprise story, own drawing, no logo): red+white chocolate egg in foil; arg 'open' = yellow toy figure pops out
    const o = arg === 'open'; x.rotate(Math.sin(t * 4) * .08); x.lineWidth = 6;
    x.fillStyle = '#fff'; ellipse(x, 0, -70, 44, 58); x.fill(); x.stroke();
    x.fillStyle = '#e03a3a'; x.beginPath(); x.ellipse(0, -70, 44, 58, 0, 0, Math.PI); x.lineTo(44, -62); x.fill(); x.stroke();
    x.fillStyle = '#e03a3a'; x.beginPath(); x.ellipse(0, -70, 44, 58, 0, .2, Math.PI - .2); x.fill();
    x.fillStyle = '#ffd23f'; ellipse(x, 0, -92, 16, 12); x.fill(); x.stroke();
    if (o) { x.fillStyle = '#2fd6a3'; rr(x, -12, -150, 24, 34, 8); x.fill(); x.stroke(); x.fillStyle = '#ffd23f'; ellipse(x, 0, -160, 12, 12); x.fill(); x.stroke(); x.fillStyle = INK; ellipse(x, -4, -162, 2, 3); x.fill(); ellipse(x, 4, -162, 2, 3); x.fill(); } }
  else if (name === 'pixmoji') {   // 2027-06 Batch K (Emoji story, own drawing): big 12x12-pixel smiley face on a grid; arg = face color
    const c = (arg && arg[0] === '#') ? arg : '#ffd23f'; x.rotate(-.06); x.scale(1.2, 1.2); const P = 14, ox = -6 * P, oy = -12 * P - 10;
    const M = ['....####....', '..########..', '.##########.', '.##########.', '############', '############', '############', '############', '.##########.', '.##########.', '..########..', '....####....'];
    const eyes = new Set(['3,3', '4,3', '3,4', '4,4', '7,3', '8,3', '7,4', '8,4']), mouth = new Set(['2,7', '3,8', '4,9', '5,9', '6,9', '7,9', '8,8', '9,7']);
    x.fillStyle = '#f4f1e8'; rr(x, ox - 8, oy - 8, 12 * P + 16, 12 * P + 16, 8); x.fill(); x.strokeStyle = INK; x.lineWidth = 6; x.stroke();
    for (let r = 0; r < 12; r++) for (let q = 0; q < 12; q++) { if (M[r][q] !== '#') continue; x.fillStyle = (eyes.has(q + ',' + r) || mouth.has(q + ',' + r)) ? INK : c; x.fillRect(ox + q * P, oy + r * P, P - 1, P - 1); }
    x.strokeStyle = INK; x.lineWidth = 7; }
  else if (name === 'critter') {   // 2027-06 Batch K (Jurassic Park sounds story, own drawing): plush-style animal head; arg = elephant | tiger | gator
    const a = arg || 'elephant'; x.rotate(Math.sin(t * 3) * .07); x.lineWidth = 6; x.scale(1.3, 1.3);
    if (a === 'elephant') { x.fillStyle = '#9aa6b8'; ellipse(x, -52, -76, 30, 36); x.fill(); x.stroke(); ellipse(x, 52, -76, 30, 36); x.fill(); x.stroke(); ellipse(x, 0, -76, 42, 44); x.fill(); x.stroke(); x.beginPath(); x.moveTo(-10, -62); x.quadraticCurveTo(-8 + Math.sin(t * 5) * 8, -10, 14, -6); x.lineTo(24, -14); x.quadraticCurveTo(10, -30, 10, -62); x.closePath(); x.fill(); x.stroke(); x.fillStyle = INK; ellipse(x, -16, -86, 4, 5); x.fill(); ellipse(x, 16, -86, 4, 5); x.fill(); }
    else if (a === 'tiger') { x.fillStyle = '#ff8a3d'; ellipse(x, -34, -112, 12, 12); x.fill(); x.stroke(); ellipse(x, 34, -112, 12, 12); x.fill(); x.stroke(); ellipse(x, 0, -76, 46, 40); x.fill(); x.stroke(); x.fillStyle = INK; for (const sx of [-26, 26]) { x.save(); x.translate(sx, -90); x.rotate(sx * .02); x.fillRect(-3, -4, 6, 18); x.restore(); } ellipse(x, -16, -82, 4, 5); x.fill(); ellipse(x, 16, -82, 4, 5); x.fill(); x.fillStyle = '#fff'; ellipse(x, 0, -58, 22, 14); x.fill(); x.stroke(); x.fillStyle = '#ff4f7b'; ellipse(x, 0, -66, 6, 4); x.fill(); }
    else { x.fillStyle = '#4fa05a'; rr(x, -70, -62, 140, 38, 16); x.fill(); x.stroke(); const m = Math.abs(Math.sin(t * 4)) * 14; x.fillStyle = '#3d8548'; rr(x, -70, -62 - m, 140, 20, 10); x.fill(); x.stroke(); x.fillStyle = '#fff'; for (let i = -3; i <= 3; i++) { x.beginPath(); x.moveTo(i * 18 - 5, -42); x.lineTo(i * 18, -32); x.lineTo(i * 18 + 5, -42); x.fill(); } x.fillStyle = INK; ellipse(x, -24, -70 - m, 5, 5); x.fill(); ellipse(x, 24, -70 - m, 5, 5); x.fill(); }
  }
  else if (name === 'deck') {   // 2027-03 Vorrat Batch 2 (Tony Hawk story, own drawing, no logo): skateboard held up, bottom graphic + wheels; arg = deck color
    const c = (arg && arg[0] === '#') ? arg : '#ff8a3d'; x.rotate(-.18 + Math.sin(t * 3) * .05);
    x.fillStyle = c; rr(x, -38, -230, 76, 230, 38); x.fill(); x.stroke();
    x.fillStyle = '#fff'; ellipse(x, 0, -135, 22, 22); x.fill(); x.fillStyle = INK; ellipse(x, 0, -135, 9, 9); x.fill();
    x.fillStyle = '#ffd23f'; for (const dy of [-200, -30]) for (const dx of [-46, 46]) { rr(x, dx - 9, dy - 20, 18, 40, 6); x.fill(); x.stroke(); }
    x.fillStyle = '#9aa0a8'; for (const dy of [-200, -30]) { rr(x, -30, dy - 5, 60, 10, 4); x.fill(); } }
  else if (name === 'doll') {   // 2026-12-10 (Barbie story, own drawing): grown-up fashion doll in a striped swimsuit, ponytail; arg = swimsuit color; sways
    const col = arg || '#222'; x.rotate(Math.sin(t * 3) * .07); x.lineWidth = 6;
    x.fillStyle = '#f6d2b8'; rr(x, -9, -20, 8, 70, 4); x.fill(); x.stroke(); rr(x, 3, -20, 8, 70, 4); x.fill(); x.stroke();
    x.fillStyle = col; x.beginPath(); x.moveTo(-20, -110); x.lineTo(20, -110); x.lineTo(16, -18); x.lineTo(-16, -18); x.closePath(); x.fill(); x.stroke();
    x.strokeStyle = '#fff'; x.lineWidth = 5; for (let i = 0; i < 4; i++) { x.beginPath(); x.moveTo(-18, -96 + i * 20); x.lineTo(18, -96 + i * 20); x.stroke(); } x.strokeStyle = INK; x.lineWidth = 6;
    x.fillStyle = '#f6d2b8'; rr(x, -30, -108, 9, 56, 4); x.fill(); x.stroke(); rr(x, 21, -108, 9, 56, 4); x.fill(); x.stroke(); rr(x, -6, -124, 12, 16, 3); x.fill(); x.stroke();
    ellipse(x, 0, -146, 22, 26); x.fill(); x.stroke();
    x.fillStyle = '#ffd23f'; x.beginPath(); x.ellipse(0, -156, 24, 18, 0, Math.PI, 0); x.fill(); x.stroke(); x.beginPath(); x.moveTo(18, -162); x.quadraticCurveTo(44 + Math.sin(t * 5) * 6, -150, 30, -112); x.lineTo(22, -118); x.quadraticCurveTo(30, -146, 14, -150); x.closePath(); x.fill(); x.stroke();
    x.fillStyle = INK; ellipse(x, -8, -146, 3, 4); x.fill(); ellipse(x, 8, -146, 3, 4); x.fill(); x.fillStyle = '#ff4f7b'; ellipse(x, 0, -132, 6, 3); x.fill(); }
  else if (name === 'flyer') {  // 2026-12-10 (Wright story, own drawing): model biplane with two wings, struts, twin propellers spinning
    x.rotate(-.12 + Math.sin(t * 3) * .05); x.lineWidth = 6; const w = '#f1e4c4';
    x.fillStyle = w; rr(x, -130, -110, 260, 22, 6); x.fill(); x.stroke(); rr(x, -130, -40, 260, 22, 6); x.fill(); x.stroke();
    x.strokeStyle = '#7a4a2a'; for (const sx of [-110, -55, 55, 110]) { x.beginPath(); x.moveTo(sx, -88); x.lineTo(sx, -40); x.stroke(); }
    x.strokeStyle = INK; x.fillStyle = w; rr(x, 70, -86, 70, 14, 4); x.fill(); x.stroke(); rr(x, -175, -96, 40, 34, 4); x.fill(); x.stroke();
    x.fillStyle = '#7a4a2a'; for (const sx of [-30, 30]) { x.save(); x.translate(sx, -64); x.rotate(t * 25); rr(x, -4, -26, 8, 52, 3); x.fill(); x.restore(); } }
  else if (name === 'snurfer') { // 2026-12-10 (snowboard story, own drawing): wooden snow board with a rope at the nose, held upright; arg = color
    const col = arg || '#d9a35f'; x.rotate(-.15); x.scale(1.45, 1.45); x.lineWidth = 6; x.fillStyle = col; rr(x, -26, -200, 52, 250, 26); x.fill(); x.stroke();
    x.strokeStyle = shade2(col, -.3); x.lineWidth = 4; for (let i = 0; i < 6; i++) { x.beginPath(); x.moveTo(-14, -150 + i * 30); x.lineTo(14, -150 + i * 30); x.stroke(); }
    x.strokeStyle = '#c0392b'; x.lineWidth = 6; x.beginPath(); x.moveTo(0, -190); x.quadraticCurveTo(50, -160 + Math.sin(t * 4) * 10, 30, -100); x.stroke(); }
  else if (name === 'minirocket') { // 2026-12-10 (Goddard story, own drawing): small rocket model with fins + flickering flame
    x.rotate(-.1); x.lineWidth = 6; x.fillStyle = '#f2f2f2'; rr(x, -22, -170, 44, 150, 12); x.fill(); x.stroke();
    x.fillStyle = '#ff4f7b'; x.beginPath(); x.moveTo(-22, -165); x.quadraticCurveTo(0, -230, 22, -165); x.closePath(); x.fill(); x.stroke();
    x.beginPath(); x.moveTo(-22, -60); x.lineTo(-48, -14); x.lineTo(-22, -24); x.closePath(); x.fill(); x.stroke(); x.beginPath(); x.moveTo(22, -60); x.lineTo(48, -14); x.lineTo(22, -24); x.closePath(); x.fill(); x.stroke();
    x.fillStyle = '#7fd3ff'; ellipse(x, 0, -125, 11, 11); x.fill(); x.stroke();
    const f = 40 + Math.sin(t * 30) * 12; x.fillStyle = '#ffd23f'; x.beginPath(); x.moveTo(-14, -20); x.quadraticCurveTo(0, -20 + f * 1.6, 14, -20); x.closePath(); x.fill(); x.fillStyle = '#ff8a3d'; x.beginPath(); x.moveTo(-8, -20); x.quadraticCurveTo(0, -20 + f, 8, -20); x.closePath(); x.fill(); }
  else if (name === 'burger') { x.fillStyle = '#e0a050'; x.beginPath(); x.ellipse(0, -40, 60, 34, 0, Math.PI, 0); x.fill(); x.stroke(); x.fillStyle = '#6b3a1f'; rr(x, -62, -42, 124, 22, 8); x.fill(); x.stroke(); x.fillStyle = '#e0a050'; rr(x, -58, -20, 116, 22, 8); x.fill(); x.stroke(); }
  else if (name === 'duck') {   // 2027-06 (Batch H, rubber duck story, own drawing): yellow bath duck held up, bobs; arg 'big' = bigger
    const k = arg === 'big' ? 1.5 : 1; x.scale(k, k); x.rotate(Math.sin(t * 3) * .08); x.lineWidth = 6;
    x.fillStyle = '#ffd23f'; x.beginPath(); x.ellipse(0, -44, 56, 38, 0, 0, Math.PI * 2); x.fill(); x.stroke();
    x.beginPath(); x.moveTo(-52, -52); x.quadraticCurveTo(-84, -86, -64, -92); x.quadraticCurveTo(-52, -82, -40, -66); x.closePath(); x.fill(); x.stroke();
    ellipse(x, 24, -102, 30, 30); x.fill(); x.stroke();
    x.fillStyle = '#ff8a3d'; x.beginPath(); x.moveTo(48, -108); x.quadraticCurveTo(84, -108, 82, -94); x.quadraticCurveTo(66, -86, 48, -92); x.closePath(); x.fill(); x.stroke();
    x.fillStyle = INK; ellipse(x, 28, -114, 5, 6); x.fill();
    x.strokeStyle = 'rgba(255,255,255,.7)'; x.lineWidth = 5; x.beginPath(); x.ellipse(0, -50, 28, 18, 0, Math.PI * 1.1, Math.PI * 1.7); x.stroke(); }
  else if (name === 'shark') {   // 2027-06 (Batch H, Jaws story, own drawing): grey cartoon shark held up, snaps its jaws; arg 'fin' = just a dorsal fin cutting through a zigzag wave
    if (arg === 'fin') { const w = Math.sin(t * 4) * 6; x.lineWidth = 6; x.fillStyle = '#7d8b99'; x.beginPath(); x.moveTo(-34, -20); x.quadraticCurveTo(-10, -100 + w, 4, -150); x.quadraticCurveTo(24, -80, 44, -20); x.closePath(); x.fill(); x.stroke();
      x.strokeStyle = '#7fd3ff'; x.lineWidth = 7; x.beginPath(); x.moveTo(-90, -14); for (let i = 0; i < 6; i++) x.lineTo(-90 + i * 36, -14 - (i % 2 ? 0 : 12)); x.stroke(); }
    else { x.rotate(-.1 + Math.sin(t * 3) * .05); x.lineWidth = 6; const o = 10 + Math.abs(Math.sin(t * 5)) * 22;
      x.fillStyle = '#7d8b99'; x.beginPath(); x.moveTo(-110, -50); x.quadraticCurveTo(-30, -130, 70, -66); x.lineTo(70, -40 - o * .2); x.quadraticCurveTo(-20, -20 + o * .2, -110, -50); x.closePath(); x.fill(); x.stroke();
      x.beginPath(); x.moveTo(-18, -92); x.lineTo(-4, -138); x.lineTo(22, -80); x.closePath(); x.fill(); x.stroke();
      x.beginPath(); x.moveTo(-110, -50); x.lineTo(-146, -86); x.lineTo(-138, -50); x.lineTo(-146, -16); x.closePath(); x.fill(); x.stroke();
      x.fillStyle = '#fff'; x.beginPath(); x.moveTo(70, -52); x.lineTo(20, -34 + o * .4); for (let i = 0; i < 4; i++) { x.lineTo(20 + i * 14 + 7, -34 + o * .4 + 12); x.lineTo(20 + i * 14 + 14, -34 + o * .4); } x.lineTo(70, -40); x.closePath(); x.fill(); x.stroke();
      x.fillStyle = INK; ellipse(x, 30, -76, 5, 6); x.fill(); } }
  else if (name === 'coin') {   // 2027-06 (Batch H, Wright coin toss story, own drawing): big gold coin, spins like a flip
    const f = Math.cos(t * 7); x.translate(0, -70 + Math.sin(t * 3.5) * 18); x.scale(Math.max(.12, Math.abs(f)), 1); x.lineWidth = 7;
    x.fillStyle = '#ffd23f'; ellipse(x, 0, 0, 48, 48); x.fill(); x.stroke(); x.strokeStyle = '#c9961f'; x.lineWidth = 4; ellipse(x, 0, 0, 36, 36); x.stroke();
    x.fillStyle = '#c9961f'; x.font = '44px Lucky'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(f > 0 ? '1' : 'W', 0, 2); }
  x.restore();
}
function shade2(hex, f) { const n = parseInt(hex.slice(1), 16); const c = [n >> 16, (n >> 8) & 255, n & 255].map(v => Math.max(0, Math.min(255, Math.round(v * (1 + f))))); return '#' + c.map(v => v.toString(16).padStart(2, '0')).join(''); }
function ellipse(x, cx, cy, rx, ry) { x.beginPath(); x.ellipse(cx, cy, rx, ry, 0, 0, Math.PI * 2); }
function hair(x, L, hr) {
  if (!L.hair) return;
  x.fillStyle = L.hair; x.lineWidth = 10; x.strokeStyle = INK; const s = L.hairStyle || 'swoop';
  x.beginPath();
  if (s === 'spiky') { x.moveTo(-hr, -hr * .2); for (let i = 0; i <= 8; i++) { const a = Math.PI + i * Math.PI / 8; x.lineTo(Math.cos(a) * hr * (i % 2 ? 1.3 : 1.0), Math.sin(a) * hr * (i % 2 ? 1.3 : 1.02)); } x.lineTo(hr, -hr * .2); x.quadraticCurveTo(0, -hr * .55, -hr, -hr * .2); }
  else if (s === 'bald') { for (const sd of [-1, 1]) { x.moveTo(sd * hr * .99, hr * .05); x.ellipse(sd * hr * .9, -hr * .12, hr * .16, hr * .3, 0, 0, Math.PI * 2); } }
  else if (s === 'slick') { x.ellipse(0, -hr * .35, hr * 1.02, hr * .78, 0, Math.PI, 0); x.quadraticCurveTo(hr * .3, -hr * .62, -hr * 1.02, -hr * .3); }
  else if (s === 'bun') { x.ellipse(0, -hr * .35, hr * 1.02, hr * .75, 0, Math.PI, 0); x.closePath(); x.moveTo(hr * .3, -hr * 1.15); x.arc(0, -hr * 1.15, hr * .3, 0, Math.PI * 2); }
  else if (s === 'mohawk') { x.moveTo(-hr * .2, -hr * .8); for (let i = 0; i <= 6; i++) { x.lineTo(-hr * .2 + i * hr * .066, -hr * (i % 2 ? 1.45 : 1.0)); } x.lineTo(hr * .2, -hr * .8); x.closePath(); }
  else if (s === 'afro') { x.ellipse(0, -hr * .55, hr * .95, hr * .5, 0, Math.PI, 0); x.closePath(); }
  else if (s === 'ponytail') { x.ellipse(0, -hr * .35, hr * 1.02, hr * .78, 0, Math.PI, 0); x.quadraticCurveTo(0, -hr * .55, -hr * 1.02, -hr * .3); }
  else if (s === 'bob') { x.moveTo(-hr * 1.05, -hr * .1); x.quadraticCurveTo(-hr * 1.05, -hr * 1.15, 0, -hr * 1.12); x.quadraticCurveTo(hr * 1.05, -hr * 1.15, hr * 1.05, -hr * .1); x.quadraticCurveTo(hr * .2, -hr * .6, -hr * 1.05, -hr * .1); }
  else if (s === 'curly') { for (let i = 0; i < 9; i++) { const a = Math.PI * (1.0 + i / 8); x.moveTo(Math.cos(a) * hr * .95 + 40, Math.sin(a) * hr * .95); x.arc(Math.cos(a) * hr * .95, Math.sin(a) * hr * .95, 40, 0, Math.PI * 2); } }
  else { x.moveTo(-hr * 1.02, -hr * .15); x.quadraticCurveTo(-hr * 1.1, -hr * 1.2, 0, -hr * 1.12); x.quadraticCurveTo(hr * 1.15, -hr * 1.05, hr * 1.02, -hr * .1); x.quadraticCurveTo(hr * .5, -hr * .8, -hr * .2, -hr * .55); x.quadraticCurveTo(-hr * .7, -hr * .45, -hr * 1.02, -hr * .15); }
  x.fill(); x.stroke();
  if (L.beard) { x.fillStyle = L.hair; x.beginPath(); x.ellipse(0, hr * .55, hr * .75, hr * .5, 0, 0.1, Math.PI - 0.1); x.closePath(); x.fill(); x.stroke(); }
}
// 24 expressions: eyes / brows / mouth combinations
const EMO = {
  smile:      { eye: 'open', brow: 0, mouth: 'smile' },
  talk:       { eye: 'open', brow: 0, mouth: 'talk' },
  grin:       { eye: 'open', brow: -.1, mouth: 'grin' },
  laugh:      { eye: 'happy', brow: -.15, mouth: 'laugh' },
  smug:       { eye: 'half', brow: -.25, mouth: 'smirk', browAsym: 1 },
  shock:      { eye: 'big', brow: -.1, mouth: 'shockO', browUp: 15 },
  sad:        { eye: 'half', brow: .35, mouth: 'sad', lidSad: 1 },
  think:      { eye: 'half', brow: .2, mouth: 'flat', look: 12, lookY: -10 },
  nervous:    { eye: 'open', brow: .3, mouth: 'wavy', small: 1 },
  angry:      { eye: 'squint', brow: -.45, mouth: 'teeth' },
  cry:        { eye: 'cry', brow: .4, mouth: 'cry' },
  sleep:      { eye: 'closed', brow: 0, mouth: 'sleep' },
  surprised:  { eye: 'big', brow: 0, mouth: 'o', browUp: 10 },
  scared:     { eye: 'big', brow: .4, mouth: 'wavy', small: 1, browUp: 8 },
  bored:      { eye: 'half', brow: .05, mouth: 'flat', lidLow: 1, look: -8 },
  suspicious: { eye: 'squint', brow: -.2, mouth: 'crooked', browAsym: 1, look: 12 },
  excited:    { eye: 'star', brow: -.15, mouth: 'grin', blush: 1 },
  dizzy:      { eye: 'spiral', brow: .25, mouth: 'wavy' },
  wink:       { eye: 'wink', brow: -.1, mouth: 'grin' },
  proud:      { eye: 'happy', brow: -.2, mouth: 'smile' },
  confused:   { eye: 'open', brow: .1, mouth: 'crooked', browAsym: 2, look: -10 },
  embarrassed:{ eye: 'happy', brow: .3, mouth: 'wavy', blush: 2 },
  disgust:    { eye: 'squint', brow: .25, mouth: 'tongue' },
  determined: { eye: 'open', brow: -.35, mouth: 'flat', small: .5 },
};
function face(x, L, emo, t, mouth, hr, k, extra) {
  const E = EMO[emo] || EMO.smile;
  const blink = ((t + k * .37) % 3.7) < .12 && (E.eye === 'open' || E.eye === 'big' || E.eye === 'half');
  const ey = -18, ex = 55; x.lineWidth = 9; x.strokeStyle = INK;
  const lookX = (extra.look ?? E.look ?? 6), lookY = E.lookY || 0;
  for (const s of [-1, 1]) {
    const cx = s * ex; let type = E.eye;
    if (type === 'wink') type = s > 0 ? 'happy' : 'open';
    if (blink || type === 'closed') { x.beginPath(); x.moveTo(cx - 26, ey); x.lineTo(cx + 26, ey); x.stroke(); continue; }
    if (type === 'happy') { x.beginPath(); x.arc(cx, ey + 12, 26, Math.PI * 1.1, Math.PI * 1.9); x.stroke(); continue; }
    if (type === 'cry') { x.beginPath(); x.arc(cx, ey + 6, 26, Math.PI * 1.1, Math.PI * 1.9); x.stroke(); x.fillStyle = '#7fd3ff'; const d = (t * 1.6 + (s > 0 ? .5 : 0)) % 1; x.beginPath(); x.ellipse(cx, ey + 30 + d * 120, 10, 16, 0, 0, Math.PI * 2); x.fill(); continue; }
    if (type === 'star') { x.fillStyle = PAL.lemon; ink8(x); star(x, cx, ey, 34 + Math.sin(t * 10) * 3); x.fill(); x.stroke(); continue; }
    if (type === 'spiral') { x.beginPath(); for (let i = 0; i < 40; i++) { const a = i * .45 + t * 8 * s, r = i * .9; x.lineTo(cx + Math.cos(a) * r, ey + Math.sin(a) * r); } x.lineWidth = 6; x.stroke(); x.lineWidth = 9; continue; }
    const big = type === 'big' ? 1.3 : 1;
    x.fillStyle = '#fff'; ellipse(x, cx, ey, 30 * big, 37 * big); x.fill(); x.stroke();
    const pr = E.small ? 14 - 7 * E.small : type === 'big' ? 9 : 14;
    x.fillStyle = INK; ellipse(x, cx + lookX, ey + 4 + lookY, pr, pr * 1.15); x.fill();
    if (!E.small && pr > 10) { x.fillStyle = '#fff'; ellipse(x, cx + lookX - 4, ey - 2 + lookY, 4, 4); x.fill(); }
    if (type === 'half' || type === 'squint') {   // eyelids
      const top = type === 'squint' ? 14 : E.lidLow ? 4 : E.lidSad ? 18 : 12;
      x.fillStyle = L.skin; x.beginPath(); x.rect(cx - 36, ey - 46, 72, 46 - top + 6); x.fill();
      x.beginPath(); x.moveTo(cx - 31, ey - top + 6); x.lineTo(cx + 31, ey - top + 6); x.stroke();
      if (type === 'squint') { x.beginPath(); x.rect(cx - 36, ey + 22, 72, 30); x.fill(); x.beginPath(); x.moveTo(cx - 28, ey + 22); x.quadraticCurveTo(cx, ey + 30, cx + 28, ey + 22); x.stroke(); }
    }
  }
  // brows
  const bA = E.brow, by = ey - 55 - (E.browUp || 0) - (emo === 'shock' ? 15 : 0);
  x.lineWidth = 12;
  for (const s of [-1, 1]) {
    let a = s * bA, dy = 0;
    if (E.browAsym === 1 && s < 0) a = -a;                       // one brow raised (smug / suspicious)
    if (E.browAsym === 2 && s > 0) { a = -s * .3; dy = -16; }    // confused: one brow way up
    x.save(); x.translate(s * ex, by + dy); x.rotate(a); x.beginPath(); x.moveTo(-28, 0); x.lineTo(28, 0); x.stroke(); x.restore();
  }
  if (L.lashes && E.eye === 'open' && !blink) { x.lineWidth = 6; for (const s of [-1, 1]) for (let i = 0; i < 3; i++) { x.beginPath(); x.moveTo(s * ex + s * (8 + i * 10), ey - 34); x.lineTo(s * ex + s * (14 + i * 14), ey - 50); x.stroke(); } x.lineWidth = 9; }
  if (L.freckles) { x.fillStyle = 'rgba(150,80,40,.5)'; for (const s of [-1, 1]) for (let i = 0; i < 3; i++) { ellipse(x, s * (80 + i * 12), 30 + (i % 2) * 10, 4, 4); x.fill(); } }
  // cheeks / blush
  x.fillStyle = E.blush ? `rgba(255,60,90,${E.blush > 1 ? .6 : .42})` : 'rgba(255,90,110,.28)';
  ellipse(x, -95, 45, E.blush ? 32 : 24, E.blush ? 18 : 14); x.fill(); ellipse(x, 95, 45, E.blush ? 32 : 24, E.blush ? 18 : 14); x.fill();
  if (E.blush > 1) { x.strokeStyle = 'rgba(200,30,60,.6)'; x.lineWidth = 4; for (const s of [-1, 1]) for (let i = 0; i < 3; i++) { x.beginPath(); x.moveTo(s * 85 + i * 10 - 10, 36); x.lineTo(s * 85 + i * 10 - 16, 54); x.stroke(); } x.strokeStyle = INK; }
  if (L.mustache) { x.fillStyle = L.hair || INK; x.beginPath(); x.ellipse(-26, 58, 30, 13, .2, 0, Math.PI * 2); x.ellipse(26, 58, 30, 13, -.2, 0, Math.PI * 2); x.fill(); }
  // mouth
  const my = 80; x.lineWidth = 9; x.strokeStyle = INK; let m = E.mouth;
  if (mouth > .12 && (m === 'smile' || m === 'flat' || m === 'crooked' || m === 'smirk')) m = 'talk';   // talking opens any calm mouth
  const openMouth = (w, h, smileTop) => { x.fillStyle = '#7a1d3a'; x.beginPath(); x.moveTo(-w, my - 6); x.quadraticCurveTo(0, my - 4 + (smileTop ? 0 : -h * .2), w, my - 6); x.quadraticCurveTo(w * .7, my + h, 0, my + h); x.quadraticCurveTo(-w * .7, my + h, -w, my - 6); x.fill(); x.stroke();
    x.fillStyle = '#fff'; x.beginPath(); x.rect(-w * .6, my - 4, w * 1.2, Math.min(14, h * .3)); x.fill(); if (h > 30) { x.fillStyle = '#ff6f8a'; ellipse(x, 0, my + h * .72, w * .35, h * .2); x.fill(); } };
  if (m === 'talk') openMouth(42, 10 + 52 * mouth, false);
  else if (m === 'grin') openMouth(62, 10 + 52 * Math.max(.45, mouth), true);
  else if (m === 'laugh') openMouth(62, 10 + 52 * (.75 + .25 * Math.abs(Math.sin(t * 19))), true);
  else if (m === 'shockO') { x.fillStyle = '#7a1d3a'; x.beginPath(); x.ellipse(0, my + 10, 26, 36, 0, 0, Math.PI * 2); x.fill(); x.stroke(); }
  else if (m === 'o') { x.fillStyle = '#7a1d3a'; x.beginPath(); x.ellipse(0, my + 8, 14, 18, 0, 0, Math.PI * 2); x.fill(); x.stroke(); }
  else if (m === 'teeth') { x.fillStyle = '#fff'; rr(x, -44, my - 6, 88, 30, 8); x.fill(); x.stroke(); x.beginPath(); x.moveTo(-44, my + 9); x.lineTo(44, my + 9); x.stroke(); }
  else if (m === 'cry') { x.fillStyle = '#7a1d3a'; x.beginPath(); x.ellipse(0, my + 14, 38, 22 + mouth * 20, 0, Math.PI, 0); x.fill(); x.stroke(); }
  else if (m === 'sleep') { x.beginPath(); x.ellipse(0, my + 8, 14, 10, 0, 0, Math.PI * 2); x.stroke(); }
  else if (m === 'sad') { x.beginPath(); x.arc(0, my + 34, 34, Math.PI * 1.2, Math.PI * 1.8); x.stroke(); }
  else if (m === 'wavy') { x.beginPath(); x.moveTo(-34, my + 8); for (let i = 1; i <= 6; i++) x.lineTo(-34 + i * 11.3, my + 8 + (i % 2 ? -8 : 0)); x.stroke(); }
  else if (m === 'smirk') { x.beginPath(); x.moveTo(-34, my + 4); x.quadraticCurveTo(10, my + 18, 40, my - 10); x.stroke(); }
  else if (m === 'flat') { x.beginPath(); x.moveTo(-24, my + 6); x.lineTo(24, my + 4); x.stroke(); }
  else if (m === 'crooked') { x.beginPath(); x.moveTo(-30, my + 10); x.quadraticCurveTo(0, my - 2, 30, my + 2); x.stroke(); }
  else if (m === 'tongue') { x.beginPath(); x.moveTo(-34, my + 2); x.quadraticCurveTo(0, my + 12, 34, my + 2); x.stroke(); x.fillStyle = '#ff6f8a'; x.beginPath(); x.ellipse(10, my + 16, 14, 16, .2, 0, Math.PI); x.fill(); x.stroke(); }
  else { x.beginPath(); x.arc(0, my - 18, 38, Math.PI * .2, Math.PI * .8); x.stroke(); }
}
function ink8(x) { x.lineWidth = 7; x.strokeStyle = INK; }
export const EMOTIONS = Object.keys(EMO);
export { POSES, TW };
