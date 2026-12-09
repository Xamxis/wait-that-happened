// Render frames of pipeline/scene in headless Chromium and encode them.
// Usage: WORK=<job> node pipeline/render.js [--preview t1,t2,...]
// Needs <job>/story.json + <job>/timing.json (pipeline/tts.py). Writes <job>/video.mp4 (silent) or preview PNGs.
const http = require('http'), fs = require('fs'), path = require('path'), { spawn } = require('child_process');
const { chromium } = require('playwright');
const WORK = process.env.WORK || process.cwd(), FPS = +(process.env.FPS || 30);
const STORY = JSON.parse(fs.readFileSync(path.join(WORK, 'story.json')));
// style "cine" = cinematic 3D renderer (pipeline/cine), otherwise the classic one (pipeline/scene)
const SCENE = path.join(__dirname, STORY.style === 'cine' ? 'cine' : 'scene');
const data = JSON.stringify({ story: STORY, timing: JSON.parse(fs.readFileSync(path.join(WORK, 'timing.json'))) });
const types = { '.html': 'text/html', '.js': 'text/javascript', '.woff2': 'font/woff2', '.json': 'application/json' };
const srv = http.createServer((q, r) => {
  const u = decodeURIComponent(q.url.split('?')[0]);
  if (u === '/data.json') { r.writeHead(200, { 'content-type': 'application/json' }); return r.end(data); }
  const f = path.join(SCENE, path.normalize(u === '/' ? '/index.html' : u));
  if (!f.startsWith(SCENE) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r);
});
(async () => {
  await new Promise(ok => srv.listen(0, ok));
  const browser = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const LAND = STORY.format === 'landscape';
  const page = await browser.newPage({ viewport: LAND ? { width: 1920, height: 1080 } : { width: 1080, height: 1920 } });
  page.on('console', m => { if (m.type() === 'error') console.error('page:', m.text()); });
  page.on('pageerror', e => console.error('pageerror:', e.message));
  await page.goto(`http://127.0.0.1:${srv.address().port}/`);
  await page.waitForFunction(() => window.READY || window.ERR, null, { timeout: 180000 });
  const err = await page.evaluate(() => window.ERR); if (err) throw new Error(err);
  const dur = await page.evaluate(() => window.DURATION);
  const pi = process.argv.indexOf('--preview');
  if (pi > 0) {
    for (const t of process.argv[pi + 1].split(',').map(Number)) {
      await page.evaluate(t => window.renderFrame(t), t);
      const b64 = (await page.evaluate(() => window.grab(.9))).split(',')[1];
      const f = path.join(WORK, `prev_${t.toFixed(2)}.jpg`); fs.writeFileSync(f, Buffer.from(b64, 'base64')); console.log(f);
    }
  } else {
    // optional chunking for parallel renders: --part i/n  (writes video_part<i>.mp4)
    const pa = process.argv.indexOf('--part'), [pi_, pn] = pa > 0 ? process.argv[pa + 1].split('/').map(Number) : [0, 1];
    const N = Math.ceil(dur * FPS), per = Math.ceil(N / pn); let f0 = pi_ * per, n = Math.min(N, f0 + per);
    // --frames a-b: re-render only frames [a, b) into video_frames.mp4 (to patch one scene without a full render)
    const fa = process.argv.indexOf('--frames'); if (fa > 0) { [f0, n] = process.argv[fa + 1].split('-').map(Number); n = Math.min(N, n); }
    const outf = path.join(WORK, process.argv.includes('--frames') ? (process.env.OUT || 'video_frames.mp4') : pn > 1 ? `video_part${pi_}.mp4` : 'video.mp4');
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
      '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', '-r', String(FPS), outf], { stdio: ['pipe', 'inherit', 'inherit'] });
    const t0 = Date.now();
    for (let f = f0; f < n; f++) {
      const b64 = await page.evaluate(t => { window.renderFrame(t); return window.grab(.93); }, f / FPS);
      if (!ff.stdin.write(Buffer.from(b64.split(',')[1], 'base64'))) await new Promise(ok => ff.stdin.once('drain', ok));
      if (f % 150 === 0) console.log(`frame ${f}/${n}  ${((Date.now() - t0) / 1000).toFixed(0)}s`);
    }
    ff.stdin.end(); await new Promise(ok => ff.on('close', ok)); console.log('video', outf, n, 'frames');
  }
  await browser.close(); srv.close();
})().catch(e => { console.error(e); process.exit(1); });
