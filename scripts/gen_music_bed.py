#!/usr/bin/env python3
"""Procedurally synthesize an original, royalty-free light comedy music bed (plucked arps + bass + shaker).
Usage: python3 scripts/gen_music_bed.py <out.wav> [seconds] [bpm]
Everything is generated from scratch (no samples), so there is no licensing concern.
"""
import sys, wave
import numpy as np

SR = 48000
out = sys.argv[1]
dur = float(sys.argv[2]) if len(sys.argv) > 2 else 34.0
bpm = float(sys.argv[3]) if len(sys.argv) > 3 else 112.0
beat = 60.0 / bpm
rng = np.random.default_rng(7)
N = int(SR * dur)
mix = np.zeros((N, 2), np.float32)

def midi_hz(m): return 440.0 * 2 ** ((m - 69) / 12)

def pluck(freq, length, bright=0.5):
    # Karplus-Strong plucked string
    n = int(SR * length); p = max(2, int(SR / freq))
    buf = rng.uniform(-1, 1, p).astype(np.float32)
    out = np.zeros(n, np.float32); decay = 0.996
    for i in range(n):
        out[i] = buf[i % p]
        j = (i + 1) % p
        buf[i % p] = decay * (bright * buf[i % p] + (1 - bright) * buf[j]) if True else 0
    env = np.minimum(1, np.arange(n) / (0.003 * SR))
    return out * env

def bass(freq, length):
    n = int(SR * length); t = np.arange(n) / SR
    env = np.exp(-t * 3.2) * np.minimum(1, t / 0.01)
    return (np.sin(2 * np.pi * freq * t) + 0.25 * np.sin(4 * np.pi * freq * t)) * env

def shaker(length=0.09):
    n = int(SR * length); x = rng.uniform(-1, 1, n).astype(np.float32)
    x = np.diff(np.concatenate([[0], x]))  # crude high-pass
    return x * np.exp(-np.arange(n) / (0.025 * SR))

def kick():
    n = int(SR * 0.25); t = np.arange(n) / SR
    f = 55 + 70 * np.exp(-t * 30)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 14)

def add(sig, start_s, gain, pan=0.0):
    i = int(start_s * SR)
    if i >= N: return
    sig = sig[: N - i] * gain
    mix[i:i + len(sig), 0] += sig * (1 - pan) * 0.5 ** 0.5 * 1.2
    mix[i:i + len(sig), 1] += sig * (1 + pan) * 0.5 ** 0.5 * 1.2

# C - G - Am - F, one chord per bar (4 beats)
chords = [(60, [60, 64, 67, 72]), (55, [59, 62, 67, 71]), (57, [60, 64, 69, 72]), (53, [60, 65, 69, 72])]
arp_pat = [0, 2, 1, 3, 2, 1, 3, 2]  # 8th notes
melody = [76, None, 74, 72, None, 74, 76, None, 79, None, 77, 76, None, 74, 72, None]
bar = 0; t = 0.0
cache = {}
while t < dur:
    root, notes = chords[bar % 4]
    add(bass(midi_hz(root - 12), beat * 1.8), t, 0.38)
    add(bass(midi_hz(root - 12), beat * 1.8), t + beat * 2, 0.30)
    for k, idx in enumerate(arp_pat):
        m = notes[idx]
        key = (m, 'a')
        if key not in cache: cache[key] = pluck(midi_hz(m), beat * 1.2, 0.55)
        add(cache[key], t + k * beat / 2, 0.16 if k % 2 == 0 else 0.11, pan=-0.35 if k % 2 else 0.35)
    for b in range(4):
        add(kick(), t + b * beat, 0.30 if b % 2 == 0 else 0.0)
        for s in (0, 0.5):
            add(shaker(), t + (b + s) * beat, 0.05 if s else 0.035, pan=0.5)
    if bar % 2 == 1:  # light ukulele-ish melody every other bar
        for k, m in enumerate(melody[(bar // 2 % 2) * 8:(bar // 2 % 2) * 8 + 8]):
            if m is None: continue
            key = (m, 'm')
            if key not in cache: cache[key] = pluck(midi_hz(m), beat * 0.9, 0.35)
            add(cache[key], t + k * beat / 2, 0.15, pan=0.1)
    t += beat * 4; bar += 1

# fades, normalize
fade = int(1.5 * SR); mix[-fade:] *= np.linspace(1, 0, fade)[:, None]
mix[: int(0.05 * SR)] *= np.linspace(0, 1, int(0.05 * SR))[:, None]
mix /= np.max(np.abs(mix)) + 1e-9; mix *= 0.8
with wave.open(out, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix * 32767).astype(np.int16).tobytes())
print('wrote', out, f'{dur:.1f}s @ {bpm} bpm')
