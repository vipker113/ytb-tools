#!/usr/bin/env python3
"""Speed up the narration, get word timings (faster-whisper) and a per-frame voice envelope for lip-sync.
Writes voice.wav (here) and public/kairo-stickman/3d/story-data/icecream.json
Run with ytb-tools/.venv-chatterbox/bin/python
"""
import os, json, subprocess, sys
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
TEMPO = float(sys.argv[1]) if len(sys.argv) > 1 else 1.18
src, voice = os.path.join(HERE, 'voice_raw.wav'), os.path.join(HERE, 'voice.wav')
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', src, '-af', f'atempo={TEMPO},loudnorm=I=-16:TP=-1.5:LRA=11', '-ar', '48000', '-ac', '1', voice], check=True)
from faster_whisper import WhisperModel
model = WhisperModel('small.en', device='cpu', compute_type='int8')
segs, _ = model.transcribe(voice, word_timestamps=True, language='en', beam_size=5,
    initial_prompt='He poured salt all over his ice. Salt melts ice, genius! Twenty degrees below freezing.')
words = [{'w': w.word.strip(), 's': round(w.start, 3), 'e': round(w.end, 3)} for s in segs for w in s.words]
# whisper sometimes repeats the last sentence at the very end; keep exactly the script's word count
import re
script = open(os.path.join(HERE, 'gen_voice.py')).read()
n_script = sum(len(c.split()) for c in re.findall(r'\("(.+?)", 0\.\d+\)', script))
words = words[:n_script]
y, sr = sf.read(voice); y = y if y.ndim == 1 else y.mean(1)
hop = sr // 30
rms = [round(float(np.sqrt(np.mean(y[i:i + hop] ** 2))), 4) for i in range(0, len(y), hop)]
peak = max(rms) or 1; rms = [round(r / peak, 3) for r in rms]
dur = len(y) / sr
out = os.path.join(ROOT, 'public', 'kairo-stickman', '3d', 'story-data', 'icecream.json')
json.dump({'words': words, 'rms': rms, 'voiceDur': round(dur, 3), 'tempo': TEMPO}, open(out, 'w'))
print(f'{len(words)} words, {dur:.2f}s, {len(words) / dur * 60:.0f} wpm')
print(' '.join(f"{w['w']}@{w['s']}" for w in words))
