#!/usr/bin/env python3
"""
Kairo Spark — Episode #6 Short #1 ("How Headphones Erase Sound With Sound?!")
TRUE NATIVE 9:16 ANTI-SLOP STANDARD (Rule 19):
  - 100% FULL-BLEED 1080x1920 native portrait artwork (4 portrait 2x2 grids = 16 unique 4x HD Real-ESRGAN scenes)
  - ZERO letterbox, ZERO starry voids/borders, ZERO static top banners, ZERO Pillow UI boxes/arrows
  - Organic Sticky-Note Exec pointing down-left + "Watch the full video below." on final 2.75s
  - Governed VERIFIED_CLEAN SFX mix normalized to -14.0 LUFS / -1.0 dBTP
  - Full 8x2 16-scene QA contact sheet (qa_short01_verify.jpg)
"""

import os
import re
import sys
import json
import subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter

EP_DIR = "/Applications/code/science-knowledge/ytb-tools/episodes/ep-06-how-noise-cancelling-works"
SHORT_DIR = os.path.join(EP_DIR, "shorts")
TMP_DIR = os.path.join(SHORT_DIR, "_tmp_s01")
RAW_DIR = os.path.join(TMP_DIR, "raw")
HD_DIR = os.path.join(TMP_DIR, "hd")
FRAMES_DIR = os.path.join(TMP_DIR, "frames")
FONT_BOLD = "/Applications/code/science-knowledge/ytb-tools/public/kairo-stickman/fonts/BeVietnamPro-Bold.ttf"
SFX_DIR = "/Applications/code/science-knowledge/ytb-tools/public/kairo-stickman/sfx"
SFX_CATALOG = os.path.join(SFX_DIR, "sfx_catalog.json")

VOICE_ONLY = os.path.join(TMP_DIR, "short01_voice_only.mp3")
MIXED_AUDIO = os.path.join(TMP_DIR, "short01_mixed_14lufs.mp3")
OUT_MP4 = os.path.join(SHORT_DIR, "ep06_short01_erase_sound_with_sound.mp4")
OUT_QA = os.path.join(SHORT_DIR, "qa_short01_verify.jpg")

TOTAL_DUR = 45.350

os.makedirs(HD_DIR, exist_ok=True)
os.makedirs(FRAMES_DIR, exist_ok=True)

# Exact 16-scene native 9:16 timeline locked to Whisper words (start, end, panel_name, sub_y)
SCENES = [
    (0.000,  2.330, "v1_1.jpg", 1420),  # You're sitting on a roaring airplane.
    (2.330,  5.150, "v1_2.jpg", 1420),  # You put on a pair of headphones, press one tiny button,
    (5.150,  8.050, "v1_3.jpg", 1420),  # and suddenly—the jet engines vanish.
    (8.050, 11.300, "v1_4.jpg", 1420),  # Not muffled, not turned down—almost completely gone.
    (11.300, 12.740, "v2_1.jpg", 1420), # But here's the strange part.
    (12.740, 15.300, "v2_2.jpg", 1420), # Your headphones aren't just blocking the noise out.
    (15.300, 20.600, "v2_3.jpg", 1420), # To give you silence, they're actually pumping more noise straight into your ears—
    (20.600, 22.940, "v2_4.jpg", 1420), # built from real-time mirror waves
    (22.940, 25.720, "v3_1.jpg", 1420), # that cancel the outside world mid-air.
    (25.720, 28.780, "v3_2.jpg", 1420), # And once you see how that trick works, you'll also understand
    (28.780, 31.680, "v3_3.jpg", 1420), # why your headphones can erase a jet engine,
    (31.680, 34.200, "v3_4.jpg", 1420), # yet still can't mute the guy talking next to you.
    (34.200, 37.780, "v4_1.jpg", 1420), # The answer comes down to a half-inch speed race inside your ear,
    (37.780, 39.300, "v4_2.jpg", 1420), # a hidden second microphone,
    (39.300, 42.600, "v4_3.jpg", 1420), # and a blueprint drawn on a 1978 airplane napkin.
    (42.600, TOTAL_DUR, "v4_4.jpg", 1420), # Watch the full video below.
]

# Punchy 2-5 word native Shorts subtitle pops (exact millisecond sync to Whisper alignment!)
SUB_POPS = [
    (0.000,  2.330, "You're sitting on a roaring airplane."),
    (2.330,  3.770, "You put on headphones,"),
    (3.770,  5.150, "press one tiny button,"),
    (5.150,  6.380, "and suddenly—"),
    (6.380,  8.050, "the jet engines vanish."),
    (8.050,  9.850, "Not muffled, not turned down—"),
    (9.850, 11.300, "almost completely gone."),
    (11.300, 12.740, "But here's the strange part."),
    (12.740, 15.300, "Your headphones aren't just blocking noise."),
    (15.300, 16.680, "To give you silence,"),
    (16.680, 18.680, "they're pumping MORE noise"),
    (18.680, 20.600, "straight into your ears—"),
    (20.600, 22.940, "built from real-time mirror waves"),
    (22.940, 25.720, "that cancel the outside world mid-air."),
    (25.720, 27.680, "Once you see how that works,"),
    (27.680, 28.780, "you'll understand"),
    (28.780, 31.680, "why they can erase a jet engine,"),
    (31.680, 34.200, "yet can't mute the guy next to you."),
    (34.200, 35.400, "It all comes down to"),
    (35.400, 37.780, "a half-inch speed race in your ear,"),
    (37.780, 39.300, "a hidden second microphone,"),
    (39.300, 42.600, "and a 1978 airplane napkin."),
    (42.600, TOTAL_DUR, "Watch the full video below."),
]

# Governed VERIFIED_CLEAN SFX cues (time, file, tier, trim_start, max_dur, reason)
SFX_CUES = [
    (0.05,  "136_airplane_cabin_drone.mp3",  "t3",      0.00, 4.45, "Subtle -37dBFS jet cabin roar fading out cleanly at CLICK"),
    (4.55,  "76_light_switch_click.mp3",     "t2",      0.00, 0.13, "Crisp CLICK! as finger presses glowing cyan ANC button"),
    (6.00,  "108_power_down_mute_sweep.mp3", "t2_soft", 0.13, 0.72, "Smooth mute drop as roaring jet engines vanish into calm"),
    (13.85, "04_stamp_red_x.mp3",            "t2_soft", 0.00, 0.45, "Giant red X slamming over brick wall NOT JUST BLOCKING"),
    (17.25, "05_record_scratch.mp3",         "t2_soft", 0.06, 0.52, "Plot-twist vinyl scratch on MORE NOISE?! earcup cutaway"),
    (21.20, "104_digital_signal_hum.mp3",    "t1",      0.34, 0.75, "Pure electronic tone under glowing inverted MIRROR WAVES"),
    (23.50, "119_deadbolt_lock_snap.mp3",    "t2_soft", 0.10, 0.42, "Crisp phase-lock snap as +1 + (-1) = 0 goes flat green"),
    (26.50, "03_ding_eureka.mp3",            "t2_soft", 0.10, 0.62, "Bright eureka ding as lightbulb glows over Sticky-Note Exec"),
    (30.25, "16_correct_chime.mp3",          "t2_soft", 0.05, 0.55, "Clean chime on JET ENGINE: ERASED green checkmark"),
    (34.90, "14_swoosh_fast.mp3",            "t2_soft", 0.00, 0.36, "High-speed swoosh as rocket and chip race 0.5 INCH RACE!"),
    (37.90, "106_sonar_satellite_ping.mp3",  "t1",      0.00, 0.65, "Emerald sonar ping on HIDDEN MIC #2 inside earbud cutaway"),
    (40.00, "11_pencil_write.mp3",           "t1",      0.18, 1.05, "Fountain pen sketching opposite waves on 1978 NAPKIN"),
    (43.25, "100_calm_chime_end.mp3",        "t2_soft", 0.10, 1.55, "Warm wind chime as Sticky-Note Exec points down-left to full video"),
]

HIGHLIGHTS = {
    "airplane", "headphones", "button", "suddenly", "jet", "engines", "vanish", "gone",
    "strange", "blocking", "noise", "silence", "more", "ears", "mirror", "waves", "cancel",
    "mid-air", "erase", "mute", "guy", "half-inch", "speed", "race", "ear", "hidden",
    "second", "microphone", "1978", "napkin", "watch", "full", "video", "below",
}

PORTRAIT_LIFT = {}


def validate_sfx():
    cat = json.load(open(SFX_CATALOG))
    by_file = {it["file"]: it for it in cat["items"]}
    discrete = []
    last = {}
    for t, fn, tier, ts, md, reason in sorted(SFX_CUES, key=lambda x: x[0]):
        assert fn in by_file, f"NOT IN CATALOG: {fn}"
        meta = by_file[fn]
        assert meta.get("auditioned") is True and meta.get("status") == "VERIFIED_CLEAN", f"UNAUDITIONED: {fn}"
        assert len(reason) >= 12
        if fn in last:
            assert t - last[fn] >= meta.get("cooldownSec", 18), f"COOLDOWN: {fn}"
        last[fn] = t
        if tier != "t3":
            if discrete:
                assert t - discrete[-1] >= 1.2, f"STACKED ({t - discrete[-1]:.2f}s) at {t}s {fn}"
            discrete.append(t)
    print(f"SFX GOVERNANCE PASSED: {len(discrete)} discrete + {len(SFX_CUES)-len(discrete)} ambience, 100% VERIFIED_CLEAN!", flush=True)


def probe_sfx(path, trim_start=0.0, use_dur=None):
    af = f"atrim={trim_start:.3f}" + (f":{trim_start + use_dur:.3f}" if use_dur else "") + ",asetpts=PTS-STARTPTS,volumedetect"
    r = subprocess.run(["ffmpeg", "-i", path, "-af", af, "-f", "null", "-"], capture_output=True, text=True)
    m_mean = re.search(r"mean_volume:\s*([-\d.]+)", r.stderr)
    m_max = re.search(r"max_volume:\s*([-\d.]+)", r.stderr)
    m_dur = re.search(r"Duration:\s*(\d+):(\d+):([\d.]+)", r.stderr)
    dur = int(m_dur.group(1)) * 3600 + int(m_dur.group(2)) * 60 + float(m_dur.group(3)) if m_dur else 1.0
    return max(0.05, dur - trim_start), (float(m_mean.group(1)) if m_mean else -20.0), (float(m_max.group(1)) if m_max else -3.0)


def compute_gain(tier, mean_db, max_db):
    if tier == "t3":
        return round(max(-34.0, min(-3.0, -37.0 - mean_db)), 1)
    if tier == "t2":
        return round(max(-24.0, min(6.0, -10.5 - max_db)), 1)
    if tier == "t2_soft":
        return round(max(-24.0, min(6.0, -14.0 - max_db)), 1)
    return round(max(-24.0, min(6.0, -15.5 - max_db)), 1)


def mix_audio():
    validate_sfx()
    cmd = ["ffmpeg", "-y", "-i", VOICE_ONLY]
    valid = []
    for t, fn, tier, ts, md, reason in SFX_CUES:
        p = os.path.join(SFX_DIR, fn)
        avail, smean, smax = probe_sfx(p, ts, md)
        udur = min(md, avail)
        gdb = compute_gain(tier, smean, smax)
        cmd.extend(["-i", p])
        valid.append((t, fn, tier, ts, udur, gdb))

    filters = [f"[0:a]aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur={TOTAL_DUR:.3f}[v]"]
    ins = ["[v]"]
    for i, (t, fn, tier, ts, udur, gdb) in enumerate(valid, 1):
        d_ms = max(0, int(round(t * 1000)))
        fin = min(0.35, round(udur * 0.15, 3)) if tier == "t3" else min(0.02, round(udur * 0.10, 3))
        fout = min(0.45, round(udur * 0.20, 3)) if tier == "t3" else min(0.14, round(udur * 0.25, 3))
        fst = max(0.01, round(udur - fout, 3))
        filters.append(
            f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,"
            f"atrim={ts:.3f}:{ts + udur:.3f},asetpts=PTS-STARTPTS,"
            f"afade=t=in:st=0:d={fin:.3f},afade=t=out:st={fst:.3f}:d={fout:.3f},"
            f"volume={gdb:+.1f}dB,adelay={d_ms}|{d_ms}[s{i}]"
        )
        ins.append(f"[s{i}]")
    filters.append(f"{''.join(ins)}amix=inputs={len(ins)}:duration=first:dropout_transition=0:normalize=0,loudnorm=I=-14.0:TP=-1.0:LRA=11[aout]")
    cmd.extend(["-filter_complex", ";".join(filters), "-map", "[aout]", "-c:a", "libmp3lame", "-b:a", "192k", "-t", f"{TOTAL_DUR:.3f}", MIXED_AUDIO])
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print("Mixed governed Short audio ->", MIXED_AUDIO, flush=True)


def upscale_16_panels():
    sys.path.insert(0, "/Applications/code/science-knowledge/ytb-tools/scripts")
    import kairo_realesrgan_hd as kr

    todo = [f for f in sorted(os.listdir(RAW_DIR)) if f.endswith(".jpg") and not os.path.exists(os.path.join(HD_DIR, f))]
    if not todo:
        print("All 16 HD portrait panels already upscaled!", flush=True)
        return
    model, dev = kr.load_model("mps", dn=0.50)
    for fn in todo:
        im = Image.open(os.path.join(RAW_DIR, fn)).convert("RGB")
        out = kr.upscale_pil(im, model, dev, target_size=(1080, 1920))
        out.save(os.path.join(HD_DIR, fn), "JPEG", quality=95, subsampling=0)
    print(f"Upscaled {len(todo)} portrait panels to 1080x1920 on {dev}!", flush=True)


def burn_native_short_sub(img, text, center_y=1420):
    if not text or not text.strip():
        return img
    font = ImageFont.truetype(FONT_BOLD, 62)
    words = text.strip().split()
    max_w = 820
    tmp_d = ImageDraw.Draw(Image.new("RGBA", (10, 10)))

    lines, cur = [], []
    for w in words:
        test = " ".join(cur + [w])
        if cur and tmp_d.textlength(test, font=font) > max_w:
            lines.append(cur)
            cur = [w]
        else:
            cur.append(w)
    if cur:
        lines.append(cur)

    base = img.convert("RGBA")
    sh = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
    tx = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
    ds, dt = ImageDraw.Draw(sh), ImageDraw.Draw(tx)

    line_h = 76
    start_y = center_y - (len(lines) * line_h) // 2
    cx_safe = 505

    for li, lwords in enumerate(lines):
        ls = " ".join(lwords)
        bb = dt.textbbox((0, 0), ls, font=font)
        x = cx_safe - (bb[2] - bb[0]) // 2
        y = start_y + li * line_h
        ds.text((x, y + 5), ls, font=font, fill=(0, 0, 0, 225), stroke_width=14, stroke_fill=(0, 0, 0, 225))
        sp = dt.textlength(" ", font=font)
        for tok in lwords:
            cw = tok.lower().strip(".,?!:;\"'—()")
            col = (255, 226, 98, 255) if cw in HIGHLIGHTS else (255, 255, 255, 255)
            dt.text((x, y), tok, font=font, fill=col, stroke_width=7, stroke_fill=(6, 10, 16, 255))
            x += dt.textlength(tok, font=font) + sp

    out = Image.alpha_composite(base, sh.filter(ImageFilter.GaussianBlur(radius=14)))
    return Image.alpha_composite(out, tx).convert("RGB")


def main():
    upscale_16_panels()
    mix_audio()

    cuts = sorted(set(
        [round(s[0], 3) for s in SCENES] + [round(s[1], 3) for s in SCENES] +
        [round(b[0], 3) for b in SUB_POPS] + [round(b[1], 3) for b in SUB_POPS]
    ))

    def scene_at(t):
        for s0, s1, fn, cy in SCENES:
            if s0 - 1e-6 <= t < s1 - 1e-6:
                return fn, cy
        return SCENES[-1][2], SCENES[-1][3]

    def sub_at(t):
        for b0, b1, txt in SUB_POPS:
            if b0 - 1e-6 <= t < b1 - 1e-6:
                return txt
        return ""

    concat_lines = []
    scene_rep = {}
    fidx = 0
    for i in range(len(cuts) - 1):
        t0, t1 = cuts[i], cuts[i + 1]
        dur = round(t1 - t0, 3)
        if dur < 0.04:
            continue
        mid = (t0 + t1) / 2.0
        sfn, cy = scene_at(mid)
        stxt = sub_at(mid)
        fidx += 1
        im = Image.open(os.path.join(HD_DIR, sfn)).convert("RGB")
        if sfn in PORTRAIT_LIFT:
            lift = PORTRAIT_LIFT[sfn]
            nh = 1920 - lift
            nw = int(round(1080 * (nh / 1920.0)))
            scaled = im.resize((nw, nh), Image.Resampling.LANCZOS)
            ox = (1080 - nw) // 2
            canvas = Image.new("RGB", (1080, 1920))
            canvas.paste(scaled, (ox, 0))
            if ox > 0:
                canvas.paste(scaled.crop((0, 0, 2, nh)).resize((ox, nh), Image.Resampling.BILINEAR), (0, 0))
                canvas.paste(scaled.crop((nw - 2, 0, nw, nh)).resize((1080 - ox - nw, nh), Image.Resampling.BILINEAR), (ox + nw, 0))
            canvas.paste(canvas.crop((0, nh - 3, 1080, nh)).resize((1080, lift), Image.Resampling.BILINEAR), (0, nh))
            im = canvas
        im_sub = burn_native_short_sub(im, stxt, center_y=cy)
        fp = os.path.join(FRAMES_DIR, f"f_{fidx:03d}.jpg")
        im_sub.save(fp, quality=94)
        if sfn not in scene_rep:
            scene_rep[sfn] = fp
        concat_lines.append(f"file '{fp}'")
        concat_lines.append(f"duration {dur:.3f}")
    concat_lines.append(f"file '{os.path.join(FRAMES_DIR, f'f_{fidx:03d}.jpg')}'")

    cpath = os.path.join(TMP_DIR, "concat_s01.txt")
    with open(cpath, "w") as f:
        f.write("\n".join(concat_lines) + "\n")

    subprocess.run([
        "ffmpeg", "-y",
        "-f", "concat", "-safe", "0", "-i", cpath,
        "-i", MIXED_AUDIO,
        "-vf", "fps=30,scale=1080:1920,setsar=1,format=yuv420p",
        "-c:v", "libx264", "-preset", "medium", "-crf", "16",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
        "-t", f"{TOTAL_DUR:.3f}",
        "-movflags", "+faststart",
        OUT_MP4,
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    tw, th = 270, 480
    sheet = Image.new("RGB", (8 * tw, 2 * th), (16, 18, 22))
    ds = ImageDraw.Draw(sheet)
    fl = ImageFont.truetype(FONT_BOLD, 15)
    for idx, (s0, s1, sfn, _) in enumerate(SCENES):
        r, c = divmod(idx, 8)
        fp = scene_rep.get(sfn)
        if fp:
            sheet.paste(Image.open(fp).resize((tw, th), Image.Resampling.LANCZOS), (c * tw, r * th))
            ds.rectangle([c * tw + 3, r * th + 3, c * tw + 150, r * th + 24], fill=(0, 0, 0))
            ds.text((c * tw + 6, r * th + 4), f"#{idx+1:02d} {sfn[:-4]} ({s1-s0:.1f}s)", font=fl, fill=(255, 226, 98))
    sheet.save(OUT_QA, quality=92)
    print(f"DONE NATIVE 9:16 EP6 SHORT #1 -> {OUT_MP4} ({TOTAL_DUR:.2f}s) | QA -> {OUT_QA}", flush=True)


if __name__ == "__main__":
    main()
