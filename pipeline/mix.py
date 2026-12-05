"""Music bed + sound effects + voice -> <job>/final.mp4 (H.264 + AAC, -14 LUFS).
Usage: WORK=<job> python3 pipeline/mix.py
Everything is synthesized here (no third-party audio): a bouncy pluck/bass loop and simple cartoon SFX
(whoosh on every cut, pop for cards, a "boing" when someone laughs, a sad trombone-ish "wah" on the payoff).
"""
import os, json, subprocess, numpy as np, soundfile as sf
WORK = os.environ.get('WORK', os.getcwd()); SR = 24000
story = json.load(open(f'{WORK}/story.json')); tm = json.load(open(f'{WORK}/timing.json'))
voice, _ = sf.read(f'{WORK}/voice.wav', dtype='float32'); N = len(voice); dur = N / SR
rng = np.random.default_rng(7)
def hz(n): return 440 * 2 ** ((n - 69) / 12)
def tone(f, d, kind='pluck', vol=1.0):
    t = np.arange(int(d * SR)) / SR
    if kind == 'pluck': s = (np.sin(2*np.pi*f*t) + .35*np.sin(4*np.pi*f*t) + .12*np.sin(6*np.pi*f*t)) * np.exp(-t*9)
    elif kind == 'bass': s = np.tanh(2*np.sin(2*np.pi*f*t)) * np.exp(-t*4)
    else: s = np.sin(2*np.pi*f*t)
    a = np.minimum(1, t / .004); return (s * a * vol).astype(np.float32)
def put(buf, x, at):
    i = int(at * SR); 
    if i >= len(buf): return
    x = x[:len(buf) - i]; buf[i:i + len(x)] += x
# ---- music: 112 bpm, I-vi-IV-V in C major, pluck arps + bass + light hats
music = np.zeros(N, np.float32); bpm = 112; beat = 60 / bpm
prog = [[60, 64, 67], [57, 60, 64], [53, 57, 60], [55, 59, 62]]
pattern = [0, 2, 1, 2, 0, 2, 1, 2]
nbar = int(dur / (4 * beat)) + 1
for b in range(nbar):
    ch = prog[b % 4]; t0 = b * 4 * beat
    for i, p in enumerate(pattern):
        put(music, tone(hz(ch[p] + 12), .35, 'pluck', .22), t0 + i * beat / 2)
    for i in (0, 2, 2.75 if b % 2 else 3):
        put(music, tone(hz(ch[0] - 24), .5, 'bass', .32), t0 + i * beat)
    for i in range(8):
        n = rng.standard_normal(int(.04 * SR)).astype(np.float32) * np.exp(-np.arange(int(.04 * SR)) / SR * 90)
        n = np.diff(n, prepend=0) * (.10 if i % 2 else .05); put(music, n, t0 + i * beat / 2)
    put(music, (rng.standard_normal(int(.12*SR)) * np.exp(-np.arange(int(.12*SR))/SR*35) * .08).astype(np.float32), t0 + beat * 1)
    put(music, (rng.standard_normal(int(.12*SR)) * np.exp(-np.arange(int(.12*SR))/SR*35) * .08).astype(np.float32), t0 + beat * 3)
music /= max(1e-6, np.abs(music).max()); music *= .16
OUTROS = [b for b in story['beats'] if b.get('part') == 'outro']
OUTRO = bool(OUTROS)
SILENT_OUT = OUTRO and not OUTROS[-1].get('say', '').strip()   # Shorts: end card ~1 s, no spoken follow line
fade = int((1.5 if SILENT_OUT else 2.6 if OUTRO else 1.2) * SR); music[-fade:] *= np.linspace(1, 0, fade) ** 1.5   # soft ending
# duck under the voice
envv = np.convolve(np.abs(voice), np.ones(2400) / 2400, mode='same'); duck = 1 - .45 * np.clip(envv / (envv.max() * .25), 0, 1)
music *= duck.astype(np.float32)
# ---- sfx
sfx = np.zeros(N, np.float32)
def whoosh(d=.32):
    n = rng.standard_normal(int(d * SR)).astype(np.float32); t = np.arange(len(n)) / SR
    k = int(SR * .002); lp = np.convolve(n, np.ones(k) / k, mode='same')
    return (lp * np.sin(np.pi * t / d) ** 2 * .5).astype(np.float32)
def pop():
    t = np.arange(int(.12 * SR)) / SR; f = 900 - 3000 * t
    return (np.sin(2*np.pi*np.cumsum(f)/SR) * np.exp(-t*30) * .35).astype(np.float32)
def boing():
    t = np.arange(int(.5 * SR)) / SR; f = 220 + 160 * np.sin(2*np.pi*9*t) * np.exp(-t*4)
    return (np.sin(2*np.pi*np.cumsum(f)/SR) * np.exp(-t*5) * .3).astype(np.float32)
def wah():
    out = []
    for n, d in [(58, .35), (57, .35), (56, .35), (55, .9)]:
        t = np.arange(int(d * SR)) / SR; f = hz(n) * (1 + .012*np.sin(2*np.pi*5*t) * (d > .5))
        s = np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)) * .5 + np.sin(2*np.pi*np.cumsum(f)/SR)
        s = np.convolve(s, np.ones(18)/18, mode='same') * np.minimum(1, t/.03) * np.minimum(1, (d - t)/.08)
        out.append(s.astype(np.float32))
    return np.concatenate(out) * .16
def wordt(bi, needle):
    b = tm['beats'][bi]
    if isinstance(needle, (int, float)): return b['t0'] + (b['t1'] - b['t0']) * needle
    for w in tm['words']:
        if b['t0'] - .01 <= w['t0'] < b['t1'] and ''.join(ch for ch in w['w'].lower() if ch.isalnum() or ch in '$%').startswith(needle.lower()):
            return w['t0']
    return b['t0']
for bi, b in enumerate(story['beats']):
    if bi: put(sfx, whoosh(), tm['beats'][bi]['t0'] - .16)
    if b.get('card'): put(sfx, pop(), wordt(bi, b['card'].get('at', 0)) + .05)
    for c in b.get('cast', []):
        th = c.get('then', [])
        for i in range(0, len(th), 2):
            if th[i] == 'laugh': put(sfx, boing(), wordt(bi, th[i + 1]))
    if b.get('part') == 'payoff': put(sfx, wah(), tm['beats'][bi]['t1'] - 2.4)
    if b.get('part') == 'outro':   # little rising chime under the end card
        for i, n in enumerate([72, 76, 79, 84]): put(sfx, tone(hz(n), .5, 'pluck', .22), tm['beats'][bi]['t0'] + .15 + i * .09)
mix = voice + music + sfx
sf.write(f'{WORK}/mix.wav', mix / max(1, np.abs(mix).max() * 1.05), SR)
LONG = json.load(open(f'{WORK}/story.json')).get('format') == 'landscape'
# long videos are re-encoded so the file stays well below GitHub's 100 MB limit (raw URL hand-off)
VCODEC = ['-c:v', 'libx264', '-preset', 'medium', '-crf', '23', '-maxrate', '1000k', '-bufsize', '2000k', '-pix_fmt', 'yuv420p'] if LONG else ['-c:v', 'copy']
if not LONG and story.get('style') == 'cine':   # detailed 3D frames: cap the bitrate so a Short stays well under 100 MB
    VCODEC = ['-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-maxrate', '8000k', '-bufsize', '16000k', '-pix_fmt', 'yuv420p']
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{WORK}/video.mp4', '-i', f'{WORK}/mix.wav',
                '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', *VCODEC, '-c:a', 'aac', '-b:a', '160k' if LONG else '192k', '-ar', '48000',
                '-shortest', '-movflags', '+faststart', f'{WORK}/final.mp4'], check=True)
print('final', f'{WORK}/final.mp4', f'{dur:.1f}s')
