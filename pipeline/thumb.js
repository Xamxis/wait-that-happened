// Thumbnail for a long video: WORK=<job> node pipeline/thumb.js  -> <job>/thumb.jpg
// Uses story.json "thumb": {top, big, pill, stamp, cast:[{id, pose, face, x, h}]} (ids from story.cast)
const http=require('http'),fs=require('fs'),path=require('path');const {chromium}=require('playwright');
const S=path.join(__dirname,'scene'), WORK=process.env.WORK;
const story=JSON.parse(fs.readFileSync(path.join(WORK,'story.json')));
const spec={...story.thumb, cast:(story.thumb.cast||[]).map(m=>({...m, look:story.cast[m.id]}))};
const types={'.html':'text/html','.js':'text/javascript','.woff2':'font/woff2'};
const srv=http.createServer((q,r)=>{const f=path.join(S,path.normalize(decodeURIComponent(q.url.split('?')[0])));if(!f.startsWith(S)||!fs.existsSync(f)){r.writeHead(404);return r.end();}r.writeHead(200,{'content-type':types[path.extname(f)]||'application/octet-stream'});fs.createReadStream(f).pipe(r);});
(async()=>{await new Promise(o=>srv.listen(0,o));const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage();
p.on('pageerror',e=>console.error(e.message));await p.goto(`http://127.0.0.1:${srv.address().port}/brand.html`);await p.waitForFunction(()=>window.READY,null,{timeout:30000});
const d=await p.evaluate(s=>window.makeThumb(s),spec);const out=path.join(WORK,'thumb.jpg');fs.writeFileSync(out,Buffer.from(d.split(',')[1],'base64'));console.log(out);
await b.close();srv.close();})().catch(e=>{console.error(e);process.exit(1);});
