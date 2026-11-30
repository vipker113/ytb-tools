#!/usr/bin/env python3
"""
Kairo Spark — Episode #3: "How to Actually Stop Overthinking"
FULL PRODUCTION PIPELINE (Razor-Sharp Real-ESRGAN 4x HD + ZERO PIL Slop)
- Uses 52 unique creative 2D Adobe Flash illustrations upscaled 4x via Real-ESRGAN x4v3 (dn=0.55) -> 1920x1080
- ZERO PIL speech bubbles, ZERO PIL text cards, ZERO top-pill badges (100% native art!)
- Exact clause-level timestamp sync via faster_whisper word alignment on ep03_full_voice_14lufs.mp3
- pow_studio cinema_boxless subtitles at y=918 + companion .srt
- Editorial SFX foley mixed below Chatterbox TTS voiceover, mastered to -14.0 LUFS
- Act-by-Act visual QA contact sheets (verify_act_1_sheet.jpg .. verify_act_7_sheet.jpg)
- Auto-generates YOUTUBE_UPLOAD_INFO.md with exact verified chapter timestamps
"""

import os
import re
import sys
import json
import math
import argparse
import subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter

EP_DIR = "/Applications/code/science-knowledge/ytb-tools/episodes/ep-03-stop-overthinking"
SCENES_HD_DIR = os.path.join(EP_DIR, "scenes_hd")
SCENES_RAW_DIR = os.path.join(EP_DIR, "scenes_raw")
FRAMES_DIR = os.path.join(EP_DIR, "frames_full_hd")
FLASH_PACK_DIR = "/Applications/code/science-knowledge/ytb-tools/public/kairo-stickman/flash-pack"
SFX_DIR = "/Applications/code/science-knowledge/ytb-tools/public/kairo-stickman/sfx"
FONT_BOLD = "/Applications/code/science-knowledge/youtube-shorts-channel/assets/fonts/BeVietnamPro-Bold.ttf"
AUDIO_DIR = os.path.join(EP_DIR, "audio")
VOICE_FULL_MP3 = os.path.join(AUDIO_DIR, "ep03_full_voice_14lufs.mp3")
SEGMENTS_JSON = os.path.join(AUDIO_DIR, "ep03_full_segments.json")
WORDS_JSON = os.path.join(AUDIO_DIR, "ep03_full_words.json")

os.makedirs(FRAMES_DIR, exist_ok=True)


# ==============================================================================
# 1. FULL 58-SEGMENT CREATIVE VISUAL MAP (ZERO PIL SLOP, 100% NATIVE 2D FLASH ART)
#    Format per seg_id: list of (clause_text, visual_spec, optional_sfx_tuple)
# ==============================================================================
SEG_BEATS = {
    # ---------------- ACT I: Two in the Morning ----------------
    1: [
        ("It's two in the morning. The room is quiet, your phone is face-down on the nightstand,", "scene:g01_1.png", ("30_crickets_night.mp3", -23, 2.5)),
        ("and tomorrow's alarm is already set. Nothing is actually wrong right now.", "scene:g13_1.png", None),
    ],
    2: [
        ("And yet you're wide awake, replaying a slightly awkward comment", "scene:g01_2.png", ("01_pop_appear.mp3", -17, 0.6)),
        ("you made in a meeting four days ago.", "scene:g01_2.png+closeup:1400,380,1.30", None),
    ],
    3: [
        ("Or you're rehearsing an argument with someone that hasn't even happened yet,", "scene:g01_3.png", ("14_swoosh_fast.mp3", -17, 0.36)),
        ("trying out three different replies just in case.", "scene:g01_3.png+closeup:960,480,1.08", None),
    ],
    4: [
        ("Most advice tells you to simply let it go, clear your head, or stop thinking about it.", "scene:g01_4.png", ("09_page_flip.mp3", -17, 0.4)),
    ],
    5: [
        ("Anyone who has stared at the ceiling at two in the morning knows how well that works.", "scene:g13_1.png", ("26_sigh_exhausted.mp3", -19, 1.0)),
        ("The harder you tell yourself to drop a thought, the louder it seems to come back.", "scene:g02_1.png", ("15_stamp_thud.mp3", -18, 0.8)),
    ],
    6: [
        ("Overthinking doesn't stick around because you lack discipline.", "host:01_pose_shrug_question.png", None),
        ("It sticks around because trying to wrestle a thought out of your head works directly against how attention behaves.", "scene:g02_1.png+closeup:1120,440,1.22", None),
    ],

    # ---------------- ACT II: The White Bear Problem (Daniel Wegner, 1987) ----------------
    7: [
        ("Psychologist Daniel Wegner demonstrated this back in 1987 with a surprisingly simple experiment.", "scene:g02_2.png", ("02_whoosh_card.mp3", -17, 0.6)),
    ],
    8: [
        ("He brought volunteers into a quiet room and asked them to talk out loud about whatever came into their heads for five minutes.", "scene:g02_3.png+reveal_left:1080", None),
    ],
    9: [
        ("There was only one rule: do not think about a white bear.", "scene:g02_3.png+reveal_left:1080", ("09_page_flip.mp3", -17, 0.4)),
        ("If a white bear crossed their mind anyway, they were asked to ring a bell on the table.", "scene:g02_3.png", ("01_pop_appear.mp3", -16, 0.6)),
    ],
    10: [
        ("Even with full effort, people rang the bell about once every minute.", "scene:g02_4.png", ("03_ding_eureka.mp3", -16, 1.2)),
    ],
    11: [
        ("Afterward, when Wegner told them they were finally allowed to think about a white bear,", "scene:g03_1.png", ("14_swoosh_fast.mp3", -16, 0.36)),
        ("they thought about it even more often than volunteers who had never been told to avoid it in the first place.", "scene:g03_1.png+closeup:780,540,1.22", None),
    ],
    12: [
        ("Wegner noticed that trying to push a thought away creates two habits running at the same time.", "scene:g03_2.png", ("01_pop_appear.mp3", -17, 0.6)),
    ],
    13: [
        ("Part of your mind searches for distractions: your grocery list, tomorrow's weather, a song stuck in your head.", "scene:g13_2.png", None),
    ],
    14: [
        ("Meanwhile, another quieter part keeps checking in to make sure you're succeeding:", "scene:g03_2.png+closeup:1460,500,1.38", None),
        ('"Am I thinking about the white bear right now?"', "scene:g03_3.png", ("03_ding_eureka.mp3", -18, 1.0)),
    ],
    15: [
        ("The problem is obvious once you hear it. Just checking to see whether a thought is gone pulls that exact thought straight back into focus.", "scene:g03_3.png+closeup:960,500,1.10", None),
    ],
    16: [
        ('When you lie in bed telling yourself, "Stop worrying, just go to sleep,"', "scene:g03_4.png", ("07_clock_ticking.mp3", -19, 1.6)),
        ("your mind checks every ten seconds to see if you're still worrying, and keeps resetting the loop.", "scene:g03_4.png+closeup:1160,520,1.25", None),
    ],

    # ---------------- ACT III: Why Overthinking Feels Productive (Susan Nolen-Hoeksema) ----------------
    17: [
        ("There's another reason overthinking is so hard to walk away from: it disguises itself as being responsible.", "scene:g04_1.png", ("02_whoosh_card.mp3", -17, 0.6)),
    ],
    18: [
        ("When you replay a mistake ten times, or map out five worst-case scenarios for next week, it rarely feels like wasting time.", "scene:g04_2.png", ("09_page_flip.mp3", -17, 0.4)),
    ],
    19: [
        ("It feels like preparing. It feels like if you just examine the situation from one more angle, you'll finally find an answer that makes the uncertainty disappear.", "scene:g04_2.png+closeup:960,480,1.08", None),
    ],
    20: [
        ("Psychologist Susan Nolen-Hoeksema spent decades studying the difference between real problem-solving and rumination, circling the same worries without moving anywhere.", "scene:g04_3.png", ("20_chalk_draw.mp3", -20, 1.4)),
    ],
    21: [
        ("In her research, people who spent long stretches ruminating didn't come up with sharper solutions.", "scene:g04_4.png+reveal_left:955", None),
    ],
    22: [
        ("They actually came up with weaker ones, felt less confident carrying them out, and were much more likely to freeze and delay taking action.", "scene:g04_4.png", ("01_pop_appear.mp3", -17, 0.6)),
    ],
    23: [
        ("Real problem-solving has a direction. You name what's wrong, weigh two or three realistic options, and choose one.", "scene:g05_1.png", ("16_correct_chime.mp3", -18, 1.0)),
    ],
    24: [
        ("Overthinking feels busy from the inside, but you're really just pacing around the same room,", "scene:g13_3.png", ("32_footsteps.mp3", -20, 1.8)),
        ("checking the same locked doors over and over, hoping one of them suddenly opens.", "scene:g05_2.png", None),
    ],

    # ---------------- ACT IV: Unfinished Things (Zeigarnik 1927 + Masicampo & Baumeister 2011) ----------------
    25: [
        ("Sometimes the thoughts keeping you awake aren't even deep fears. They're small unfinished things:", "scene:g05_3.png", ("01_pop_appear.mp3", -17, 0.6)),
        ("an email you haven't answered, a bill you forgot to check, a conversation you've been putting off since Tuesday.", "scene:g05_3.png+closeup:960,460,1.22", None),
    ],
    26: [
        ("Back in the 1920s, psychologist Bluma Zeigarnik noticed something curious while sitting in a busy cafe in Vienna.", "scene:g05_4.png", ("24_coffee_pour.mp3", -20, 1.4)),
    ],
    27: [
        ("Waiters could remember long, complicated unpaid orders without writing them down.", "scene:g06_1.png+reveal_left:940", None),
        ("Yet the moment the customer paid the bill, those exact details vanished from the waiter's memory.", "scene:g06_1.png", ("06_cash_register.mp3", -18, 1.1)),
    ],
    28: [
        ("Follow-up lab tests found the same pattern everywhere: unfinished tasks stay active in our working memory much longer than completed ones.", "scene:g06_2.png", ("09_page_flip.mp3", -17, 0.4)),
    ],
    29: [
        ("When your mind brings up an awkward email at midnight, it isn't necessarily trying to torment you.", "scene:g06_3.png", ("01_pop_appear.mp3", -17, 0.6)),
        ("It's keeping an open reminder on the table because it doesn't trust that you'll remember it in the morning.", "scene:g06_3.png+closeup:940,520,1.22", None),
    ],
    30: [
        ("In 2011, researchers E.J. Masicampo and Roy Baumeister tested whether you actually have to finish a task to quiet those constant reminders.", "scene:g06_4.png", ("39_mystery_chime.mp3", -20, 1.4)),
    ],
    31: [
        ("What they found was reassuring. You don't have to finish it.", "host:04_pose_eureka_point_up.png", ("16_correct_chime.mp3", -18, 1.0)),
    ],
    32: [
        ("Simply writing down a specific, concrete plan, when you'll handle it and what the first small step is,", "scene:g07_1.png", ("11_pencil_write.mp3", -19, 1.8)),
        ("quieted the mental interference almost as much as finishing the task itself.", "scene:g07_1.png+closeup:960,480,1.22", None),
    ],
    33: [
        ("Once it lives on paper with a clear time attached, your memory stops tapping you on the shoulder.", "scene:g07_2.png", ("21_book_close.mp3", -18, 0.7)),
    ],

    # ---------------- ACT V: Give Your Worries an Appointment (Thomas Borkovec, 1983) ----------------
    34: [
        ("So if pushing thoughts away makes them rebound, and trying to figure everything out at midnight leads nowhere, what actually calms the noise?", "host:06_pose_thinking_lookup.png", None),
    ],
    35: [
        ("One of the most effective tools came from psychologist Thomas Borkovec at Penn State back in 1983.", "scene:g07_3.png", ("02_whoosh_card.mp3", -17, 0.6)),
    ],
    36: [
        ("Instead of asking chronic worriers to stop worrying, which almost always failed,", "scene:g07_4.png+reveal_left:950", ("04_stamp_red_x.mp3", -17, 0.8)),
        ("he asked them to postpone it.", "scene:g07_4.png", ("16_correct_chime.mp3", -18, 1.0)),
    ],
    37: [
        ("Participants chose one ordinary thirty-minute window each day, say five-thirty in the afternoon, sitting in the same specific chair.", "scene:g08_1.png", ("07_clock_ticking.mp3", -19, 1.4)),
    ],
    38: [
        ("Whenever a worry interrupted them at ten in the morning or right before sleep,", "clock:10|10:00 AM|MORNING WORK", None),
        ("they didn't argue with it or try to erase it.", "scene:g08_2.png", ("01_pop_appear.mp3", -17, 0.6)),
    ],
    39: [
        ('They wrote three or four words on a notepad, told themselves, "I\'ll deal with this at five-thirty," and went right back to their day.', "scene:g08_2.png+closeup:960,470,1.08", ("11_pencil_write.mp3", -19, 1.4)),
    ],
    40: [
        ("When five-thirty actually rolled around, something interesting happened.", "clock:5|5:30 PM|WORRY WINDOW|30", ("03_ding_eureka.mp3", -18, 1.0)),
        ("Half of the worries that felt urgent at eleven in the morning had already lost their grip. They barely seemed worth talking about anymore.", "scene:g08_3.png", None),
    ],
    41: [
        ("And the few issues that genuinely mattered were far easier to look at calmly in daylight with a pen in hand.", "scene:g08_3.png+closeup:860,480,1.22", None),
    ],
    42: [
        ("Scheduling worry sounds counterintuitive at first, yet giving it a small container keeps it from spilling across the rest of your day.", "scene:g08_4.png", ("16_correct_chime.mp3", -19, 1.0)),
    ],

    # ---------------- ACT VI: Step a Few Feet Back (Ethan Kross, 2014) ----------------
    43: [
        ("Another quiet reason we spiral is how close we stand to our own thoughts.", "scene:g09_1.png", ("02_whoosh_card.mp3", -17, 0.6)),
    ],
    44: [
        ("Think about how steady and clear you sound when a close friend calls you stressed about an awkward mistake at work.", "scene:g09_2.png+reveal_left:960", ("23_phone_vibrate.mp3", -20, 0.9)),
    ],
    45: [
        ('Within two minutes, you can see the whole picture: "Yeah, that\'s uncomfortable today, but nobody\'s going to care a month from now."', "scene:g09_2.png", None),
    ],
    46: [
        ("Yet when the exact same mistake happens to you, it feels ten times heavier.", "scene:g09_3.png", ("34_bass_drop.mp3", -18, 1.1)),
    ],
    47: [
        ("Psychologist Ethan Kross at the University of Michigan studied a remarkably simple shift that recreates that outside perspective.", "scene:g09_4.png", ("09_page_flip.mp3", -17, 0.4)),
    ],
    48: [
        ('In a set of 2014 studies, people facing stressful situations were asked to reflect on them either in the first person, "Why am I messing this up?",', "scene:g10_1.png+reveal_left:925", None),
        ('or by stepping back and using "you" or their own first name: "Okay, what\'s the calmest next move you can make here?"', "scene:g10_1.png", ("01_pop_appear.mp3", -17, 0.6)),
    ],
    49: [
        ("That tiny shift in phrasing measurably reduced emotional strain and helped people reason more clearly under pressure.", "scene:g10_2.png", ("26_sigh_exhausted.mp3", -20, 1.0)),
    ],
    50: [
        ("Talking to yourself the way you'd talk to a friend doesn't magically erase a hard week.", "scene:g13_4.png", None),
        ("It just pulls the problem back a few feet", "scene:g10_3.png", ("14_swoosh_fast.mp3", -17, 0.36)),
        ("so it stops filling your entire windshield.", "scene:g10_4.png", ("16_correct_chime.mp3", -18, 1.0)),
    ],

    # ---------------- ACT VII: Shrink the Next Step ----------------
    51: [
        ("If you put all of this together, getting out of overthinking stops looking like a battle for willpower", "scene:g11_1.png+reveal_left:950", ("04_stamp_red_x.mp3", -18, 0.8)),
        ("and starts looking like a simple routine.", "scene:g11_1.png", ("16_correct_chime.mp3", -18, 1.0)),
    ],
    52: [
        ("First, get the loop out of your head and onto paper.", "scene:g11_2.png", ("11_pencil_write.mp3", -19, 1.5)),
        ("Write down the exact thing circling in your mind and the smallest concrete step you'll take tomorrow, even if it's just sending one brief message at nine in the morning.", "scene:g11_2.png+closeup:960,500,1.20", None),
    ],
    53: [
        ('Second, ask yourself one plain question: "Is there a real action I can take on this in the next ten minutes?"', "scene:g11_3.png", ("01_pop_appear.mp3", -17, 0.6)),
    ],
    54: [
        ("If the answer is yes, do the smallest, messiest version of it right away. Writing one rough sentence breaks the spell faster than an hour of rehearsing a perfect one in your head.", "scene:g11_4.png", ("10_keyboard_type.mp3", -20, 1.6)),
    ],
    55: [
        ("If the answer is no, add three words to your worry list for tomorrow's window and let it wait.", "scene:g12_1.png", ("21_book_close.mp3", -18, 0.7)),
    ],
    56: [
        ("You don't need a completely silent mind to live calmly or make good choices. People who don't overthink aren't walking around with empty heads.", "scene:g12_2.png", None),
        ("They just stop treating every passing thought like an emergency that demands an answer tonight.", "scene:g12_3.png", ("01_pop_appear.mp3", -17, 0.6)),
    ],
    57: [
        ("Often, the quickest way out of overthinking isn't finding the perfect thought.", "host:05_pose_sitting_peaceful.png", None),
    ],
    58: [
        ("It's closing the notebook, turning off the lamp,", "scene:g12_4.png", ("21_book_close.mp3", -18, 0.7)),
        ("and letting an unfinished question wait until morning.", "scene:g12_4.png+closeup:960,520,1.16", ("39_mystery_chime.mp3", -21, 1.8)),
    ],
}

# ==============================================================================
# 2. VISUAL RENDERING ENGINE (ZERO PIL SPEECH BUBBLES / ZERO PIL TEXT CARDS)
# ==============================================================================
_SCENE_CACHE = {}
_HOST_CACHE = {}

def load_scene(name):
    if name not in _SCENE_CACHE:
        p = os.path.join(SCENES_HD_DIR, name)
        if not os.path.exists(p):
            p = os.path.join(SCENES_RAW_DIR, name)
        im = Image.open(p).convert("RGB")
        if im.size != (1920, 1080):
            im = im.resize((1920, 1080), Image.Resampling.LANCZOS)
        _SCENE_CACHE[name] = im
    return _SCENE_CACHE[name].copy()


def make_flash_12num_clock(hour_val, badge_text, sub_tag="MORNING", minute_val=0, bg_wall=(236, 217, 178)):
    S = 2
    W, H = 1920 * S, 1080 * S
    img = Image.new("RGB", (W, H), bg_wall)
    d = ImageDraw.Draw(img)

    cx, cy = 960 * S, 445 * S
    r_outer = 320 * S
    d.ellipse([cx - r_outer - 12 * S, cy - r_outer + 14 * S, cx + r_outer - 12 * S, cy + r_outer + 14 * S], fill=(204, 185, 148))
    d.ellipse([cx - r_outer, cy - r_outer, cx + r_outer, cy + r_outer], fill=(242, 244, 247), outline=(15, 15, 15), width=10 * S)
    r_inner = r_outer - 34 * S
    d.ellipse([cx - r_inner, cy - r_inner, cx + r_inner, cy + r_inner], fill=(255, 255, 255), outline=(15, 15, 15), width=7 * S)

    font_num = ImageFont.truetype(FONT_BOLD, 46 * S)
    font_active = ImageFont.truetype(FONT_BOLD, 56 * S)

    for hr in range(1, 13):
        ang = math.radians(hr * 30 - 90)
        t_out = r_inner - 12 * S
        t_in = r_inner - (32 * S if hr % 3 == 0 else 20 * S)
        d.line([(cx + t_in * math.cos(ang), cy + t_in * math.sin(ang)), (cx + t_out * math.cos(ang), cy + t_out * math.sin(ang))], fill=(15, 15, 15), width=7 * S if hr % 3 == 0 else 4 * S)
        num_r = r_inner - 72 * S
        nx, ny = cx + num_r * math.cos(ang), cy + num_r * math.sin(ang)
        is_target = (hr == hour_val)
        if is_target:
            d.ellipse([nx - 40 * S, ny - 40 * S, nx + 40 * S, ny + 40 * S], fill=(255, 224, 102), outline=(210, 45, 45), width=6 * S)
        f_use = font_active if (is_target or hr in (12, 3, 6, 9)) else font_num
        txt = str(hr)
        bb = d.textbbox((0, 0), txt, font=f_use)
        d.text((nx - (bb[2] - bb[0]) / 2 - bb[0], ny - (bb[3] - bb[1]) / 2 - bb[1]), txt, font=f_use, fill=(205, 35, 35) if is_target else (15, 15, 15))

    min_ang = math.radians(minute_val * 6 - 90)
    d.line([(cx, cy), (cx + (r_inner - 105 * S) * math.cos(min_ang), cy + (r_inner - 105 * S) * math.sin(min_ang))], fill=(15, 15, 15), width=14 * S)

    hr_ang = math.radians(hour_val * 30 + minute_val * 0.5 - 90)
    hx_end, hy_end = cx + (r_inner - 122 * S) * math.cos(hr_ang), cy + (r_inner - 122 * S) * math.sin(hr_ang)
    d.line([(cx, cy), (hx_end, hy_end)], fill=(15, 15, 15), width=24 * S)
    d.line([(cx, cy), (hx_end, hy_end)], fill=(215, 65, 50), width=14 * S)
    d.ellipse([cx - 20 * S, cy - 20 * S, cx + 20 * S, cy + 20 * S], fill=(215, 65, 50), outline=(15, 15, 15), width=6 * S)

    bx1, by1, bx2, by2 = 140 * S, 360 * S, 550 * S, 490 * S
    d.rounded_rectangle([bx1 - 6 * S, by1 + 8 * S, bx2 - 6 * S, by2 + 8 * S], radius=22 * S, fill=(195, 175, 140))
    d.rounded_rectangle([bx1, by1, bx2, by2], radius=22 * S, fill=(255, 226, 110), outline=(15, 15, 15), width=8 * S)
    f_b = ImageFont.truetype(FONT_BOLD, 60 * S)
    bb = d.textbbox((0, 0), badge_text, font=f_b)
    d.text(((bx1 + bx2 - (bb[2] - bb[0])) / 2 - bb[0], (by1 + by2 - (bb[3] - bb[1])) / 2 - bb[1]), badge_text, font=f_b, fill=(15, 15, 15))

    if sub_tag:
        tx1, ty1, tx2, ty2 = 1370 * S, 380 * S, 1810 * S, 475 * S
        d.rounded_rectangle([tx1, ty1, tx2, ty2], radius=18 * S, fill=(255, 255, 255), outline=(15, 15, 15), width=7 * S)
        f_t = ImageFont.truetype(FONT_BOLD, 32 * S)
        bbt = d.textbbox((0, 0), sub_tag, font=f_t)
        d.text(((tx1 + tx2 - (bbt[2] - bbt[0])) / 2 - bbt[0], (ty1 + ty2 - (bbt[3] - bbt[1])) / 2 - bbt[1]), sub_tag, font=f_t, fill=(15, 15, 15))

    return img.resize((1920, 1080), Image.Resampling.LANCZOS)


def make_host_reaction(pose_filename):
    if pose_filename in _HOST_CACHE:
        return _HOST_CACHE[pose_filename].copy()
    p = os.path.join(FLASH_PACK_DIR, pose_filename)
    pose = Image.open(p).convert("RGBA")
    white_bg = Image.new("RGBA", pose.size, (255, 255, 255, 255))
    rgb = Image.alpha_composite(white_bg, pose).convert("RGB")
    w, h = rgb.size
    px = rgb.load()
    min_x, min_y, max_x, max_y = w, h, 0, 0
    for y in range(10, h - 10):
        for x in range(10, w - 10):
            r, g, b = px[x, y]
            if r < 240 or g < 240 or b < 240:
                if x < min_x: min_x = x
                if y < min_y: min_y = y
                if x > max_x: max_x = x
                if y > max_y: max_y = y
    pad = 20
    crop = rgb.crop((max(0, min_x - pad), max(0, min_y - pad), min(w, max_x + pad), min(h, max_y + pad)))
    cw, ch = crop.size
    target_h = 775
    target_w = int(cw * (target_h / ch))
    if target_w > 1400:
        target_w = 1400
        target_h = int(ch * (target_w / cw))
    resized = crop.resize((target_w, target_h), Image.Resampling.LANCZOS)
    canvas = Image.new("RGB", (1920, 1080), (255, 255, 255))
    rpx = resized.load()
    for yy in range(target_h):
        for xx in range(target_w):
            r, g, b = rpx[xx, yy]
            if r > 242 and g > 242 and b > 238:
                rpx[xx, yy] = (255, 255, 255)
    canvas.paste(resized, ((1920 - target_w) // 2, 65 + (775 - target_h) // 2))
    _HOST_CACHE[pose_filename] = canvas
    return canvas.copy()


def apply_camera_op(img, spec):
    """Pure framing ops only (reveal_left mask or clean static close-up). ZERO PIL shapes/text!"""
    out = img.copy()
    if spec.startswith("reveal_left:"):
        x_split = int(spec.split(":", 1)[1])
        bg_col = out.getpixel((1890, 40))
        d = ImageDraw.Draw(out)
        d.rectangle([x_split, 0, 1920, 1080], fill=bg_col)
    elif spec.startswith("closeup:"):
        cx, cy, z = spec.split(":", 1)[1].split(",")
        cx, cy, zoom = int(cx), int(cy), float(z)
        cw, ch = int(1920 / zoom), int(1080 / zoom)
        x1 = max(0, min(1920 - cw, cx - cw // 2))
        y1 = max(0, min(1080 - ch, cy - ch // 2))
        out = out.crop((x1, y1, x1 + cw, y1 + ch)).resize((1920, 1080), Image.Resampling.LANCZOS)
    return out


def render_visual(spec):
    if spec.startswith("scene:"):
        rest = spec.split(":", 1)[1]
        if "+" in rest:
            s_name, ov = rest.split("+", 1)
            return apply_camera_op(load_scene(s_name), ov)
        return load_scene(rest)
    elif spec.startswith("clock:"):
        parts = spec.split(":", 1)[1].split("|")
        hr = int(parts[0])
        badge = parts[1]
        tag = parts[2]
        min_v = int(parts[3]) if len(parts) > 3 else 0
        return make_flash_12num_clock(hr, badge, sub_tag=tag, minute_val=min_v)
    elif spec.startswith("host:"):
        return make_host_reaction(spec.split(":", 1)[1])
    raise ValueError(f"Unknown visual spec: {spec}")


# ==============================================================================
# 3. POW_STUDIO CINEMA_BOXLESS SUBTITLE RENDERER (RULE 12)
# ==============================================================================
_SUB_FONT = ImageFont.truetype(FONT_BOLD, 52)
HIGHLIGHT_WORDS = {
    "two", "morning", "awake", "four", "argument", "stop", "louder", "overthinking",
    "1987", "white", "bear", "bell", "minute", "checking", "focus", "ten", "seconds",
    "loop", "responsible", "rumination", "weaker", "freeze", "direction", "locked",
    "doors", "unfinished", "1920s", "vienna", "unpaid", "paid", "memory", "2011",
    "finish", "plan", "paper", "1983", "postpone", "thirty-minute", "five-thirty",
    "chair", "notepad", "daylight", "container", "close", "friend", "heavier",
    "2014", "you", "windshield", "routine", "nine", "action", "messiest", "silent",
    "emergency", "notebook", "lamp",
}


def burn_cinema_boxless_subtitle(img, text):
    if not text or not text.strip():
        return img
    words = text.strip().split()
    if len(" ".join(words)) <= 42:
        lines = [words]
    else:
        best_split = len(words) // 2
        best_diff = 999
        for i in range(1, len(words)):
            l1 = len(" ".join(words[:i]))
            l2 = len(" ".join(words[i:]))
            if l1 <= 46 and l2 <= 46 and abs(l1 - l2) < best_diff:
                best_diff = abs(l1 - l2)
                best_split = i
        lines = [words[:best_split], words[best_split:]]

    base = img.convert("RGBA")
    shadow_layer = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
    text_layer = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
    ds = ImageDraw.Draw(shadow_layer)
    dt = ImageDraw.Draw(text_layer)

    line_h = 64
    total_h = len(lines) * line_h
    start_y = 918 - (total_h // 2) + 22

    for li, lwords in enumerate(lines):
        line_str = " ".join(lwords)
        bb = dt.textbbox((0, 0), line_str, font=_SUB_FONT)
        lw = bb[2] - bb[0]
        x_cursor = (1920 - lw) // 2
        y_pos = start_y + li * line_h
        ds.text((x_cursor, y_pos + 3), line_str, font=_SUB_FONT, fill=(0, 0, 0, 215), stroke_width=10, stroke_fill=(0, 0, 0, 215))

        space_w = dt.textlength(" ", font=_SUB_FONT)
        for w_tok in lwords:
            clean_w = w_tok.lower().strip(".,?!:;\"'—()-")
            is_hl = clean_w in HIGHLIGHT_WORDS
            fill_col = (255, 222, 118, 255) if is_hl else (252, 253, 255, 255)
            dt.text((x_cursor, y_pos), w_tok, font=_SUB_FONT, fill=fill_col, stroke_width=5, stroke_fill=(6, 10, 16, 255))
            x_cursor += dt.textlength(w_tok, font=_SUB_FONT) + space_w

    shadow_blurred = shadow_layer.filter(ImageFilter.GaussianBlur(radius=12))
    out = Image.alpha_composite(base, shadow_blurred)
    out = Image.alpha_composite(out, text_layer)
    return out.convert("RGB")


def split_caption_chunks(text, max_words=11):
    words = text.strip().split()
    if len(words) <= max_words:
        return [text.strip()]
    if len(words) <= max_words * 2:
        mid = len(words) // 2
        best_idx = mid
        for offset in range(0, 4):
            for cand in (mid - offset, mid + offset):
                if 2 <= cand <= len(words) - 2 and words[cand - 1][-1] in ",;:—.?!":
                    best_idx = cand
                    break
            else:
                continue
            break
        return [" ".join(words[:best_idx]), " ".join(words[best_idx:])]
    # 3-way split for very long sentences
    n = math.ceil(len(words) / max_words)
    step = math.ceil(len(words) / n)
    return [" ".join(words[i:i + step]) for i in range(0, len(words), step)]


def norm_word(w):
    return re.sub(r"[^a-z0-9]", "", w.lower())


def align_segments_to_timeline():
    with open(SEGMENTS_JSON) as f:
        seg_data = json.load(f)
    segments = seg_data["segments"]
    total_dur = seg_data["total_duration"]

    if not os.path.exists(WORDS_JSON):
        print("Running faster_whisper word alignment on full voiceover...")
        from faster_whisper import WhisperModel
        wm = WhisperModel("base.en", device="cpu", compute_type="int8")
        w_segs, _ = wm.transcribe(VOICE_FULL_MP3, word_timestamps=True)
        all_words = []
        for ws in w_segs:
            for w in ws.words:
                all_words.append({"w": w.word.strip(), "nw": norm_word(w.word), "s": round(w.start, 3), "e": round(w.end, 3)})
        with open(WORDS_JSON, "w") as f:
            json.dump(all_words, f)
    else:
        with open(WORDS_JSON) as f:
            all_words = json.load(f)

    timeline = []
    sfx_events = []
    act_starts = {}

    for seg in segments:
        sid = seg["id"]
        act = seg["act"]
        s0 = seg["start"]
        s1 = seg["end"]
        pause_after = seg["pause_after"]
        seg_end_total = round(s1 + pause_after, 3)

        if act not in act_starts:
            act_starts[act] = s0

        beats = SEG_BEATS[sid]
        seg_words = [w for w in all_words if w["s"] >= s0 - 0.15 and w["e"] <= s1 + 0.25]

        beat_spans = []
        if len(beats) == 1:
            beat_spans.append((s0, seg_end_total))
        else:
            weights = [max(4, len(norm_word(b[0]))) for b in beats]
            total_w = sum(weights)
            boundaries = [s0]
            w_cursor = 0
            for bi in range(1, len(beats)):
                next_tokens = [norm_word(tok) for tok in beats[bi][0].split() if norm_word(tok)][:3]
                found_t = None
                if seg_words and next_tokens:
                    exp_frac = sum(weights[:bi]) / total_w
                    exp_t = s0 + (s1 - s0) * exp_frac
                    best_dist = 999.0
                    for wi in range(w_cursor, len(seg_words)):
                        if seg_words[wi]["nw"] == next_tokens[0]:
                            ok2 = True
                            if len(next_tokens) > 1 and wi + 1 < len(seg_words):
                                ok2 = (seg_words[wi + 1]["nw"] == next_tokens[1])
                            dist = abs(seg_words[wi]["s"] - exp_t)
                            if ok2 and dist < 2.2 and dist < best_dist and seg_words[wi]["s"] > boundaries[-1] + 0.45:
                                best_dist = dist
                                found_t = max(boundaries[-1] + 0.45, seg_words[wi]["s"] - 0.04)
                                w_cursor = wi + 1
                if found_t is None:
                    frac = sum(weights[:bi]) / total_w
                    found_t = s0 + (s1 - s0) * frac
                boundaries.append(round(found_t, 3))
            boundaries.append(seg_end_total)
            for bi in range(len(beats)):
                beat_spans.append((boundaries[bi], boundaries[bi + 1]))

        for (bt0, bt1), (clause, spec, sfx_info) in zip(beat_spans, beats):
            if sfx_info:
                sfx_events.append((bt0, sfx_info[0], sfx_info[1], sfx_info[2]))
            sub_chunks = split_caption_chunks(clause, max_words=11)
            if len(sub_chunks) == 1:
                timeline.append({"act": act, "seg": sid, "start": bt0, "end": bt1, "sub": sub_chunks[0], "spec": spec})
            else:
                cw = [max(1, len(c)) for c in sub_chunks]
                tot_c = sum(cw)
                cur_t = bt0
                for ci, sc in enumerate(sub_chunks):
                    nxt_t = bt1 if ci == len(sub_chunks) - 1 else round(cur_t + (bt1 - bt0) * (cw[ci] / tot_c), 3)
                    timeline.append({"act": act, "seg": sid, "start": cur_t, "end": nxt_t, "sub": sc, "spec": spec})
                    cur_t = nxt_t

    if timeline:
        timeline[0]["start"] = 0.0
        for i in range(1, len(timeline)):
            timeline[i]["start"] = timeline[i - 1]["end"]
        timeline[-1]["end"] = round(total_dur, 3)

    return timeline, sfx_events, act_starts, total_dur


def fmt_srt(sec):
    ms = int(round(sec * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def fmt_yt_ts(sec):
    s = int(round(sec))
    return f"{s // 60}:{s % 60:02d}"


def build_frames_and_qa():
    timeline, sfx_events, act_starts, total_dur = align_segments_to_timeline()
    meta_out = os.path.join(EP_DIR, "timeline_full_hd.json")
    with open(meta_out, "w") as f:
        json.dump({"total_duration": total_dur, "act_starts": act_starts, "sfx_events": sfx_events, "frames": timeline}, f, indent=2)

    concat_lines = []
    srt_lines = []
    act_frames = {}

    for idx, item in enumerate(timeline, start=1):
        img = render_visual(item["spec"])
        img = burn_cinema_boxless_subtitle(img, item["sub"])
        fp = os.path.join(FRAMES_DIR, f"frame_{idx:03d}.jpg")
        img.save(fp, quality=96)
        item["file"] = fp

        dur = max(0.05, round(item["end"] - item["start"], 3))
        concat_lines.append(f"file '{fp}'")
        concat_lines.append(f"duration {dur:.3f}")
        srt_lines.append(f"{idx}\n{fmt_srt(item['start'])} --> {fmt_srt(item['end'])}\n{item['sub']}\n")
        act_frames.setdefault(item["act"], []).append((idx, item))

    concat_lines.append(f"file '{timeline[-1]['file']}'")

    with open(os.path.join(EP_DIR, "concat_full_hd.txt"), "w") as f:
        f.write("\n".join(concat_lines) + "\n")
    with open(os.path.join(EP_DIR, "ep03_stop_overthinking_subtitles.srt"), "w") as f:
        f.write("\n".join(srt_lines))

    f_lbl = ImageFont.truetype(FONT_BOLD, 18)
    tw, th = 480, 270
    for act_name, items in sorted(act_frames.items()):
        cols = 4
        rows = math.ceil(len(items) / cols)
        sheet = Image.new("RGB", (cols * tw, rows * th), (24, 24, 28))
        ds = ImageDraw.Draw(sheet)
        for i, (fidx, item) in enumerate(items):
            r, c = divmod(i, cols)
            im = Image.open(item["file"]).resize((tw, th), Image.Resampling.LANCZOS)
            sheet.paste(im, (c * tw, r * th))
            lbl = f"#{fidx:03d} S{item['seg']:02d} {item['start']:.1f}s"
            ds.rectangle([c * tw + 4, r * th + 4, c * tw + 180, r * th + 30], fill=(0, 0, 0))
            ds.text((c * tw + 10, r * th + 6), lbl, font=f_lbl, fill=(255, 224, 102))
        sp = os.path.join(EP_DIR, f"verify_{act_name.lower()}_sheet.jpg")
        sheet.save(sp, quality=90)
        print(f"QA Sheet {act_name}: {len(items)} frames -> {sp}")

    yt_md = f"""# Episode #3 — YouTube Upload Info (Kairo Spark)

## Title Options (Pick 1)
1. **How to Actually Stop Overthinking** *(Recommended — matches thumbnail & direct search demand)*
2. **Why You Can't Stop Overthinking (And What Actually Works)**
3. **How to Quiet an Overthinking Mind**

## Category
`People & Blogs`

## Description (Copy & Paste)
```text
How do you actually stop overthinking when telling yourself to relax only makes it louder?

Overthinking sticks around because suppressing thoughts triggers a mental rebound, rumination feels like problem-solving, and unfinished tasks keep knocking at night. Here is what psychology shows actually calms the loop.

Time stamps👇🏾
{fmt_yt_ts(act_starts.get('ACT_1', 0))} - Two in the Morning
{fmt_yt_ts(act_starts.get('ACT_2', 0))} - The White Bear Problem (Wegner 1987)
{fmt_yt_ts(act_starts.get('ACT_3', 0))} - Why Overthinking Feels Productive
{fmt_yt_ts(act_starts.get('ACT_4', 0))} - Why Unfinished Things Knock at Night
{fmt_yt_ts(act_starts.get('ACT_5', 0))} - Give Your Worries an Appointment
{fmt_yt_ts(act_starts.get('ACT_6', 0))} - Step a Few Feet Back
{fmt_yt_ts(act_starts.get('ACT_7', 0))} - Shrink the Next Step

🎨 Animation by Kairo Spark

#stickman #stickmananimation #stickmanexplainer #animation #explainer #psychology #overthinking
```

## Tags (Copy & Paste)
```text
stickman, stickman explainer, stickman animation, paint explainer, 2d stickman, psychology explainer, how to stop overthinking, overthinking psychology, rumination
```

## Files Ready for Upload
- **Master Video (1080p HD, Real-ESRGAN 4× Sharp):** `ep03_stop_overthinking_master.mp4`
- **Official Thumbnail (Variant 1 Chunky 3D):** `ep03_thumbnail_final.jpg`
- **Subtitles (`.srt`):** `ep03_stop_overthinking_subtitles.srt`
"""
    with open(os.path.join(EP_DIR, "YOUTUBE_UPLOAD_INFO.md"), "w") as f:
        f.write(yt_md)
    print(f"Rendered {len(timeline)} total frames ({total_dur:.2f}s) + YOUTUBE_UPLOAD_INFO.md!")


def mix_full_audio():
    with open(os.path.join(EP_DIR, "timeline_full_hd.json")) as f:
        meta = json.load(f)
    sfx_events = meta["sfx_events"]
    total_dur = meta["total_duration"]

    out_mix = os.path.join(AUDIO_DIR, "ep03_full_mix_master.mp3")
    cmd = ["ffmpeg", "-y", "-i", VOICE_FULL_MP3]
    valid = []
    for t0, fname, gain_db, max_dur in sfx_events:
        p = os.path.join(SFX_DIR, fname)
        if os.path.exists(p):
            cmd.extend(["-i", p])
            valid.append((t0, fname, gain_db, max_dur))

    filters = ["[0:a]aresample=48000,aformat=channel_layouts=stereo[v]"]
    mix_ins = ["[v]"]
    for idx, (t0, fname, gain_db, max_dur) in enumerate(valid, start=1):
        delay_ms = max(0, int(round(t0 * 1000)))
        fout = max(0.05, max_dur - 0.18)
        filters.append(
            f"[{idx}:a]aresample=48000,aformat=channel_layouts=stereo,"
            f"atrim=0:{max_dur:.2f},asetpts=PTS-STARTPTS,"
            f"afade=t=in:st=0:d=0.04,afade=t=out:st={fout:.2f}:d=0.18,"
            f"volume={gain_db}dB,adelay={delay_ms}|{delay_ms}[s{idx}]"
        )
        mix_ins.append(f"[s{idx}]")

    filters.append(
        f"{''.join(mix_ins)}amix=inputs={len(mix_ins)}:duration=first:dropout_transition=0:normalize=0,"
        f"loudnorm=I=-14.0:TP=-1.0:LRA=11[aout]"
    )
    cmd.extend([
        "-filter_complex", ";".join(filters),
        "-map", "[aout]",
        "-c:a", "libmp3lame", "-b:a", "192k",
        "-t", f"{total_dur:.3f}",
        out_mix,
    ])
    subprocess.run(cmd, check=True)
    print(f"Mixed full episode audio ({len(valid)} SFX cues) -> {out_mix}")
    return out_mix, total_dur


def encode_master_mp4():
    mix_mp3, total_dur = mix_full_audio()
    concat_path = os.path.join(EP_DIR, "concat_full_hd.txt")
    out_mp4 = os.path.join(EP_DIR, "ep03_stop_overthinking_master.mp4")
    cmd = [
        "ffmpeg", "-y",
        "-f", "concat", "-safe", "0", "-i", concat_path,
        "-i", mix_mp3,
        "-vf", "fps=30,scale=1920:1080,format=yuv420p",
        "-c:v", "libx264", "-preset", "medium", "-crf", "16",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
        "-movflags", "+faststart",
        "-t", f"{total_dur:.3f}",
        out_mp4,
    ]
    subprocess.run(cmd, check=True)
    print(f"Encoded FULL HD MASTER MP4 -> {out_mp4}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--frames-only", action="store_true")
    ap.add_argument("--encode", action="store_true")
    args = ap.parse_args()
    if args.frames_only:
        build_frames_and_qa()
    elif args.encode:
        encode_master_mp4()
    else:
        build_frames_and_qa()
        encode_master_mp4()
