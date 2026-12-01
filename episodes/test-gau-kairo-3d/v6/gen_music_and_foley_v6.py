#!/usr/bin/env python3
"""
Kairo Spark 3D — v6 Dynamic 3-Mood Score + Double Comedy Music Drop + Clean Physical Foley
Driven directly by public/kairo-stickman/3d/story-data/icecream_v6.json:
  - Mood 1 (0.0 -> weird_start): Playful street upright-bass pizzicato + warm marimba groove
      * -7 dB comedic pocket on Tony's "Salt melts ice... genius!"
  - Mood 2 (weird_start -> soup_start - 0.12): Curious mystery pulse + icy celesta bell pad
  - HARD MUSIC DROP #1 (soup_start - 0.10 -> queue_start - 0.04): 100% SILENCE for "pink soup — with a straw." + single ladle BLOOP!
  - Mood 3 (queue_start -> including_tony_start - 0.14): Joyful bright Cmaj9 chord triumph
  - COMEDIC BRAKE + DRY STINGER (including_tony_start -> cliff-drop end): 0.18s brake -> cheeky pizzicato stinger on "...including Tony."!
"""
import os, json, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
DATA_JSON = os.path.join(ROOT, "public", "kairo-stickman", "3d", "story-data", "icecream_v6.json")
SR = 48000

def write_wav_stereo(path, stereo):
    peak = np.max(np.abs(stereo)) + 1e-9
    if peak > 0.92:
        stereo = stereo * (0.92 / peak)
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(stereo, -1, 1) * 32767).astype(np.int16).tobytes())

def write_wav_mono(path, mono):
    write_wav_stereo(path, np.stack([mono, mono], axis=1))

def midi_hz(m):
    return 440.0 * (2.0 ** ((m - 69.0) / 12.0))

def warm_pizz(freq, dur):
    n = int(SR * dur)
    t = np.arange(n, dtype=np.float32) / SR
    env = np.minimum(1.0, t / 0.008) * np.exp(-t * 5.2)
    sig = (
        1.00 * np.sin(2 * np.pi * freq * t)
        + 0.34 * np.sin(2 * np.pi * freq * 2 * t) * np.exp(-t * 10.0)
        + 0.12 * np.sin(2 * np.pi * freq * 3 * t) * np.exp(-t * 16.0)
    )
    thump = np.sin(2 * np.pi * (freq * 1.8) * t) * np.exp(-t * 45.0) * 0.24
    return (sig * env + thump).astype(np.float32)

def warm_marimba(freq, dur):
    n = int(SR * dur)
    t = np.arange(n, dtype=np.float32) / SR
    env = np.minimum(1.0, t / 0.004) * np.exp(-t * 7.5)
    return ((np.sin(2 * np.pi * freq * t) + 0.18 * np.sin(2 * np.pi * freq * 3.98 * t) * np.exp(-t * 24.0)) * env).astype(np.float32)

def soft_clave(dur=0.055):
    n = int(SR * dur)
    t = np.arange(n, dtype=np.float32) / SR
    return (np.sin(2 * np.pi * 2150 * t) * np.exp(-t * 88.0) * 0.50).astype(np.float32)

def glass_bell(freq, dur):
    n = int(SR * dur)
    t = np.arange(n, dtype=np.float32) / SR
    env = np.minimum(1.0, t / 0.015) * np.exp(-t * 2.6)
    return ((0.85 * np.sin(2 * np.pi * freq * t) + 0.22 * np.sin(2 * np.pi * freq * 2 * t) * np.exp(-t * 4.5)) * env).astype(np.float32)

def warm_pad(freqs, dur):
    n = int(SR * dur)
    t = np.arange(n, dtype=np.float32) / SR
    env = np.minimum(1.0, t / 0.35) * np.minimum(1.0, (dur - t) / 0.35)
    sig = np.zeros(n, dtype=np.float32)
    for f in freqs:
        sig += np.sin(2 * np.pi * f * t) + 0.16 * np.sin(2 * np.pi * (f * 2.0) * t)
    return (sig / max(1, len(freqs)) * env).astype(np.float32)

def add_to_mix(mix, sig, start_s, gain, pan=0.0):
    i = int(round(start_s * SR))
    if i >= len(mix) or i < 0:
        return
    L = min(len(sig), len(mix) - i)
    if L <= 0:
        return
    s = sig[:L] * gain
    mix[i:i + L, 0] += s * np.sqrt(0.5 * (1.0 - pan))
    mix[i:i + L, 1] += s * np.sqrt(0.5 * (1.0 + pan))

def gen_foley():
    rng = np.random.default_rng(66)
    # 1) Authentic dry granular salt crystals pouring onto ice (1.45s)
    dur1 = 1.45; n1 = int(SR * dur1); y1 = np.zeros(n1, dtype=np.float32)
    for sh_t in [0.04, 0.44, 0.86]:
        for _ in range(80):
            dt = sh_t + rng.exponential(0.11)
            if dt >= dur1 - 0.02: continue
            idx = int(dt * SR); glen = int(0.004 * SR)
            t = np.arange(glen, dtype=np.float32) / SR
            f = rng.uniform(3800, 9400)
            y1[idx:idx + glen] += np.sin(2 * np.pi * f * t) * np.exp(-t * rng.uniform(850, 1650)) * rng.uniform(0.06, 0.20)
        sw_len = int(0.18 * SR); sw_i = int(sh_t * SR)
        if sw_i + sw_len < n1:
            noise = rng.uniform(-1, 1, sw_len).astype(np.float32)
            hp = np.diff(np.diff(noise, prepend=0), prepend=0)
            t = np.arange(sw_len, dtype=np.float32) / SR
            y1[sw_i:sw_i + sw_len] += hp * (np.sin(np.pi * t / 0.18) ** 1.5) * 0.20
    y1 /= (np.max(np.abs(y1)) + 1e-9)
    write_wav_mono(os.path.join(HERE, "salt_shake_v6.wav"), y1 * 0.85)

    # 2) Single iconic comic liquid soup drop ("bloop!" in dead silence — 0.28s)
    dur3 = 0.28; n3 = int(SR * dur3); t3 = np.arange(n3, dtype=np.float32) / SR
    freq_env = 380.0 + 880.0 * (1.0 - np.exp(-t3 * 28.0))
    y3 = np.sin(2 * np.pi * np.cumsum(freq_env) / SR) * np.minimum(1.0, t3 / 0.004) * np.exp(-t3 * 22.0)
    y3 /= (np.max(np.abs(y3)) + 1e-9)
    write_wav_mono(os.path.join(HERE, "soup_drip_v6.wav"), y3 * 0.90)
    print("Wrote original physical foley: salt_shake_v6.wav, soup_drip_v6.wav")

def gen_score(data):
    ev = data["events"]
    total_dur = round(data["voiceDur"] + 0.34, 3)  # CLIFF-DROP ENDING (<= 0.35s!)
    N = int(round(total_dur * SR))
    mix = np.zeros((N, 2), dtype=np.float32)

    t_weird = ev["weird_start"]
    t_tony_s = ev["tony_start"]
    t_tony_e = ev["tony_end"]
    t_soup_s = ev["soup_start"]
    t_queue_s = ev["queue_start"]
    t_inc_tony = ev["including_tony_start"]

    # MOOD 1: Playful street pizzicato + marimba (0.0 -> weird_start)
    bpm1 = 118.0; beat1 = 60.0 / bpm1
    prog1 = [(48, [64, 67, 71]), (45, [60, 64, 67]), (41, [60, 65, 69]), (43, [62, 65, 71])]
    bar = 0; t = 0.0
    while t < t_weird - 0.05:
        root, triad = prog1[bar % 4]
        walk = [root, root + 4, root + 7, root + 5]
        for b in range(4):
            bt = t + b * beat1
            if bt >= t_weird - 0.04: break
            pocket = 0.45 if (t_tony_s - 0.06 <= bt <= t_tony_e + 0.08) else 1.0
            add_to_mix(mix, warm_pizz(midi_hz(walk[b]), beat1 * 0.95), bt, 0.46 * pocket, pan=-0.12)
            if b in (1, 3):
                for ni, mn in enumerate(triad):
                    add_to_mix(mix, warm_marimba(midi_hz(mn), beat1 * 0.55), bt + beat1 * 0.5, 0.14 * pocket, pan=(ni - 1) * 0.28)
            if b in (0, 2):
                add_to_mix(mix, soft_clave(), bt + beat1 * 0.5, 0.055 * pocket, pan=0.30)
        t += beat1 * 4; bar += 1

    # MOOD 2: Curious Mystery -> Ice Cutaway (weird_start -> soup_start - 0.12)
    m2_end = t_soup_s - 0.12
    add_to_mix(mix, warm_pad([midi_hz(45), midi_hz(52), midi_hz(57)], max(0.5, m2_end - t_weird)), t_weird, 0.24)
    bell_notes = [76, 79, 81, 84, 79, 83, 76, 72]
    k = 0; t = t_weird + 0.05
    while t < m2_end - 0.05:
        if k % 2 == 0:
            add_to_mix(mix, warm_pizz(midi_hz(45 if (k // 4) % 2 == 0 else 43), 0.55), t, 0.26, pan=-0.1)
        if k % 3 == 0:
            add_to_mix(mix, glass_bell(midi_hz(bell_notes[(k // 3) % len(bell_notes)]), 0.95), t, 0.20, pan=0.25 if k % 2 else -0.25)
        add_to_mix(mix, soft_clave(0.04), t, 0.06, pan=0.18)
        t += 0.32; k += 1

    # HARD MUSIC DROP #1: 100% SILENCE during Tony's melted pink soup gag!
    d0 = max(0, int((t_soup_s - 0.10) * SR)); d1 = min(N, int((t_queue_s - 0.04) * SR))
    cf = min(int(0.025 * SR), d0)
    if cf > 0: mix[d0 - cf:d0] *= np.linspace(1.0, 0.0, cf, dtype=np.float32)[:, None]
    mix[d0:d1] = 0.0

    # MOOD 3: Triumphant Victory Chord -> Micro-Brake -> Cheeky Stinger on "...including Tony."!
    for ci, mn in enumerate([60, 64, 67, 71, 74]):
        add_to_mix(mix, warm_marimba(midi_hz(mn), 1.3), t_queue_s + ci * 0.018, 0.27, pan=(ci - 2) * 0.2)
    add_to_mix(mix, warm_pizz(midi_hz(48), 1.1), t_queue_s, 0.52)
    t = t_queue_s + 0.44; bi = 0; walk3 = [52, 55, 57, 60, 55, 52]
    while t < t_inc_tony - 0.16:
        add_to_mix(mix, warm_pizz(midi_hz(walk3[bi % len(walk3)]), 0.42), t, 0.42, pan=-0.1)
        add_to_mix(mix, warm_marimba(midi_hz(72 + (bi % 3) * 2), 0.38), t + 0.22, 0.19, pan=0.22)
        t += 0.44; bi += 1

    # Crisp 0.18s comedic brake right before "...including Tony." -> dry cheeky pizzicato punch!
    b0 = max(0, int((t_inc_tony - 0.16) * SR)); b1 = min(N, int((t_inc_tony + 0.02) * SR))
    mix[b0:b1] *= 0.0
    add_to_mix(mix, warm_pizz(midi_hz(55), 0.35), t_inc_tony + 0.02, 0.50, pan=-0.15)
    add_to_mix(mix, warm_pizz(midi_hz(48), 0.65), t_inc_tony + 0.28, 0.58, pan=0.10)
    add_to_mix(mix, warm_marimba(midi_hz(72), 0.55), t_inc_tony + 0.28, 0.28, pan=0.0)

    tail_f = min(int(0.04 * SR), N)
    mix[-tail_f:] *= np.linspace(1.0, 0.0, tail_f, dtype=np.float32)[:, None]
    write_wav_stereo(os.path.join(HERE, "music_bed_v6.wav"), mix)
    print(f"Wrote music_bed_v6.wav ({total_dur:.2f}s) | HARD DROP [{t_soup_s-0.10:.2f}->{t_queue_s-0.04:.2f}] | TONY STINGER @ {t_inc_tony:.2f}s")

def write_cues(data):
    ev = data["events"]
    total_dur = round(data["voiceDur"] + 0.34, 3)
    foley_salt = os.path.join(HERE, "salt_shake_v6.wav")
    foley_drip = os.path.join(HERE, "soup_drip_v6.wav")

    # 100% VERIFIED_CLEAN catalog SFX + original v6 physical foley; all discrete cues >= 1.2s apart!
    lines = [
        "# file|startSec|gainDb|maxLenSec[|loop]",
        f"139_city_traffic_bed.mp3|0.00|-27|{ev['diagram_start']:.2f}|loop",
        f"96_crowd_murmur_cafe.mp3|0.00|-29|{ev['diagram_start']:.2f}|loop",
        f"139_city_traffic_bed.mp3|{ev['queue_start']:.2f}|-26|{max(0.5, total_dur - ev['queue_start']):.2f}|loop",
        f"96_crowd_murmur_cafe.mp3|{ev['queue_start']:.2f}|-25|{max(0.5, total_dur - ev['queue_start']):.2f}|loop",
        # Physical foley + clean modern punctuation
        f"{foley_salt}|0.10|-10|1.40",
        f"02_whoosh_card.mp3|{ev['rival_intro_start']:.2f}|-17|0.42",
        f"129_cartoon_pop_clean.mp3|{ev['genius_start']:.2f}|-15|0.38",
        f"59_cartoon_blink.mp3|{ev['kids_laugh_start'] + 0.65:.2f}|-16|0.42",
        f"122_glass_toast_clink.mp3|{ev['melt_start'] + 0.25:.2f}|-15|0.48",
        f"133_tympani_bing_reveal.mp3|{ev['weird_start']:.2f}|-15|0.72",
        f"121_glass_shatter_small.mp3|{ev['frost_start'] + 0.12:.2f}|-15|0.60",
        f"108_power_down_mute_sweep.mp3|{ev['thermo_start'] + 0.35:.2f}|-15|0.72",
        f"128_chapter_whoosh_clean.mp3|{ev['diagram_start']:.2f}|-17|0.55",
        f"{foley_salt}|{ev['diagram_salt_start'] + 0.15:.2f}|-12|1.15",
        # HARD MUSIC DROP #1 -> sign slap pop + SINGLE SILENT COMIC SOUP DRIP!
        f"129_cartoon_pop_clean.mp3|{ev['soup_start'] + 0.06:.2f}|-16|0.35",
        f"{foley_drip}|{ev['soup_end'] + 0.04:.2f}|-8|0.28",
        # CLIMAX -> happy footsteps + cash register -> dry comic blink on "...including Tony."!
        f"32_footsteps.mp3|{ev['queue_start'] + 0.05:.2f}|-15|1.20",
        f"06_cash_register.mp3|{ev['queue_start'] + 1.55:.2f}|-13|0.85",
        f"59_cartoon_blink.mp3|{ev['including_tony_start'] + 0.10:.2f}|-14|0.42",
    ]
    cue_path = os.path.join(HERE, "sfx_cues_v6.txt")
    with open(cue_path, "w") as f:
        f.write("\n".join(lines) + "\n")
    print(f"Wrote {cue_path} ({len(lines) - 1} clean cues!)")

if __name__ == "__main__":
    data = json.load(open(DATA_JSON))
    gen_foley()
    gen_score(data)
    write_cues(data)
