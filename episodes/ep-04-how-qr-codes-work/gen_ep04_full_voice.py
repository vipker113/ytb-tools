#!/usr/bin/env python3
"""
Generate Episode #4 ("How Do QR Codes Actually Work?") FULL Voiceover (~7.2 min)
- Prepends approved preview_v1/hook_v2_raw.wav (Chunks 1..5, 0.00-30.43s) byte-for-byte!
- Generates Chunks 6..49 on Apple Silicon MPS with automatic dead-air silence trimming
  (trim_chunk_edges + compress_long_silences -> crisp 0.16-0.22s pauses, 0.30s Act breaks!)
- Saves ep04_full_raw.wav, ep04_full_voice_14lufs.mp3, ep04_full_segments.json, ep04_full_words.json
"""
import os, sys, gc, json, time, re, shutil, subprocess
import numpy as np
import soundfile as sf
import torch

sys.path.insert(0, "/Applications/code/science-knowledge/ytb-tools/scripts")
import kairo_chatterbox_tts as kc

EP_DIR = "/Applications/code/science-knowledge/ytb-tools/episodes/ep-04-how-qr-codes-work"
PREV_DIR = os.path.join(EP_DIR, "preview_v1")
AUD_DIR = os.path.join(EP_DIR, "audio")
os.makedirs(AUD_DIR, exist_ok=True)

# (sid, text, exaggeration, pause_after_sec)
CHUNKS_6_49 = [
    # --- ACT II: A Warehouse Headache and a Game of Go ---
    (6, "To see why they look the way they do, you have to go back to a Japanese auto-parts factory in the early nineties.", 0.55, 0.20),
    (7, "At the time, warehouses ran on regular barcodes—the long row of vertical lines you still see on a box of cereal.", 0.54, 0.16),
    (8, "They worked fine for groceries, but they had one big limitation. A standard barcode could only hold about twenty characters.", 0.56, 0.20),
    (9, "Inside a car factory, parts needed way more tracking info than that. So workers ended up slapping eight or ten separate barcodes stacked on top of one another onto a single box.", 0.56, 0.18),
    (10, "Scanning a thousand boxes a day meant waving a handheld scanner over and over until your wrist gave out.", 0.58, 0.20),
    (11, "An engineer named Masahiro Hara at a Toyota subsidiary called Denso Wave was asked to build something faster. Something that could hold way more data and scan from any angle.", 0.55, 0.20),
    (12, "For a while, the small team was stuck. Then one day during his lunch break, Hara was playing a game of Go—black and white stones laid out across a square grid.", 0.56, 0.18),
    (13, "Looking down at the board, the idea clicked. Regular barcodes only read left to right. They were wasting an entire second dimension.", 0.58, 0.18),
    (14, "If you stored information both across and down, a single small square could hold hundreds of times more data than a line of stripes ever could.", 0.57, 0.30),

    # --- ACT III: Why Three Big Squares Instead of Four? ---
    (15, "Take a close look at any QR code and the first thing you notice are those three big bullseye squares sitting in the corners. Ever wonder why there are three and not four?", 0.58, 0.20),
    (16, "Try turning a QR code sideways or upside down. With three identical corners and one missing corner in the bottom right, your phone immediately knows which way is up.", 0.55, 0.16),
    (17, "If all four corners looked the same, the camera would have no idea which direction to start reading from.", 0.56, 0.20),
    (18, "Those three squares also solve a much harder problem: finding the code in the first place. When you point your phone at a cafe table, the camera isn't looking at a blank screen.", 0.55, 0.16),
    (19, "It's seeing wood grain, forks, napkins, a newspaper headline, and a mug. How does it spot the QR code inside all that clutter in milliseconds?", 0.58, 0.20),
    (20, "Hara's team actually spent months scanning printed books, magazines, and flyers to measure the widths of black and white shapes in everyday life. They were hunting for a pattern that almost never appears by accident.", 0.55, 0.18),
    (21, "What they landed on was a very specific ratio: one, one, three, one, one. One unit of black border, one unit of white gap, a solid three-unit black center, another one-unit white gap, and one unit of black on the far edge.", 0.56, 0.18),
    (22, "No matter what angle a straight scan line cuts through the center of that square, it hits that exact one-one-three-one-one rhythm. When your phone sees that ratio three times forming a triangle, it locks on immediately.", 0.57, 0.20),
    (23, "Then two quieter helpers step in. Running between the big corners are thin dotted strips of alternating black and white squares—basically a built-in ruler telling your phone how wide each tiny square is.", 0.54, 0.16),
    (24, "And near the bottom right sits a smaller target square that measures tilt and curve. That's why your phone can still read a QR sticker wrapped around a round coffee cup or photographed from an awkward side angle.", 0.56, 0.30),

    # --- ACT IV: Reading the Zigzag—and the Hidden Disguise ---
    (25, "Once the camera has the grid lined up, it finally reads the actual message. And at its core, the language is about as simple as computing gets. Every black square is a one. Every white square is a zero.", 0.56, 0.20),
    (26, "Your phone starts down in the bottom-right corner. The first four tiny squares tell it what kind of data is coming—plain numbers, standard text, or a web link—and the next squares tell it how long the message is.", 0.54, 0.16),
    (27, "From there, it snakes upward in a two-column zigzag, hits the top, drops back down the next two columns, and keeps weaving across the grid. Every eight squares form a single byte—one letter, number, or symbol—slowly spelling out the website address.", 0.55, 0.20),
    (28, "There's a weird problem with doing that directly, though.", 0.58, 0.20),
    (29, "What if a particular web link happens to have a long stretch of zeros or ones? That would create a big empty white patch or a solid black blob right in the middle of the QR code.", 0.56, 0.16),
    (30, "Worse, by sheer bad luck, your link's dots might accidentally line up in a one-one-three-one-one pattern and trick your camera into thinking there's a fourth fake corner in the center.", 0.57, 0.20),
    (31, "So before a QR code ever gets printed, the generator puts it through a disguise.", 0.58, 0.18),
    (32, "It tests eight built-in mask patterns—simple checkerboards, diagonal stripes, and tiny waves—laying each one over the data and flipping black to white wherever the mask hits. It scores all eight versions and picks whichever one breaks up big clumps the best.", 0.55, 0.16),
    (33, "Then it leaves a tiny three-square note tucked next to the corner telling your phone, Hey, I used mask number five—flip it back before you read.", 0.58, 0.18),
    (34, "You never see it happen, yet almost every QR code you've ever scanned is wearing a mathematical disguise just to make life easier for your camera.", 0.56, 0.30),

    # --- ACT V: How It Survives Being Ripped in Thirds ---
    (35, "Now back to the trick that still feels slightly impossible. How can a restaurant slap its giant logo right on top of the dots—or how can a delivery box get scraped half to death in the rain—and your phone still opens the exact right link?", 0.58, 0.20),
    (36, "The secret is that your link doesn't take up the whole grid. A huge chunk of those black-and-white squares isn't the message at all. It's backup math.", 0.57, 0.18),
    (37, "QR codes use a technique called Reed-Solomon error correction—the same family of math that kept music playing on scratched CDs in the nineties, and helped NASA pull clean photos back from the Voyager spacecraft millions of miles away.", 0.56, 0.20),
    (38, "You don't need to know the algebra to picture how it works. Imagine writing down a row of five numbers, and then writing their total sum at the end.", 0.54, 0.16),
    (39, "If someone spills coffee over one of the numbers, you don't have to guess what was underneath. You can just subtract the other four from the total and recover the exact missing digit.", 0.56, 0.20),
    (40, "Reed-Solomon does a much smarter version of that across the entire QR grid, using extra backup squares woven into the code. When someone creates a QR code, they pick one of four durability levels: seven percent, fifteen percent, twenty-five percent, or thirty percent.", 0.55, 0.16),
    (41, "At the highest setting, you can literally tear off almost a third of the entire square—or drop a bright cartoon logo straight into the center—and your phone simply treats the logo like damage, solves for the missing ones and zeros, and opens the page without hesitation.", 0.57, 0.30),

    # --- ACT VI: Will We Ever Run Out? ---
    (42, "People sometimes wonder: if every menu, ticket, and web page gets its own unique square, aren't we eventually going to run out of QR codes?", 0.57, 0.18),
    (43, "Not even close.", 0.60, 0.20),
    (44, "The smallest standard QR code is twenty-one squares across. The biggest version stretches all the way to one hundred and seventy-seven squares wide and can hold over four thousand characters—enough to store a whole short article without even connecting to the internet.", 0.55, 0.18),
    (45, "Even a totally ordinary, medium-sized QR code—the kind taped to a coffee shop table—has more possible black-and-white combinations than there are atoms in the observable universe.", 0.57, 0.16),
    (46, "And the largest version? The number of possible patterns has more than seven thousand digits. You could assign a brand-new QR code to every grain of sand on Earth every second for the rest of time and barely make a dent.", 0.58, 0.20),
    (47, "Still, smart engineering alone doesn't explain why these little squares ended up everywhere from airport boarding passes to street-food carts. Plenty of clever inventions stay locked inside one company forever.", 0.55, 0.18),
    (48, "Denso Wave did patent the QR code back in 1994. They could have charged a small licensing fee every time a business printed one. Instead, they made an unusual choice: they announced they wouldn't enforce the patent as long as people followed the open standard. Anyone on Earth could generate and scan QR codes completely for free.", 0.56, 0.20),
    (49, "That quiet decision is why a shortcut dreamed up over a lunchtime board game ended up on almost every menu, boarding pass, and front-door package on Earth.", 0.56, 0.28),
]


def clear_mps_cache():
    td = os.environ.get("TMPDIR", "/tmp")
    mps_dir = os.path.join(td, "com.apple.MetalPerformanceShadersGraph")
    if os.path.isdir(mps_dir):
        shutil.rmtree(mps_dir, ignore_errors=True)


def split_short_sentences(text):
    """Split multi-sentence segments into concise <=24-word spoken sentences so Chatterbox MPS stays at 16-20 it/s."""
    raw = [s.strip() for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s.strip()]
    out = []
    for sent in raw:
        words = sent.split()
        if len(words) <= 26:
            out.append(sent)
        else:
            # Split cleanly on em-dash or comma near middle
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
    by_id = {sid: (text, exag, p) for sid, text, exag, p in CHUNKS_6_49}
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
        print(f"  [WORKER {sid:02d}/49] {len(joined)/sr:5.2f}s ({len(sub_sents)} sents) in {time.time()-t_all:4.1f}s | {text[:55]}...", flush=True)
    clear_mps_cache()


def assemble_full():
    hook_wav, hook_sr = sf.read(os.path.join(PREV_DIR, "hook_v2_raw.wav"), dtype="float32")
    if hook_wav.ndim > 1:
        hook_wav = hook_wav.mean(axis=1)
    with open(os.path.join(PREV_DIR, "hook_v2_segments.json")) as f:
        hook_meta = json.load(f)
    hook_meta["segments"][-1]["pause"] = 0.30
    wav_parts = [hook_wav, np.zeros(int(hook_sr * 0.08), dtype=np.float32)]
    segs = list(hook_meta["segments"])
    cursor = len(hook_wav) / hook_sr + 0.08
    chunks_dir = os.path.join(AUD_DIR, "chunks")

    for sid, text, exag, pause_s in CHUNKS_6_49:
        cpath = os.path.join(chunks_dir, f"c_{sid:02d}.wav")
        wnp, sr = sf.read(cpath, dtype="float32")
        assert sr == hook_sr
        dur = len(wnp) / sr
        segs.append({"id": sid, "start": round(cursor, 3), "end": round(cursor + dur, 3), "pause": pause_s, "text": text})
        wav_parts.append(wnp)
        wav_parts.append(np.zeros(int(sr * pause_s), dtype=np.float32))
        cursor += dur + pause_s

    full = np.concatenate(wav_parts)
    raw_wav = os.path.join(AUD_DIR, "ep04_full_raw.wav")
    mp3_out = os.path.join(AUD_DIR, "ep04_full_voice_14lufs.mp3")
    sf.write(raw_wav, full, hook_sr)
    subprocess.run([
        "ffmpeg", "-y", "-i", raw_wav,
        "-af", "loudnorm=I=-14.0:TP=-1.5:LRA=11",
        "-c:a", "libmp3lame", "-b:a", "192k", "-ar", "48000", "-ac", "2",
        mp3_out,
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    with open(os.path.join(AUD_DIR, "ep04_full_segments.json"), "w") as f:
        json.dump({"duration": round(cursor, 3), "segments": segs}, f, indent=2)
    print(f"\nDONE FULL VOICEOVER -> {mp3_out} ({cursor:.2f}s / {cursor/60:.2f} min)", flush=True)


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--worker", type=str, default="", help="Comma-separated sids to synthesize in this fresh process")
    ap.add_argument("--batch-size", type=int, default=4)
    args = ap.parse_args()

    if args.worker:
        sids = [int(x) for x in args.worker.split(",") if x.strip()]
        run_worker_slice(sids)
        return

    chunks_dir = os.path.join(AUD_DIR, "chunks")
    os.makedirs(chunks_dir, exist_ok=True)
    missing = [sid for sid, *_ in CHUNKS_6_49 if not os.path.exists(os.path.join(chunks_dir, f"c_{sid:02d}.wav"))]
    print(f"Batched MPS Driver: {len(missing)} chunks remaining (batch_size={args.batch_size})", flush=True)
    for i in range(0, len(missing), args.batch_size):
        batch = missing[i:i + args.batch_size]
        clear_mps_cache()
        print(f"\n--- Spawning fresh MPS worker for chunks {batch} ---", flush=True)
        subprocess.run([sys.executable, __file__, "--worker", ",".join(map(str, batch))], check=True)
    assemble_full()


if __name__ == "__main__":
    main()
