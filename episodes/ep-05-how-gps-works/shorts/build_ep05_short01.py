#!/usr/bin/env python3
"""
Kairo Spark — Episode #5 Short #1 (v2 — TRUE NATIVE 9:16 ANTI-SLOP STANDARD, Rule 19)
  - 100% FULL-BLEED 1080x1920 native portrait artwork (4 portrait 2x2 grids = 16 unique HD vertical scenes)
  - ZERO letterbox, ZERO fake borders/starry voids, ZERO permanent static top banner, ZERO Pillow UI pills/arrows
  - Crisp word-level native Shorts subtitles (3-5 words/pop via faster-whisper, safe zone y=1360, x=90..910)
  - Reuses exact verified 44.8s Short audio (Ep #5 Master Hook+Offline + local Chatterbox Einstein Open Loop)
"""

import os
import re
import sys
import json
import shutil
import subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter

EP_DIR = "/Applications/code/science-knowledge/ytb-tools/episodes/ep-05-how-gps-works"
SHORT_DIR = os.path.join(EP_DIR, "shorts")
TMP_DIR = os.path.join(SHORT_DIR, "_tmp_v2")
ART_DIR = "/Users/admin/.gemini/antigravity/brain/9c914627-c4fa-4486-ab2e-ea9740fd1166"
FONT_BOLD = "/Applications/code/science-knowledge/ytb-tools/public/kairo-stickman/fonts/BeVietnamPro-Bold.ttf"

OUT_MP4 = os.path.join(SHORT_DIR, "ep05_short01_airplane_mode_gps.mp4")
OUT_QA = os.path.join(SHORT_DIR, "qa_short01_verify.jpg")
AUDIO_SAVED = os.path.join(SHORT_DIR, "ep05_short01_audio.m4a")

os.makedirs(TMP_DIR, exist_ok=True)

GRIDS = {
    "v1": "ep05_s01_v1_1795685530626.jpg",
    "v2": "ep05_s01_v2_1795685533869.jpg",
    "v3": "ep05_s01_v3_1795685592454.jpg",
    "v4": "ep05_s01_v4_1795685539858.jpg",
}

# Exact 16-scene native 9:16 timeline synced to the 44.80s Short audio!
# (start_sec, end_sec, panel_name, subtitle_y)
SCENES = [
    (0.000,  3.095, "v1_1.jpg", 1445),  # Your phone knows exactly where you are.
    (3.095,  4.710, "v1_2.jpg", 1445),  # Even in the middle of the ocean.
    (4.710,  6.695, "v1_3.jpg", 1455),  # Even with airplane mode on.
    (6.695,  8.715, "v1_4.jpg", 1485),  # If GPS doesn't need the internet,
    (8.715, 10.395, "v2_1.jpg", 1445),  # why does your map screen turn blank
    (10.395, 12.555, "v2_2.jpg", 1465), # the moment you lose cell service?
    (12.555, 15.955, "v2_3.jpg", 1455), # Because GPS only hands your phone raw coordinates—
    (15.955, 19.875, "v2_4.jpg", 1455), # latitude, longitude, and elevation straight from space.
    (19.875, 23.875, "v3_1.jpg", 1455), # The roads, street names, and live traffic are separate map files
    (23.875, 25.915, "v3_2.jpg", 1445), # downloaded through your data plan.
    (25.915, 29.155, "v3_3.jpg", 1455), # If you save an offline map before a hike or a flight,
    (29.155, 31.695, "v3_4.jpg", 1455), # flip on airplane mode, and open the app,
    (31.695, 34.415, "v4_1.jpg", 1445), # that little blue dot will still glide down every road
    (34.415, 36.535, "v4_2.jpg", 1445), # without a single bar of signal.
    (36.535, 42.360, "v4_3.jpg", 1465), # Even crazier—those satellites still need Albert Einstein's physics just to stay accurate.
    (42.360, 44.770, "v4_4.jpg", 1455), # Watch the full video below.
]

# Seamless upward lift (px) on vertical panels whose built-in labels sit near y=1350..1500
PORTRAIT_LIFT = {
    "v1_3.jpg": 175,  # Lift crossed cell bars cleanly above y=1455 subtitle
    "v1_4.jpg": 300,  # Lift torn map + "MAP TILES ✕" cleanly above y=1485 subtitle
    "v2_3.jpg": 175,  # Lift "37.77°N, 122.41°W" cleanly above y=1455 subtitle
    "v2_4.jpg": 185,  # Lift "ELEVATION" pill cleanly above y=1455 subtitle
    "v4_3.jpg": 145,  # Scale cleanly so full GPS satellite stays 100% intact AND E=mc² clears subtitle!
}

# Clean punchy Shorts subtitle pops (EXACT 3-decimal scene boundary lock -> ZERO carry-over flicker!)
SUB_POPS = [
    (0.000,  1.450, "Your phone knows"),
    (1.450,  3.095, "exactly where you are."),
    (3.095,  4.710, "Even in the middle of the ocean."),
    (4.710,  6.695, "Even with airplane mode on."),
    (6.695,  8.715, "If GPS doesn't need the internet,"),
    (8.715, 10.395, "why does your map turn blank"),
    (10.395, 12.555, "when you lose cell service?"),
    (12.555, 14.300, "Because GPS only sends"),
    (14.300, 15.955, "raw coordinates—"),
    (15.955, 18.000, "latitude, longitude, and elevation"),
    (18.000, 19.875, "straight from space."),
    (19.875, 21.950, "Roads, street names, and traffic"),
    (21.950, 23.875, "are separate map files"),
    (23.875, 25.915, "downloaded through your data plan."),
    (25.915, 27.600, "Save an offline map"),
    (27.600, 29.155, "before a hike or a flight,"),
    (29.155, 31.695, "flip on airplane mode, open the app,"),
    (31.695, 34.415, "that blue dot still glides down every road"),
    (34.415, 36.535, "without a single bar of signal."),
    (36.535, 38.450, "Even crazier—those satellites"),
    (38.450, 40.550, "still need Albert Einstein's physics"),
    (40.550, 42.360, "just to stay accurate."),
    (42.360, 44.770, "Watch the full video below."),
]

HIGHLIGHTS = {
    "phone", "ocean", "airplane", "mode", "gps", "internet", "blank", "service",
    "raw", "coordinates", "latitude", "longitude", "elevation", "space", "roads",
    "map", "files", "data", "offline", "hike", "flight", "blue", "dot", "signal",
    "crazier", "satellites", "albert", "einstein", "einstein's", "physics",
    "accurate", "watch", "full", "video", "below",
}


def slice_and_upscale_portrait_panels():
    raw_dir = os.path.join(TMP_DIR, "raw")
    hd_dir = os.path.join(TMP_DIR, "hd")
    os.makedirs(raw_dir, exist_ok=True)
    os.makedirs(hd_dir, exist_ok=True)

    for k, fn in GRIDS.items():
        im = Image.open(os.path.join(ART_DIR, fn)).convert("RGB")
        w, h = im.size
        mx, my = w // 2, h // 2
        pad_o, pad_m = 8, 8
        boxes = [
            (pad_o,      pad_o,      mx - pad_m, my - pad_m),
            (mx + pad_m, pad_o,      w - pad_o,  my - pad_m),
            (pad_o,      my + pad_m, mx - pad_m, h - pad_o),
            (mx + pad_m, my + pad_m, w - pad_o,  h - pad_o),
        ]
        for i, b in enumerate(boxes, 1):
            im.crop(b).save(os.path.join(raw_dir, f"{k}_{i}.jpg"), "JPEG", quality=95, subsampling=0)
        print(f"Sliced {k} ({w}x{h}) -> 4 portrait panels", flush=True)

    # Upscale 4x via Real-ESRGAN on MPS, then resize cleanly to exact 1080x1920!
    raw_up = os.path.join(TMP_DIR, "up_tmp")
    os.makedirs(raw_up, exist_ok=True)
    subprocess.run([
        sys.executable,
        "/Applications/code/science-knowledge/ytb-tools/scripts/kairo_realesrgan_hd.py",
        "--input", raw_dir, "--output", raw_up, "--dn", "0.50", "--ext", "jpg",
        "--width", "1080", "--height", "1920",
    ], check=True)

    # Check if kairo_realesrgan_hd supports --width/--height or outputs 1920x1080; verify & ensure exact 1080x1920!
    for fn in sorted(os.listdir(raw_up)):
        if not fn.endswith(".jpg"):
            continue
        im = Image.open(os.path.join(raw_up, fn)).convert("RGB")
        if im.size != (1080, 1920):
            im = im.resize((1080, 1920), Image.Resampling.LANCZOS)
        im.save(os.path.join(hd_dir, fn), "JPEG", quality=95, subsampling=0)
    return hd_dir


def align_sub_pops_with_whisper(audio_path):
    """Snap SUB_POPS boundaries cleanly to spoken words using faster-whisper on the 44.8s Short audio."""
    from faster_whisper import WhisperModel
    wm = WhisperModel("base.en", device="cpu", compute_type="int8")
    wsegs, _ = wm.transcribe(audio_path, word_timestamps=True)
    words = []
    for s in wsegs:
        for w in s.words:
            nw = re.sub(r"[^a-z0-9]", "", w.word.lower())
            if nw:
                words.append({"w": w.word.strip(), "nw": nw, "s": round(w.start, 3), "e": round(w.end, 3)})

    # Keep exact scene boundary anchors (3-decimal match!) and only nudge intra-scene sub splits to spoken words!
    scene_starts = {round(sc[0], 3) for sc in SCENES}
    snapped = []
    wc = 0
    for idx, (t0, t1, txt) in enumerate(SUB_POPS):
        st = round(t0, 3)
        if idx > 0 and st not in scene_starts:
            toks = [re.sub(r"[^a-z0-9]", "", t.lower()) for t in txt.split() if re.sub(r"[^a-z0-9]", "", t.lower())][:2]
            best_d, found = 1.6, None
            for wi in range(wc, len(words)):
                if words[wi]["nw"] == toks[0]:
                    ok2 = True if len(toks) == 1 or wi + 1 >= len(words) else (words[wi + 1]["nw"] == toks[1])
                    d = abs(words[wi]["s"] - t0)
                    if ok2 and d < best_d and words[wi]["s"] > snapped[-1][0] + 0.55:
                        best_d = d
                        found = max(snapped[-1][0] + 0.55, words[wi]["s"] - 0.04)
                        wc = wi + 1
            if found is not None:
                st = round(found, 3)
        snapped.append([st, t1, txt])
    for i in range(len(snapped) - 1):
        snapped[i][1] = snapped[i + 1][0]
    snapped[-1][1] = 44.770
    return snapped


def burn_native_short_sub(img, text, center_y=1365):
    """Crisp cinema_boxless native YouTube Shorts subtitle (big, readable, 0 ugly boxes, UI-safe x=90..910)."""
    text = text.replace("👇", "").strip()
    if not text:
        return img
    font = ImageFont.truetype(FONT_BOLD, 62)
    words = text.split()
    max_w = 820  # Leaves clean 90px left margin AND 170px right margin clear of YouTube Like/Comment buttons!
    tmp_d = ImageDraw.Draw(Image.new("RGBA", (10, 10)))

    lines = []
    cur = []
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
    cx_safe = 505  # Slightly left-shifted (505 instead of 540) to stay effortlessly clear of right-side YT icons!

    for li, lwords in enumerate(lines):
        ls = " ".join(lwords)
        bb = dt.textbbox((0, 0), ls, font=font)
        lw = bb[2] - bb[0]
        x = cx_safe - lw // 2
        y = start_y + li * line_h
        ds.text((x, y + 5), ls, font=font, fill=(0, 0, 0, 225), stroke_width=14, stroke_fill=(0, 0, 0, 225))
        sp = dt.textlength(" ", font=font)
        for tok in lwords:
            cw = tok.lower().strip(".,?!:;\"'—()-")
            col = (255, 226, 98, 255) if cw in HIGHLIGHTS else (255, 255, 255, 255)
            dt.text((x, y), tok, font=font, fill=col, stroke_width=7, stroke_fill=(6, 10, 16, 255))
            x += dt.textlength(tok, font=font) + sp

    out = Image.alpha_composite(base, sh.filter(ImageFilter.GaussianBlur(radius=14)))
    return Image.alpha_composite(out, tx).convert("RGB")


def main():
    # 1. Preserve verified 44.80s Short audio track before overwriting OUT_MP4
    if not os.path.exists(AUDIO_SAVED):
        subprocess.run([
            "ffmpeg", "-y", "-i", OUT_MP4, "-vn", "-c:a", "copy", AUDIO_SAVED,
        ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print("Extracted verified audio ->", AUDIO_SAVED, flush=True)

    # 2. Slice & upscale 16 native 9:16 portrait panels directly via Real-ESRGAN 4x!
    raw_dir = os.path.join(TMP_DIR, "raw")
    hd_dir = os.path.join(TMP_DIR, "hd")
    os.makedirs(raw_dir, exist_ok=True)
    os.makedirs(hd_dir, exist_ok=True)
    for k, fn in GRIDS.items():
        im = Image.open(os.path.join(ART_DIR, fn)).convert("RGB")
        w, h = im.size
        mx, my = w // 2, h // 2
        for i, b in enumerate([(8, 8, mx - 8, my - 8), (mx + 8, 8, w - 8, my - 8), (8, my + 8, mx - 8, h - 8), (mx + 8, my + 8, w - 8, h - 8)], 1):
            im.crop(b).save(os.path.join(raw_dir, f"{k}_{i}.jpg"), "JPEG", quality=95, subsampling=0)

    # Run Real-ESRGAN directly via kairo_realesrgan_hd.load_model + upscale_pil -> native 1080x1920!
    sys.path.insert(0, "/Applications/code/science-knowledge/ytb-tools/scripts")
    import kairo_realesrgan_hd as kr

    model, dev = kr.load_model("mps", dn=0.50)
    print(f"Loaded Real-ESRGAN 4x on {dev} for native 1080x1920 portrait panels!", flush=True)

    for fn in sorted(os.listdir(raw_dir)):
        if not fn.endswith(".jpg"):
            continue
        im = Image.open(os.path.join(raw_dir, fn)).convert("RGB")
        out_im = kr.upscale_pil(im, model, dev, target_size=(1080, 1920))
        out_im.save(os.path.join(hd_dir, fn), "JPEG", quality=95, subsampling=0)
        print(f"  4x HD portrait: {fn} {im.size} -> {out_im.size}", flush=True)

    # 3. Align punchy subtitle pops to spoken words
    subs = align_sub_pops_with_whisper(AUDIO_SAVED)

    # 4. Intersect SCENES x SUB_POPS -> composite frames cleanly (zero flicker, crisp pop-in subtitles!)
    frames_dir = os.path.join(TMP_DIR, "frames")
    os.makedirs(frames_dir, exist_ok=True)
    cuts = sorted(set([round(s[0], 3) for s in SCENES] + [round(s[1], 3) for s in SCENES] + [round(sb[0], 3) for sb in subs] + [round(sb[1], 3) for sb in subs]))

    def scene_at(t):
        for s0, s1, fn, cy in SCENES:
            if s0 - 1e-6 <= t < s1 - 1e-6:
                return fn, cy
        return SCENES[-1][2], SCENES[-1][3]

    def sub_at(t):
        for b0, b1, txt in subs:
            if b0 - 1e-6 <= t < b1 - 1e-6:
                return txt
        return ""

    concat_lines = []
    scene_rep = {}  # Representative frame per 16 scenes for QA contact sheet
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
        im = Image.open(os.path.join(hd_dir, sfn)).convert("RGB")
        if sfn in PORTRAIT_LIFT:
            lift = PORTRAIT_LIFT[sfn]
            if sfn == "v4_3.jpg":
                # Keep full golden satellite intact at top AND Earth anchored at bottom with spacious starry band for subtitle!
                upper = im.crop((0, 0, 1080, 1520)).resize((1080, 1520 - lift), Image.Resampling.LANCZOS)
                lower = im.crop((0, 1660, 1080, 1920))
                canvas = Image.new("RGB", (1080, 1920), (14, 30, 56))
                canvas.paste(upper, (0, 0))
                # Fill dark starry sky strip cleanly between lifted E=mc² and Earth
                gap_h = 1660 - (1520 - lift)
                sky_strip = im.crop((0, 1500, 1080, 1580)).resize((1080, gap_h), Image.Resampling.BILINEAR)
                canvas.paste(sky_strip, (0, 1520 - lift))
                canvas.paste(lower, (0, 1660))
                im = canvas
            else:
                # Seamless upward shift: crop top sky margin & extend clean bottom strip seamlessly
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
        fp = os.path.join(frames_dir, f"f_{fidx:03d}.jpg")
        im_sub.save(fp, quality=94)
        if sfn not in scene_rep:
            scene_rep[sfn] = fp
        concat_lines.append(f"file '{fp}'")
        concat_lines.append(f"duration {dur:.3f}")
    concat_lines.append(f"file '{os.path.join(frames_dir, f'f_{fidx:03d}.jpg')}'")

    cpath = os.path.join(TMP_DIR, "concat_v2.txt")
    with open(cpath, "w") as f:
        f.write("\n".join(concat_lines) + "\n")

    # 5. Encode final 1080x1920 30fps native Short!
    subprocess.run([
        "ffmpeg", "-y",
        "-f", "concat", "-safe", "0", "-i", cpath,
        "-i", AUDIO_SAVED,
        "-vf", "fps=30,scale=1080:1920,setsar=1,format=yuv420p",
        "-c:v", "libx264", "-preset", "medium", "-crf", "16",
        "-c:a", "copy",
        "-shortest", "-movflags", "+faststart",
        OUT_MP4,
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    # 6. Build 8x2 full 16-scene QA contact sheet so we inspect EVERY SINGLE native 9:16 scene!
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
    print(f"DONE NATIVE 9:16 SHORT #1 -> {OUT_MP4} | 16-scene QA -> {OUT_QA}", flush=True)


if __name__ == "__main__":
    main()
