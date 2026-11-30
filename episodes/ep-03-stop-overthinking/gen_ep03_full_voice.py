#!/usr/bin/env python3
"""
Generate FULL Episode #3 Voiceover ("How to Actually Stop Overthinking") using Chatterbox TTS (Apple Silicon MPS)
Clones exact locked Kairo Spark narrator voice (ref_kairo_voice_12s.wav) with natural calm human delivery.
"""

import os
import sys
import json
import time
import subprocess
import numpy as np
import soundfile as sf

sys.path.insert(0, "/Applications/code/science-knowledge/ytb-tools/scripts")
import kairo_chatterbox_tts as kc

EP_DIR = "/Applications/code/science-knowledge/ytb-tools/episodes/ep-03-stop-overthinking"
AUDIO_DIR = os.path.join(EP_DIR, "audio")
CHUNKS_DIR = os.path.join(AUDIO_DIR, "full_chunks")
os.makedirs(CHUNKS_DIR, exist_ok=True)

# 58 conversational breath chunks matching script_verified_human.md word-for-word
# Format: (seg_id, act_label, text, exaggeration, post_pause_sec)
SCRIPT_CHUNKS = [
    # ACT I: Two in the Morning
    (1, "ACT_1", "It's two in the morning. The room is quiet, your phone is face-down on the nightstand, and tomorrow's alarm is already set. Nothing is actually wrong right now.", 0.52, 0.50),
    (2, "ACT_1", "And yet you're wide awake, replaying a slightly awkward comment you made in a meeting four days ago.", 0.56, 0.35),
    (3, "ACT_1", "Or you're rehearsing an argument with someone that hasn't even happened yet, trying out three different replies just in case.", 0.58, 0.45),
    (4, "ACT_1", "Most advice tells you to simply let it go, clear your head, or stop thinking about it.", 0.54, 0.35),
    (5, "ACT_1", "Anyone who has stared at the ceiling at two in the morning knows how well that works. The harder you tell yourself to drop a thought, the louder it seems to come back.", 0.58, 0.48),
    (6, "ACT_1", "Overthinking doesn't stick around because you lack discipline. It sticks around because trying to wrestle a thought out of your head works directly against how attention behaves.", 0.56, 0.65),

    # ACT II: The White Bear Problem (Daniel Wegner, 1987)
    (7, "ACT_2", "Psychologist Daniel Wegner demonstrated this back in 1987 with a surprisingly simple experiment.", 0.53, 0.35),
    (8, "ACT_2", "He brought volunteers into a quiet room and asked them to talk out loud about whatever came into their heads for five minutes.", 0.53, 0.35),
    (9, "ACT_2", "There was only one rule: do not think about a white bear. If a white bear crossed their mind anyway, they were asked to ring a bell on the table.", 0.58, 0.45),
    (10, "ACT_2", "Even with full effort, people rang the bell about once every minute.", 0.56, 0.40),
    (11, "ACT_2", "Afterward, when Wegner told them they were finally allowed to think about a white bear, they thought about it even more often than volunteers who had never been told to avoid it in the first place.", 0.56, 0.45),
    (12, "ACT_2", "Wegner noticed that trying to push a thought away creates two habits running at the same time.", 0.54, 0.35),
    (13, "ACT_2", "Part of your mind searches for distractions: your grocery list, tomorrow's weather, a song stuck in your head.", 0.55, 0.38),
    (14, "ACT_2", "Meanwhile, another quieter part keeps checking in to make sure you're succeeding: Am I thinking about the white bear right now?", 0.60, 0.45),
    (15, "ACT_2", "The problem is obvious once you hear it. Just checking to see whether a thought is gone pulls that exact thought straight back into focus.", 0.56, 0.40),
    (16, "ACT_2", "When you lie in bed telling yourself, Stop worrying, just go to sleep, your mind checks every ten seconds to see if you're still worrying, and keeps resetting the loop.", 0.56, 0.65),

    # ACT III: Why Overthinking Feels Productive (Susan Nolen-Hoeksema)
    (17, "ACT_3", "There's another reason overthinking is so hard to walk away from: it disguises itself as being responsible.", 0.55, 0.45),
    (18, "ACT_3", "When you replay a mistake ten times, or map out five worst-case scenarios for next week, it rarely feels like wasting time.", 0.55, 0.35),
    (19, "ACT_3", "It feels like preparing. It feels like if you just examine the situation from one more angle, you'll finally find an answer that makes the uncertainty disappear.", 0.56, 0.45),
    (20, "ACT_3", "Psychologist Susan Nolen-Hoeksema spent decades studying the difference between real problem-solving and rumination, circling the same worries without moving anywhere.", 0.53, 0.38),
    (21, "ACT_3", "In her research, people who spent long stretches ruminating didn't come up with sharper solutions.", 0.55, 0.35),
    (22, "ACT_3", "They actually came up with weaker ones, felt less confident carrying them out, and were much more likely to freeze and delay taking action.", 0.56, 0.45),
    (23, "ACT_3", "Real problem-solving has a direction. You name what's wrong, weigh two or three realistic options, and choose one.", 0.54, 0.40),
    (24, "ACT_3", "Overthinking feels busy from the inside, but you're really just pacing around the same room, checking the same locked doors over and over, hoping one of them suddenly opens.", 0.56, 0.65),

    # ACT IV: Why Unfinished Things Knock at Night (Zeigarnik 1927 + Masicampo & Baumeister 2011)
    (25, "ACT_4", "Sometimes the thoughts keeping you awake aren't even deep fears. They're small unfinished things: an email you haven't answered, a bill you forgot to check, a conversation you've been putting off since Tuesday.", 0.55, 0.45),
    (26, "ACT_4", "Back in the 1920s, psychologist Bluma Zeigarnik noticed something curious while sitting in a busy cafe in Vienna.", 0.54, 0.35),
    (27, "ACT_4", "Waiters could remember long, complicated unpaid orders without writing them down. Yet the moment the customer paid the bill, those exact details vanished from the waiter's memory.", 0.56, 0.40),
    (28, "ACT_4", "Follow-up lab tests found the same pattern everywhere: unfinished tasks stay active in our working memory much longer than completed ones.", 0.54, 0.45),
    (29, "ACT_4", "When your mind brings up an awkward email at midnight, it isn't necessarily trying to torment you. It's keeping an open reminder on the table because it doesn't trust that you'll remember it in the morning.", 0.55, 0.45),
    (30, "ACT_4", "In 2011, researchers E.J. Masicampo and Roy Baumeister tested whether you actually have to finish a task to quiet those constant reminders.", 0.54, 0.35),
    (31, "ACT_4", "What they found was reassuring. You don't have to finish it.", 0.56, 0.38),
    (32, "ACT_4", "Simply writing down a specific, concrete plan, when you'll handle it and what the first small step is, quieted the mental interference almost as much as finishing the task itself.", 0.55, 0.40),
    (33, "ACT_4", "Once it lives on paper with a clear time attached, your memory stops tapping you on the shoulder.", 0.55, 0.65),

    # ACT V: Give Your Worries an Appointment (Thomas Borkovec, 1983)
    (34, "ACT_5", "So if pushing thoughts away makes them rebound, and trying to figure everything out at midnight leads nowhere, what actually calms the noise?", 0.57, 0.48),
    (35, "ACT_5", "One of the most effective tools came from psychologist Thomas Borkovec at Penn State back in 1983.", 0.53, 0.35),
    (36, "ACT_5", "Instead of asking chronic worriers to stop worrying, which almost always failed, he asked them to postpone it.", 0.56, 0.42),
    (37, "ACT_5", "Participants chose one ordinary thirty-minute window each day, say five-thirty in the afternoon, sitting in the same specific chair.", 0.54, 0.38),
    (38, "ACT_5", "Whenever a worry interrupted them at ten in the morning or right before sleep, they didn't argue with it or try to erase it.", 0.54, 0.35),
    (39, "ACT_5", "They wrote three or four words on a notepad, told themselves, I'll deal with this at five-thirty, and went right back to their day.", 0.56, 0.45),
    (40, "ACT_5", "When five-thirty actually rolled around, something interesting happened. Half of the worries that felt urgent at eleven in the morning had already lost their grip. They barely seemed worth talking about anymore.", 0.56, 0.40),
    (41, "ACT_5", "And the few issues that genuinely mattered were far easier to look at calmly in daylight with a pen in hand.", 0.54, 0.38),
    (42, "ACT_5", "Scheduling worry sounds counterintuitive at first, yet giving it a small container keeps it from spilling across the rest of your day.", 0.55, 0.65),

    # ACT VI: Step a Few Feet Back (Ethan Kross, 2014)
    (43, "ACT_6", "Another quiet reason we spiral is how close we stand to our own thoughts.", 0.54, 0.45),
    (44, "ACT_6", "Think about how steady and clear you sound when a close friend calls you stressed about an awkward mistake at work.", 0.55, 0.35),
    (45, "ACT_6", "Within two minutes, you can see the whole picture: Yeah, that's uncomfortable today, but nobody's going to care a month from now.", 0.57, 0.38),
    (46, "ACT_6", "Yet when the exact same mistake happens to you, it feels ten times heavier.", 0.57, 0.48),
    (47, "ACT_6", "Psychologist Ethan Kross at the University of Michigan studied a remarkably simple shift that recreates that outside perspective.", 0.53, 0.35),
    (48, "ACT_6", "In a set of 2014 studies, people facing stressful situations were asked to reflect on them either in the first person, Why am I messing this up?, or by stepping back and using you or their own first name: Okay, what's the calmest next move you can make here?", 0.56, 0.42),
    (49, "ACT_6", "That tiny shift in phrasing measurably reduced emotional strain and helped people reason more clearly under pressure.", 0.54, 0.38),
    (50, "ACT_6", "Talking to yourself the way you'd talk to a friend doesn't magically erase a hard week. It just pulls the problem back a few feet so it stops filling your entire windshield.", 0.55, 0.65),

    # ACT VII: Shrink the Next Step
    (51, "ACT_7", "If you put all of this together, getting out of overthinking stops looking like a battle for willpower and starts looking like a simple routine.", 0.54, 0.45),
    (52, "ACT_7", "First, get the loop out of your head and onto paper. Write down the exact thing circling in your mind and the smallest concrete step you'll take tomorrow, even if it's just sending one brief message at nine in the morning.", 0.54, 0.42),
    (53, "ACT_7", "Second, ask yourself one plain question: Is there a real action I can take on this in the next ten minutes?", 0.56, 0.40),
    (54, "ACT_7", "If the answer is yes, do the smallest, messiest version of it right away. Writing one rough sentence breaks the spell faster than an hour of rehearsing a perfect one in your head.", 0.56, 0.40),
    (55, "ACT_7", "If the answer is no, add three words to your worry list for tomorrow's window and let it wait.", 0.54, 0.48),
    (56, "ACT_7", "You don't need a completely silent mind to live calmly or make good choices. People who don't overthink aren't walking around with empty heads. They just stop treating every passing thought like an emergency that demands an answer tonight.", 0.55, 0.52),
    (57, "ACT_7", "Often, the quickest way out of overthinking isn't finding the perfect thought.", 0.54, 0.38),
    (58, "ACT_7", "It's closing the notebook, turning off the lamp, and letting an unfinished question wait until morning.", 0.56, 0.85),
]


def main():
    dev = kc.get_device()
    ref = kc.ensure_ref_voice_clip()
    model = kc.load_chatterbox(dev)
    sr = model.sr

    wav_parts = []
    manifest = []
    cursor = 0.0
    t_all = time.time()

    for seg_id, act, text, exag, pause_s in SCRIPT_CHUNKS:
        chunk_wav_path = os.path.join(CHUNKS_DIR, f"seg_{seg_id:02d}.wav")
        if os.path.exists(chunk_wav_path):
            wav_np, file_sr = sf.read(chunk_wav_path, dtype="float32")
            assert file_sr == sr
            dur = len(wav_np) / sr
            print(f"[{seg_id:02d}/{len(SCRIPT_CHUNKS)}] CACHED {dur:.2f}s | {text[:60]}...", flush=True)
        else:
            t0 = time.time()
            wav_tensor = model.generate(
                text,
                audio_prompt_path=ref,
                exaggeration=exag,
                cfg_weight=0.40,
            )
            wav_np = wav_tensor.squeeze().detach().cpu().numpy().astype(np.float32)
            sf.write(chunk_wav_path, wav_np, sr)
            dur = len(wav_np) / sr
            print(f"[{seg_id:02d}/{len(SCRIPT_CHUNKS)}] {dur:.2f}s (gen {time.time()-t0:.1f}s) | {text[:60]}...", flush=True)

        seg_start = cursor
        seg_end = cursor + dur
        manifest.append({
            "id": seg_id,
            "act": act,
            "start": round(seg_start, 3),
            "end": round(seg_end, 3),
            "duration": round(dur, 3),
            "pause_after": pause_s,
            "text": text,
            "wav": chunk_wav_path,
        })
        wav_parts.append(wav_np)
        wav_parts.append(np.zeros(int(sr * pause_s), dtype=np.float32))
        cursor = seg_end + pause_s

    full_wav = np.concatenate(wav_parts)
    raw_wav = os.path.join(AUDIO_DIR, "ep03_full_voice_raw.wav")
    out_mp3 = os.path.join(AUDIO_DIR, "ep03_full_voice_14lufs.mp3")
    sf.write(raw_wav, full_wav, sr)

    subprocess.run([
        "ffmpeg", "-y", "-i", raw_wav,
        "-af", "loudnorm=I=-14.0:TP=-1.2:LRA=11",
        "-ar", "48000", "-ac", "1", "-c:a", "libmp3lame", "-b:a", "192k",
        out_mp3
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    manifest_path = os.path.join(AUDIO_DIR, "ep03_full_segments.json")
    with open(manifest_path, "w") as f:
        json.dump({
            "total_duration": round(len(full_wav) / sr, 3),
            "sample_rate": sr,
            "segments": manifest,
        }, f, indent=2)

    print(f"DONE FULL VOICEOVER: {out_mp3} ({len(full_wav)/sr:.2f}s) in {time.time()-t_all:.1f}s", flush=True)


if __name__ == "__main__":
    main()
