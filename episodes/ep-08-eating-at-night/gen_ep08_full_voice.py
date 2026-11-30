#!/usr/bin/env python3
"""
Generate Episode #8 ("Does Eating at Night Really Cause Weight Gain?") FULL Voiceover (~6.3 min)
- Reuses exact user-approved Act I v2 audio (ep08_preview20s_v2_raw.wav = 28.43s, slower calmer hook + natural pauses!)
- Synthesizes Acts II-VII (Chunks 6..45) in fresh MPS subprocess batches (--batch-size 4)
- Locked Natural Sentence Breathing Room: 0.34s internal sentence pauses, 0.36s-0.44s between chunks,
  trigger_sec=0.38 / target_sec=0.26 silence compression
- Automatic -14.0 LUFS loudnorm + faster-whisper exact word alignment
"""
import os, sys, gc, json, time, re, subprocess, argparse
import numpy as np
import soundfile as sf
import torch

sys.path.insert(0, "/Applications/code/science-knowledge/ytb-tools/scripts")
import kairo_chatterbox_tts as kc

EP_DIR = "/Applications/code/science-knowledge/ytb-tools/episodes/ep-08-eating-at-night"
AUD_DIR = os.path.join(EP_DIR, "audio")
os.makedirs(AUD_DIR, exist_ok=True)

# Acts II-VII chunks (Act I = sid 1 comes verbatim from approved ep08_preview20s_v2_raw.wav!)
# (sid, text, exaggeration, pause_after_sec)
CHUNKS = [
    # --- ACT II: Why Your Body Doesn't Shut Off at 8 PM ---
    (6,  "Start with simple physics.", 0.52, 0.38),
    (7,  "Your body does not have a magical trapdoor that slams shut at eight o'clock and dumps every late-night bite straight into body fat.", 0.54, 0.38),
    (8,  "Even when you're fast asleep, your heart is still pumping, your lungs are still drawing breath, your brain is busy sorting memories, and trillions of cells are repairing tissue.", 0.54, 0.36),
    (9,  "Sleeping burns roughly forty to sixty calories every single hour—just to keep the lights on.", 0.54, 0.38),
    (10, "And your stomach doesn't clock out either. If you eat a bowl of rice at ten P.M., your digestive tract still breaks it down, absorbs the nutrients, and feeds your cells the exact same energy it would have at noon.", 0.54, 0.38),
    (11, "In strict controlled trials where people eat the exact same total daily calories—just shifted earlier or later—weight loss looks remarkably similar on the scale.", 0.54, 0.38),
    (12, "So if midnight calories aren't secretly worth double, why do late-night eaters consistently gain more weight in real life?", 0.56, 0.44),

    # --- ACT III: The 2022 Harvard Clock Experiment ---
    (13, "In 2022, researchers at Harvard and Brigham and Women's Hospital put that exact question under a microscope.", 0.54, 0.36),
    (14, "They brought volunteers into a tightly controlled sleep lab—same rooms, same light, same exercise, and the exact same meals down to the gram.", 0.54, 0.36),
    (15, "The only variable was timing. One week, volunteers ate their meals on a normal daytime schedule. Another week, they ate the exact same food four hours later into the evening.", 0.54, 0.38),
    (16, "The results were surprisingly clear.", 0.55, 0.38),
    (17, "Eating late didn't bend the laws of thermodynamics—but it nudged three quiet biological switches inside the body.", 0.55, 0.38),
    (18, "First, late eaters woke up measurably hungrier the next morning. Their levels of leptin—the hormone that tells your brain you're full—dropped significantly across twenty-four hours.", 0.54, 0.38),
    (19, "Second, they burned calories slightly slower. Digesting food takes energy—called the thermic effect of food—and your body simply runs that furnace a little cooler late at night than in the morning.", 0.54, 0.38),
    (20, "Third, fat tissue biopsies showed gene pathways gently tilting away from burning fat and toward storing it.", 0.54, 0.38),
    (21, "Not a huge overnight explosion—just a quiet biological nudge, stacking up week after week.", 0.55, 0.44),

    # --- ACT IV: The Real Villain: What Happens at 11 PM ---
    (22, "Still, biology is only the smaller piece of the puzzle.", 0.54, 0.36),
    (23, "The much bigger reason late-night eating shows up on the scale has nothing to do with magic clocks—and everything to do with what happens in your kitchen at eleven P.M.", 0.55, 0.38),
    (24, "Think honestly about your last midnight snack. Was it a balanced plate of steamed broccoli and grilled chicken?", 0.55, 0.38),
    (25, "Probably not.", 0.54, 0.40),
    (26, "Late at night, almost nobody snacks because they missed dinner. Those midnight bowls of noodles, chips, cookies, and ice cream are usually pure bonus calories—stacked right on top of a full day's meals.", 0.55, 0.38),
    (27, "Worse, willpower behaves like a phone battery. After twelve hours of work, decisions, and stress, the decision-making part of your brain is running on five percent.", 0.55, 0.38),
    (28, "When you're tired, your brain stops caring about next month's health goals and reaches straight for fast sugar, salt, and fat—often while staring at a glowing screen so you don't even notice half the bag disappearing.", 0.55, 0.38),
    (29, "Eating five hundred extra calories at midnight doesn't make you gain weight because it's midnight. It makes you gain weight because you just ate five hundred extra calories.", 0.56, 0.44),

    # --- ACT V: How Late Meals Quietly Wreck Your Sleep ---
    (30, "There's a second domino nobody talks about: what a heavy late meal does to your pillow.", 0.55, 0.38),
    (31, "Normally, as bedtime approaches, your core body temperature drops by about one degree Celsius—a signal telling your brain it's time for deep sleep.", 0.54, 0.38),
    (32, "Drop a heavy, greasy meal into your stomach right before bed, and digestion cranks internal heat right back up while forcing blood flow to your gut.", 0.54, 0.36),
    (33, "Lying flat too soon also makes stomach acid much more likely to creep upward, triggering heartburn or restless tossing and turning.", 0.54, 0.36),
    (34, "Even if you still fall asleep, your deep restorative sleep gets choppier.", 0.54, 0.38),
    (35, "And here's the sneaky chain reaction: just one rough night of broken sleep spikes your hunger hormone ghrelin the very next morning, blunts your sense of fullness, and makes high-calorie snacks look twice as tempting by three P.M.", 0.55, 0.38),
    (36, "One heavy midnight meal doesn't just add calories tonight—it quietly sabotages your appetite tomorrow.", 0.56, 0.44),

    # --- ACT VI: The Two-Hour Buffer Rule ---
    (37, "So does that mean you have to starve yourself if you work late or hit the gym at nine P.M.?", 0.55, 0.38),
    (38, "Not at all.", 0.54, 0.38),
    (39, "If you genuinely haven't hit your daily calories, eating a late dinner won't magically betray you. Going to bed with your stomach growling can wreck your sleep just as badly as overeating.", 0.54, 0.38),
    (40, "What researchers actually recommend is far simpler than a strict eight P.M. curfew: align most of your calories with daylight when your metabolism and insulin sensitivity peak, and aim to finish heavy meals two to three hours before bed.", 0.54, 0.38),
    (41, "If genuine hunger hits late anyway, skip the endless bag of chips and go for something small, light, and high in protein or fiber—like Greek yogurt, a handful of nuts, or a banana. Enough to quiet your stomach without keeping your digestive system working the night shift.", 0.54, 0.44),

    # --- ACT VII: Calories Count, Timing Nudges ---
    (42, "So the next time the fridge light hits your face at midnight, you don't need to panic about an imaginary eight P.M. curse.", 0.55, 0.38),
    (43, "Food doesn't suddenly turn toxic when the sun goes down. Total daily calories still drive the bus—always have, always will.", 0.55, 0.38),
    (44, "Late-night eating just makes it much easier to accidentally step on the gas: a slightly slower internal furnace, choppier sleep, tired decision-making, and a kitchen full of easy snacks.", 0.55, 0.40),
    (45, "It's not the clock on the wall that changes the food. It's what the late hour quietly changes in you.", 0.56, 0.30),
]


def clear_mps_cache():
    if torch.backends.mps.is_available():
        torch.mps.synchronize()
        torch.mps.empty_cache()
    gc.collect()


def split_short_sentences(text):
    sents = [s.strip() for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s.strip()]
    out = []
    for sent in sents:
        if len(sent.split()) > 22 and "—" in sent:
            parts = [p.strip() for p in sent.split("—") if p.strip()]
            if all(len(p.split()) >= 4 for p in parts):
                out.extend(parts)
                continue
        if len(sent.split()) > 24 and "," in sent:
            idx = sent.find(",", len(sent) // 2 - 12)
            if idx != -1:
                a, b = sent[:idx + 1].strip(), sent[idx + 1:].strip()
                if len(a.split()) >= 5 and len(b.split()) >= 5:
                    out.extend([a, b])
                    continue
        out.append(sent)
    return out


def run_worker_slice(sids):
    clear_mps_cache()
    dev = kc.get_device()
    ref = kc.ensure_ref_voice_clip()
    model = kc.load_chatterbox(dev)
    sr = model.sr
    chunks_dir = os.path.join(AUD_DIR, "chunks")
    os.makedirs(chunks_dir, exist_ok=True)
    by_id = {sid: (text, exag, p) for sid, text, exag, p in CHUNKS}
    for sid in sids:
        cpath = os.path.join(chunks_dir, f"c_{sid:02d}.wav")
        if os.path.exists(cpath):
            continue
        text, exag, pause_s = by_id[sid]
        sub_sents = split_short_sentences(text)
        sub_wavs = []
        t0 = time.time()
        for si, st in enumerate(sub_sents):
            clear_mps_cache()
            with torch.inference_mode():
                wt = model.generate(st, audio_prompt_path=ref, exaggeration=exag, cfg_weight=0.38)
                wnp = wt.squeeze().detach().cpu().numpy().astype(np.float32)
            del wt
            clear_mps_cache()
            wnp = kc.trim_chunk_edges(wnp, sr, thresh_db=-40.0, pad_lead=0.02, pad_trail=0.05)
            wnp = kc.compress_long_silences(wnp, sr, thresh_db=-38.0, trigger_sec=0.38, target_sec=0.26)
            sub_wavs.append(wnp)
            if si < len(sub_sents) - 1:
                # Comfortable human breathing pause between sentences (0.24s comma-split / 0.34s sentence-end!)
                gap = 0.24 if st.endswith(",") else 0.34
                sub_wavs.append(np.zeros(int(sr * gap), dtype=np.float32))
        joined = np.concatenate(sub_wavs)
        sf.write(cpath, joined, sr)
        print(f"  [WORKER {sid:02d}/45] {len(joined)/sr:5.2f}s ({len(sub_sents)} sents) in {time.time()-t0:4.1f}s | {text[:55]}...", flush=True)
    clear_mps_cache()


def assemble_full():
    chunks_dir = os.path.join(AUD_DIR, "chunks")
    sr = 24000
    act1_raw, fsr = sf.read(os.path.join(AUD_DIR, "ep08_preview20s_v2_raw.wav"), dtype="float32")
    assert fsr == sr
    act1_dur = len(act1_raw) / sr
    # Approved Act I already has 0.14s trailing silence -> add 0.30s to give clean 0.44s Act I -> Act II breath!
    act1_extra = 0.30
    wav_parts = [act1_raw, np.zeros(int(sr * act1_extra), dtype=np.float32)]
    segs = [{
        "id": 1,
        "start": 0.0,
        "end": round(act1_dur, 3),
        "pause": act1_extra,
        "text": "Does eating at night, really cause weight gain? It's eleven forty-five at night. You're hungry, you grab a snack from the fridge, and suddenly a voice in your head whispers: don't do it—after eight P.M., everything turns straight into fat. Almost everyone has heard that rule. And for years, nutritionists said it was pure myth. A calorie is a calorie, no matter what the clock says. Turns out, both sides missed half the story.",
    }]
    cursor = act1_dur + act1_extra
    for sid, text, exag, pause_s in CHUNKS:
        cpath = os.path.join(chunks_dir, f"c_{sid:02d}.wav")
        wnp, fsr = sf.read(cpath, dtype="float32")
        assert fsr == sr
        dur = len(wnp) / sr
        segs.append({"id": sid, "start": round(cursor, 3), "end": round(cursor + dur, 3), "pause": pause_s, "text": text})
        wav_parts.append(wnp)
        wav_parts.append(np.zeros(int(sr * pause_s), dtype=np.float32))
        cursor += dur + pause_s

    full = np.concatenate(wav_parts)
    raw_wav = os.path.join(AUD_DIR, "ep08_full_raw.wav")
    mp3_out = os.path.join(AUD_DIR, "ep08_full_voice_14lufs.mp3")
    sf.write(raw_wav, full, sr)
    subprocess.run([
        "ffmpeg", "-y", "-i", raw_wav,
        "-af", "loudnorm=I=-14.0:TP=-1.5:LRA=11",
        "-c:a", "libmp3lame", "-b:a", "192k", "-ar", "48000", "-ac", "2",
        mp3_out,
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    with open(os.path.join(AUD_DIR, "ep08_full_segments.json"), "w") as f:
        json.dump({"duration": round(cursor, 3), "segments": segs}, f, indent=2)

    from faster_whisper import WhisperModel
    wm = WhisperModel("base.en", device="cpu", compute_type="int8")
    wsegs, _ = wm.transcribe(mp3_out, word_timestamps=True)
    words = []
    for s in wsegs:
        for w in s.words:
            words.append({"w": w.word.strip(), "nw": re.sub(r"[^a-z0-9]", "", w.word.lower()), "s": round(w.start, 3), "e": round(w.end, 3)})
    with open(os.path.join(AUD_DIR, "ep08_full_words.json"), "w") as f:
        json.dump(words, f, indent=2)
    print(f"\nDONE EP #8 FULL VOICEOVER -> {mp3_out} ({cursor:.2f}s / {cursor/60:.2f} min, {len(words)} words aligned)", flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--worker", type=str, default="")
    ap.add_argument("--batch-size", type=int, default=4)
    ap.add_argument("--assemble-only", action="store_true")
    args = ap.parse_args()
    if args.worker:
        run_worker_slice([int(x) for x in args.worker.split(",") if x.strip()])
        return
    if not args.assemble_only:
        chunks_dir = os.path.join(AUD_DIR, "chunks")
        os.makedirs(chunks_dir, exist_ok=True)
        todo = [sid for sid, _, _, _ in CHUNKS if not os.path.exists(os.path.join(chunks_dir, f"c_{sid:02d}.wav"))]
        print(f"Generating {len(todo)} remaining Act II-VII chunks in fresh subprocess batches of {args.batch_size}...", flush=True)
        for i in range(0, len(todo), args.batch_size):
            batch = todo[i:i + args.batch_size]
            subprocess.run([sys.executable, __file__, "--worker", ",".join(map(str, batch))], check=True)
    assemble_full()


if __name__ == "__main__":
    main()
