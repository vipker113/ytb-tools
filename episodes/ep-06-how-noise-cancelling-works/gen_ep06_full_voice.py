#!/usr/bin/env python3
"""
Generate Episode #6 ("How Does Noise Cancelling Actually Work?") FULL Voiceover (~6.2 min)
- Batched fresh-subprocess MPS runner (--batch-size 4) + sentence-level splitting (<=25w)
- Automatic dead-air silence trimming (trim_chunk_edges + compress_long_silences -> crisp 0.16-0.22s pauses, 0.30s Act breaks)
- Uses permanent locked voice ref: /Applications/code/science-knowledge/ytb-tools/public/kairo-stickman/voice/ref_kairo_voice_12s.wav
"""
import os, sys, gc, json, time, re, shutil, subprocess, argparse
import numpy as np
import soundfile as sf
import torch

sys.path.insert(0, "/Applications/code/science-knowledge/ytb-tools/scripts")
import kairo_chatterbox_tts as kc

EP_DIR = "/Applications/code/science-knowledge/ytb-tools/episodes/ep-06-how-noise-cancelling-works"
AUD_DIR = os.path.join(EP_DIR, "audio")
os.makedirs(AUD_DIR, exist_ok=True)

# (sid, text, exaggeration, pause_after_sec)
CHUNKS = [
    # --- ACT I: The Airplane Silence Trick (0:00-0:30) ---
    (1, "You're sitting on a roaring airplane.", 0.56, 0.18),
    (2, "You put on a pair of headphones, press one tiny button, and suddenly—the jet engines vanish.", 0.57, 0.20),
    (3, "Not muffled, not turned down—almost completely gone.", 0.56, 0.22),
    (4, "But here's the strange part.", 0.58, 0.20),
    (5, "Your headphones aren't just blocking the noise out.", 0.57, 0.20),
    (6, "To give you silence, they're actually pumping more noise straight into your ears—built from real-time mirror waves that cancel the outside world mid-air.", 0.57, 0.18),
    (7, "And once you see how that trick works, you'll also understand why your headphones can erase a jet engine, yet still can't mute the guy talking next to you.", 0.58, 0.30),

    # --- ACT II: What Sound Actually Is & Why Foam Fails (0:30-1:10) ---
    (8, "To erase a sound, you first have to picture what sound actually is.", 0.55, 0.18),
    (9, "Sound isn't an invisible cloud floating around you. It's just air getting shoved back and forth in ripples—like waves rolling across a pond.", 0.55, 0.18),
    (10, "Every ripple has a high crest pushing air inward, followed by a low valley pulling air back out. When those ripples hit your eardrum, your brain hears a sound.", 0.55, 0.18),
    (11, "Ordinary headphones try to block those ripples the brute-force way: thick foam cushions and plastic shells. That's passive isolation.", 0.56, 0.18),
    (12, "It handles sharp, rapid sounds pretty well—like clacking keyboards or clinking cups.", 0.55, 0.18),
    (13, "Deep rumbles are a different story. An airplane engine creates huge, lazy sound waves several feet wide that roll right through thin foam as if it weren't even there.", 0.56, 0.18),
    (14, "To block a jet engine with foam alone, you'd have to strap two giant pillows to your head.", 0.58, 0.30),

    # --- ACT III: Fighting Sound With Sound (1:10-2:15) ---
    (15, "So engineers tried something that sounds completely backwards: using waves against themselves.", 0.57, 0.18),
    (16, "Picture two ripples rolling toward each other across a calm pool.", 0.55, 0.16),
    (17, "If two high crests collide at the exact same moment, they stack together into one splash twice as tall.", 0.56, 0.18),
    (18, "Now flip one wave upside down.", 0.58, 0.20),
    (19, "When a high crest meets an identical deep valley, they push in opposite directions with equal force. The crest fills the valley—and the water goes flat.", 0.56, 0.20),
    (20, "Active noise cancelling pulls off that exact collision inside your headphones.", 0.56, 0.18),
    (21, "First, tiny microphones on the outside listen to the engine roar heading toward your ear.", 0.55, 0.16),
    (22, "Second, a miniature chip reads that wave and builds its exact upside-down twin—every crest flipped into a valley, every valley into a crest.", 0.55, 0.16),
    (23, "Third, the speaker plays that anti-noise wave right as the real rumble slips through the cushion. Crest meets valley. Plus one meets minus one. The air stops moving—and you hear quiet.", 0.57, 0.30),

    # --- ACT IV: The Half-Inch Speed Race (2:15-3:15) ---
    (24, "On paper, flipping a wave looks easy. In real life, it's an absurdly tight race against time.", 0.57, 0.18),
    (25, "Remember the golden rule: if the mirror wave arrives even a hair too late, silence turns into double the noise.", 0.58, 0.20),
    (26, "Sound travels through air at over seven hundred miles an hour. From the outer microphone on your earbud to your eardrum is only about half an inch.", 0.56, 0.18),
    (27, "In that microscopic blink, your headphones have to record the noise, analyze its wave, flip it upside down, and fire it out of the speaker—before the real sound crosses the width of your thumb.", 0.56, 0.18),
    (28, "And your music? It plays through the exact same speaker at the exact same instant. The chip blends your song and the invisible anti-noise into one signal—so you hear the music, while the rumble erases itself.", 0.55, 0.18),
    (29, "That's also why some people feel a weird cabin pressure feeling in a quiet room. No air pressure is changing—your brain is just confused when low vibrations suddenly disappear.", 0.56, 0.30),

    # --- ACT V: Why Voices Still Sneak Through (3:15-4:30) ---
    (30, "Which brings us back to that annoying mystery: if these tiny chips can wipe out a jet engine, why can you still hear someone chatting two rows behind you, or a plate crashing in a café?", 0.57, 0.18),
    (31, "Two reasons—both tied to that exact same timing rule.", 0.57, 0.18),
    (32, "First, steady rumbles like engines, air conditioners, and train tracks are predictable. Their waves repeat smoothly, giving the chip an easy pattern to lock onto.", 0.55, 0.18),
    (33, "Human voices and sudden claps are chaotic. They jump wildly in pitch and volume from moment to moment—leaving almost no time to predict the next ripple.", 0.56, 0.18),
    (34, "Second, higher-pitched sounds pack hundreds of tiny ripples tightly together. When ripples are that narrow, arriving even a hair too late turns silence into extra noise. So engineers tell the chip to back off on sharp highs and let the physical ear tips block those instead.", 0.56, 0.18),
    (35, "Modern headphones even hide a second microphone on the inside, right next to your ear canal—listening for whatever stray rumble slipped through and tweaking the mirror wave thousands of times a second to mop up the leftovers.", 0.56, 0.30),

    # --- ACT VI: The 1978 Airplane Napkin (4:30-5:35) ---
    (36, "For tech that feels straight out of sci-fi, active noise cancelling began with one frustrated passenger.", 0.56, 0.18),
    (37, "In 1978, MIT professor Amar Bose boarded a flight from Zurich to Boston. Excited to try the airline's new electronic headphones, he put them on—and couldn't hear a quiet note of his classical music over the screaming cabin roar.", 0.56, 0.18),
    (38, "So Bose pulled out a pen, started scribbling wave equations on a paper napkin, and worked out how a headphone could erase cabin noise with an opposite sound wave.", 0.56, 0.18),
    (39, "By the time the plane landed in Boston, he had the blueprint.", 0.57, 0.20),
    (40, "It still took over a decade of clunky prototypes, and the first headsets weren't built for commuters—they were built for pilots, including the historic non-stop Voyager flight around the world in 1986, where engine roar could permanently damage hearing.", 0.55, 0.18),
    (41, "Decades of shrinking microchips later, that entire cockpit survival system shrank down until it weighed less than a single nickel.", 0.57, 0.30),

    # --- ACT VII: The Invisible Shield in Your Ear (5:35-6:25) ---
    (42, "So the next time you slip an earbud into your ear on a crowded train, a noisy coffee shop, or a packed flight—and watch the room drop into sudden calm—pause for a second.", 0.55, 0.18),
    (43, "That quiet isn't empty space.", 0.58, 0.22),
    (44, "Half an inch from your eardrum, two tiny microphones and a silicon chip are locked in a nonstop speed race—sculpting thousands of invisible mirror waves every second, fighting chaos with math, and turning roaring noise into silence—all so you can finally hear your thoughts in peace.", 0.57, 0.28),
]


def clear_mps_cache():
    td = os.environ.get("TMPDIR", "/tmp")
    mps_dir = os.path.join(td, "com.apple.MetalPerformanceShadersGraph")
    if os.path.isdir(mps_dir):
        shutil.rmtree(mps_dir, ignore_errors=True)


def split_short_sentences(text):
    raw = [s.strip() for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s.strip()]
    out = []
    for sent in raw:
        words = sent.split()
        if len(words) <= 25:
            out.append(sent)
        else:
            m_dash = [m.start() for m in re.finditer(r"—", sent)]
            if m_dash:
                mid = len(sent) // 2
                idx = min(m_dash, key=lambda x: abs(x - mid))
                a, b = sent[:idx].strip().rstrip("—").strip() + ",", sent[idx + 1:].strip()
                if a and b:
                    out.extend([a, b])
                    continue
            commas = [m.start() for m in re.finditer(r",\s+", sent)]
            if commas:
                mid = len(sent) // 2
                idx = min(commas, key=lambda x: abs(x - mid))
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
        t_all = time.time()
        for si, st in enumerate(sub_sents):
            clear_mps_cache()
            with torch.inference_mode():
                wt = model.generate(st, audio_prompt_path=ref, exaggeration=exag, cfg_weight=0.40)
                wnp = wt.squeeze().detach().cpu().numpy().astype(np.float32)
            del wt
            if dev == "mps":
                torch.mps.synchronize()
                torch.mps.empty_cache()
            gc.collect()
            wnp = kc.trim_chunk_edges(wnp, sr, thresh_db=-40.0, pad_lead=0.02, pad_trail=0.045)
            wnp = kc.compress_long_silences(wnp, sr, thresh_db=-38.0, trigger_sec=0.26, target_sec=0.16)
            sub_wavs.append(wnp)
            if si < len(sub_sents) - 1:
                gap = 0.14 if st.endswith(",") else 0.17
                sub_wavs.append(np.zeros(int(sr * gap), dtype=np.float32))
        joined = np.concatenate(sub_wavs)
        sf.write(cpath, joined, sr)
        print(f"  [WORKER {sid:02d}/44] {len(joined)/sr:5.2f}s ({len(sub_sents)} sents) in {time.time()-t_all:4.1f}s | {text[:55]}...", flush=True)
    clear_mps_cache()


def assemble_full():
    chunks_dir = os.path.join(AUD_DIR, "chunks")
    sr = 24000
    wav_parts = [np.zeros(int(sr * 0.02), dtype=np.float32)]
    segs = []
    cursor = 0.02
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
    raw_wav = os.path.join(AUD_DIR, "ep06_full_raw.wav")
    mp3_out = os.path.join(AUD_DIR, "ep06_full_voice_14lufs.mp3")
    sf.write(raw_wav, full, sr)
    subprocess.run([
        "ffmpeg", "-y", "-i", raw_wav,
        "-af", "loudnorm=I=-14.0:TP=-1.5:LRA=11",
        "-c:a", "libmp3lame", "-b:a", "192k", "-ar", "48000", "-ac", "2",
        mp3_out,
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    with open(os.path.join(AUD_DIR, "ep06_full_segments.json"), "w") as f:
        json.dump({"duration": round(cursor, 3), "segments": segs}, f, indent=2)
    print(f"\nDONE EP #6 FULL VOICEOVER -> {mp3_out} ({cursor:.2f}s / {cursor/60:.2f} min)", flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--worker", type=str, default="")
    ap.add_argument("--batch-size", type=int, default=4)
    args = ap.parse_args()
    if args.worker:
        run_worker_slice([int(x) for x in args.worker.split(",") if x.strip()])
        return
    chunks_dir = os.path.join(AUD_DIR, "chunks")
    os.makedirs(chunks_dir, exist_ok=True)
    missing = [sid for sid, *_ in CHUNKS if not os.path.exists(os.path.join(chunks_dir, f"c_{sid:02d}.wav"))]
    print(f"Ep #6 Batched MPS Driver: {len(missing)} chunks remaining (batch_size={args.batch_size})", flush=True)
    for i in range(0, len(missing), args.batch_size):
        batch = missing[i:i + args.batch_size]
        clear_mps_cache()
        print(f"\n--- Spawning fresh MPS worker for chunks {batch} ---", flush=True)
        subprocess.run([sys.executable, __file__, "--worker", ",".join(map(str, batch))], check=True)
    assemble_full()


if __name__ == "__main__":
    main()
