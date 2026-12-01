"""Kokoro TTS (setup as in Xamxis/deep-record-upload): synth(text, speed) -> float32 mono @ 24 kHz.

Channel voice settings (change here only):
  VOICE  : energetic male narrator, a Kokoro voice or blend 'name:w+name:w'
  SPEED  : default narration speed
  STUDIO : broadcast polish (EQ + compressor) on the finished voice track
"""
import numpy as np, subprocess, tempfile, os, soundfile as sf
SR = 24000
VOICE = 'am_puck:0.55+am_fenrir:0.45'
SPEED = 0.95
STUDIO = True
STUDIO_FILTER = ('highpass=f=70,equalizer=f=180:t=q:w=1:g=3,equalizer=f=3500:t=q:w=1.5:g=3,'
                 'acompressor=threshold=-20dB:ratio=3:attack=5:release=80:makeup=2')
MODEL = '/home/claude/tts/kokoro-v1.0.onnx'
VOICES = '/home/claude/tts/voices-v1.0.bin'


def studio(a):
    if not STUDIO:
        return a
    with tempfile.TemporaryDirectory() as d:
        i, o = os.path.join(d, 'i.wav'), os.path.join(d, 'o.wav')
        sf.write(i, a, SR)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', i, '-af', STUDIO_FILTER, '-ar', str(SR), o], check=True)
        b, _ = sf.read(o, dtype='float32')
    b = b[:len(a)] if len(b) >= len(a) else np.pad(b, (0, len(a) - len(b)))
    return b.astype(np.float32)


def make(voice=None):
    """Returns (synth, phonemize)."""
    from kokoro_onnx import Kokoro
    k = Kokoro(MODEL, VOICES)
    name = voice or VOICE
    if '+' in name or ':' in name:
        style = sum(float(w) * k.get_voice_style(n) for n, w in (p.split(':') for p in name.split('+')))
        first = name.split(':')[0]
    else:
        style, first = name, name
    lang = 'en-gb' if first.startswith('b') else 'en-us'
    def synth(text, speed=SPEED):
        a, _ = k.create(text, voice=style, speed=speed, lang=lang)
        return a.astype(np.float32)
    def phonemize(text):
        return k.tokenizer.phonemize(text, lang)
    return synth, phonemize
