"""Narration + word timings for a story.

Usage: WORK=<job> python3 pipeline/tts.py
Reads  <job>/story.json  (see pipeline/example_story.json)
Writes <job>/voice.wav   narration (studio-polished)
       <job>/timing.json beats [{t0,t1}], captions [{t0,t1,text,hl}], env (mouth level per frame @30 fps), duration
Word timings: every sentence is synthesized on its own; inside a sentence the time is split by
phoneme count (+ pauses at commas), then snapped to quiet spots in the audio. Captions are 1-2 words.
"""
import os, sys, re, json
import numpy as np, soundfile as sf
PIPE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, PIPE)
import voice as V
WORK = os.environ.get('WORK', os.getcwd())
SR, FPS = V.SR, 30
LEAD = 0.06          # silence before the first word
GAP_SENT = 0.10      # pause between sentences
GAP_BEAT = 0.16      # extra pause between beats
TAIL = 0.9           # silence after the last word

story = json.load(open(f'{WORK}/story.json'))
SAYFIX = story.get('sayfix', {})          # display word -> spoken text (e.g. "$50" -> "fifty")
CAPS = story.get('caps', [])              # [spoken phrase, caption text] merges words into one caption
speed = story.get('speed', V.SPEED)
synth, phonemize = V.make(story.get('voice'))


def trim(a, thr=0.012):
    idx = np.where(np.abs(a) > thr)[0]
    if not len(idx):
        return a[:0]
    s, e = max(0, idx[0] - int(0.01 * SR)), min(len(a), idx[-1] + int(0.04 * SR))
    return a[s:e]


def spoken(word):
    core = re.sub(r'^[^\w$]+|[^\w%]+$', '', word)
    return SAYFIX.get(core, SAYFIX.get(word, word))


def weight(word):
    sp = re.sub(r'[^\w\s\'-]', ' ', spoken(word)).strip() or 'x'
    w = len(re.sub(r'\s', '', phonemize(sp))) + 1.5
    if re.search(r'[,;:]$', word): w += 4
    if re.search(r'[—–-]$', word): w += 3
    return w


def snap(a, t, win=0.07):
    """move a boundary to the quietest 10 ms within +-win seconds"""
    hop = int(0.01 * SR); c = int(t * SR); lo, hi = max(0, c - int(win * SR)), min(len(a) - hop, c + int(win * SR))
    if hi <= lo: return t
    best, bt = 9e9, c
    for i in range(lo, hi, hop // 2):
        e = float(np.mean(a[i:i + hop] ** 2))
        if e < best: best, bt = e, i + hop // 2
    return bt / SR


if story.get('format') == 'landscape':   # long videos breathe a bit more between sentences/beats
    GAP_SENT, GAP_BEAT = 0.24, 0.34
OUTRO = [b for b in story['beats'] if b.get('part') == 'outro']
if OUTRO:
    # spoken outro (long videos): hold the end card while the music fades out.
    # silent outro (Shorts, 2026-12-05): no spoken follow line, end card only ~1 s -> ends on the punchline, loops better
    TAIL = 2.2 if OUTRO[-1].get('say', '').strip() else 1.1
pieces, words, beats = [], [], []
t = LEAD
pieces.append(np.zeros(int(LEAD * SR), np.float32))
for bi, beat in enumerate(story['beats']):
    b0 = t
    sents = [s for s in re.split(r'(?<=[.!?])\s+', beat.get('say', '').strip()) if s]
    for si, s in enumerate(sents):
        ws = s.split()
        a = trim(synth(' '.join(spoken(w) for w in ws), speed))
        d = len(a) / SR
        wt = np.array([weight(w) for w in ws], float); cum = np.concatenate([[0], np.cumsum(wt)]) / wt.sum() * d
        bounds = [0.0] + [snap(a, x) for x in cum[1:-1]] + [d]
        for i, w in enumerate(ws):
            words.append(dict(w=w, sp=spoken(w), t0=t + bounds[i], t1=t + bounds[i + 1], beat=bi))
        pieces.append(a); t += d
        g = GAP_SENT + (GAP_BEAT if si == len(sents) - 1 else 0) + float(beat.get('pause', 0)) * (si == len(sents) - 1)
        pieces.append(np.zeros(int(g * SR), np.float32)); t += g
    beats.append(dict(t0=b0, t1=t))
pieces.append(np.zeros(int(TAIL * SR), np.float32)); t += TAIL
beats[-1]['t1'] = t
audio = V.studio(np.concatenate(pieces))
sf.write(f'{WORK}/voice.wav', audio, SR)

# ---- captions: 1-2 words, CAPS phrases merged ----
def norm(s): return re.sub(r'[^\w%$]', '', s.lower())
caps = []
i = 0
while i < len(words):
    hit = None
    for phrase, text in CAPS:
        n = len(phrase.split())
        if [norm(x) for x in phrase.split()] == [norm(w['w']) for w in words[i:i + n]]:
            hit = (n, text); break
    if hit:
        n, text = hit; grp = words[i:i + n]
    else:
        n = 1
        w0 = re.sub(r'[^\w\'$%,.-]', '', words[i]['w'])
        nxt = words[i + 1] if i + 1 < len(words) else None
        short = len(norm(words[i]['w'])) <= 3 and not re.search(r'[,.!?;:]$', words[i]['w'])
        cap_next = any([norm(x) for x in ph.split()] == [norm(w['w']) for w in words[i + 1:i + 1 + len(ph.split())]] for ph, _ in CAPS)
        if nxt and nxt['beat'] == words[i]['beat'] and short and len(norm(nxt['w'])) <= 8 and not cap_next:
            n = 2
        grp = words[i:i + n]
        text = ' '.join(re.sub(r'^[\"“”‘’\'(]+|[\"“”‘’\')]+$', '', re.sub(r'[,.;:!?]+[\"”’]?$', '', g['w'])) for g in grp)
        if grp[-1]['w'].rstrip('"”’').endswith('?'): text += '?'
        if grp[-1]['w'].rstrip('"”’').endswith('!'): text += '!'
    caps.append(dict(t0=round(grp[0]['t0'], 3), t1=round(grp[-1]['t1'], 3), text=text.upper(), beat=grp[0]['beat']))
    i += n
hl = [norm(x) for x in story.get('highlight', [])]
for j, c in enumerate(caps):
    c['hl'] = any(h and h in norm(c['text']) for h in hl) or bool(re.search(r'\d', c['text']))
    c['t1'] = round(max(c['t1'], caps[j + 1]['t0'] if j + 1 < len(caps) and caps[j + 1]['beat'] == c['beat'] else c['t1'] + 0.25), 3)

# ---- mouth envelope per video frame ----
hop = SR // FPS; nf = int(np.ceil(len(audio) / hop))
env = [float(np.sqrt(np.mean(audio[f * hop:(f + 1) * hop] ** 2))) if f * hop < len(audio) else 0 for f in range(nf)]
m = max(env) or 1
env = [round(min(1, (e / m) * 1.8), 3) for e in env]
json.dump(dict(duration=round(len(audio) / SR, 3), beats=beats, captions=caps, env=env,
               words=[dict(w=w['w'], t0=round(w['t0'], 3), t1=round(w['t1'], 3)) for w in words]),
          open(f'{WORK}/timing.json', 'w'))
print(f'voice {len(audio)/SR:.1f}s, {len(words)} words, {len(caps)} captions')
