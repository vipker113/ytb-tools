#!/usr/bin/env python3
"""
Generate Episode #5 ("How Does GPS Know Exactly Where You Are?") FULL Voiceover (~6.5 min)
- Batched fresh-subprocess MPS runner (--batch-size 4) + sentence-level splitting (<=24w)
- Automatic dead-air silence trimming (trim_chunk_edges + compress_long_silences -> crisp 0.16-0.22s pauses, 0.30s Act breaks)
- Uses permanent locked voice ref: /Applications/code/science-knowledge/ytb-tools/public/kairo-stickman/voice/ref_kairo_voice_12s.wav
"""
import os, sys, gc, json, time, re, shutil, subprocess, argparse
import numpy as np
import soundfile as sf
import torch

sys.path.insert(0, "/Applications/code/science-knowledge/ytb-tools/scripts")
import kairo_chatterbox_tts as kc

EP_DIR = "/Applications/code/science-knowledge/ytb-tools/episodes/ep-05-how-gps-works"
AUD_DIR = os.path.join(EP_DIR, "audio")
os.makedirs(AUD_DIR, exist_ok=True)

# (sid, text, exaggeration, pause_after_sec)
CHUNKS = [
    # --- ACT I: Airplane Mode Mystery (0:00-0:30) ---
    (1, "Your phone knows exactly where you are.", 0.56, 0.18),
    (2, "Even in the middle of the ocean. Even with airplane mode on.", 0.57, 0.22),
    (3, "But here's the strange part.", 0.58, 0.20),
    (4, "Those satellites orbiting thousands of miles above you? They have absolutely no idea you exist.", 0.58, 0.20),
    (5, "Your phone never sends them a signal.", 0.56, 0.20),
    (6, "Instead, it listens to invisible radio broadcasts, measures time with extraordinary precision, and uses a theory Einstein published over a century ago.", 0.56, 0.18),
    (7, "And without that theory, GPS would become useless within days.", 0.58, 0.30),

    # --- ACT II: Satellites in Space (0:30-1:15) ---
    (8, "Twelve thousand five hundred miles above your head, about thirty-one GPS satellites are circling the Earth twice a day.", 0.55, 0.18),
    (9, "They're spaced out in tilted rings so that wherever you stand—a busy downtown street, a remote mountain trail, or the middle of the Pacific—at least four of them are always in view above the horizon.", 0.55, 0.20),
    (10, "Every fraction of a second, each satellite broadcasts one simple message in every direction: Here is where I am in space, and here is the exact time I sent this.", 0.55, 0.18),
    (11, "That's all it does. It works just like an old FM radio station.", 0.56, 0.18),
    (12, "A million cars can listen to the same radio tower at once without the tower knowing a single driver is tuned in.", 0.55, 0.18),
    (13, "Because GPS is strictly one-way, billions of phones can use it at the exact same moment—without overloading anything, and without needing Wi-Fi or a cell tower.", 0.56, 0.30),

    # --- ACT III: How GPS Measures Distance (1:15-2:20) ---
    (14, "Turning those quiet timestamps into a blue dot on your screen comes down to one simple fact: radio waves travel at the speed of light.", 0.55, 0.18),
    (15, "When a signal from Satellite One hits your phone, your phone checks how long the message spent traveling through space.", 0.54, 0.16),
    (16, "Travel time multiplied by the speed of light gives you one thing—your exact distance from that satellite.", 0.56, 0.18),
    (17, "On a map, one distance doesn't pinpoint you. It just draws a giant ring of every possible spot you could be standing.", 0.55, 0.18),
    (18, "So your phone listens to Satellite Two. Now two rings overlap, narrowing your location down to just two possible spots on Earth.", 0.56, 0.18),
    (19, "Add Satellite Three, and only one spot matches all three rings at once.", 0.57, 0.20),
    (20, "Clean, simple geometry. On paper, three satellites should be enough to find anyone on the planet.", 0.55, 0.18),
    (21, "In real life, three satellites would drop your blue dot in the wrong state.", 0.58, 0.30),

    # --- ACT IV: The Clock Problem (2:20-3:15) ---
    (22, "Here's why: light moves absurdly fast. Which means one tiny timing error becomes a massive location error.", 0.57, 0.18),
    (23, "If your phone's clock is off by just a single thousandth of a second, your distance calculation misses the mark by nearly two hundred miles.", 0.56, 0.16),
    (24, "You'd open your map in New York and watch your blue dot show up near Boston.", 0.57, 0.20),
    (25, "GPS satellites solve this by carrying atomic clocks on board—instruments worth hundreds of thousands of dollars that stay accurate down to a few billionths of a second.", 0.55, 0.18),
    (26, "Your phone? It has a cheap quartz clock that costs less than a dollar and drifts every single day.", 0.57, 0.20),
    (27, "So engineers added a fourth satellite.", 0.58, 0.20),
    (28, "With four satellites instead of three, your phone compares all four distance rings at once. If its own cheap clock is slightly off, the four rings won't quite meet—there'll be an awkward gap right in the middle.", 0.55, 0.18),
    (29, "So your phone nudges its own clock forward or backward until all four rings snap cleanly onto one single point.", 0.56, 0.18),
    (30, "Without ever carrying an atomic clock, your phone borrows atomic accuracy straight from space.", 0.57, 0.30),

    # --- ACT V: Einstein's Relativity (3:15-4:55) ---
    (31, "At this point, you've got four satellites, pinpoint geometry, and atomic clocks synced across the sky. It should work flawlessly.", 0.55, 0.18),
    (32, "Except time itself doesn't tick at the same speed in orbit as it does down here on the ground.", 0.58, 0.20),
    (33, "More than a hundred years ago, Albert Einstein proved two strange things about time.", 0.56, 0.18),
    (34, "First, moving fast slows time down. GPS satellites whip around Earth at nearly nine thousand miles an hour, and that sheer speed makes their onboard clocks tick slightly slower than clocks sitting still on your kitchen counter.", 0.55, 0.18),
    (35, "Second, gravity slows time down too—the closer you are to a massive planet, the slower your clock runs. Because GPS satellites sit twelve thousand miles up in much weaker gravity, their clocks actually tick faster than ours.", 0.56, 0.18),
    (36, "So you end up with a cosmic tug-of-war. Speed pulls satellite time slightly backward. Weaker gravity pushes it much further forward.", 0.57, 0.18),
    (37, "When you add both effects together, every GPS satellite clock naturally runs ahead of Earth clocks by about thirty-eight millionths of a second every single day.", 0.55, 0.20),
    (38, "Thirty-eight millionths of a second sounds completely harmless. Remember the rule, though: one tiny timing error becomes a massive location error.", 0.57, 0.18),
    (39, "Left uncorrected, that tiny daily gap would push your GPS location off by six to seven miles every single day. Day one, you're across town. By day five, your map thinks you're thirty miles off the highway. Within a week, the entire system would be unusable.", 0.56, 0.20),
    (40, "So before a GPS satellite ever leaves the launchpad, engineers deliberately tune its atomic clock to tick slightly too slow on Earth. The moment it settles into orbit, Einstein's gravity shift speeds it right back up to match clocks on the ground.", 0.56, 0.30),

    # --- ACT VI: Why Offline GPS Works (4:55-5:45) ---
    (41, "One everyday question still throws people off: if GPS doesn't need the internet, why does your map screen turn blank the moment you lose cell service?", 0.56, 0.18),
    (42, "Because GPS only hands your phone raw coordinates—latitude, longitude, and elevation straight from space. The roads, street names, and live traffic are separate map files downloaded through your data plan.", 0.55, 0.18),
    (43, "If you save an offline map before a hike or a flight, flip on airplane mode, and open the app, that little blue dot will still glide down every road without a single bar of signal.", 0.56, 0.20),
    (44, "And it's free for the exact same reason FM radio is free. The U.S. military built the constellation starting in the seventies and originally scrambled the public signal on purpose so civilian receivers could only get within a football field.", 0.55, 0.16),
    (45, "In May of 2000, they turned that blur off permanently, opening pinpoint accuracy to the whole world.", 0.56, 0.30),

    # --- ACT VII: The Final Payoff (5:45-6:40) ---
    (46, "Now think about that ordinary slab of glass sitting in your pocket right now.", 0.55, 0.20),
    (47, "The next time you pull it out in a strange city, or glance down at that quiet blue dot while turning onto a side street, remember what's actually happening behind the screen.", 0.55, 0.18),
    (48, "Your phone isn't asking anyone where you are. It's silently catching faint whispers of light from thirty-one falling atomic clocks twelve thousand miles overhead, solving a four-way geometry puzzle in real time, and correcting for the warping of space and time itself—all just so you don't miss your left turn.", 0.57, 0.28),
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
        print(f"  [WORKER {sid:02d}/48] {len(joined)/sr:5.2f}s ({len(sub_sents)} sents) in {time.time()-t_all:4.1f}s | {text[:55]}...", flush=True)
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
    raw_wav = os.path.join(AUD_DIR, "ep05_full_raw.wav")
    mp3_out = os.path.join(AUD_DIR, "ep05_full_voice_14lufs.mp3")
    sf.write(raw_wav, full, sr)
    subprocess.run([
        "ffmpeg", "-y", "-i", raw_wav,
        "-af", "loudnorm=I=-14.0:TP=-1.5:LRA=11",
        "-c:a", "libmp3lame", "-b:a", "192k", "-ar", "48000", "-ac", "2",
        mp3_out,
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    with open(os.path.join(AUD_DIR, "ep05_full_segments.json"), "w") as f:
        json.dump({"duration": round(cursor, 3), "segments": segs}, f, indent=2)
    print(f"\nDONE EP #5 FULL VOICEOVER -> {mp3_out} ({cursor:.2f}s / {cursor/60:.2f} min)", flush=True)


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
    print(f"Ep #5 Batched MPS Driver: {len(missing)} chunks remaining (batch_size={args.batch_size})", flush=True)
    for i in range(0, len(missing), args.batch_size):
        batch = missing[i:i + args.batch_size]
        clear_mps_cache()
        print(f"\n--- Spawning fresh MPS worker for chunks {batch} ---", flush=True)
        subprocess.run([sys.executable, __file__, "--worker", ",".join(map(str, batch))], check=True)
    assemble_full()


if __name__ == "__main__":
    main()
