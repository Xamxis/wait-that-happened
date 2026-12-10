// Wait, That Happened? – cinematic 3D renderer ("cine" style).
// Detailed, sun-lit 3D locations + the channel's cartoon characters as shadow-casting billboards,
// continuous camera moves with focus pulls, depth of field, bloom and a color grade.
// Deterministic: renderFrame(t) depends on t only.
import * as THREE from 'three';
import { Toon, PAL, INK, POSES } from './toon.js';
import { LOCS } from './locs.js';
import { OBJ } from './objects.js';
import { LOCS2 } from './locs2.js';
import { PEOPLE } from './people.js';
const ALLLOCS = { ...LOCS, ...LOCS2 };
import { cloudTexture } from './tex.js';

let W = 1080, H = 1920, LAND = false; const FPS = 30;
let DATA, renderer, scene, camera, out, octx, sun, hemi, post;
const locs = {}, chars = {}, vehicles = {};
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const ease = x => { x = clamp(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
const smooth = x => { x = clamp(x); return x * x * (3 - 2 * x); };
const sine = x => .5 - .5 * Math.cos(Math.PI * clamp(x));
const backOut = x => { x = clamp(x); const c = 1.9; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
const V = (x, y, z) => new THREE.Vector3(x, y, z);

// ------------------------------------------------------------------ sky dome per location
function makeSky(o) {
  const g = new THREE.Group();
  const mat = new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, fog: false,
    uniforms: { top: { value: new THREE.Color(o.top) }, mid: { value: new THREE.Color(o.mid || o.bottom) }, bottom: { value: new THREE.Color(o.bottom) }, sunDir: { value: o.sunDir.clone().normalize() }, sunCol: { value: new THREE.Color(o.sunGlow || '#fff3d6') }, glow: { value: o.glow ?? .6 }, stars: { value: o.stars ? 1 : 0 } },
    vertexShader: 'varying vec3 vP; void main(){ vP = normalize(position); gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.); }',
    fragmentShader: `uniform vec3 top, mid, bottom, sunCol, sunDir; uniform float glow, stars; varying vec3 vP;
      float h(vec3 p){ return fract(sin(dot(p, vec3(12.9898,78.233,45.164)))*43758.5453); }
      void main(){ float y = vP.y; vec3 c = y > 0. ? mix(mid, top, pow(clamp(y,0.,1.), .55)) : mix(mid, bottom, clamp(-y*4.,0.,1.));
        float s = max(dot(normalize(vP), normalize(sunDir)), 0.); c += sunCol * (pow(s, 6.) * .35 + pow(s, 200.) * 3.) * glow;
        if (stars > .5) { vec3 q = floor(vP * 300.); float r = h(q); c += vec3(step(.9975, r)) * smoothstep(0., .3, y) * 1.5; }
        gl_FragColor = vec4(c, 1.); }` });
  const dome = new THREE.Mesh(new THREE.SphereGeometry(o.radius || 400, 32, 16), mat); dome.renderOrder = -10; g.add(dome);
  if (o.clouds !== 0) {
    const n = o.clouds ?? 10, r = mulberry(o.seed || 7);
    for (let i = 0; i < n; i++) {
      const a = r() * Math.PI * 2, d = 150 + r() * 120, y = 30 + r() * 70, s = 60 + r() * 70;
      const m = new THREE.Mesh(new THREE.PlaneGeometry(s, s * .5), new THREE.MeshBasicMaterial({ map: cloudTexture(i % 6 + 1), transparent: true, depthWrite: false, fog: false, color: new THREE.Color(o.cloudTint || '#ffffff') }));
      m.position.set(Math.cos(a) * d, y, Math.sin(a) * d); m.lookAt(0, y * .6, 0); m.renderOrder = -9; g.add(m);
    }
  }
  return g;
}
function mulberry(a) { return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }

// ------------------------------------------------------------------ post processing
const FS_VERT = 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy, 0., 1.); }';
function makePost() {
  const P = {};
  const rtOpt = { type: THREE.HalfFloatType, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter };
  P.main = new THREE.WebGLRenderTarget(W, H, { ...rtOpt, samples: 4 });
  P.main.depthTexture = new THREE.DepthTexture(W, H); P.main.depthTexture.type = THREE.UnsignedIntType;
  P.dof = new THREE.WebGLRenderTarget(W, H, rtOpt); P.ao = new THREE.WebGLRenderTarget(W, H, rtOpt);
  P.b1 = new THREE.WebGLRenderTarget(W / 4, H / 4, rtOpt); P.b2 = new THREE.WebGLRenderTarget(W / 4, H / 4, rtOpt);
  P.b3 = new THREE.WebGLRenderTarget(W / 8, H / 8, rtOpt); P.b4 = new THREE.WebGLRenderTarget(W / 8, H / 8, rtOpt);
  const quad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2)); const qs = new THREE.Scene(); qs.add(quad); const qc = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
  P.run = (mat, target) => { quad.material = mat; renderer.setRenderTarget(target); renderer.render(qs, qc); };
  // depth of field: circle of confusion from depth, golden-angle gather
  P.dofMat = new THREE.ShaderMaterial({ vertexShader: FS_VERT, uniforms: { tCol: { value: null }, tDep: { value: null }, near: { value: .1 }, far: { value: 600 }, focus: { value: 5 }, aperture: { value: 1 }, maxBlur: { value: 14 }, res: { value: new THREE.Vector2(W, H) } },
    fragmentShader: `uniform sampler2D tCol, tDep; uniform float near, far, focus, aperture, maxBlur; uniform vec2 res; varying vec2 vUv;
      float lin(float d){ float z = d * 2. - 1.; return 2. * near * far / (far + near - z * (far - near)); }
      float coc(float z){ return clamp(aperture * abs(z - focus) / max(z, .001) * 18., 0., maxBlur); }
      void main(){ float z = lin(texture2D(tDep, vUv).x); float c0 = coc(z);
        vec4 acc = vec4(texture2D(tCol, vUv).rgb, 1.);
        if (c0 > .6) { acc = vec4(0.);
          for (int i = 0; i < 40; i++) { float fi = float(i); float r = sqrt((fi + .5) / 40.); float a = fi * 2.39996;
            vec2 o = vec2(cos(a), sin(a)) * r * c0 / res; vec3 s = texture2D(tCol, vUv + o).rgb; float zs = lin(texture2D(tDep, vUv + o).x); float cs = coc(zs);
            float w = (zs < z) ? clamp(cs / max(c0, .001), 0., 1.) : 1.; w = max(w, .05); acc += vec4(s * w, w); }
          acc.rgb /= acc.a; acc.a = 1.; }
        gl_FragColor = vec4(acc.rgb, 1.); }` });
  // screen-space ambient occlusion from depth only (contact shadows in corners, under objects)
  P.aoMat = new THREE.ShaderMaterial({ vertexShader: FS_VERT, uniforms: { tCol: { value: null }, tDep: { value: null }, near: { value: .1 }, far: { value: 600 }, res: { value: new THREE.Vector2(W, H) }, strength: { value: .55 }, radius: { value: .5 }, fovY: { value: 1 } },
    fragmentShader: `uniform sampler2D tCol, tDep; uniform float near, far, strength, radius, fovY; uniform vec2 res; varying vec2 vUv;
      float lin(float d){ float z = d * 2. - 1.; return 2. * near * far / (far + near - z * (far - near)); }
      void main(){ vec3 c = texture2D(tCol, vUv).rgb; float z = lin(texture2D(tDep, vUv).x);
        if (z > 80.) { gl_FragColor = vec4(c, 1.); return; }
        float pr = radius / (z * tan(fovY * .5)) * .5 * res.y;   // world radius in pixels
        pr = clamp(pr, 3., 90.); float occ = 0.;
        for (int i = 0; i < 16; i++) { float fi = float(i); float a = fi * 2.39996 + fract(sin(dot(vUv, vec2(12.9, 78.2))) * 43758.5) * 6.28; float r = sqrt((fi + .5) / 16.);
          vec2 o = vec2(cos(a), sin(a)) * r * pr / res; float zs = lin(texture2D(tDep, vUv + o).x); float d = z - zs;
          occ += smoothstep(.02, .25, d) * (1. - smoothstep(radius, radius * 2.5, d)); }
        occ /= 16.; gl_FragColor = vec4(c * (1. - strength * occ), 1.); }` });
  P.brightMat = new THREE.ShaderMaterial({ vertexShader: FS_VERT, uniforms: { tCol: { value: null }, thr: { value: 1.0 } },
    fragmentShader: `uniform sampler2D tCol; uniform float thr; varying vec2 vUv; void main(){ vec3 c = texture2D(tCol, vUv).rgb; float l = max(c.r, max(c.g, c.b)); gl_FragColor = vec4(c * smoothstep(thr, thr * 1.8, l), 1.); }` });
  P.blurMat = new THREE.ShaderMaterial({ vertexShader: FS_VERT, uniforms: { tCol: { value: null }, dir: { value: new THREE.Vector2() } },
    fragmentShader: `uniform sampler2D tCol; uniform vec2 dir; varying vec2 vUv; void main(){ vec3 c = texture2D(tCol, vUv).rgb * .227;
      c += (texture2D(tCol, vUv + dir * 1.385).rgb + texture2D(tCol, vUv - dir * 1.385).rgb) * .316; c += (texture2D(tCol, vUv + dir * 3.23).rgb + texture2D(tCol, vUv - dir * 3.23).rgb) * .07; gl_FragColor = vec4(c, 1.); }` });
  P.finalMat = new THREE.ShaderMaterial({ vertexShader: FS_VERT,
    uniforms: { tCol: { value: null }, tB1: { value: null }, tB2: { value: null }, exposure: { value: 1 }, bloom: { value: .35 }, sat: { value: 1.12 }, contrast: { value: 1.06 },
      shadowTint: { value: new THREE.Color('#2a4a6a') }, highTint: { value: new THREE.Color('#ffd9a0') }, split: { value: .12 }, vig: { value: .32 }, grain: { value: .018 }, frame: { value: 0 },
      whip: { value: 0 }, whipDir: { value: 1 }, fade: { value: 0 }, ca: { value: .0016 }, res: { value: new THREE.Vector2(W, H) } },
    fragmentShader: `uniform sampler2D tCol, tB1, tB2; uniform float exposure, bloom, sat, contrast, split, vig, grain, frame, whip, whipDir, fade, ca; uniform vec3 shadowTint, highTint; uniform vec2 res; varying vec2 vUv;
      vec3 aces(vec3 x){ return clamp((x * (2.51 * x + .03)) / (x * (2.43 * x + .59) + .14), 0., 1.); }
      float h(vec2 p){ return fract(sin(dot(p, vec2(12.9898, 78.233)) + frame * 7.13) * 43758.5453); }
      vec3 samp(vec2 uv){ vec2 d = (uv - .5); vec3 c; c.r = texture2D(tCol, uv - d * ca).r; c.g = texture2D(tCol, uv).g; c.b = texture2D(tCol, uv + d * ca).b; return c; }
      void main(){ vec3 c;
        if (whip > .001) { c = vec3(0.); for (int i = 0; i < 16; i++) { float f = (float(i) / 15. - .5) * whip * .25; c += samp(vUv + vec2(f * whipDir, 0.)); } c /= 16.; } else c = samp(vUv);
        c += (texture2D(tB1, vUv).rgb * .6 + texture2D(tB2, vUv).rgb * .8) * bloom;
        c = aces(c * exposure);
        c = pow(c, vec3(1. / 2.2));
        float l = dot(c, vec3(.2126, .7152, .0722));
        c = mix(vec3(l), c, sat);
        c = (c - .5) * contrast + .5;
        c = mix(c, c * shadowTint * 2., split * (1. - smoothstep(0., .5, l)));
        c = mix(c, c * highTint * 1.25, split * smoothstep(.5, 1., l));
        vec2 q = vUv - .5; q.x *= res.x / res.y; c *= 1. - vig * smoothstep(.35, 1.05, length(q) * 1.25);
        c += (h(vUv * res) - .5) * grain;
        c = mix(c, vec3(0.), fade);
        gl_FragColor = vec4(clamp(c, 0., 1.), 1.); }` });
  return P;
}
function renderPost(grade) {
  const P = post;
  renderer.setRenderTarget(P.main); renderer.render(scene, camera);
  const a = P.aoMat.uniforms; a.tCol.value = P.main.texture; a.tDep.value = P.main.depthTexture; a.near.value = camera.near; a.far.value = camera.far; a.fovY.value = camera.fov * Math.PI / 180; a.strength.value = grade.ao ?? .6;
  P.run(P.aoMat, P.ao);
  P.dofMat.uniforms.tCol.value = P.ao.texture; P.dofMat.uniforms.tDep.value = P.main.depthTexture;
  P.dofMat.uniforms.near.value = camera.near; P.dofMat.uniforms.far.value = camera.far;
  P.run(P.dofMat, P.dof);
  P.brightMat.uniforms.tCol.value = P.dof.texture; P.brightMat.uniforms.thr.value = grade.bloomThr ?? 1.0; P.run(P.brightMat, P.b1);
  const blur = (src, dst, dx, dy) => { P.blurMat.uniforms.tCol.value = src.texture; P.blurMat.uniforms.dir.value.set(dx, dy); P.run(P.blurMat, dst); };
  blur(P.b1, P.b2, 4 / W, 0); blur(P.b2, P.b1, 0, 4 / H); blur(P.b1, P.b2, 8 / W, 0); blur(P.b2, P.b1, 0, 8 / H);
  P.brightMat.uniforms.tCol.value = P.b1.texture; P.brightMat.uniforms.thr.value = 0; P.run(P.brightMat, P.b3);
  blur(P.b3, P.b4, 8 / W, 0); blur(P.b4, P.b3, 0, 8 / H); blur(P.b3, P.b4, 16 / W, 0); blur(P.b4, P.b3, 0, 16 / H);
  const u = P.finalMat.uniforms; u.tCol.value = P.dof.texture; u.tB1.value = P.b1.texture; u.tB2.value = P.b3.texture;
  for (const k of ['exposure', 'bloom', 'sat', 'contrast', 'split', 'vig', 'grain', 'whip', 'whipDir', 'fade', 'frame']) if (grade[k] != null) u[k].value = grade[k];
  if (grade.shadowTint) u.shadowTint.value.set(grade.shadowTint); if (grade.highTint) u.highTint.value.set(grade.highTint);
  P.run(P.finalMat, null);
}

// ------------------------------------------------------------------ timeline helpers
let beats, caps, env, dur, words;
function beatAt(t) { let i = 0; while (i + 1 < beats.length && t >= beats[i + 1].t0) i++; return i; }
function wordTime(bi, needle, fallback) {
  if (needle == null) return fallback;
  if (typeof needle === 'number') return beats[bi].t0 + (beats[bi].t1 - beats[bi].t0) * needle;
  const n = String(needle).toLowerCase();
  const w = words.find(w => w.t0 >= beats[bi].t0 - .01 && w.t0 < beats[bi].t1 && w.w.toLowerCase().replace(/[^\w$%]/g, '').startsWith(n));
  return w ? w.t0 : fallback;
}
const B = bi => DATA.story.beats[bi];
const locOf = bi => locs[B(bi).locKey];
// a cast member's position (world) at time t: at:[x,z] (or x), enter:{from:[x,z]} or ±1, move:[[word,[x,z]]], ride:vehicleId
function castPos(bi, cm, t) {
  const L = locOf(bi), O = L.group.position;
  const at = Array.isArray(cm.at) ? cm.at : [cm.at ?? cm.x ?? 0, cm.z ?? 0];
  let x = at[0], z = at[1], walking = false, speed = 0, vx = 0, vz = 0;
  if (cm.enter) { const from = Array.isArray(cm.enter) ? cm.enter : [x + cm.enter * 5, z]; const d = Math.hypot(from[0] - x, from[1] - z), T = Math.max(.6, d / (cm.run ? 5 : 2.2));
    const t0 = wordTime(bi, cm.enterAt, beats[bi].t0), e = clamp((t - t0) / T);
    if (t < t0) { x = from[0]; z = from[1]; } else if (e < 1) { const k = ease(e); vx = x - from[0]; vz = z - from[1]; x = from[0] + (x - from[0]) * k; z = from[1] + (z - from[1]) * k; walking = true; } }
  if (cm.move) for (const [w, to] of cm.move) {
    const t0 = wordTime(bi, w, 1e9); if (t < t0) break;
    const d = Math.hypot(to[0] - x, to[1] - z), T = Math.max(.5, d / (cm.run ? 5 : 2.2)), e = clamp((t - t0) / T);
    if (e < 1) { walking = true; vx = to[0] - x; vz = to[1] - z; const k = ease(e); x += (to[0] - x) * k; z += (to[1] - z) * k; break; }
    x = to[0]; z = to[1];
  }
  let y = cm.y || 0;
  if (cm.ride && vehicles[cm.ride]) { const v = vehicles[cm.ride]; const p = vehPos(bi, v.spec, t); const s = cm.seat || [.3, .35, -.35];
    const c = Math.cos(p.ry), sn = Math.sin(p.ry); return { p: V(p.x + s[0] * c + s[2] * sn, s[1], p.z - s[0] * sn + s[2] * c), walking: false, vel: V(p.vx, 0, p.vz) }; }
  return { p: V(O.x + x, O.y + y, O.z + z), walking, vel: V(vx, 0, vz), run: cm.run };
}
function poseInfo(bi, cm, t) {
  let pose = cm.pose || 'idle', prev = pose, ts = beats[bi].t0, emo = cm.emo;
  if (cm.then) for (let i = 0; i < cm.then.length; i += 2) { const w = wordTime(bi, cm.then[i + 1], 1e9); if (t >= w) { prev = pose; pose = cm.then[i]; ts = w; emo = null; } }
  if (ts === beats[bi].t0) {   // continuity: same character in the previous beat → blend from its last pose
    const pb = bi > 0 ? (B(bi - 1).cast || []).find(c => c.id === cm.id) : null;
    prev = pb ? (pb.then ? pb.then[pb.then.length - 2] : pb.pose || 'idle') : 'idle';
  }
  return { pose, prev, bk: (t - ts) / .32, emo };
}
// vehicles: {id, type, from:[x,z], to:[x,z], at:word, dur, ry}
function vehPos(bi, v, t) {
  const L = locOf(bi), O = L.group.position, from = v.from || v.at0 || [0, 0], to = v.to || from;
  const t0 = wordTime(bi, v.start, beats[bi].t0), T = v.dur || 3; const e = v.cruise ? clamp((t - t0) / T) : clamp((t - t0) / T);
  const k = v.cruise ? e : (v.stop ? 1 - Math.pow(1 - e, 2.2) : v.go ? e * e : sine(e));
  const x = from[0] + (to[0] - from[0]) * k, z = from[1] + (to[1] - from[1]) * k;
  const ry = v.ry ?? Math.atan2(-(to[1] - from[1]), to[0] - from[0]);
  const sp = (t > t0 && e < 1) ? Math.hypot(to[0] - from[0], to[1] - from[1]) / T : 0;
  return { x: O.x + x, z: O.z + z, ry, dist: Math.hypot(to[0] - from[0], to[1] - from[1]) * k, vx: (to[0] - from[0]) * (sp > 0 ? 1 : 0), vz: (to[1] - from[1]) * (sp > 0 ? 1 : 0) };
}

// ------------------------------------------------------------------ camera
// cam: {shot, on, yaw, pitch, move, dist, h, lens, focus, amt, look:[dx,dy,dz]}
const SHOTS = {      // dist (m), camera height (m), look height (m), vertical FOV (deg), aperture
  extreme: [2.3, 1.5, 1.45, 32, 1.5], close: [3.3, 1.45, 1.3, 36, 1.2], mid: [4.8, 1.4, 1.1, 40, .85], full: [5.8, 1.35, 1.0, 42, .7], wide: [7.2, 1.5, 1.25, 48, .5],
  low: [4.2, .45, 1.25, 46, .8], high: [7, 6.5, .8, 44, .5], aerial: [26, 22, 0, 40, .15], establish: [15, 4.5, 3, 46, .25], ots: [6, 1.6, 1.3, 38, 1.1], insert: [1.6, 1.1, .9, 30, 1.6],
};
function subjectPoint(bi, on, t) {
  const L = locOf(bi), O = L.group.position;
  if (Array.isArray(on) && typeof on[0] === 'number') return V(O.x + on[0], O.y + (on.length > 2 ? on[1] : 0), O.z + (on.length > 2 ? on[2] : on[1]));
  if (on && L.marks && L.marks[on]) { const m = L.marks[on]; return V(O.x + m[0], O.y + (m[2] || 0), O.z + m[1]); }
  if (on && vehicles[on]) { const p = vehPos(bi, vehicles[on].spec, t); return V(p.x, 0, p.z); }
  const ids = on ? [].concat(on) : (B(bi).cast || []).map(c => c.id);
  const cms = ids.map(id => (B(bi).cast || []).find(c => c.id === id)).filter(Boolean);
  const pts = cms.map(c => cms.length > 1 && !c.ride ? homePos(bi, c) : castPos(bi, c, t).p);   // groups are framed on where people end up
  if (!pts.length) { const c = L.center || [0, 0]; return V(O.x + c[0], O.y, O.z + c[1]); }
  const s = V(0, 0, 0); pts.forEach(p => s.add(p)); return s.divideScalar(pts.length);
}
function homePos(bi, cm) {
  const O = locOf(bi).group.position, at = Array.isArray(cm.at) ? cm.at : [cm.at ?? cm.x ?? 0, cm.z ?? 0], m = cm.move && cm.move.length ? cm.move[cm.move.length - 1][1] : at;
  return V(O.x + m[0], O.y + (cm.y || 0), O.z + m[1]);
}
function camState(bi, spec, t, t0, t1) {
  const L = locOf(bi), S = SHOTS[spec.shot || 'mid'] || SHOTS.mid;
  const k = sine((t - t0) / Math.max(.5, t1 - t0)), amt = spec.amt ?? 1;
  let dist = spec.dist ?? S[0], h = spec.h ?? S[1], lookH = spec.lookH ?? S[2], fov = spec.fov ?? S[3], yaw = (spec.yaw ?? L.yaw ?? 0) * Math.PI / 180;
  if (LAND) fov *= .62;
  const subj = subjectPoint(bi, spec.on, t);
  if (spec.dist == null && spec.on && !(Array.isArray(spec.on) && typeof spec.on[0] === 'number')) {   // widen until every named subject fits
    const ids = [].concat(spec.on).filter(id => (B(bi).cast || []).some(c => c.id === id));
    if (ids.length > 1) { let spread = 0; for (const id of ids) spread = Math.max(spread, homePos(bi, B(bi).cast.find(c => c.id === id)).distanceTo(subj));
      const aspect = LAND ? 16 / 9 : 9 / 16, halfW = Math.tan(fov * Math.PI / 360) * aspect; dist = Math.min(spec.maxDist ?? 11, Math.max(dist, (spread + .75) / halfW)); }
  }
  const mv = spec.move || 'in';
  if (mv === 'in') dist *= 1.18 - .3 * k * amt; if (mv === 'out') dist *= .88 + .3 * k * amt;
  if (mv === 'orbitL') yaw += (-.22 + .44 * k) * amt; if (mv === 'orbitR') yaw -= (-.22 + .44 * k) * amt;
  if (mv === 'rise') { h += (-.5 + 1.4 * k) * amt * (spec.shot === 'establish' || spec.shot === 'aerial' ? 4 : 1); }
  if (mv === 'drop') { h += (1.6 - 1.6 * k) * amt * (spec.shot === 'establish' || spec.shot === 'aerial' ? 3 : 1); }
  let side = 0; if (mv === 'truckL') side = (1 - 2 * k) * 1.2 * amt; if (mv === 'truckR') side = (-1 + 2 * k) * 1.2 * amt;
  if (mv === 'push') dist *= 1.35 - .55 * k * amt;
  if (mv === 'crane') { h += (3.5 - 3.5 * k) * amt; dist *= 1.3 - .3 * k; }
  const off = spec.look || [0, 0, 0];
  const target = V(subj.x + off[0], subj.y + lookH + off[1], subj.z + off[2]);
  const pos = V(subj.x + Math.sin(yaw) * dist + Math.cos(yaw) * side, (subj.y) + h, subj.z + Math.cos(yaw) * dist - Math.sin(yaw) * side);
  // focus distance: the `focus` subject (default: the shot subject)
  const fp = spec.focus ? subjectPoint(bi, spec.focus, t).add(V(0, 1.3, 0)) : target;
  return { pos, target, fov, focus: pos.distanceTo(fp), ap: spec.ap ?? S[4] };
}
function camSpecs(bi) {   // cam blocks of a beat: [{t0, spec}]
  const b = B(bi), list = [{ t0: beats[bi].t0, spec: b.cam || { shot: 'wide' } }];
  if (b.cams) for (const [w, spec] of b.cams) list.push({ t0: wordTime(bi, w, beats[bi].t1), spec });
  return list;
}
function camAt(bi, t) {
  const list = camSpecs(bi), T1 = beats[bi].t1;
  let i = 0; while (i + 1 < list.length && t >= list[i + 1].t0) i++;
  const end = i + 1 < list.length ? list[i + 1].t0 : T1 + (LOCKEY(bi + 1) === LOCKEY(bi) ? 0 : .3);
  const cur = camState(bi, list[i].spec, t, list[i].t0, end);
  // smooth hand-over between cam blocks / same-location beats (no hard cut): blend from the previous framing
  let prev = null, pt0 = list[i].t0;
  if (i > 0) prev = camState(bi, list[i - 1].spec, t, list[i - 1].t0, list[i].t0);
  else if (bi > 0 && LOCKEY(bi - 1) === LOCKEY(bi) && !B(bi).cut) { const pl = camSpecs(bi - 1), ps = pl[pl.length - 1]; prev = camState(bi - 1, ps.spec, t, ps.t0, beats[bi].t0); }
  const bl = (list[i].spec.blend ?? 1.1);
  if (prev && t - pt0 < bl) { const k = smooth((t - pt0) / bl); cur.pos.lerpVectors(prev.pos, cur.pos, k); cur.target.lerpVectors(prev.target, cur.target, k); cur.fov = prev.fov + (cur.fov - prev.fov) * k; cur.focus = prev.focus + (cur.focus - prev.focus) * k; cur.ap = prev.ap + (cur.ap - prev.ap) * k; }
  return cur;
}
const LOCKEY = bi => bi >= 0 && bi < beats.length ? B(bi).locKey : null;

// ------------------------------------------------------------------ overlay (captions, number cards, end card)
function rr(x, a, b, w, h, r) { x.beginPath(); x.roundRect(a, b, w, h, r); }
function capText(ctx, text, x, y, size, fill, stroke, scale = 1, rot = 0) {
  ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(scale, scale);
  ctx.font = `${size}px Lucky`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  let f = size; while (ctx.measureText(text).width > W * .86 && f > 40) { f -= 4; ctx.font = `${f}px Lucky`; }
  ctx.shadowColor = 'rgba(0,0,0,.45)'; ctx.shadowBlur = 18; ctx.shadowOffsetY = 6;
  ctx.lineJoin = 'round'; ctx.lineWidth = f * .22; ctx.strokeStyle = stroke; ctx.strokeText(text, 0, 0); ctx.shadowColor = 'transparent';
  ctx.fillStyle = fill; ctx.fillText(text, 0, 0); ctx.restore();
}
function overlay(t) {
  const c = octx, bi = beatAt(t), b = B(bi), T0 = beats[bi].t0;
  // brand chip
  c.save(); c.translate(LAND ? 40 : 54, LAND ? 34 : 168); c.rotate(-.03); if (LAND) c.scale(.8, .8);
  c.font = '40px Lucky'; const bw = c.measureText('WAIT, THAT HAPPENED?').width + 56;
  c.globalAlpha = .92; c.fillStyle = INK; rr(c, 6, 8, bw, 74, 37); c.fill(); c.fillStyle = PAL.lemon; rr(c, 0, 0, bw, 74, 37); c.fill(); c.lineWidth = 6; c.strokeStyle = INK; c.stroke();
  c.fillStyle = INK; c.textBaseline = 'middle'; c.fillText('WAIT, THAT HAPPENED?', 28, 41); c.restore();
  // reaction bubbles above characters
  for (const cm of (b.cast || [])) {
    const ch = chars[cm.id]; if (!ch || !ch.mesh.visible) continue;
    const pose = poseInfo(bi, cm, t).pose;
    const v = ch.mesh.position.clone(); v.y += 2.05 * (ch.look.scale || 1); v.project(camera);
    if (v.z > 1) continue; const sx = (v.x * .5 + .5) * W, sy = (-v.y * .5 + .5) * H;
    if (pose === 'laugh') for (let i = 0; i < 3; i++) { const ph = ((t * 1.6 + i / 3) % 1); capText(c, i % 2 ? 'HA!' : 'HAHA', sx + (i - 1) * 130 + Math.sin(ph * 6) * 20, sy - 30 - ph * 140, 60, PAL.lemon, INK, .55 + ph * .45, (i - 1) * .2); }
    if (pose === 'shock' || pose === 'surprised') capText(c, pose === 'shock' ? '?!' : '!', sx + 120, sy - 30, 110, PAL.berry, INK, backOut((t - T0) * 4), .2);
  }
  // number / fact card
  if (b.card) {
    const ct = wordTime(bi, b.card.at ?? 0, T0) + .05, p = backOut((t - ct) * 3.2), out_ = b.card.until ? clamp(1 - (t - wordTime(bi, b.card.until, 1e9)) * 4) : 1;
    if (t >= ct && out_ > 0) {
      c.save(); c.translate(W / 2, LAND ? 215 : 430); c.rotate(b.card.rot ?? -.035); c.scale(p * out_, p * out_); if (LAND) c.scale(.85, .85);
      c.font = '150px Lucky'; let f = 150; while (c.measureText(b.card.big).width > 860 && f > 60) { f -= 6; c.font = `${f}px Lucky`; }
      const tw = Math.max(c.measureText(b.card.big).width, 360) + 90, th = f + (b.card.sub ? 120 : 60);
      c.shadowColor = 'rgba(0,0,0,.35)'; c.shadowBlur = 30; c.shadowOffsetY = 14;
      c.fillStyle = b.card.color ? PAL[b.card.color] || b.card.color : PAL.paper; rr(c, -tw / 2, -th / 2, tw, th, 34); c.fill(); c.shadowColor = 'transparent'; c.lineWidth = 8; c.strokeStyle = INK; c.stroke();
      c.fillStyle = INK; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(b.card.big, 0, b.card.sub ? -th / 2 + f * .62 + 22 : 8);
      if (b.card.sub) { c.font = '50px Fred'; let s = 50; while (c.measureText(b.card.sub).width > tw - 60) { s -= 2; c.font = `${s}px Fred`; } c.fillStyle = PAL.grape; c.fillText(b.card.sub, 0, th / 2 - 52); }
      if (b.card.stamp) { c.save(); c.translate(tw / 2 - 40, -th / 2 + 10); c.rotate(.25); capText(c, b.card.stamp, 0, 0, 58, PAL.berry, INK); c.restore(); }
      c.restore();
    }
  }
  if (b.level && b.levelBadge) {   // LVL badge off (Timon 2026-12-09: "das muss weg")
    const p = backOut((t - T0) * 4);
    c.save(); c.translate(W - (LAND ? 120 : 150), LAND ? 130 : 300); c.scale(p, p); c.rotate(.08); if (LAND) c.scale(.8, .8);
    c.shadowColor = 'rgba(0,0,0,.35)'; c.shadowBlur = 20; c.fillStyle = PAL.berry; c.beginPath(); c.ellipse(0, 0, 82, 82, 0, 0, 7); c.fill(); c.shadowColor = 'transparent'; c.lineWidth = 7; c.strokeStyle = INK; c.stroke();
    c.fillStyle = '#fff'; c.font = '44px Lucky'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('LVL', 0, -22); c.font = '64px Lucky'; c.fillText(String(b.level), 0, 28);
    c.restore();
  }
  const silentOut = b.part === 'outro' && !(b.say || '').trim();   // Shorts: end card pops at once, ~1 s
  // follow hint as text over the last ~2.2 s of the punchline beat (instead of a spoken follow line)
  const nb = B(bi + 1);
  if (!LAND && nb && nb.part === 'outro' && !(nb.say || '').trim() && t > beats[bi].t1 - 2.2) {
    const q = backOut((t - (beats[bi].t1 - 2.2)) * 3), txt = DATA.story.follow || 'FOLLOW FOR MORE TRUE STORIES';
    c.save(); c.translate(W / 2, 1250); c.scale(q, q); c.font = '46px Lucky'; const w = c.measureText(txt).width + 64;
    c.fillStyle = PAL.mint; rr(c, -w / 2, -40, w, 80, 40); c.fill(); c.lineWidth = 6; c.strokeStyle = INK; c.stroke();
    c.fillStyle = INK; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(txt, 0, 4); c.restore();
  }
  if (b.part === 'outro') {
    const p = backOut((t - T0 - (silentOut ? 0 : .35)) * (silentOut ? 4 : 2.2)), cy = LAND ? H * .26 : H * .24;
    if (p > 0) {
      c.save(); c.translate(W / 2, cy); c.scale(p, p); c.rotate(-.04);
      const bw = LAND ? 520 : 470, bh = LAND ? 230 : 210;
      const bub = (dx, dy, col) => { c.beginPath(); c.ellipse(dx, dy, bw / 2, bh / 2, 0, 0, Math.PI * 2); c.moveTo(dx - bw * .2, dy + bh * .38); c.lineTo(dx - bw * .34, dy + bh * .7); c.lineTo(dx - bw * .02, dy + bh * .45); c.fillStyle = col; c.fill(); };
      c.shadowColor = 'rgba(0,0,0,.4)'; c.shadowBlur = 30; c.shadowOffsetY = 12; bub(0, 0, PAL.lemon); c.shadowColor = 'transparent'; c.lineWidth = 10; c.strokeStyle = INK; c.beginPath(); c.ellipse(0, 0, bw / 2, bh / 2, 0, 0, Math.PI * 2); c.stroke();
      capText(c, 'WAIT, THAT', 0, -34, LAND ? 78 : 70, '#fff', INK); capText(c, 'HAPPENED?', 0, 46, LAND ? 92 : 84, PAL.berry, INK);
      c.restore();
      const q = backOut((t - T0 - (silentOut ? .15 : .8)) * (silentOut ? 4 : 2.5));
      if (q > 0) { c.save(); c.translate(W / 2, cy + (LAND ? 215 : 225)); c.scale(q, q); c.rotate(-.03);
        const txt = b.endcard || 'NEW TRUE STORY TOMORROW'; c.font = `${LAND ? 54 : 50}px Lucky`; const w = c.measureText(txt).width + 70;
        c.fillStyle = PAL.mint; rr(c, -w / 2, -44, w, 88, 44); c.fill(); c.lineWidth = 7; c.strokeStyle = INK; c.stroke();
        c.fillStyle = INK; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(txt, 0, 4); c.restore(); }
    }
  }
  const cap = caps.find(k => t >= k.t0 && t < k.t1);
  if (cap) { const p = backOut((t - cap.t0) * 7); capText(c, cap.text, W / 2, LAND ? H - 150 : 1400, LAND ? 104 : 118, cap.hl ? PAL.lemon : '#ffffff', INK, .6 + .4 * p, 0); }
}

// ------------------------------------------------------------------ frame
const _tmp = new THREE.Vector3();
function renderFrame(t) {
  const bi = beatAt(t), b = B(bi), L = locOf(bi);
  for (const l of Object.values(locs)) l.group.visible = l === L;
  scene.environment = L.envMap; scene.fog = L.fog;
  sun.color.set(L.light.sun); sun.intensity = L.light.sunI ?? 3; hemi.color.set(L.light.sky); hemi.groundColor.set(L.light.ground); hemi.intensity = L.light.hemiI ?? 1;
  renderer.shadowMap.enabled = true;
  for (const tk of L.ticks || []) tk(t);   // animated props (2026-12-10: ferrisWheel)
  // vehicles of this beat
  for (const v of Object.values(vehicles)) v.obj.visible = false;
  for (const vs of (b.vehicles || [])) { const v = vehicles[vs.id]; if (!v) continue; v.spec = vs; const p = vehPos(bi, vs, t); v.obj.visible = true; v.obj.position.set(p.x, 0, p.z); v.obj.rotation.y = p.ry;
    for (const w of v.obj.userData.wheels || []) w.rotation.z = -p.dist / .36; v.obj.position.y = (p.vx || p.vz) ? Math.sin(t * 30) * .006 : 0; }
  // camera
  const cs = camAt(bi, t);
  // whip transition between locations
  let whip = 0, whipDir = 1; const nextT = beats[bi].t1, prevT = beats[bi].t0;
  const toNext = nextT - t, fromPrev = t - prevT;
  if (bi + 1 < beats.length && LOCKEY(bi + 1) !== LOCKEY(bi) && toNext < .22) { whip = 1 - toNext / .22; whipDir = 1; }
  if (bi > 0 && LOCKEY(bi - 1) !== LOCKEY(bi) && fromPrev < .22) { whip = 1 - fromPrev / .22; whipDir = 1; }
  whip = whip * whip;
  const hand = .015; const hx = Math.sin(t * 1.3) * hand + Math.sin(t * 2.9) * hand * .4, hy = Math.cos(t * 1.1) * hand * .7;
  camera.position.copy(cs.pos); camera.fov = cs.fov; camera.updateProjectionMatrix();
  _tmp.copy(cs.target); if (whip > 0) { const right = V(0, 0, 0).subVectors(cs.target, cs.pos).cross(V(0, 1, 0)).normalize(); _tmp.addScaledVector(right, whip * whipDir * (toNext < .22 ? 1 : -1) * 2.5); }
  camera.lookAt(_tmp.x + hx, _tmp.y + hy, _tmp.z);
  if (b.fx === 'shake') { const s = Math.max(0, 1 - (t - prevT) / .7) * .05; camera.rotation.z += Math.sin(t * 60) * s; camera.position.y += Math.cos(t * 53) * s; }
  // characters
  const fr = Math.min(env.length - 1, Math.floor(t * FPS));
  for (const ch of Object.values(chars)) { ch.mesh.visible = ch.shadow.visible = ch.caster.visible = false; }
  const sunDir = L.light.dir.clone().normalize();
  const camRight = V(0, 0, 0).subVectors(cs.target, cs.pos).cross(V(0, 1, 0)).normalize();
  for (const cm of (b.cast || [])) {
    const ch = chars[cm.id]; if (!ch) continue;
    const pi = poseInfo(bi, cm, t), cp = castPos(bi, cm, t);
    const speaking = cm.speak || pi.pose === 'talk' || pi.pose === 'pitch';
    ch.mesh.position.copy(cp.p); ch.caster.position.copy(cp.p); ch.shadow.position.set(cp.p.x, cp.p.y + .015, cp.p.z);
    ch.mesh.lookAt(camera.position.x, cp.p.y, camera.position.z);
    ch.caster.lookAt(cp.p.x + sunDir.x, cp.p.y, cp.p.z + sunDir.z);
    ch.mesh.visible = ch.caster.visible = true; ch.shadow.visible = !cm.ride && !cm.noShadow;
    // facing: walking direction on screen, else explicit, else toward the other cast
    let facing = cm.face;
    if (cp.walking && cp.vel.lengthSq() > 0) facing = Math.sign(cp.vel.dot(camRight)) || 1;
    if (facing == null) { const others = (b.cast || []).filter(o => o.id !== cm.id).map(o => castPos(bi, o, t).p); if (others.length) { const c = others.reduce((a, p) => a.add(p), V(0, 0, 0)).divideScalar(others.length); facing = Math.sign(_tmp.subVectors(c, cp.p).dot(camRight)) || 1; } else facing = 1; }
    ch.mat.color.setScalar(L.light.toon ?? 1.0);
    ch.draw(pi.pose, t, speaking ? env[fr] : 0, facing, { prev: pi.prev, bk: pi.bk, walking: cp.walking, walk: t * (cp.run ? 17 : 11), prop: cm.prop, emo: pi.emo, legs: cm.ride || cm.legs === false ? false : undefined });
  }
  // sun shadow frustum follows the subject
  const foc = cs.target, span = clamp(cs.pos.distanceTo(cs.target) * 1.1, 8, 60);
  sun.position.copy(foc).addScaledVector(sunDir, 80); sun.target.position.copy(foc); sun.target.updateMatrixWorld();
  const sc = sun.shadow.camera; sc.left = sc.bottom = -span; sc.right = sc.top = span; sc.updateProjectionMatrix();
  // post settings
  const g = { ...(L.grade || {}), ...(b.grade || {}) };
  post.dofMat.uniforms.focus.value = cs.focus; post.dofMat.uniforms.aperture.value = cs.ap * (g.dof ?? 1); post.dofMat.uniforms.maxBlur.value = LAND ? 16 : 14;
  g.frame = fr; g.whip = whip; g.whipDir = whipDir;
  const fadeIn = LAND ? clamp(1 - t / .25) : 0,   // Shorts: no black first frame (2026-12-05)
        fadeOut = clamp((t - (dur - .5)) / .5); g.fade = Math.max(fadeIn, fadeOut);
  renderPost(g);
  octx.drawImage(renderer.domElement, 0, 0, W, H);
  overlay(t);
}

async function init() {
  DATA = await (await fetch('data.json')).json();
  ({ beats, captions: caps, env, duration: dur, words } = DATA.timing);
  await document.fonts.load('100px Lucky'); await document.fonts.load('700 50px Fred');
  if (DATA.story.format === 'landscape') { LAND = true; W = 1920; H = 1080; }
  out = document.getElementById('out'); out.width = W; out.height = H; octx = out.getContext('2d');
  renderer = new THREE.WebGLRenderer({ antialias: false, preserveDrawingBuffer: true, powerPreference: 'high-performance' });
  renderer.setSize(W, H, false); renderer.setPixelRatio(1);
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  renderer.toneMapping = THREE.NoToneMapping; renderer.outputColorSpace = THREE.LinearSRGBColorSpace;
  scene = new THREE.Scene(); camera = new THREE.PerspectiveCamera(40, W / H, .1, 600);
  hemi = new THREE.HemisphereLight('#bfe3ff', '#6b5a48', 1); scene.add(hemi);
  sun = new THREE.DirectionalLight('#fff1dc', 3); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -.0004; sun.shadow.normalBias = .03;
  sun.shadow.camera.near = 1; sun.shadow.camera.far = 200; scene.add(sun); scene.add(sun.target);
  const pmrem = new THREE.PMREMGenerator(renderer);
  // locations (one instance per distinct spec), placed far apart
  let n = 0;
  DATA.story.beats.forEach(b => {
    const spec = typeof b.loc === 'string' ? { type: b.loc } : b.loc; const key = JSON.stringify(spec); b.locKey = key;
    if (locs[key]) return;
    if (!ALLLOCS[spec.type]) throw new Error('unknown loc ' + spec.type);
    const L = ALLLOCS[spec.type](spec, DATA.story); L.group.position.set(n++ * 1000, 0, 0); scene.add(L.group);
    (spec.props || []).forEach(pr => { const f = OBJ[pr.type]; if (!f) throw new Error('unknown prop ' + pr.type); const at = pr.at || [0, 0]; const g = f(L.group, at[0], at[1], pr); if (g && pr.y != null) g.position.y = pr.y; if (pr.mark && g) L.marks[pr.mark] = [at[0], at[1]]; if (g && g.userData.tick) (L.ticks = L.ticks || []).push(g.userData.tick); });
    L.light.dir = V(...(L.light.dirArr || [.5, .8, .35]));
    const sky = makeSky({ ...L.sky, sunDir: L.light.dir }); sky.position.copy(L.group.position); L.group.add(sky); sky.position.set(0, 0, 0);
    // environment map from this location's sky
    const es = new THREE.Scene(); es.add(makeSky({ ...L.sky, sunDir: L.light.dir, clouds: 0, radius: 50 })); const gnd = new THREE.Mesh(new THREE.PlaneGeometry(200, 200), new THREE.MeshBasicMaterial({ color: L.light.ground })); gnd.rotation.x = -Math.PI / 2; gnd.position.y = -2; es.add(gnd); es.add(new THREE.HemisphereLight(L.light.sky, L.light.ground, 1));
    L.envMap = pmrem.fromScene(es, .04).texture;
    L.fog = L.fogSpec ? new THREE.Fog(L.fogSpec[0], L.fogSpec[1], L.fogSpec[2]) : null;
    L.group.traverse(o => { if (o.isMesh && o.castShadow == null) o.castShadow = true; });
    locs[key] = L;
  });
  scene.environmentIntensity = 1;
  for (const [id, look0] of Object.entries(DATA.story.cast)) { if (look0.preset && !PEOPLE[look0.preset]) throw new Error('unknown preset ' + look0.preset); const look = look0.preset ? { ...PEOPLE[look0.preset].look, ...look0 } : look0; const c = new Toon(id, look); chars[id] = c; scene.add(c.mesh); scene.add(c.shadow); scene.add(c.caster); }
  // vehicles declared in beats
  const { VEH } = await import('./locs.js');
  DATA.story.beats.forEach(b => (b.vehicles || []).forEach(v => { if (!vehicles[v.id]) { const obj = VEH(v); scene.add(obj); vehicles[v.id] = { obj, spec: v }; } }));
  post = makePost();
  window.DURATION = dur; window.READY = true;
}
window.renderFrame = renderFrame;
window.grab = (q = .92) => out.toDataURL('image/jpeg', q);
init().catch(e => { window.ERR = String(e.stack || e); });
