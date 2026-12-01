#!/usr/bin/env python3
"""
Kairo Spark 3D — v5 Dynamic 3-Mood Score + Original Physical Foley + Clean SFX Cues
Enforces KAIRO_3D_PRODUCTION_STANDARD.md Section 6.2 & 6.3:
  - 3 distinct acoustic-styled moods driven directly by icecream_v5.json timestamps:
      1) Playful Street Pizzicato Bass + Warm Marimba + Soft Clave (0.0 -> weird_start)
         with -7 dB comedic pocket during Tony's "Salt melts ice... genius!"
      2) Curious Mystery Pulse + Soft Shimmer Bell Pad (weird_start -> soup_start - 0.12)
      3) HARD MUSIC DROP (100% silence!) across "By noon, his rival was selling soup." + ladle drip!
      4) Triumphant Warm Chord Punch (queue_start -> cliff-drop ending)
  - Synthesizes 3 100%-original physical foley WAVs (zero copyright risk):
      * salt_shake_v5.wav   — authentic dry granular salt crystals hitting ice
      * ice_freeze_v5.wav   — crisp crystalline ice flash-freeze crackle
      * soup_drip_v5.wav    — single iconic comic melted-soup drop ("bloop!")
  - Emits sfx_cues_v5.txt using ONLY VERIFIED_CLEAN catalog SFX + our 3 original foley WAVs
    (ZERO banned Mixkit/2005 slapstick: no laugh tracks, no sad trombone, no falling whistle, no boing!)
"""
import os, json, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
DATA_JSON = os.path.join(ROOT, "public", "kairo-stickman", "3d", "story-data", "icecream_v5.json")
SR = 48000

def write_wav_stereo(path, stereo):
    peak = np.max(np.abs(stereo)) + 1e-9
    if peak > 0.92:
        stereo = stereo * (0.92 / peak)
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((np.clip(stereo, -1, 1) * 32767).astype(np.int16).tobytes())

def write_wav_mono(path, mono):
    stereo = np.stack([mono, mono], axis=1)
    write_wav_stereo(path, stereo)

def midi_hz(m):
    return 440.0 * (2.0 ** ((m - 69.0) / 12.0))

def warm_pizz(freq, dur):
    """Warm upright acoustic bass pluck (soft rounded harmonics, wooden finger thump)."""
    n = int(SR * dur)
    t = np.arange(n, dtype=np.float32) / SR
    env = np.minimum(1.0, t / 0.008) * np.exp(-t * 5.2)
    sig = (
        1.00 * np.sin(2 * np.pi * freq * t)
        + 0.35 * np.sin(2 * np.pi * freq * 2 * t) * np.exp(-t * 10.0)
        + 0.12 * np.sin(2 * np.pi * freq * 3 * t) * np.exp(-t * 16.0)
    )
    # tiny finger pluck transient
    thump = np.sin(2 * np.pi * (freq * 1.8) * t) * np.exp(-t * 45.0) * 0.25
    return (sig * env + thump).astype(np.float32)

def warm_marimba(freq, dur):
    """Soft wooden marimba bar (fundamental + damped 4th harmonic)."""
    n = int(SR * dur)
    t = np.arange(n, dtype=np.float32) / SR
    env = np.minimum(1.0, t / 0.004) * np.exp(-t * 7.5)
    sig = (
        1.00 * np.sin(2 * np.pi * freq * t)
        + 0.18 * np.sin(2 * np.pi * freq * 3.98 * t) * np.exp(-t * 24.0)
    )
    return (sig * env).astype(np.float32)

def soft_clave(dur=0.06):
    n = int(SR * dur)
    t = np.arange(n, dtype=np.float32) / SR
    return (np.sin(2 * np.pi * 2150 * t) * np.exp(-t * 85.0) * 0.55).astype(np.float32)

def glass_bell(freq, dur):
    """Icy celesta/bell tone for the 'weird / colder / physics cutaway' mood."""
    n = int(SR * dur)
    t = np.arange(n, dtype=np.float32) / SR
    env = np.minimum(1.0, t / 0.015) * np.exp(-t * 2.6)
    sig = (
        0.85 * np.sin(2 * np.pi * freq * t)
        + 0.22 * np.sin(2 * np.pi * freq * 2.0 * t) * np.exp(-t * 4.5)
        + 0.08 * np.sin(2 * np.pi * freq * 3.01 * t) * np.exp(-t * 7.0)
    )
    return (sig * env).astype(np.float32)

def warm_pad(freqs, dur):
    n = int(SR * dur)
    t = np.arange(n, dtype=np.float32) / SR
    env = np.minimum(1.0, t / 0.35) * np.minimum(1.0, (dur - t) / 0.35)
    sig = np.zeros(n, dtype=np.float32)
    for f in freqs:
        sig += np.sin(2 * np.pi * f * t) + 0.18 * np.sin(2 * np.pi * (f * 2.0) * t)
    return (sig / max(1, len(freqs)) * env).astype(np.float32)

def add_to_mix(mix, sig, start_s, gain, pan=0.0):
    i = int(round(start_s * SR))
    if i >= len(mix) or i < 0:
        return
    L = min(len(sig), len(mix) - i)
    if L <= 0:
        return
    s = sig[:L] * gain
    gl = np.sqrt(0.5 * (1.0 - pan))
    gr = np.sqrt(0.5 * (1.0 + pan))
    mix[i:i + L, 0] += s * gl
    mix[i:i + L, 1] += s * gr

def gen_foley():
    rng = np.random.default_rng(42)

    # 1) Authentic dry granular salt crystals shaking out of shaker (1.45s)
    dur1 = 1.45
    n1 = int(SR * dur1)
    y1 = np.zeros(n1, dtype=np.float32)
    # Three crisp rhythmic shakes at 0.04s, 0.42s, 0.84s
    for sh_t in [0.04, 0.44, 0.86]:
        # burst of ~70 tiny high-frequency salt crystals pattering onto ice
        for _ in range(75):
            dt = sh_t + rng.exponential(0.11)
            if dt >= dur1 - 0.02:
                continue
            idx = int(dt * SR)
            glen = int(0.004 * SR)
            t = np.arange(glen, dtype=np.float32) / SR
            f = rng.uniform(3600, 9200)
            grain = np.sin(2 * np.pi * f * t) * np.exp(-t * rng.uniform(800, 1600))
            amp = rng.uniform(0.06, 0.20)
            y1[idx:idx + glen] += grain * amp
        # subtle dry shaker swish (band-limited noise)
        sw_len = int(0.18 * SR)
        sw_i = int(sh_t * SR)
        if sw_i + sw_len < n1:
            noise = rng.uniform(-1, 1, sw_len).astype(np.float32)
            # 2nd order diff -> crisp high-pass dry sand/salt swish
            hp = np.diff(np.diff(noise, prepend=0), prepend=0)
            t = np.arange(sw_len, dtype=np.float32) / SR
            env = np.sin(np.pi * t / 0.18) ** 1.5
            y1[sw_i:sw_i + sw_len] += hp * env * 0.22
    y1 /= (np.max(np.abs(y1)) + 1e-9)
    write_wav_mono(os.path.join(HERE, "salt_shake_v5.wav"), y1 * 0.85)

    # 2) Crisp natural crystalline ice flash-freeze crackle (0.95s, organic brittle snaps + airy frost sparkle)
    dur2 = 0.95
    n2 = int(SR * dur2)
    y2 = np.zeros(n2, dtype=np.float32)
    # 7 distinct organic ice fracture snaps (sharp noisy brittle impulse + brief glass resonance)
    for dt, amp, base_f in [(0.04, 0.65, 3100), (0.14, 0.45, 4200), (0.21, 0.80, 2750), (0.33, 0.55, 5100), (0.46, 0.90, 3550), (0.58, 0.40, 4800), (0.70, 0.50, 3900)]:
        idx = int(dt * SR)
        clen = int(0.055 * SR)
        if idx + clen >= n2:
            continue
        t = np.arange(clen, dtype=np.float32) / SR
        # crisp brittle fracture noise click (3ms) + delicate crystal ring
        noise = rng.uniform(-1, 1, clen).astype(np.float32)
        click = np.diff(noise, prepend=0) * np.exp(-t * 420.0) * 0.75
        ring = (np.sin(2 * np.pi * base_f * t) * 0.45 + np.sin(2 * np.pi * base_f * 1.48 * t) * 0.25) * np.exp(-t * 85.0)
        y2[idx:idx + clen] += (click + ring) * amp
    y2 /= (np.max(np.abs(y2)) + 1e-9)
    write_wav_mono(os.path.join(HERE, "ice_freeze_v5.wav"), y2 * 0.85)

    # 3) Single iconic comic liquid soup drop ("bloop!" in silence — 0.28s)
    dur3 = 0.28
    n3 = int(SR * dur3)
    t3 = np.arange(n3, dtype=np.float32) / SR
    # Classic water-drop upward chirp: 380 Hz -> 1240 Hz in 85ms!
    freq_env = 380.0 + 880.0 * (1.0 - np.exp(-t3 * 28.0))
    phase = 2 * np.pi * np.cumsum(freq_env) / SR
    env3 = np.minimum(1.0, t3 / 0.004) * np.exp(-t3 * 22.0)
    y3 = np.sin(phase) * env3
    y3 /= (np.max(np.abs(y3)) + 1e-9)
    write_wav_mono(os.path.join(HERE, "soup_drip_v5.wav"), y3 * 0.90)
    print("Wrote original physical foley: salt_shake_v5.wav, ice_freeze_v5.wav, soup_drip_v5.wav")

def gen_score(data):
    ev = data["events"]
    total_dur = round(data["voiceDur"] + 0.36, 3)  # CLIFF-DROP ENDING (<= 0.40s after last word!)
    N = int(round(total_dur * SR))
    mix = np.zeros((N, 2), dtype=np.float32)

    t_weird = ev["weird_start"]
    t_rival_s = ev["rival_start"]
    t_rival_e = ev["rival_end"]
    t_soup_s = ev["soup_start"]
    t_queue_s = ev["queue_start"]

    # --- MOOD 1: Playful warm street pizzicato groove (0.0 -> t_weird) ---
    bpm1 = 118.0
    beat1 = 60.0 / bpm1
    # Cmaj7 - Am7 - Fmaj7 - G7 (jazzy cartoon walk, NOT generic pop arpeggio)
    prog1 = [
        (48, [64, 67, 71]),  # C
        (45, [60, 64, 67]),  # Am
        (41, [60, 65, 69]),  # F
        (43, [62, 65, 71]),  # G7
    ]
    bar = 0
    t = 0.0
    while t < t_weird - 0.05:
        root, triad = prog1[bar % 4]
        walk = [root, root + 4, root + 7, root + 5]
        for b in range(4):
            bt = t + b * beat1
            if bt >= t_weird - 0.04:
                break
            # Duck slightly (-6 dB) during Tony's quote so his rival voice shines
            pocket = 0.48 if (t_rival_s - 0.06 <= bt <= t_rival_e + 0.08) else 1.0
            add_to_mix(mix, warm_pizz(midi_hz(walk[b]), beat1 * 0.95), bt, 0.46 * pocket, pan=-0.12)
            # Off-beat marimba comping (bouncy comedy groove)
            if b in (1, 3):
                for ni, mn in enumerate(triad):
                    add_to_mix(mix, warm_marimba(midi_hz(mn), beat1 * 0.55), bt + beat1 * 0.5, 0.14 * pocket, pan=(ni - 1) * 0.28)
            if b == 0 or b == 2:
                add_to_mix(mix, soft_clave(), bt + beat1 * 0.5, 0.055 * pocket, pan=0.32)
        t += beat1 * 4
        bar += 1

    # --- MOOD 2: Curious Mystery -> Scientific Ice Cutaway (t_weird -> t_soup_s - 0.12) ---
    m2_end = t_soup_s - 0.12
    # Deep cool A-minor / Dorian pad + crisp subtle clockwork marimba pulse + icy celesta notes
    add_to_mix(mix, warm_pad([midi_hz(45), midi_hz(52), midi_hz(57)], max(0.5, m2_end - t_weird)), t_weird, 0.24, pan=0.0)
    step2 = 0.32
    bell_notes = [76, 79, 81, 84, 79, 83, 76, 72]
    k = 0
    t = t_weird + 0.05
    while t < m2_end - 0.05:
        if k % 2 == 0:
            add_to_mix(mix, warm_pizz(midi_hz(45 if (k // 4) % 2 == 0 else 43), 0.55), t, 0.26, pan=-0.1)
        if k % 3 == 0:
            add_to_mix(mix, glass_bell(midi_hz(bell_notes[(k // 3) % len(bell_notes)]), 0.95), t, 0.20, pan=0.25 if k % 2 else -0.25)
        add_to_mix(mix, soft_clave(0.04), t, 0.08, pan=0.18)
        t += step2
        k += 1

    # --- HARD MUSIC DROP: 100% SILENCE from (t_soup_s - 0.10) to (t_queue_s - 0.04)!! ---
    drop_i0 = max(0, int((t_soup_s - 0.10) * SR))
    drop_i1 = min(N, int((t_queue_s - 0.04) * SR))
    # Ultra-crisp 25ms cut-out into pure silence!
    cut_fade = min(int(0.025 * SR), drop_i0)
    if cut_fade > 0:
        mix[drop_i0 - cut_fade:drop_i0] *= np.linspace(1.0, 0.0, cut_fade, dtype=np.float32)[:, None]
    mix[drop_i0:drop_i1] = 0.0

    # --- MOOD 3: Triumphant Punchline Climax (t_queue_s -> cliff-drop ending) ---
    # Bright joyful Cmaj9 chord punch + snappy upbeat bounce!
    chord_hit = [60, 64, 67, 71, 74]
    for ci, mn in enumerate(chord_hit):
        add_to_mix(mix, warm_marimba(midi_hz(mn), 1.4), t_queue_s + ci * 0.018, 0.26, pan=(ci - 2) * 0.2)
    add_to_mix(mix, warm_pizz(midi_hz(48), 1.2), t_queue_s, 0.52, pan=0.0)
    beat3 = 0.44
    walk3 = [48, 52, 55, 57, 60, 55]
    for bi in range(6):
        bt = t_queue_s + bi * beat3
        if bt >= total_dur - 0.05:
            break
        add_to_mix(mix, warm_pizz(midi_hz(walk3[bi]), 0.45), bt, 0.42, pan=-0.1)
        if bi > 0:
            add_to_mix(mix, warm_marimba(midi_hz(72 + (bi % 3) * 2), 0.40), bt + 0.22, 0.20, pan=0.22)

    # Tiny 40ms tail anti-click fade (NO slow 1.5s fade-out -> cliff-drop punch!)
    tail_f = min(int(0.04 * SR), N)
    mix[-tail_f:] *= np.linspace(1.0, 0.0, tail_f, dtype=np.float32)[:, None]
    write_wav_stereo(os.path.join(HERE, "music_bed_v5.wav"), mix)
    print(f"Wrote music_bed_v5.wav ({total_dur:.2f}s) with HARD MUSIC DROP [{t_soup_s-0.10:.2f}s -> {t_queue_s-0.04:.2f}s]")

def write_cues(data):
    ev = data["events"]
    total_dur = round(data["voiceDur"] + 0.36, 3)
    # Relative paths from public/kairo-stickman/sfx OR absolute paths (supported by updated encoder!)
    foley_salt = os.path.join(HERE, "salt_shake_v5.wav")
    foley_freeze = os.path.join(HERE, "ice_freeze_v5.wav")
    foley_drip = os.path.join(HERE, "soup_drip_v5.wav")

    # Note: Ambience drops during cutaway AND drops sharply during the Hard Music Drop so the soup drip hits in crisp quiet!
    lines = [
        "# file|startSec|gainDb|maxLenSec[|loop]  (100% VERIFIED_CLEAN catalog + original v5 physical foley; ZERO 2005 slapstick!)",
        f"139_city_traffic_bed.mp3|0.00|-27|{ev['diagram_start']:.2f}|loop",
        f"96_crowd_murmur_cafe.mp3|0.00|-29|{ev['diagram_start']:.2f}|loop",
        f"139_city_traffic_bed.mp3|{ev['queue_start']:.2f}|-26|{max(0.5, total_dur - ev['queue_start']):.2f}|loop",
        f"96_crowd_murmur_cafe.mp3|{ev['queue_start']:.2f}|-25|{max(0.5, total_dur - ev['queue_start']):.2f}|loop",
        # --- Crisp Physical Foley + Clean Modern Punctuation (all >= 1.2s apart!) ---
        f"{foley_salt}|0.10|-10|1.40",
        f"59_cartoon_blink.mp3|{ev['laugh_start'] + 0.70:.2f}|-16|0.45",
        f"02_whoosh_card.mp3|{ev['carts_start']:.2f}|-17|0.45",
        f"129_cartoon_pop_clean.mp3|{ev['genius_start']:.2f}|-15|0.40",
        f"122_glass_toast_clink.mp3|{ev['melt_start'] + 0.35:.2f}|-15|0.50",
        f"133_tympani_bing_reveal.mp3|{ev['weird_start']:.2f}|-15|0.75",
        f"121_glass_shatter_small.mp3|{ev['colder_start'] + 0.15:.2f}|-15|0.65",
        f"108_power_down_mute_sweep.mp3|{ev['way_colder_start'] + 0.25:.2f}|-15|0.75",
        f"128_chapter_whoosh_clean.mp3|{ev['diagram_start']:.2f}|-17|0.55",
        f"{foley_salt}|{ev['diagram_salt_start'] + 0.15:.2f}|-12|1.10",
        # HARD MUSIC DROP MOMENT -> crisp cartoon pop when "HOT SOUP $1" sign slaps + SINGLE COMEDIC SOUP DRIP in silence!
        f"129_cartoon_pop_clean.mp3|{ev['soup_start'] + 0.08:.2f}|-16|0.35",
        f"{foley_drip}|{ev['soup_word_end'] + 0.04:.2f}|-8|0.28",
        # TRIUMPHANT CLIMAX -> lively footsteps rushing to Kairo + crisp cash register!
        f"32_footsteps.mp3|{ev['queue_start'] + 0.05:.2f}|-15|1.25",
        f"06_cash_register.mp3|{ev['cart_end'] - 0.65:.2f}|-12|0.95",
    ]
    cue_path = os.path.join(HERE, "sfx_cues_v5.txt")
    with open(cue_path, "w") as f:
        f.write("\n".join(lines) + "\n")
    print(f"Wrote {cue_path} ({len(lines) - 1} cues, 100% clean!)")

if __name__ == "__main__":
    data = json.load(open(DATA_JSON))
    gen_foley()
    gen_score(data)
    write_cues(data)
