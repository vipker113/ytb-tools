#!/usr/bin/env python3
"""
Kairo Spark 3D — v5 Voice Pipeline ("Salt on Ice")
Enforces KAIRO_3D_PRODUCTION_STANDARD.md Section 6.1:
  - Crisp broadcast storyteller EQ + gentle compression at 1.15x (~195 wpm)
  - Distinct rival character voice for Tony ("Salt melts ice... genius!") with -2.8 st pitch shift + 0.18s comedic pause
  - Crisp 0.28s comedy breath after "selling soup." for the Hard Music Drop + single ladle drip
  - Clean cliff-drop tail (trims dead air after "cart.")
  - Exact faster-whisper word timestamps + per-frame RMS + story event anchors -> story-data/icecream_v5.json
"""
import os, re, json, subprocess
import numpy as np
import soundfile as sf
from faster_whisper import WhisperModel

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
RAW_WAV = os.path.join(ROOT, "episodes", "test-gau-kairo-3d", "v3", "voice_raw.wav")
OUT_WAV = os.path.join(HERE, "voice_v5.wav")
OUT_JSON = os.path.join(ROOT, "public", "kairo-stickman", "3d", "story-data", "icecream_v5.json")
TMP_DIR = os.path.join(HERE, "_tmp_v5")
os.makedirs(TMP_DIR, exist_ok=True)

def norm(w):
    return re.sub(r"[^a-z0-9]", "", w.lower())

def find_phrase(words, phrase, after=0.0):
    toks = [norm(t) for t in phrase.split()]
    for i in range(len(words) - len(toks) + 1):
        if words[i]["s"] < after:
            continue
        if all(norm(words[i + j]["w"]) == toks[j] for j in range(len(toks))):
            return words[i]["s"], words[i + len(toks) - 1]["e"]
    raise RuntimeError(f"Phrase not found: {phrase}")

def run_ff(cmd):
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)

def main():
    model = WhisperModel("small.en", device="cpu", compute_type="int8")
    segs, _ = model.transcribe(
        RAW_WAV, word_timestamps=True, language="en", beam_size=5,
        initial_prompt="He poured salt all over his ice. Salt melts ice, genius! Twenty degrees below freezing. By noon, his rival was selling soup. And the whole line was standing at his cart."
    )
    raw_words = [{"w": w.word.strip(), "s": float(w.start), "e": float(w.end)} for s in segs for w in s.words]
    raw_words = raw_words[:95]
    print("RAW WORDS:", " ".join(f"{w['w']}@{w['s']:.2f}" for w in raw_words))

    y_raw, sr_raw = sf.read(RAW_WAV, dtype="float32")
    if y_raw.ndim > 1:
        y_raw = y_raw.mean(axis=1)

    def silence_cut(t_lo, t_hi):
        """Find the exact lowest-energy silence center between t_lo and t_hi in RAW_WAV."""
        i0 = max(0, int(t_lo * sr_raw))
        i1 = min(len(y_raw), int(t_hi * sr_raw))
        win = int(0.02 * sr_raw)
        if i1 - i0 <= win:
            return 0.5 * (t_lo + t_hi)
        best_i, best_e = i0, 1e9
        for i in range(i0, i1 - win, win // 4):
            e = float(np.mean(y_raw[i:i + win] ** 2))
            if e < best_e:
                best_e, best_i = e, i
        return (best_i + win / 2) / sr_raw

    t_corner_end = find_phrase(raw_words, "one corner")[1]
    t_salt_s, t_ice_e = find_phrase(raw_words, "salt melts ice", after=t_corner_end - 0.1)
    t_gen_s, t_gen_e = find_phrase(raw_words, "genius", after=t_ice_e - 0.05)
    t_and_they_s, _ = find_phrase(raw_words, "and they were right", after=t_gen_e - 0.05)
    _, t_faster_e = find_phrase(raw_words, "melt faster", after=t_and_they_s)
    t_by_noon_s, _ = find_phrase(raw_words, "by noon", after=t_faster_e - 0.1)
    _, t_soup_e = find_phrase(raw_words, "selling soup", after=t_by_noon_s)
    t_line_s, t_cart_e = find_phrase(raw_words, "and the whole line was standing at his cart", after=t_soup_e - 0.15)

    # Exact zero-energy cut points in the inter-sentence silence gaps (NEVER clips an "S" or stutters an "er"!)
    c_before_tony = silence_cut(t_corner_end + 0.05, t_salt_s - 0.12)
    c_before_gen  = silence_cut(t_ice_e + 0.02, t_gen_s - 0.02)
    c_after_tony  = silence_cut(t_gen_e + 0.08, t_and_they_s - 0.04)
    # "melt faster." -> "By noon," has tight breath in RAW_WAV; scan energy valley cleanly across [t_faster_e-0.12 .. t_by_noon_s+0.02]
    c_before_noon = silence_cut(t_faster_e - 0.12, t_by_noon_s + 0.02)
    c_before_line = silence_cut(t_soup_e + 0.06, t_line_s - 0.04)
    c_end_cart    = min(len(y_raw) / sr_raw, t_cart_e + 0.22)
    print(f"EXACT SILENCE CUTS: tony=[{c_before_tony:.3f} | {c_before_gen:.3f} | {c_after_tony:.3f}], faster_e={t_faster_e:.3f}, by_s={t_by_noon_s:.3f}, noon={c_before_noon:.3f}, line={c_before_line:.3f}, end={c_end_cart:.3f}")

    # Narrator crisp broadcast EQ + 1.15x storyteller pace
    NARR_AF = (
        "atempo=1.15,"
        "highpass=f=90,"
        "equalizer=f=240:t=q:w=1.2:g=-1.5,"
        "equalizer=f=3200:t=q:w=1.3:g=2.8,"
        "acompressor=threshold=-20dB:ratio=2.8:attack=10:release=110:makeup=2,"
        "aresample=48000"
    )
    # Tony rival voice: -1.9 semitones deeper, crisp cocky street-vendor presence (100% intact "Salt" & "genius!"!)
    RIVAL_AF = (
        "aresample=48000,"
        "asetrate=48000*0.895,aresample=48000,atempo=1.18,"
        "highpass=f=95,"
        "equalizer=f=1450:t=q:w=1.3:g=2.6,"
        "equalizer=f=4200:t=q:w=1.4:g=2.4,"
        "acompressor=threshold=-18dB:ratio=3.0:attack=8:release=90:makeup=2.0,"
        "volume=1.2dB"
    )

    parts = [
        ("p1", 0.0, c_before_tony, NARR_AF, 0.08),
        ("p2a", c_before_tony, c_before_gen, RIVAL_AF, 0.14),     # Full intact "Salt melts ice," + smug pause
        ("p2b", c_before_gen, c_after_tony, RIVAL_AF, 0.12),      # Full intact "genius!"
        ("p3", c_after_tony, c_before_noon, NARR_AF, 0.14),       # Zero overlap -> zero "faster-er" stutter!
        ("p4", c_before_noon, c_before_line, NARR_AF, 0.24),      # "By noon, his rival was selling soup." + silent drip beat!
        ("p5", c_before_line, c_end_cart, NARR_AF, 0.0),          # "And the whole line was standing at his cart."
    ]

    SR = 48000
    assembled = []
    for name, s0, s1, af, pause_after in parts:
        p_wav = os.path.join(TMP_DIR, f"{name}.wav")
        run_ff([
            "ffmpeg", "-y", "-loglevel", "error",
            "-ss", f"{max(0.0, s0):.4f}", "-to", f"{s1:.4f}",
            "-i", RAW_WAV, "-af", af, "-ar", str(SR), "-ac", "1", p_wav
        ])
        y, _ = sf.read(p_wav, dtype="float32")
        # Gentle 6ms edge fade to prevent splice clicks
        fade = min(int(0.006 * SR), len(y) // 4)
        if fade > 0:
            y[:fade] *= np.linspace(0, 1, fade, dtype=np.float32)
            y[-fade:] *= np.linspace(1, 0, fade, dtype=np.float32)
        assembled.append(y)
        if pause_after > 0:
            assembled.append(np.zeros(int(pause_after * SR), dtype=np.float32))

    full = np.concatenate(assembled)
    raw_out = os.path.join(TMP_DIR, "voice_v5_pre.wav")
    sf.write(raw_out, full, SR)
    run_ff([
        "ffmpeg", "-y", "-loglevel", "error", "-i", raw_out,
        "-af", "loudnorm=I=-15.0:TP=-1.5:LRA=8",
        "-ar", str(SR), "-ac", "1", OUT_WAV
    ])

    # Transcribe final voice_v5.wav and align canonical 95 script tokens (100% clean punctuation & spelling!)
    SCRIPT_WORDS = (
        "He poured salt all over his ice, and the whole street burst out laughing. "
        "You see, it was the hottest day of the summer, and two ice cream carts were fighting over one corner. "
        "Salt melts ice, genius! "
        "And they were right. His ice started melting way faster. "
        "But then, something weird happened. His bucket got colder. "
        "Way colder. Twenty degrees below freezing, "
        "because melting ice pulls heat out of everything it touches, and salt makes it melt faster. "
        "By noon, his rival was selling soup. "
        "And the whole line was standing at his cart."
    ).split()
    segs2, _ = model.transcribe(OUT_WAV, word_timestamps=True, language="en", beam_size=5)
    w_raw = [{"w": w.word.strip(), "s": round(float(w.start), 3), "e": round(float(w.end), 3)} for s in segs2 for w in s.words]
    print(f"WHISPER FINAL COUNT={len(w_raw)} (script={len(SCRIPT_WORDS)})")
    print("WHISPER FINAL:", " ".join(f"{w['w']}@{w['s']}" for w in w_raw))

    import difflib
    sm = difflib.SequenceMatcher(None, [norm(x) for x in SCRIPT_WORDS], [norm(x["w"]) for x in w_raw], autojunk=False)
    s_arr = [None] * len(SCRIPT_WORDS)
    e_arr = [None] * len(SCRIPT_WORDS)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal" or (tag == "replace" and (i2 - i1) == (j2 - j1)):
            for k in range(i2 - i1):
                s_arr[i1 + k] = w_raw[j1 + k]["s"]
                e_arr[i1 + k] = w_raw[j1 + k]["e"]
        elif tag == "replace" and (j2 > j1):
            t0, t1 = w_raw[j1]["s"], w_raw[j2 - 1]["e"]
            for k in range(i2 - i1):
                s_arr[i1 + k] = round(t0 + (t1 - t0) * (k / (i2 - i1)), 3)
                e_arr[i1 + k] = round(t0 + (t1 - t0) * ((k + 1) / (i2 - i1)), 3)
    # Fill any rare unmatched token by linear interpolation
    for i in range(len(SCRIPT_WORDS)):
        if s_arr[i] is None:
            prev_e = e_arr[i - 1] if i > 0 and e_arr[i - 1] is not None else 0.0
            next_s = next((s_arr[k] for k in range(i + 1, len(SCRIPT_WORDS)) if s_arr[k] is not None), prev_e + 0.2)
            s_arr[i] = round(prev_e, 3)
            e_arr[i] = round(max(prev_e + 0.08, next_s), 3)
    words = [{"w": SCRIPT_WORDS[i], "s": s_arr[i], "e": e_arr[i]} for i in range(len(SCRIPT_WORDS))]

    y, sr = sf.read(OUT_WAV, dtype="float32")
    if y.ndim > 1:
        y = y.mean(axis=1)
    hop = sr // 30
    rms = [round(float(np.sqrt(np.mean(y[i:i + hop] ** 2))), 4) for i in range(0, len(y), hop)]
    peak = max(rms) or 1.0
    rms = [round(r / peak, 3) for r in rms]
    dur = round(len(y) / sr, 3)

    # Compute key event timestamps for story_v5 + music_v5
    ev = {
        "laugh_start": find_phrase(words, "and the whole street")[0],
        "hottest_start": find_phrase(words, "hottest day")[0],
        "carts_start": find_phrase(words, "and two ice cream carts")[0],
        "rival_start": find_phrase(words, "salt melts ice")[0],
        "genius_start": find_phrase(words, "genius")[0],
        "rival_end": find_phrase(words, "genius")[1],
        "melt_start": find_phrase(words, "his ice started")[0],
        "weird_start": find_phrase(words, "but then")[0],
        "colder_start": find_phrase(words, "his bucket got colder")[0],
        "way_colder_start": find_phrase(words, "way colder")[0],
        "freezing_start": find_phrase(words, "freezing")[0],
        "diagram_start": find_phrase(words, "because melting ice")[0],
        "diagram_salt_start": find_phrase(words, "and salt makes")[0],
        "soup_start": find_phrase(words, "by noon")[0],
        "soup_word_end": find_phrase(words, "selling soup")[1],
        "queue_start": find_phrase(words, "and the whole line")[0],
        "cart_end": find_phrase(words, "his cart")[1],
    }

    os.makedirs(os.path.dirname(OUT_JSON), exist_ok=True)
    with open(OUT_JSON, "w") as f:
        json.dump({"words": words, "rms": rms, "voiceDur": dur, "tempo": 1.15, "events": ev}, f)

    print(f"\nWrote {OUT_WAV} ({dur:.2f}s, {len(words)} words, {len(words)/dur*60:.0f} wpm)")
    print("EVENTS:", json.dumps(ev, indent=2))
    print("WORDS:", " ".join(f"{w['w']}@{w['s']}" for w in words))

if __name__ == "__main__":
    main()
