#!/usr/bin/env python3
"""
Generate FULL Episode #3 v2 Voiceover ("How to Actually Stop Overthinking" — Human Script v2)
- Preserves the EXACT approved v3 preview hook audio (hook_v2_raw.wav, 0.00s - 28.13s, segs 1-5) byte-for-byte!
- Runs Chatterbox TTS (Apple Silicon MPS) in safe memory/disk batches (--batch 1 / --batch 2 / --assemble)
  so macOS TMPDIR mpsgraph caches flush cleanly between batches.
"""

import os
import sys
import json
import time
import argparse
import subprocess
import numpy as np
import soundfile as sf

sys.path.insert(0, "/Applications/code/science-knowledge/ytb-tools/scripts")

EP_DIR = "/Applications/code/science-knowledge/ytb-tools/episodes/ep-03-stop-overthinking"
AUDIO_DIR = os.path.join(EP_DIR, "audio_v2")
CHUNKS_DIR = os.path.join(AUDIO_DIR, "chunks")
HOOK_RAW_WAV = os.path.join(EP_DIR, "preview_v2", "hook_v2_raw.wav")
HOOK_SEGS_JSON = os.path.join(EP_DIR, "preview_v2", "hook_v2_segments.json")
os.makedirs(CHUNKS_DIR, exist_ok=True)

# Segs 6..58 match script_verified_human.md (v2) word-for-word after the approved 28.13s hook (segs 1..5).
# Format: (seg_id, act_label, text, exaggeration, post_pause_sec)
NEW_CHUNKS = [
    # ACT I (continued after 28.13s approved hook)
    (6, "ACT_1", "Anyone who has stared at the ceiling at two in the morning knows how well that goes.", 0.55, 0.35),
    (7, "ACT_1", "It's not that you lack discipline. It's just that fighting a thought head-on usually makes it stick around longer.", 0.55, 0.60),

    # ACT II: Don't Picture a White Bear
    (8, "ACT_2", "Try something for five seconds. Whatever you do right now, don't picture a white bear.", 0.60, 0.48),
    (9, "ACT_2", "Doesn't work, does it? The second you try to block it, there it is.", 0.60, 0.45),
    (10, "ACT_2", "That's actually based on an old experiment from 1987.", 0.52, 0.32),
    (11, "ACT_2", "Volunteers sat alone in a room and talked out loud about whatever came into their heads for five minutes.", 0.52, 0.35),
    (12, "ACT_2", "Only one rule: don't think about a white bear. If it popped up anyway, ring a bell on the table.", 0.57, 0.45),
    (13, "ACT_2", "People tried hard, and they still rang the bell about once a minute.", 0.55, 0.38),
    (14, "ACT_2", "Then Daniel Wegner, the psychologist running it, told them they were finally allowed to think about the bear.", 0.54, 0.32),
    (15, "ACT_2", "Suddenly they thought about it even more often than people who had never been told to avoid it.", 0.56, 0.48),
    (16, "ACT_2", "Why? Because trying not to think about something splits your attention in two.", 0.58, 0.35),
    (17, "ACT_2", "Part of you tries to look somewhere else: your grocery list, tomorrow's weather, whatever.", 0.54, 0.35),
    (18, "ACT_2", "Meanwhile, another part keeps checking to make sure it's working. Wait, am I still thinking about it?", 0.60, 0.42),
    (19, "ACT_2", "And just asking that question brings the exact thought right back.", 0.56, 0.38),
    (20, "ACT_2", "That's what happens in bed at two in the morning. You tell yourself, Stop worrying, go to sleep.", 0.56, 0.35),
    (21, "ACT_2", "Ten seconds later, your mind checks in to see if you've stopped worrying yet. And you're right back at the start.", 0.56, 0.62),

    # ACT III: Why Overthinking Feels Useful
    (22, "ACT_3", "Here's the tricky part, though. Overthinking often feels like you're doing something useful.", 0.56, 0.40),
    (23, "ACT_3", "You're reviewing what happened. Preparing for what might happen next week. Trying to make sure you don't get caught off guard again.", 0.54, 0.38),
    (24, "ACT_3", "From the inside, it doesn't feel like wasting time. It feels like being careful.", 0.56, 0.45),
    (25, "ACT_3", "But there's a big difference between solving a problem and simply thinking about it over and over.", 0.55, 0.35),
    (26, "ACT_3", "Psychologist Susan Nolen-Hoeksema spent years studying that exact difference.", 0.52, 0.35),
    (27, "ACT_3", "What she noticed was pretty blunt: people who spent a lot of time circling their worries didn't come up with better answers. They actually came up with weaker ones.", 0.56, 0.38),
    (28, "ACT_3", "They felt less sure about acting on them, and they were much more likely to freeze and do nothing at all.", 0.55, 0.45),
    (29, "ACT_3", "Real problem-solving usually gets you somewhere. You figure out what's wrong, decide what you can actually do about it, and take a step.", 0.54, 0.38),
    (30, "ACT_3", "Overthinking is different. You can spend an entire evening thinking about the same problem and still be exactly where you started.", 0.56, 0.62),

    # ACT IV: The Unfinished List at Night
    (31, "ACT_4", "Of course, not every late-night thought is some deep fear about your life. Half the time, it's small unfinished stuff.", 0.54, 0.35),
    (32, "ACT_4", "An email you haven't replied to. A bill you meant to check. A slightly awkward conversation you've been putting off since Tuesday.", 0.55, 0.45),
    (33, "ACT_4", "There's an old story from a crowded cafe in Vienna in the 1920s.", 0.53, 0.32),
    (34, "ACT_4", "A group of diners noticed that the waiters could keep huge, complicated orders in their heads without writing anything down. No mistakes, even with a dozen tables going at once.", 0.55, 0.38),
    (35, "ACT_4", "Yet the minute someone paid their bill and left, the waiter would blank on what that table had ordered just minutes earlier.", 0.56, 0.42),
    (36, "ACT_4", "One of the diners happened to be a psychologist named Bluma Zeigarnik, and she decided to test this in a lab.", 0.53, 0.35),
    (37, "ACT_4", "Sure enough, unfinished tasks stay active in your memory much longer than finished ones. Once something is done, your mind lets it go. Until then, it keeps bringing it back up.", 0.54, 0.45),
    (38, "ACT_4", "So when a work email pops into your head at midnight, your mind isn't really trying to ruin your night. It's just worried you'll forget about it by morning.", 0.55, 0.45),
    (39, "ACT_4", "Years later, researchers tested a practical question: do you actually have to finish the task to make those reminders quiet down? Turns out, no.", 0.57, 0.40),
    (40, "ACT_4", "Just writing down a specific plan, when you'll handle it and what the first step is, quieted the mental noise almost as much as finishing it.", 0.54, 0.38),
    (41, "ACT_4", "Once it's sitting on paper with a time next to it, your mind doesn't feel like it has to hold onto it all night.", 0.54, 0.62),

    # ACT V: Schedule Your Worrying
    (42, "ACT_5", "So if forcing thoughts away makes them rebound, and lying there trying to solve everything goes nowhere, what actually helps?", 0.57, 0.45),
    (43, "ACT_5", "One of the strangest, and honestly most useful habits, is to schedule your worrying.", 0.57, 0.42),
    (44, "ACT_5", "It sounds backward at first. Why would you set aside time to worry on purpose?", 0.57, 0.38),
    (45, "ACT_5", "Here's how it works. You pick one ordinary thirty-minute window each day, say five-thirty in the afternoon, and you stick to that same time.", 0.54, 0.38),
    (46, "ACT_5", "Then, whenever a worry interrupts you at ten in the morning or right before bed, you don't argue with it. You don't try to prove it wrong either.", 0.54, 0.35),
    (47, "ACT_5", "You just jot three or four words down, tell yourself, I'll look at this at five-thirty, and move on.", 0.56, 0.45),
    (48, "ACT_5", "Researchers at Penn State tested this with chronic worriers back in the eighties, and something interesting happened when that five-thirty window actually showed up.", 0.54, 0.38),
    (49, "ACT_5", "About half the things that felt urgent earlier in the day didn't even seem worth worrying about anymore. They had already faded on their own.", 0.55, 0.38),
    (50, "ACT_5", "And the few problems that still mattered were much easier to think through in daylight with a pen in hand.", 0.54, 0.42),
    (51, "ACT_5", "You're not telling your mind never think about this. You're just saying not right now. And weirdly enough, your mind accepts that a lot more easily.", 0.56, 0.62),

    # ACT VI: Talk to Yourself Like a Friend
    (52, "ACT_6", "One other thing that feeds overthinking is simply how close you are to it.", 0.54, 0.42),
    (53, "ACT_6", "Think about how calm and clear you sound when a close friend calls you stressed about a mistake at work.", 0.54, 0.35),
    (54, "ACT_6", "Within two minutes, you can see the whole situation. You say something like, Yeah, that feels rough today, but nobody's even going to remember this next month. And you mean it.", 0.56, 0.40),
    (55, "ACT_6", "Then the exact same thing happens to you, and suddenly it feels ten times heavier.", 0.58, 0.48),
    (56, "ACT_6", "A group of studies out of Michigan looked at a very small tweak to recreate that outside view.", 0.53, 0.35),
    (57, "ACT_6", "Instead of asking yourself, Why am I messing this up?, you shift out of first person and talk to yourself using you or your own name. Something plain, like, Okay, what's the calmest move you can make right now?", 0.56, 0.42),
    (58, "ACT_6", "It sounds almost too small to matter, yet people who did this felt noticeably less stressed and made clearer choices under pressure.", 0.54, 0.38),
    (59, "ACT_6", "Talking to yourself the way you'd talk to a friend doesn't magically fix a bad week. It just gives you a little room to breathe and look at the problem without panicking.", 0.54, 0.62),

    # ACT VII: Keep the Next Step Small
    (60, "ACT_7", "Put all of this together, and getting out of your own head stops feeling like a willpower test. It's really just a couple of small habits.", 0.54, 0.42),
    (61, "ACT_7", "First, get the thought out of your head and onto paper. Write down what's bothering you and one concrete step for tomorrow, even if it's tiny, like sending one quick message at nine in the morning.", 0.54, 0.42),
    (62, "ACT_7", "Then ask yourself one simple question: Is there anything real I can do about this in the next ten minutes?", 0.56, 0.40),
    (63, "ACT_7", "If yes, do the smallest, messiest version of it now. Typing one rough sentence breaks the loop way faster than spending an hour writing a perfect one in your head.", 0.56, 0.38),
    (64, "ACT_7", "If the answer is no, drop three words onto tomorrow's list and leave it alone.", 0.54, 0.48),
    (65, "ACT_7", "You don't need a totally quiet mind to feel okay. People who don't overthink still get random anxious thoughts, same as anyone else.", 0.54, 0.38),
    (66, "ACT_7", "They just don't treat every single one like an emergency that has to be solved tonight.", 0.55, 0.48),
    (67, "ACT_7", "Most of the time, the answer isn't thinking harder. It's letting an unfinished question wait until morning.", 0.55, 0.85),
]


def run_batch(start_id, end_id):
    import gc
    import torch
    import kairo_chatterbox_tts as kc
    dev = kc.get_device()
    ref = kc.ensure_ref_voice_clip()
    model = kc.load_chatterbox(dev)
    sr = model.sr
    target_chunks = [c for c in NEW_CHUNKS if start_id <= c[0] <= end_id]
    print(f"Generating batch segs {start_id}..{end_id} ({len(target_chunks)} chunks) on {dev}...", flush=True)
    for seg_id, act, text, exag, pause_s in target_chunks:
        out_wav = os.path.join(CHUNKS_DIR, f"seg_{seg_id:02d}.wav")
        if os.path.exists(out_wav) and os.path.getsize(out_wav) > 2000:
            wav_np, _ = sf.read(out_wav, dtype="float32")
            print(f"  [{seg_id:02d}] CACHED ({len(wav_np)/sr:.2f}s)", flush=True)
            continue
        t0 = time.time()
        with torch.inference_mode():
            wav_tensor = model.generate(text, audio_prompt_path=ref, exaggeration=exag, cfg_weight=0.40)
            wav_np = wav_tensor.squeeze().detach().cpu().numpy().astype(np.float32)
        del wav_tensor
        if dev == "mps":
            torch.mps.empty_cache()
        gc.collect()
        sf.write(out_wav, wav_np, sr)
        print(f"  [{seg_id:02d}] GEN {len(wav_np)/sr:.2f}s (took {time.time()-t0:.1f}s) | {text[:55]}...", flush=True)


def assemble():
    # 1. Start with exact approved hook_v2_raw.wav (24kHz mono, segs 1..5, 28.13s)
    hook_wav, sr = sf.read(HOOK_RAW_WAV, dtype="float32")
    with open(HOOK_SEGS_JSON) as f:
        hook_meta = json.load(f)

    manifest = []
    for s in hook_meta["segments"]:
        manifest.append({
            "id": s["id"],
            "act": "ACT_1",
            "start": s["start"],
            "end": s["end"],
            "pause": s["pause"],
            "text": s["text"],
        })

    wav_parts = [hook_wav]
    cursor = len(hook_wav) / sr

    for seg_id, act, text, exag, pause_s in NEW_CHUNKS:
        p = os.path.join(CHUNKS_DIR, f"seg_{seg_id:02d}.wav")
        assert os.path.exists(p) and os.path.getsize(p) > 2000, f"Missing chunk {seg_id}"
        w, fsr = sf.read(p, dtype="float32")
        assert fsr == sr, f"SR mismatch: {fsr} != {sr}"
        dur = len(w) / sr
        manifest.append({
            "id": seg_id,
            "act": act,
            "start": round(cursor, 3),
            "end": round(cursor + dur, 3),
            "pause": pause_s,
            "text": text,
        })
        wav_parts.append(w)
        if pause_s > 0:
            wav_parts.append(np.zeros(int(sr * pause_s), dtype=np.float32))
        cursor += dur + pause_s

    full_wav = np.concatenate(wav_parts)
    raw_path = os.path.join(AUDIO_DIR, "ep03_v2_voice_raw.wav")
    mp3_path = os.path.join(AUDIO_DIR, "ep03_v2_voice_14lufs.mp3")
    sf.write(raw_path, full_wav, sr)

    subprocess.run([
        "ffmpeg", "-y", "-i", raw_path,
        "-af", "loudnorm=I=-14.0:TP=-1.5:LRA=11",
        "-c:a", "libmp3lame", "-b:a", "192k", "-ar", "48000", "-ac", "2",
        mp3_path,
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    segs_path = os.path.join(AUDIO_DIR, "ep03_v2_segments.json")
    with open(segs_path, "w") as f:
        json.dump({"duration": round(cursor, 3), "segments": manifest}, f, indent=2)
    print(f"ASSEMBLED FULL V2 VOICEOVER -> {mp3_path} ({cursor:.2f}s / {cursor/60:.2f} min, {len(manifest)} segs)")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--range", nargs=2, type=int, metavar=("START", "END"))
    ap.add_argument("--batch", type=int, choices=[1, 2], help="1: segs 6-36, 2: segs 37-67")
    ap.add_argument("--assemble", action="store_true")
    args = ap.parse_args()
    if args.range:
        run_batch(args.range[0], args.range[1])
    elif args.batch == 1:
        run_batch(6, 36)
    elif args.batch == 2:
        run_batch(37, 67)
    elif args.assemble:
        assemble()
    else:
        run_batch(6, 36)
        run_batch(37, 67)
        assemble()
