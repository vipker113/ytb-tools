#!/usr/bin/env python3
"""
Generate Episode #7 ("Is Your Phone REALLY Listening to You?") FULL Voiceover (~6.2 min)
- Reuses exact user-approved Act I audio (ep07_preview20s_v2_raw.wav = Chunks 1..5, 21.35s)
- Synthesizes Acts II-VII (Chunks 6..41) in fresh MPS subprocess batches (--batch-size 4)
- Automatic dead-air silence trimming + -14.0 LUFS loudnorm + faster-whisper exact word alignment
"""
import os, sys, gc, json, time, re, subprocess, argparse
import numpy as np
import soundfile as sf
import torch

sys.path.insert(0, "/Applications/code/science-knowledge/ytb-tools/scripts")
import kairo_chatterbox_tts as kc

EP_DIR = "/Applications/code/science-knowledge/ytb-tools/episodes/ep-07-is-your-phone-listening"
AUD_DIR = os.path.join(EP_DIR, "audio")
os.makedirs(AUD_DIR, exist_ok=True)

# Acts II-VII chunks (Chunks 1..5 come verbatim from approved ep07_preview20s_v2_raw.wav!)
# (sid, text, exaggeration, pause_after_sec)
CHUNKS = [
    # --- ACT II: The 17,260-App Test ---
    (6,  "Start with simple engineering.", 0.54, 0.20),
    (7,  "If major apps were quietly recording and uploading conversations from billions of phones all day, it would be almost impossible to hide.", 0.55, 0.18),
    (8,  "Constant audio recording drains batteries, burns noticeable amounts of mobile data, triggers the microphone indicator dots built into modern phones, and leaves a giant trail for any security researcher watching network traffic.", 0.56, 0.20),
    (9,  "In 2018, computer scientists at Northeastern University decided to check anyway.", 0.55, 0.18),
    (10, "They built an automated testing system and monitored more than seventeen thousand popular Android apps—including over nine thousand that already had microphone permission—watching every stream of data leaving the phones.", 0.55, 0.18),
    (11, "They looked specifically for apps secretly recording background conversations and sending audio to advertisers.", 0.55, 0.22),
    (12, "They found zero—not one.", 0.57, 0.24),
    (13, "They did catch a handful of apps quietly recording people's screens without telling them, so privacy leaks are very real—just not the microphone wiretap everyone suspects.", 0.56, 0.20),
    (14, "So if your phone isn't eavesdropping through the mic, how does an ad for your exact conversation land on your screen ten minutes later?", 0.57, 0.30),

    # --- ACT III: Your Friend Already Searched It ---
    (15, "Pause and think about how that espresso machine even entered the conversation.", 0.55, 0.18),
    (16, "Topics rarely drop out of thin air. If your friend brought up a specific model at coffee, there's a good chance they were already looking at it—googling reviews the night before, watching a short clip about it, or leaving it sitting in an online shopping cart.", 0.56, 0.18),
    (17, "You never searched for it—they did.", 0.57, 0.22),
    (18, "Now look at the table between you. Both of your phones are connected to the same coffee shop Wi-Fi, sharing the exact same public IP address.", 0.55, 0.18),
    (19, "Both phones are reporting nearly identical GPS coordinates. And you're probably already linked in app databases through saved contacts, tagged photos, and mutual messages.", 0.55, 0.18),
    (20, "Ad networks spend billions maintaining massive identity graphs—giant maps linking devices that live in the same home, work in the same office, or sit next to each other for an hour.", 0.56, 0.18),
    (21, "When one phone shows strong buying interest and spends an afternoon beside a second phone, the algorithm doesn't treat it as a coincidence.", 0.56, 0.18),
    (22, "It assumes you share tastes or might be shopping for the same thing—so it pushes that product onto your feed too.", 0.56, 0.20),
    (23, "Your phone didn't hear your friend mention the espresso machine. It just knew who you were sitting with—and what they searched last night.", 0.57, 0.30),

    # --- ACT IV: The Breadcrumbs You Don't Notice ---
    (24, "Of course, sometimes you swear neither of you searched for the product at all. That's where the quieter layer of tracking takes over.", 0.56, 0.18),
    (25, "Almost every major website and shopping app contains tiny invisible pieces of tracking code—often called pixels or embedded trackers.", 0.55, 0.18),
    (26, "They follow which pages you visit, what you hover over, and what you abandon in a cart, tying your phone and laptop back to one anonymous advertising ID.", 0.55, 0.18),
    (27, "Even without clicking a single link, apps measure dwell time: how many tenths of a second your thumb slows down as you scroll past a video of someone pouring latte art.", 0.56, 0.18),
    (28, "You forget you paused for two seconds. The algorithm writes it down.", 0.57, 0.20),
    (29, "On top of that, offline data brokers legally buy and merge loyalty card records, store receipts, neighborhood buying trends, and seasonal patterns.", 0.55, 0.18),
    (30, "Put enough of those tiny signals together, and an ad engine doesn't need to wait until you search for something.", 0.55, 0.18),
    (31, "By comparing you to millions of people with similar ages, cities, routines, and browsing habits, it can predict what you're about to get interested in—sometimes days before you say it out loud.", 0.57, 0.30),

    # --- ACT V: The 100-Millisecond Auction ---
    (32, "All of that data turns into an ad faster than you can blink.", 0.56, 0.18),
    (33, "The instant you open an app or load a webpage, a silent automated marketplace kicks off behind the screen. It's called Real-Time Bidding.", 0.56, 0.18),
    (34, "Before the page even finishes appearing, your advertising profile—your rough location, recent browsing trails, dwell signals, and nearby friend or household clusters—gets broadcast to hundreds of automated ad buyers at once.", 0.55, 0.18),
    (35, "Each buyer's software checks your profile, calculates what your attention is worth right now, and fires back a bid. The highest bidder wins, and their ad drops into your feed.", 0.56, 0.18),
    (36, "A human eye blink takes about three hundred milliseconds. That entire global auction—from page tap to winning ad—finishes in under a hundred milliseconds.", 0.57, 0.30),

    # --- ACT VI: The Trick Inside Your Own Head ---
    (37, "There's one last piece of the puzzle, and it doesn't live in a server farm. It lives in your own attention.", 0.56, 0.18),
    (38, "Every week, you scroll past hundreds—sometimes thousands—of targeted ads. You ignore nearly all of them. Your eyes glide right over mattresses, sneakers, kitchen gadgets, and travel bags without storing a single memory.", 0.55, 0.18),
    (39, "That espresso machine might have already flashed across your screen on Tuesday, completely unnoticed.", 0.56, 0.18),
    (40, "Then on Friday, your friend mentions espresso machines over coffee. Suddenly, your brain flags that object as relevant.", 0.56, 0.18),
    (41, "Psychologists call this the frequency illusion: once something enters your awareness, you start spotting it everywhere—even though it was already showing up at the exact same rate.", 0.55, 0.18),
    (42, "You vividly remember the one uncanny hit that matched your conversation. You completely forget the nine hundred and ninety-nine random ads that missed.", 0.57, 0.30),

    # --- ACT VII: No Microphone Needed ---
    (43, "So the next time you mention a pair of boots, a hotel, or an espresso machine to a friend—and watch it appear on your screen a few minutes later—you probably don't have a secret wiretap in your pocket.", 0.56, 0.18),
    (44, "What's happening is both less dramatic and far more revealing.", 0.56, 0.20),
    (45, "Ad networks don't need to listen to your conversations, because they've already mapped who sits across from you, where you go, what slows your thumb down for two seconds, and what people just like you tend to buy next.", 0.56, 0.20),
    (46, "They don't have to hear what you say—when your everyday footprints already say it for you.", 0.57, 0.28),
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
                wt = model.generate(st, audio_prompt_path=ref, exaggeration=exag, cfg_weight=0.40)
                wnp = wt.squeeze().detach().cpu().numpy().astype(np.float32)
            del wt
            clear_mps_cache()
            wnp = kc.trim_chunk_edges(wnp, sr, thresh_db=-40.0, pad_lead=0.02, pad_trail=0.045)
            wnp = kc.compress_long_silences(wnp, sr, thresh_db=-38.0, trigger_sec=0.26, target_sec=0.16)
            sub_wavs.append(wnp)
            if si < len(sub_sents) - 1:
                gap = 0.14 if st.endswith(",") else 0.17
                sub_wavs.append(np.zeros(int(sr * gap), dtype=np.float32))
        joined = np.concatenate(sub_wavs)
        sf.write(cpath, joined, sr)
        print(f"  [WORKER {sid:02d}/46] {len(joined)/sr:5.2f}s ({len(sub_sents)} sents) in {time.time()-t0:4.1f}s | {text[:55]}...", flush=True)
    clear_mps_cache()


def assemble_full():
    chunks_dir = os.path.join(AUD_DIR, "chunks")
    sr = 24000
    act1_raw, fsr = sf.read(os.path.join(AUD_DIR, "ep07_preview20s_v2_raw.wav"), dtype="float32")
    assert fsr == sr
    act1_dur = len(act1_raw) / sr
    wav_parts = [act1_raw, np.zeros(int(sr * 0.04), dtype=np.float32)]
    segs = [{
        "id": 1,
        "start": 0.0,
        "end": round(act1_dur, 3),
        "pause": 0.04,
        "text": "Is your phone really listening to you? Ever mention something random to a friend, and ten minutes later it pops up in your feed as an ad? Your phone stayed face down on the coffee table—you never searched a single word. You scroll three posts, and there's that exact espresso machine, on sale. Most of us blame the microphone. Turns out, your phone didn't need to hear a word.",
    }]
    cursor = act1_dur + 0.04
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
    raw_wav = os.path.join(AUD_DIR, "ep07_full_raw.wav")
    mp3_out = os.path.join(AUD_DIR, "ep07_full_voice_14lufs.mp3")
    sf.write(raw_wav, full, sr)
    subprocess.run([
        "ffmpeg", "-y", "-i", raw_wav,
        "-af", "loudnorm=I=-14.0:TP=-1.5:LRA=11",
        "-c:a", "libmp3lame", "-b:a", "192k", "-ar", "48000", "-ac", "2",
        mp3_out,
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    with open(os.path.join(AUD_DIR, "ep07_full_segments.json"), "w") as f:
        json.dump({"duration": round(cursor, 3), "segments": segs}, f, indent=2)

    from faster_whisper import WhisperModel
    wm = WhisperModel("base.en", device="cpu", compute_type="int8")
    wsegs, _ = wm.transcribe(mp3_out, word_timestamps=True)
    words = []
    for s in wsegs:
        for w in s.words:
            words.append({"w": w.word.strip(), "nw": re.sub(r"[^a-z0-9]", "", w.word.lower()), "s": round(w.start, 3), "e": round(w.end, 3)})
    with open(os.path.join(AUD_DIR, "ep07_full_words.json"), "w") as f:
        json.dump(words, f, indent=2)
    print(f"\nDONE EP #7 FULL VOICEOVER -> {mp3_out} ({cursor:.2f}s / {cursor/60:.2f} min, {len(words)} words aligned)", flush=True)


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
