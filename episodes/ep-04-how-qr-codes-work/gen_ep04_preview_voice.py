#!/usr/bin/env python3
"""
Generate Episode #4 ("How Do QR Codes Actually Work?") Opening Hook Preview Voiceover (~28s, 5 chunks)
Preserves raw 24kHz WAV (hook_v1_raw.wav) so full episode production can prepend it byte-for-byte!
"""
import os, sys, gc, json, time, subprocess
import numpy as np
import soundfile as sf
import torch

sys.path.insert(0, "/Applications/code/science-knowledge/ytb-tools/scripts")
import kairo_chatterbox_tts as kc

EP_DIR = "/Applications/code/science-knowledge/ytb-tools/episodes/ep-04-how-qr-codes-work"
PREV_DIR = os.path.join(EP_DIR, "preview_v1")
os.makedirs(PREV_DIR, exist_ok=True)

HOOK_CHUNKS = [
    (1, "How do QR codes actually work, when you can tear off a corner, slap a coffee logo right over the middle, and your phone still opens the page in half a second?", 0.58, 0.20),
    (2, "Think about how often you do this without even blinking.", 0.54, 0.16),
    (3, "You point your camera at a tiny square of black dots on a restaurant table, a concert ticket, or a package at your front door.", 0.55, 0.16),
    (4, "Before your hand even settles, your browser is already loading.", 0.56, 0.20),
    (5, "Up close, it looks like random TV static. Yet almost every single square inside that box has a very specific job.", 0.56, 0.22),
]

def main():
    dev = kc.get_device()
    ref = kc.ensure_ref_voice_clip()
    model = kc.load_chatterbox(dev)
    sr = model.sr

    wav_parts = [np.zeros(int(sr * 0.02), dtype=np.float32)]
    segs = []
    cursor = 0.02
    for sid, text, exag, pause_s in HOOK_CHUNKS:
        t0 = time.time()
        with torch.inference_mode():
            wt = model.generate(text, audio_prompt_path=ref, exaggeration=exag, cfg_weight=0.40)
            wnp = wt.squeeze().detach().cpu().numpy().astype(np.float32)
        del wt
        if dev == "mps":
            torch.mps.empty_cache()
        gc.collect()
        wnp = kc.trim_chunk_edges(wnp, sr)
        wnp = kc.compress_long_silences(wnp, sr, trigger_sec=0.28, target_sec=0.17)
        dur = len(wnp) / sr
        segs.append({"id": sid, "start": round(cursor, 3), "end": round(cursor + dur, 3), "pause": pause_s, "text": text})
        wav_parts.append(wnp)
        wav_parts.append(np.zeros(int(sr * pause_s), dtype=np.float32))
        cursor += dur + pause_s
        print(f"  [Hook {sid}/5] {dur:.2f}s (gen {time.time()-t0:.1f}s) | {text[:60]}...", flush=True)

    full = np.concatenate(wav_parts)
    raw_wav = os.path.join(PREV_DIR, "hook_v1_raw.wav")
    mp3_out = os.path.join(PREV_DIR, "hook_v1_voice_14lufs.mp3")
    sf.write(raw_wav, full, sr)
    subprocess.run([
        "ffmpeg", "-y", "-i", raw_wav,
        "-af", "loudnorm=I=-14.0:TP=-1.5:LRA=11",
        "-c:a", "libmp3lame", "-b:a", "192k", "-ar", "48000", "-ac", "2",
        mp3_out,
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    with open(os.path.join(PREV_DIR, "hook_v1_segments.json"), "w") as f:
        json.dump({"duration": round(cursor, 3), "segments": segs}, f, indent=2)
    print(f"DONE HOOK VOICEOVER -> {mp3_out} ({cursor:.2f}s)")

if __name__ == "__main__":
    main()
