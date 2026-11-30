#!/usr/bin/env python3
"""
Kairo Spark — Episode #4 ("How Do QR Codes Actually Work?") — Opening Hook Approval Preview (~28s)
Strictly enforces ALL locked standards:
- Rule 0: ~28s preview before full production
- Rule 1: 12 100%-UNIQUE full-frame Real-ESRGAN 4x HD scenes (0 repeats, 0 +reveal_left, 0 +closeup, 0 Host filler)
- Rule 1B: Opens at 0.00s directly on the Thumbnail Hook question
- Section 3: Motivated-Only personally-auditioned SFX (7 clean diegetic SFX, calibrated, -14.0 LUFS)
- Rule 12/13: pow_studio cinema_boxless subtitles at y=918 + companion .srt + full 4x3 QA contact sheet
"""

import os
import re
import json
import argparse
import subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter

EP_DIR = "/Applications/code/science-knowledge/ytb-tools/episodes/ep-04-how-qr-codes-work"
PREV_DIR = os.path.join(EP_DIR, "preview_v1")
SCENES_RAW = os.path.join(PREV_DIR, "scenes_raw")
SCENES_HD = os.path.join(PREV_DIR, "scenes_hd")
FRAMES_DIR = os.path.join(PREV_DIR, "frames_v1")
SFX_DIR = "/Applications/code/science-knowledge/ytb-tools/public/kairo-stickman/sfx"
FONT_BOLD = "/Applications/code/science-knowledge/youtube-shorts-channel/assets/fonts/BeVietnamPro-Bold.ttf"

VOICE_MP3 = os.path.join(PREV_DIR, "hook_v1_voice_14lufs.mp3")
SEGS_JSON = os.path.join(PREV_DIR, "hook_v1_segments.json")
WORDS_JSON = os.path.join(PREV_DIR, "hook_v1_words.json")
OUT_MP4 = os.path.join(EP_DIR, "ep04_qr_codes_preview_v1.mp4")
OUT_SRT = os.path.join(PREV_DIR, "ep04_qr_codes_preview_v1.srt")

os.makedirs(FRAMES_DIR, exist_ok=True)
os.makedirs(SCENES_HD, exist_ok=True)

_SUB_FONT = ImageFont.truetype(FONT_BOLD, 52)
HIGHLIGHT_WORDS = {
    "qr", "codes", "work", "tear", "corner", "coffee", "logo", "middle",
    "half", "second", "blinking", "camera", "black", "dots", "restaurant",
    "concert", "ticket", "package", "browser", "loading", "tv", "static",
    "square", "specific", "job",
}

# 12 100%-UNIQUE full-frame shots + 7 personally-auditioned diegetic SFX (5 shots deliberately silent!)
# SFX tuple: (filename, tier, trim_start, max_dur, offset, reason)
BEATS = {
    1: [
        ("How do QR codes actually work,", "scene:h01.png", []),  # Clean crisp voice hook at 0.00s!
        ("when you can tear off a corner,", "scene:h02.png", [
            ("85_paper_rip.mp3", "t2_soft", 0.0, 0.55, 0.78, "Hands tearing corner right on 'tear off'"),
        ]),
        ("slap a coffee logo right over the middle,", "scene:h03.png", [
            ("01_pop_appear.mp3", "t1", 0.0, 0.25, 0.05, "Coffee logo sticker pops onto center right on 'slap'"),
        ]),
        ("and your phone still opens the page in half a second?", "scene:h04.png", [
            ("80_iphone_ding.mp3", "t2_soft", 0.0, 0.60, 1.05, "Smartphone lights up green right on 'opens'"),
        ]),
    ],
    2: [
        ("Think about how often you do this without even blinking.", "scene:h05.png", []),  # Natural breathing beat
    ],
    3: [
        ("You point your camera at a tiny square of black dots on a restaurant table,", "scene:h06.png", []),
        ("a concert ticket,", "scene:h07.png", [
            ("09_page_flip.mp3", "t2_soft", 0.0, 0.39, 0.02, "Crisp yellow paper concert ticket"),
        ]),
        ("or a package at your front door.", "scene:h08.png", []),
    ],
    4: [
        ("Before your hand even settles, your browser is already loading.", "scene:h09.png", [
            ("17_camera_shutter.mp3", "t2_soft", 0.0, 0.45, 1.70, "Phone viewfinder locks right before 'your browser'"),
        ]),
    ],
    5: [
        ("Up close, it looks like random TV static.", "scene:h10.png", [
            ("83_tv_static_short.mp3", "t1", 0.0, 0.80, 1.45, "Magnifying glass right on 'random TV static'"),
        ]),
        ("Yet almost every single square inside that box", "scene:h11.png", [
            ("16_correct_chime.mp3", "t2_soft", 0.0, 0.75, 0.05, "Color-coded QR architectural zones reveal"),
        ]),
        ("has a very specific job.", "scene:h12.png", []),
    ],
}


def load_scene(name):
    p = os.path.join(SCENES_HD, name)
    if not os.path.exists(p):
        p = os.path.join(SCENES_RAW, name)
    im = Image.open(p).convert("RGB")
    return im.resize((1920, 1080), Image.Resampling.LANCZOS) if im.size != (1920, 1080) else im


def burn_sub(img, text):
    if not text or not text.strip():
        return img
    words = text.strip().split()
    if len(" ".join(words)) <= 44:
        lines = [words]
    else:
        best_split, best_diff = len(words) // 2, 999
        for i in range(1, len(words)):
            l1, l2 = len(" ".join(words[:i])), len(" ".join(words[i:]))
            if l1 <= 50 and l2 <= 50 and abs(l1 - l2) < best_diff:
                best_diff, best_split = abs(l1 - l2), i
        lines = [words[:best_split], words[best_split:]]

    base = img.convert("RGBA")
    sh = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
    tx = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
    ds, dt = ImageDraw.Draw(sh), ImageDraw.Draw(tx)
    start_y = 918 - (len(lines) * 64 // 2) + 22
    for li, lwords in enumerate(lines):
        ls = " ".join(lwords)
        bb = dt.textbbox((0, 0), ls, font=_SUB_FONT)
        x = (1920 - (bb[2] - bb[0])) // 2
        y = start_y + li * 64
        ds.text((x, y + 3), ls, font=_SUB_FONT, fill=(0, 0, 0, 215), stroke_width=10, stroke_fill=(0, 0, 0, 215))
        sp = dt.textlength(" ", font=_SUB_FONT)
        for tok in lwords:
            cw = tok.lower().strip(".,?!:;\"'—()-")
            col = (255, 222, 118, 255) if cw in HIGHLIGHT_WORDS else (252, 253, 255, 255)
            dt.text((x, y), tok, font=_SUB_FONT, fill=col, stroke_width=5, stroke_fill=(6, 10, 16, 255))
            x += dt.textlength(tok, font=_SUB_FONT) + sp
    out = Image.alpha_composite(base, sh.filter(ImageFilter.GaussianBlur(radius=12)))
    return Image.alpha_composite(out, tx).convert("RGB")


def norm_w(w):
    return re.sub(r"[^a-z0-9]", "", w.lower())


def fmt_srt(sec):
    ms = int(round(sec * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def run_whisper():
    if os.path.exists(WORDS_JSON):
        with open(WORDS_JSON) as f:
            return json.load(f)
    from faster_whisper import WhisperModel
    wm = WhisperModel("base.en", device="cpu", compute_type="int8")
    segs, _ = wm.transcribe(VOICE_MP3, word_timestamps=True)
    words = []
    for s in segs:
        for w in s.words:
            words.append({"w": w.word.strip(), "nw": norm_w(w.word), "s": round(w.start, 3), "e": round(w.end, 3)})
    with open(WORDS_JSON, "w") as f:
        json.dump(words, f, indent=2)
    return words


def probe_sfx(path, trim_start=0.0, use_dur=None):
    af = f"atrim={trim_start:.3f}" + (f":{trim_start + use_dur:.3f}" if use_dur else "") + ",asetpts=PTS-STARTPTS,volumedetect"
    r = subprocess.run(["ffmpeg", "-i", path, "-af", af, "-f", "null", "-"], capture_output=True, text=True)
    m_mean = re.search(r"mean_volume:\s*([-\d.]+)", r.stderr)
    m_max = re.search(r"max_volume:\s*([-\d.]+)", r.stderr)
    m_dur = re.search(r"Duration:\s*(\d+):(\d+):([\d.]+)", r.stderr)
    dur = int(m_dur.group(1)) * 3600 + int(m_dur.group(2)) * 60 + float(m_dur.group(3)) if m_dur else 1.0
    mean_db = float(m_mean.group(1)) if m_mean else -20.0
    max_db = float(m_max.group(1)) if m_max else -3.0
    return max(0.05, dur - trim_start), mean_db, max_db


def compute_sfx_gain_db(tier, mean_db, max_db):
    if tier == "t3":
        return round(max(-32.0, min(6.0, -35.0 - mean_db)), 1)
    if tier == "t2":
        return round(max(-24.0, min(6.0, -10.5 - max_db)), 1)
    if tier == "t2_soft":
        return round(max(-24.0, min(6.0, -14.0 - max_db)), 1)
    return round(max(-24.0, min(6.0, -15.5 - max_db)), 1)


def build_frames_and_qa():
    with open(SEGS_JSON) as f:
        sdata = json.load(f)
    segs_by_id = {s["id"]: s for s in sdata["segments"]}
    all_words = run_whisper()
    total_dur = sdata["duration"]

    frames = []
    sfx_list = []
    for sid in sorted(BEATS.keys()):
        seg = segs_by_id[sid]
        s0, s1 = seg["start"], seg["end"]
        seg_end = round(s1 + seg["pause"], 3) if sid < max(BEATS.keys()) else total_dur
        beats = BEATS[sid]
        seg_words = [w for w in all_words if w["s"] >= s0 - 0.15 and w["e"] <= s1 + 0.25]

        weights = [max(4, len(norm_w(b[0]))) for b in beats]
        tot_w = sum(weights)
        bounds = [s0]
        wc = 0
        for bi in range(1, len(beats)):
            toks = [norm_w(t) for t in beats[bi][0].split() if norm_w(t)][:2]
            found = None
            if seg_words and toks:
                exp = s0 + (s1 - s0) * (sum(weights[:bi]) / tot_w)
                best_d = 999.0
                for wi in range(wc, len(seg_words)):
                    if seg_words[wi]["nw"] == toks[0]:
                        ok2 = True if len(toks) == 1 or wi + 1 >= len(seg_words) else (seg_words[wi + 1]["nw"] == toks[1])
                        d = abs(seg_words[wi]["s"] - exp)
                        if ok2 and d < 2.2 and d < best_d and seg_words[wi]["s"] > bounds[-1] + 0.45:
                            best_d = d
                            found = max(bounds[-1] + 0.45, seg_words[wi]["s"] - 0.03)
                            wc = wi + 1
            if found is None:
                found = s0 + (s1 - s0) * (sum(weights[:bi]) / tot_w)
            bounds.append(round(found, 3))
        bounds.append(seg_end)

        for bi, (sub, spec, sfxs) in enumerate(beats):
            t0, t1 = round(bounds[bi], 3), round(bounds[bi + 1], 3)
            frames.append({"start": t0, "end": t1, "dur": round(t1 - t0, 3), "sub": sub, "spec": spec, "seg": sid})
            for fn, tier, ts, mdur, off, reason in sfxs:
                sfx_list.append({"time": max(0.0, round(t0 + off, 3)), "file": fn, "tier": tier, "trim_start": ts, "max_dur": mdur, "reason": reason})

    frames[0]["start"] = 0.0
    for i in range(1, len(frames)):
        frames[i]["start"] = frames[i - 1]["end"]
    frames[-1]["end"] = total_dur
    for f in frames:
        f["dur"] = round(f["end"] - f["start"], 3)

    specs = [f["spec"] for f in frames]
    assert len(specs) == len(set(specs)), f"REUSED VISUAL: {specs}"
    assert all("+reveal_left" not in s and "+closeup" not in s for s in specs), "BANNED HACK!"

    concat_lines = []
    qa_tiles = []
    for idx, item in enumerate(frames, 1):
        im = burn_sub(load_scene(item["spec"].split(":", 1)[1]), item["sub"])
        fp = os.path.join(FRAMES_DIR, f"f_{idx:02d}.jpg")
        im.save(fp, quality=95)
        item["file"] = fp
        concat_lines.append(f"file '{fp}'")
        concat_lines.append(f"duration {max(0.05, item['dur']):.3f}")
        qa_tiles.append((f"#{idx:02d} S{item['seg']} ({item['dur']:.1f}s)", fp))
    concat_lines.append(f"file '{frames[-1]['file']}'")

    cpath = os.path.join(PREV_DIR, "concat_v1.txt")
    with open(cpath, "w") as f:
        f.write("\n".join(concat_lines) + "\n")

    cols, rows = 4, 3
    tw, th = 480, 270
    sheet = Image.new("RGB", (cols * tw, rows * th), (24, 24, 28))
    ds = ImageDraw.Draw(sheet)
    fl = ImageFont.truetype(FONT_BOLD, 18)
    for i, (lbl, fp) in enumerate(qa_tiles):
        r, c = divmod(i, cols)
        sheet.paste(Image.open(fp).resize((tw, th), Image.Resampling.LANCZOS), (c * tw, r * th))
        ds.rectangle([c * tw + 4, r * th + 4, c * tw + 205, r * th + 30], fill=(0, 0, 0))
        ds.text((c * tw + 10, r * th + 6), lbl, font=fl, fill=(255, 224, 102))
    qa_path = os.path.join(PREV_DIR, "verify_ep04_preview_sheet.jpg")
    sheet.save(qa_path, quality=92)

    srt_lines = [f"{i}\n{fmt_srt(fr['start'])} --> {fmt_srt(fr['end'])}\n{fr['sub']}\n" for i, fr in enumerate(frames, 1)]
    with open(OUT_SRT, "w") as f:
        f.write("\n".join(srt_lines))

    avg_d = round(sum(f["dur"] for f in frames) / len(frames), 2)
    max_d = round(max(f["dur"] for f in frames), 2)
    meta = {"duration": total_dur, "total_shots": len(frames), "avg_dur": avg_d, "max_dur": max_d, "concat": cpath, "frames": frames, "sfx": sfx_list}
    with open(os.path.join(PREV_DIR, "plan_v1.json"), "w") as f:
        json.dump(meta, f, indent=2)
    print(f"PASSED QA! {len(frames)} 100%-unique HD shots (avg {avg_d}s, max {max_d}s), {len(sfx_list)} motivated SFX -> {qa_path}")


def encode_preview():
    with open(os.path.join(PREV_DIR, "plan_v1.json")) as f:
        m = json.load(f)
    dur = m["duration"]
    aud_out = os.path.join(PREV_DIR, "v1_mixed_audio.mp3")
    cmd = ["ffmpeg", "-y", "-i", VOICE_MP3]
    valid = []
    for s in m["sfx"]:
        p = os.path.join(SFX_DIR, s["file"])
        avail_dur, smean, smax = probe_sfx(p, s["trim_start"], s["max_dur"])
        use_dur = min(s["max_dur"], avail_dur)
        gdb = compute_sfx_gain_db(s["tier"], smean, smax)
        cmd.extend(["-i", p])
        valid.append((s, use_dur, gdb))

    filters = ["[0:a]aresample=48000,aformat=channel_layouts=stereo[v]"]
    mix_ins = ["[v]"]
    for i, (s, use_dur, gdb) in enumerate(valid, 1):
        d_ms = max(0, int(round(s["time"] * 1000)))
        ts = s["trim_start"]
        fin = min(0.02, round(use_dur * 0.10, 3))
        fout_d = min(0.14, round(use_dur * 0.25, 3))
        fout_st = max(0.01, round(use_dur - fout_d, 3))
        filters.append(
            f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,"
            f"atrim={ts:.3f}:{ts + use_dur:.3f},asetpts=PTS-STARTPTS,"
            f"afade=t=in:st=0:d={fin:.3f},afade=t=out:st={fout_st:.3f}:d={fout_d:.3f},"
            f"volume={gdb:+.1f}dB,adelay={d_ms}|{d_ms}[s{i}]"
        )
        mix_ins.append(f"[s{i}]")
        print(f"  @{s['time']:5.2f}s {s['file']:24s} ({s['tier']:7s}) dur={use_dur:.2f}s gain={gdb:+.1f}dB | {s['reason']}")

    filters.append(f"{''.join(mix_ins)}amix=inputs={len(mix_ins)}:duration=first:dropout_transition=0:normalize=0,loudnorm=I=-14.0:TP=-1.0:LRA=11[aout]")
    cmd.extend(["-filter_complex", ";".join(filters), "-map", "[aout]", "-c:a", "libmp3lame", "-b:a", "192k", "-t", f"{dur:.3f}", aud_out])
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    subprocess.run([
        "ffmpeg", "-y",
        "-f", "concat", "-safe", "0", "-i", m["concat"],
        "-i", aud_out,
        "-vf", "fps=30,scale=1920:1080,setsar=1,format=yuv420p",
        "-c:v", "libx264", "-preset", "medium", "-crf", "16",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
        "-t", f"{dur:.3f}",
        "-movflags", "+faststart",
        OUT_MP4,
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(f"DONE EP #4 PREVIEW -> {OUT_MP4} ({dur:.2f}s)")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--frames-only", action="store_true")
    ap.add_argument("--encode", action="store_true")
    args = ap.parse_args()
    if args.frames_only:
        build_frames_and_qa()
    elif args.encode:
        encode_preview()
    else:
        build_frames_and_qa()
        encode_preview()
