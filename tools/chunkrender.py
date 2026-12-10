# Restart-safe render: splits the video into chunks of frames, renders them with W parallel workers,
# marks finished chunks with .done, and concatenates everything into video.mp4 at the end.
# usage: python3 chunkrender.py <jobdir> [chunk=360] [workers=3]
import json, math, os, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
J = sys.argv[1]; CH = int(sys.argv[2]) if len(sys.argv) > 2 else 360; W = int(sys.argv[3]) if len(sys.argv) > 3 else 3
REPO = '/home/claude/wait-that-happened'; FPS = int(os.environ.get('FPS', '30'))
dur = json.load(open(os.path.join(J, 'timing.json')))['duration']
N = math.ceil(dur * FPS)
os.makedirs(os.path.join(J, 'chunks'), exist_ok=True)
ranges = [(a, min(N, a + CH)) for a in range(0, N, CH)]
def ok(f, n):
    r = subprocess.run(['ffprobe', '-v', 'error', '-count_packets', '-select_streams', 'v', '-show_entries', 'stream=nb_read_packets', '-of', 'csv=p=0', f], capture_output=True, text=True)
    try: return int(r.stdout.strip()) == n
    except: return False
def job(r):
    a, b = r; out = os.path.join(J, 'chunks', f'c{a:06d}.mp4'); done = out + '.done'
    if os.path.exists(done): return
    for attempt in range(3):
        env = dict(os.environ, WORK=J, OUT=os.path.relpath(out, J))
        with open(os.path.join(J, 'chunks', f'c{a:06d}.log'), 'w') as lg:
            subprocess.run(['node', 'pipeline/render.js', '--frames', f'{a}-{b}'], cwd=REPO, env=env, stdout=lg, stderr=subprocess.STDOUT)
        if ok(out, b - a): open(done, 'w').write('ok'); print('done', a, b, time.strftime('%H:%M:%S'), flush=True); return
        print('retry', a, b, flush=True)
    raise SystemExit(f'chunk {a} failed')
t0 = time.time()
with ThreadPoolExecutor(W) as ex: list(ex.map(job, ranges))
lst = os.path.join(J, 'chunks', 'list.txt')
open(lst, 'w').write(''.join(f"file 'c{a:06d}.mp4'\n" for a, _ in ranges))
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', os.path.join(J, 'video.mp4')], check=True)
print('ALL DONE', N, 'frames', round(time.time() - t0), 's', flush=True)
