// Procedural textures (canvas, seeded, deterministic). Every texture is drawn by code: no image assets.
import * as THREE from 'three';

export function rnd(seed) { let s = (seed >>> 0) || 1; return () => (s = (s * 1664525 + 1013904223) >>> 0) / 4294967296; }
const cache = new Map();
function canvas(w, h) { const c = document.createElement('canvas'); c.width = w; c.height = h; return [c, c.getContext('2d')]; }
function hex(c) { return new THREE.Color(c); }
function shade(col, f) { const c = hex(col); c.offsetHSL(0, 0, f); return '#' + c.getHexString(); }
function jitter(col, r, amt = .06, hue = .01) { const c = hex(col); c.offsetHSL((r() - .5) * hue, (r() - .5) * amt, (r() - .5) * amt); return '#' + c.getHexString(); }

// soft multi-octave noise drawn as layered, smoothed random grids
function noise(x, w, h, r, { alpha = .18, octaves = 4, dark = '#000', light = '#fff' } = {}) {
  for (let o = 0; o < octaves; o++) {
    const n = 4 << o, [c, cx] = canvas(n, n);
    for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { cx.fillStyle = r() > .5 ? dark : light; cx.globalAlpha = r(); cx.fillRect(i, j, 1, 1); }
    x.save(); x.globalAlpha = alpha / (o * .6 + 1); x.imageSmoothingEnabled = true; x.imageSmoothingQuality = 'high';
    x.drawImage(c, 0, 0, w, h); x.restore();
  }
}
function speckle(x, w, h, r, n, cols, size = 2, alpha = .35) {
  x.save(); for (let i = 0; i < n; i++) { x.globalAlpha = alpha * r(); x.fillStyle = cols[Math.floor(r() * cols.length)]; const s = size * (.5 + r()); x.fillRect(r() * w, r() * h, s, s); } x.restore();
}
function finish(c, o = {}) {
  const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 8;
  if (!o.data) t.colorSpace = THREE.SRGBColorSpace; t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter; return t;
}
function make(key, w, h, draw, bumpDraw) {
  if (cache.has(key)) return cache.get(key);
  const [c, x] = canvas(w, h); draw(x, w, h);
  const out = { map: finish(c) };
  if (bumpDraw) { const [b, bx] = canvas(w, h); bumpDraw(bx, w, h); out.bump = finish(b, { data: true }); }
  cache.set(key, out); return out;
}

export const TEX = {
  brick(col = '#b5523b', mortar = '#d9cbb8', seed = 1) {
    const rows = 16, cols = 8;
    const layout = (x, w, h, r, fill) => {
      const bh = h / rows, bw = w / cols;
      for (let j = 0; j < rows; j++) for (let i = -1; i < cols; i++) {
        const off = (j % 2) * bw / 2; fill(x, i * bw + off + 3, j * bh + 3, bw - 6, bh - 6, r);
      }
    };
    return make(`brick${col}${mortar}${seed}`, 512, 512, (x, w, h) => {
      const r = rnd(seed); x.fillStyle = mortar; x.fillRect(0, 0, w, h); noise(x, w, h, r, { alpha: .15 });
      layout(x, w, h, r, (x, a, b, bw, bh, r) => { x.fillStyle = jitter(col, r, .14, .03); x.fillRect(a, b, bw, bh);
        x.fillStyle = 'rgba(255,255,255,.07)'; x.fillRect(a, b, bw, 3); x.fillStyle = 'rgba(0,0,0,.12)'; x.fillRect(a, b + bh - 3, bw, 3);
        speckle(x, 0, 0, r, 0, ['#000']); for (let k = 0; k < 6; k++) { x.fillStyle = `rgba(0,0,0,${r() * .12})`; x.fillRect(a + r() * bw, b + r() * bh, 4 + r() * 8, 2 + r() * 4); } });
      // grime towards the bottom
      const g = x.createLinearGradient(0, 0, 0, h); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(40,20,10,.10)'); x.fillStyle = g; x.fillRect(0, 0, w, h);
    }, (x, w, h) => { const r = rnd(seed); x.fillStyle = '#000'; x.fillRect(0, 0, w, h); layout(x, w, h, r, (x, a, b, bw, bh) => { x.fillStyle = '#fff'; x.fillRect(a, b, bw, bh); }); });
  },
  plaster(col = '#efe6d6', seed = 2) {
    return make(`plaster${col}${seed}`, 256, 256, (x, w, h) => { const r = rnd(seed); x.fillStyle = col; x.fillRect(0, 0, w, h); noise(x, w, h, r, { alpha: .12 }); speckle(x, w, h, r, 900, ['#000', '#fff'], 1.5, .12); },
      (x, w, h) => { const r = rnd(seed); x.fillStyle = '#888'; x.fillRect(0, 0, w, h); noise(x, w, h, r, { alpha: .5 }); });
  },
  wood(col = '#a8743f', seed = 3, planks = 6) {
    return make(`wood${col}${seed}${planks}`, 512, 512, (x, w, h) => {
      const r = rnd(seed), pw = w / planks;
      for (let i = 0; i < planks; i++) { x.fillStyle = jitter(col, r, .12, .02); x.fillRect(i * pw, 0, pw, h);
        for (let k = 0; k < 26; k++) { x.strokeStyle = `rgba(60,30,10,${.05 + r() * .12})`; x.lineWidth = 1 + r() * 2; const gx = i * pw + r() * pw; x.beginPath(); x.moveTo(gx, 0); x.bezierCurveTo(gx + (r() - .5) * 12, h * .3, gx + (r() - .5) * 12, h * .7, gx + (r() - .5) * 6, h); x.stroke(); }
        const cut = r() * h; x.fillStyle = 'rgba(40,20,5,.5)'; x.fillRect(i * pw, cut, pw, 2); x.fillRect(i * pw, 0, 2, h);
        if (r() > .6) { x.fillStyle = 'rgba(70,35,10,.35)'; x.beginPath(); x.ellipse(i * pw + r() * pw, r() * h, 6, 10, 0, 0, 7); x.fill(); } }
    }, (x, w, h) => { x.fillStyle = '#fff'; x.fillRect(0, 0, w, h); const pw = w / planks; x.fillStyle = '#000'; for (let i = 0; i < planks; i++) x.fillRect(i * pw, 0, 3, h); });
  },
  tiles(a = '#e8e1d4', b = '#cfc5b4', seed = 4, n = 4) {
    return make(`tiles${a}${b}${seed}${n}`, 512, 512, (x, w, h) => { const r = rnd(seed), s = w / n; x.fillStyle = '#9a9184'; x.fillRect(0, 0, w, h);
      for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { x.fillStyle = jitter((i + j) % 2 ? a : b, r, .04); x.fillRect(i * s + 3, j * s + 3, s - 6, s - 6); noise(x, 0, 0, r, { octaves: 0 }); }
      noise(x, w, h, r, { alpha: .08 }); speckle(x, w, h, r, 600, ['#000'], 1.5, .1);
    }, (x, w, h) => { const s = w / n; x.fillStyle = '#000'; x.fillRect(0, 0, w, h); x.fillStyle = '#fff'; for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) x.fillRect(i * s + 3, j * s + 3, s - 6, s - 6); });
  },
  slabs(col = '#c9c2b6', seed = 5) {       // sidewalk slabs
    return make(`slabs${col}${seed}`, 512, 512, (x, w, h) => { const r = rnd(seed), n = 4, s = w / n; x.fillStyle = shade(col, -.18); x.fillRect(0, 0, w, h);
      for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { x.fillStyle = jitter(col, r, .05); x.fillRect(i * s + 2, j * s + 2, s - 4, s - 4); }
      noise(x, w, h, r, { alpha: .12 }); speckle(x, w, h, r, 1500, ['#000', '#fff'], 2, .12);
      for (let k = 0; k < 10; k++) { x.fillStyle = `rgba(30,25,20,${r() * .08})`; x.beginPath(); x.ellipse(r() * w, r() * h, 10 + r() * 30, 8 + r() * 20, r() * 3, 0, 7); x.fill(); }
    }, (x, w, h) => { const n = 4, s = w / n; x.fillStyle = '#000'; x.fillRect(0, 0, w, h); x.fillStyle = '#fff'; for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) x.fillRect(i * s + 2, j * s + 2, s - 4, s - 4); });
  },
  cobble(col = '#8f877c', seed = 6) {
    const stones = (x, w, h, r, fill) => { const n = 10, s = w / n; for (let j = 0; j < n; j++) for (let i = 0; i < n + 1; i++) { const cx = (i + (j % 2) * .5) * s, cy = (j + .5) * s; fill(x, cx, cy, s * .44 + r() * 3, s * .4 + r() * 3, r); } };
    return make(`cobble${col}${seed}`, 512, 512, (x, w, h) => { const r = rnd(seed); x.fillStyle = '#4a443c'; x.fillRect(0, 0, w, h);
      stones(x, w, h, r, (x, cx, cy, rx, ry, r) => { x.fillStyle = jitter(col, r, .14, .03); x.beginPath(); x.ellipse(cx, cy, rx, ry, r() * .4, 0, 7); x.fill(); x.fillStyle = 'rgba(255,255,255,.08)'; x.beginPath(); x.ellipse(cx - rx * .2, cy - ry * .25, rx * .6, ry * .45, 0, 0, 7); x.fill(); });
      noise(x, w, h, r, { alpha: .1 });
    }, (x, w, h) => { const r = rnd(seed); x.fillStyle = '#000'; x.fillRect(0, 0, w, h); stones(x, w, h, r, (x, cx, cy, rx, ry, r) => { const g = x.createRadialGradient(cx, cy, 0, cx, cy, rx); g.addColorStop(0, '#fff'); g.addColorStop(1, '#333'); x.fillStyle = g; x.beginPath(); x.ellipse(cx, cy, rx, ry, r() * .4, 0, 7); x.fill(); }); });
  },
  asphalt(col = '#4b4a4f', seed = 7) {
    return make(`asphalt${col}${seed}`, 512, 512, (x, w, h) => { const r = rnd(seed); x.fillStyle = col; x.fillRect(0, 0, w, h); noise(x, w, h, r, { alpha: .2 }); speckle(x, w, h, r, 5000, ['#000', '#aaa', '#777'], 2, .25);
      x.strokeStyle = 'rgba(20,20,20,.35)'; x.lineWidth = 1.5; for (let k = 0; k < 5; k++) { let px = r() * w, py = r() * h; x.beginPath(); x.moveTo(px, py); for (let s = 0; s < 8; s++) { px += (r() - .5) * 40; py += (r() - .5) * 40; x.lineTo(px, py); } x.stroke(); }
    }, (x, w, h) => { const r = rnd(seed); x.fillStyle = '#888'; x.fillRect(0, 0, w, h); speckle(x, w, h, r, 6000, ['#000', '#fff'], 2, .5); });
  },
  grass(col = '#5f9a3c', seed = 8) {
    return make(`grass${col}${seed}`, 512, 512, (x, w, h) => { const r = rnd(seed); x.fillStyle = col; x.fillRect(0, 0, w, h); noise(x, w, h, r, { alpha: .25, dark: '#1f3a10', light: '#c7e07a' });
      for (let k = 0; k < 4000; k++) { x.strokeStyle = jitter(col, r, .3, .05); x.globalAlpha = .5; x.lineWidth = 1.2; const gx = r() * w, gy = r() * h; x.beginPath(); x.moveTo(gx, gy); x.lineTo(gx + (r() - .5) * 4, gy - 4 - r() * 6); x.stroke(); }
      x.globalAlpha = 1;
    });
  },
  dirt(col = '#7a5a3e', seed = 9) {
    return make(`dirt${col}${seed}`, 512, 512, (x, w, h) => { const r = rnd(seed); x.fillStyle = col; x.fillRect(0, 0, w, h); noise(x, w, h, r, { alpha: .3 }); speckle(x, w, h, r, 3000, ['#3a2a1a', '#b08a64'], 3, .4); },
      (x, w, h) => { const r = rnd(seed); x.fillStyle = '#888'; x.fillRect(0, 0, w, h); noise(x, w, h, r, { alpha: .6 }); speckle(x, w, h, r, 3000, ['#000', '#fff'], 3, .5); });
  },
  roof(col = '#9c4a32', seed = 10) {
    return make(`roof${col}${seed}`, 256, 256, (x, w, h) => { const r = rnd(seed), rows = 8, cols = 8, th = h / rows, tw = w / cols; x.fillStyle = shade(col, -.15); x.fillRect(0, 0, w, h);
      for (let j = 0; j < rows; j++) for (let i = -1; i < cols; i++) { const ox = (j % 2) * tw / 2; x.fillStyle = jitter(col, r, .12, .02); x.beginPath(); x.roundRect(i * tw + ox + 1, j * th, tw - 2, th - 1, [0, 0, 10, 10]); x.fill(); x.fillStyle = 'rgba(0,0,0,.18)'; x.fillRect(i * tw + ox + 1, j * th + th - 5, tw - 2, 4); }
    }, (x, w, h) => { const rows = 8, th = h / rows; for (let j = 0; j < rows; j++) { const g = x.createLinearGradient(0, j * th, 0, j * th + th); g.addColorStop(0, '#222'); g.addColorStop(1, '#fff'); x.fillStyle = g; x.fillRect(0, j * th, w, th); } });
  },
  concrete(col = '#b9b4ab', seed = 11) {
    return make(`concrete${col}${seed}`, 256, 256, (x, w, h) => { const r = rnd(seed); x.fillStyle = col; x.fillRect(0, 0, w, h); noise(x, w, h, r, { alpha: .18 }); speckle(x, w, h, r, 1200, ['#000', '#fff'], 1.5, .15); },
      (x, w, h) => { const r = rnd(seed); x.fillStyle = '#888'; x.fillRect(0, 0, w, h); noise(x, w, h, r, { alpha: .5 }); });
  },
  carpet(col = '#5a4a8a', seed = 12) {
    return make(`carpet${col}${seed}`, 256, 256, (x, w, h) => { const r = rnd(seed); x.fillStyle = col; x.fillRect(0, 0, w, h); speckle(x, w, h, r, 9000, ['#000', '#fff'], 1.2, .12); noise(x, w, h, r, { alpha: .1 }); });
  },
  panel(col = '#d8d2c6', seed = 13) {      // office wall panels / stucco with seams
    return make(`panel${col}${seed}`, 256, 256, (x, w, h) => { const r = rnd(seed); x.fillStyle = col; x.fillRect(0, 0, w, h); noise(x, w, h, r, { alpha: .07 }); x.fillStyle = 'rgba(0,0,0,.12)'; x.fillRect(0, 0, 2, h); x.fillRect(0, 0, w, 2); });
  },
  // glass curtain wall: mullion grid + sky reflection gradient
  glass(sky = '#9fd0f0', frame = '#3b4654', seed = 14, cols = 4, rows = 4) {
    return make(`glass${sky}${frame}${seed}${cols}${rows}`, 512, 512, (x, w, h) => { const r = rnd(seed); const g = x.createLinearGradient(0, 0, w * .3, h); g.addColorStop(0, sky); g.addColorStop(.55, shade(sky, -.2)); g.addColorStop(1, shade(sky, -.35)); x.fillStyle = g; x.fillRect(0, 0, w, h);
      for (let i = 0; i < 6; i++) { x.fillStyle = `rgba(255,255,255,${.04 + r() * .08})`; x.beginPath(); const a = r() * w; x.moveTo(a, 0); x.lineTo(a + 60, 0); x.lineTo(a - 60, h); x.lineTo(a - 120, h); x.fill(); }
      const cw = w / cols, ch = h / rows; x.fillStyle = frame; for (let i = 0; i <= cols; i++) x.fillRect(i * cw - 5, 0, 10, h); for (let j = 0; j <= rows; j++) x.fillRect(0, j * ch - 5, w, 10);
    });
  },
};

// shop window seen from outside: warm interior with shelves of colorful items
export function shopInterior(seed = 1, kind = 'video') {
  const key = 'int' + seed + kind; if (cache.has(key)) return cache.get(key);
  const [c, x] = canvas(1024, 512), r = rnd(seed);
  const g = x.createLinearGradient(0, 0, 0, 512); g.addColorStop(0, '#fff3d6'); g.addColorStop(.7, '#f0c890'); g.addColorStop(1, '#a07050'); x.fillStyle = g; x.fillRect(0, 0, 1024, 512);
  for (let i = 0; i < 3; i++) { x.fillStyle = 'rgba(255,255,240,.9)'; x.fillRect(120 + i * 330, 18, 180, 14); }
  const cols = kind === 'video' ? ['#ff4f7b', '#2fd6a3', '#ffd23f', '#ff8a3d', '#7fd3ff', '#b48cff', '#3a3356', '#d94040'] : ['#c8a06a', '#e8d8b8', '#8a6a4a', '#d0b090'];
  for (let s = 0; s < 4; s++) { const sx = 30 + s * 250, sw = 210; x.fillStyle = '#5a3f8a'; x.fillRect(sx, 120, sw, 330);
    for (let row = 0; row < 4; row++) { let px = sx + 8; while (px < sx + sw - 14) { const w = 12 + r() * 8; x.fillStyle = cols[Math.floor(r() * cols.length)]; x.fillRect(px, 130 + row * 80, w - 2, 58 + r() * 10); px += w; } x.fillStyle = '#3a2a5a'; x.fillRect(sx, 192 + row * 80, sw, 8); } }
  x.fillStyle = 'rgba(40,20,10,.25)'; x.fillRect(0, 440, 1024, 72);
  const out = finish(c); out.wrapS = out.wrapT = THREE.ClampToEdgeWrapping; cache.set(key, out); return out;
}

// a sign / label texture with text
export function textTexture(lines, o = {}) {
  const key = 'txt' + JSON.stringify([lines, o]); if (cache.has(key)) return cache.get(key);
  const cw = o.w || 1024, ch = o.h || 256, [c, x] = canvas(cw, ch);
  if (o.bg) { x.fillStyle = o.bg; x.fillRect(0, 0, cw, ch); }
  if (o.border) { x.strokeStyle = o.border; x.lineWidth = o.bw || 16; x.strokeRect(8, 8, cw - 16, ch - 16); }
  lines = [].concat(lines); const fs = o.size || ch * (o.fill || .62) / lines.length, font = o.font || 'Lucky';
  x.textAlign = 'center'; x.textBaseline = 'middle';
  lines.forEach((l, i) => {
    let f = fs; x.font = `${o.weight || ''} ${f}px ${font}`;
    while (x.measureText(l).width > cw * .88 && f > 10) { f -= 3; x.font = `${o.weight || ''} ${f}px ${font}`; }
    const y = ch / 2 + (i - (lines.length - 1) / 2) * fs * 1.08 + f * .06;
    if (o.glow) { x.shadowColor = o.glow; x.shadowBlur = 24; }
    if (o.stroke) { x.lineWidth = f * .1; x.strokeStyle = o.stroke; x.lineJoin = 'round'; x.strokeText(l, cw / 2, y); }
    x.fillStyle = o.color || '#1d1433'; x.fillText(l, cw / 2, y); x.shadowBlur = 0;
  });
  const t = finish(c); t.wrapS = t.wrapT = THREE.ClampToEdgeWrapping; cache.set(key, t); return t;
}

// painterly cumulus cloud sprite
export function cloudTexture(seed) {
  const key = 'cloud' + seed; if (cache.has(key)) return cache.get(key);
  const [c, x] = canvas(512, 256), r = rnd(seed);
  const puffs = []; for (let i = 0; i < 16; i++) { const px = 90 + r() * 330, base = 190; const py = base - Math.sin((px - 90) / 330 * Math.PI) * (40 + r() * 70) - r() * 20; puffs.push([px, py, 34 + r() * 46]); }
  // shadow layer then light layer for volume
  for (const [px, py, pr] of puffs) { const g = x.createRadialGradient(px, py + pr * .25, 0, px, py + pr * .25, pr * 1.05); g.addColorStop(0, 'rgba(196,206,228,1)'); g.addColorStop(.8, 'rgba(196,206,228,.9)'); g.addColorStop(1, 'rgba(196,206,228,0)'); x.fillStyle = g; x.beginPath(); x.arc(px, py + pr * .25, pr * 1.05, 0, 7); x.fill(); }
  for (const [px, py, pr] of puffs) { const g = x.createRadialGradient(px - pr * .25, py - pr * .3, 0, px, py, pr); g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(.7, 'rgba(250,250,255,.95)'); g.addColorStop(1, 'rgba(245,245,252,0)'); x.fillStyle = g; x.beginPath(); x.arc(px, py, pr * .92, 0, 7); x.fill(); }
  x.globalCompositeOperation = 'destination-out'; const g = x.createLinearGradient(0, 200, 0, 256); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,1)'); x.fillStyle = g; x.fillRect(0, 0, 512, 256);
  const t = finish(c); t.wrapS = t.wrapT = THREE.ClampToEdgeWrapping; cache.set(key, t); return t;
}
export { shade, jitter };
