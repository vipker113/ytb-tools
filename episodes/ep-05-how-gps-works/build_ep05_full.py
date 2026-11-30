#!/usr/bin/env python3
"""
Kairo Spark — Episode #5 ("How Does GPS Know Exactly Where You Are?") — FULL MASTER BUILDER
Enforces ALL locked standards (Rules 0–18 + Section 3 Governed SFX Architecture):
  - 100% UNIQUE Real-ESRGAN 4x HD full-frame artwork (148 .jpg panels + 3 Host poses = 151 unique shots)
  - ZERO repeats, ZERO +reveal_left, ZERO +closeup, <=5 white-BG Host poses
  - Self-contained font (public/kairo-stickman/fonts/BeVietnamPro-Bold.ttf) & single venv (.venv-chatterbox)
  - Dead-air-trimmed voiceover (0 pauses >0.45s) + crisp visual pacing (~2.6s avg)
  - Governed 94-verified-SFX engine (auditioned=True ONLY, visual-trigger reason required, >=1.2s gap, cooldowns)
  - Act-by-Act QA contact sheets (verify_act1_sheet.jpg .. verify_act7_sheet.jpg) + cinema_boxless subtitles + .srt
"""

import os
import re
import json
import argparse
import subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter

EP_DIR = "/Applications/code/science-knowledge/ytb-tools/episodes/ep-05-how-gps-works"
SCENES_HD = os.path.join(EP_DIR, "scenes_hd")
SCENES_RAW = os.path.join(EP_DIR, "scenes_raw")
AUD_DIR = os.path.join(EP_DIR, "audio")
FRAMES_DIR = os.path.join(EP_DIR, "frames_full")
QA_DIR = os.path.join(EP_DIR, "qa_sheets")
HOST_DIR = "/Applications/code/science-knowledge/ytb-tools/public/kairo-stickman/flash-pack"
SFX_DIR = "/Applications/code/science-knowledge/ytb-tools/public/kairo-stickman/sfx"
SFX_CATALOG = os.path.join(SFX_DIR, "sfx_catalog.json")
FONT_BOLD = "/Applications/code/science-knowledge/ytb-tools/public/kairo-stickman/fonts/BeVietnamPro-Bold.ttf"

VOICE_MP3 = os.path.join(AUD_DIR, "ep05_full_voice_14lufs.mp3")
SEGS_JSON = os.path.join(AUD_DIR, "ep05_full_segments.json")
WORDS_JSON = os.path.join(AUD_DIR, "ep05_full_words.json")
OUT_MP4 = os.path.join(EP_DIR, "ep05_how_gps_works_master.mp4")
OUT_SRT = os.path.join(EP_DIR, "ep05_how_gps_works_subtitles.srt")

OUTRO_CUSHION_SEC = 3.55  # Clean 1.15s warm coffee-shop smile + 1.10s mascot tie + 1.30s KAIRO SPARK outro card

os.makedirs(FRAMES_DIR, exist_ok=True)
os.makedirs(QA_DIR, exist_ok=True)

_SUB_FONT = ImageFont.truetype(FONT_BOLD, 52)
HIGHLIGHT_WORDS = {
    "gps", "phone", "ocean", "airplane", "mode", "satellites", "satellite", "exist",
    "signal", "radio", "time", "precision", "einstein", "century", "useless", "days",
    "twelve", "thousand", "five", "hundred", "miles", "thirty", "one", "earth", "rings",
    "four", "horizon", "space", "fm", "tower", "million", "cars", "billions", "way",
    "wi", "fi", "cell", "blue", "dot", "speed", "light", "distance", "ring", "two",
    "three", "geometry", "paper", "wrong", "state", "tiny", "timing", "error", "massive",
    "location", "thousandth", "second", "hundred", "new", "york", "boston", "atomic",
    "clocks", "clock", "dollars", "billionths", "cheap", "quartz", "dollar", "drifts",
    "fourth", "gap", "snap", "point", "borrows", "accuracy", "flawlessly", "orbit",
    "ground", "albert", "moving", "fast", "slows", "nine", "slower", "kitchen", "gravity",
    "weaker", "faster", "cosmic", "tug", "war", "ahead", "eight", "millionths", "harmless",
    "six", "seven", "day", "highway", "week", "unusable", "launchpad", "slow", "match",
    "internet", "blank", "coordinates", "latitude", "longitude", "elevation", "offline",
    "free", "military", "seventies", "scrambled", "football", "field", "may", "2000",
    "blur", "pinpoint", "glass", "pocket", "whispers", "warping", "left", "turn",
}

ACT_RANGES = [
    ("Act 1 — Airplane Mode Mystery", 1, 7),
    ("Act 2 — 31 Satellites in Space", 8, 13),
    ("Act 3 — How GPS Measures Distance", 14, 21),
    ("Act 4 — The Clock Problem & Sat #4", 22, 30),
    ("Act 5 — Einstein's Relativity", 31, 40),
    ("Act 6 — Offline GPS & May 2000", 41, 45),
    ("Act 7 — The Pocket-Sized Miracle", 46, 49),
]

# Every segment -> list of (subtitle_text, visual_spec, [sfx_tuples])
# sfx tuple: (filename, tier, trim_start, max_dur, offset_from_shot_start, reason)
BEATS = {
    # ================= ACT I: AIRPLANE MODE MYSTERY (0:00 - 0:31) =================
    1: [
        ("Your phone knows exactly where you are.", "scene:g01_1.jpg", [
            ("105_gps_locator_ping.mp3", "t2_soft", 0.0, 0.70, 0.35, "Blue GPS pin pulsing cleanly onto smartphone map"),
        ]),
    ],
    2: [
        ("Even in the middle of the ocean.", "scene:g01_2.jpg", []),
        ("Even with airplane mode on.", "scene:g01_3.jpg", [
            ("136_airplane_cabin_drone.mp3", "t3", 0.0, 2.40, 0.05, "Subtle -37dBFS airplane cabin ambience for Airplane Mode ON"),
            ("76_light_switch_click.mp3", "t1", 0.0, 0.16, 0.25, "Orange Airplane Mode switch toggled ON"),
        ]),
    ],
    3: [
        ("But here's the strange part.", "scene:g01_4.jpg", []),
    ],
    4: [
        ("Those satellites orbiting thousands of miles above you?", "scene:g02_1.jpg", [
            ("05_record_scratch.mp3", "t2_soft", 0.0, 0.55, 0.85, "Golden satellite shrugging WHO? above tiny Earth"),
        ]),
        ("They have absolutely no idea you exist.", "host:01_pose_shrug_question.png", []),
    ],
    5: [
        ("Your phone never sends them a signal.", "scene:g02_2.jpg", [
            ("04_stamp_red_x.mp3", "t2_soft", 0.0, 0.45, 0.20, "Giant red X blocking upward smartphone signal arrow"),
        ]),
    ],
    6: [
        ("Instead, it listens", "scene:g02_3.jpg", []),
        ("to invisible radio broadcasts,", "scene:g03_1.jpg", [
            ("106_sonar_satellite_ping.mp3", "t1", 0.0, 0.75, 0.15, "Satellite beaming invisible cyan radio waves through clouds"),
        ]),
        ("measures time with", "scene:g02_4.jpg", []),
        ("extraordinary precision,", "scene:g03_2.jpg", [
            ("87_stopwatch_beep.mp3", "t1", 0.0, 0.45, 0.12, "Golden PRECISION TIME stopwatch click"),
        ]),
        ("and uses a theory Einstein published over a century ago.", "scene:g03_3.jpg", [
            ("20_chalk_draw.mp3", "t1", 0.0, 1.05, 0.30, "Stickman Einstein drawing TIME arrow on chalkboard"),
        ]),
    ],
    7: [
        ("And without that theory,", "host:06_pose_thinking_lookup.png", []),
        ("GPS would become useless within days.", "scene:g03_4.jpg", [
            ("64_error_buzzer_short.mp3", "t2_soft", 0.0, 0.48, 0.30, "Red USELESS IN DAYS badge flashing over chaotic route"),
        ]),
    ],

    # ================= ACT II: 31 SATELLITES IN SPACE (0:31 - 1:23) =================
    8: [
        ("Twelve thousand five hundred miles above your head,", "scene:g04_1.jpg", [
            ("128_chapter_whoosh_clean.mp3", "t1", 0.0, 0.65, 0.02, "Act II transition zooming 12,500 miles above Earth"),
        ]),
        ("about thirty-one GPS satellites", "scene:g04_2.jpg", [
            ("109_outer_space_orbit_bed.mp3", "t3", 0.0, 6.80, 0.05, "Subtle -37dBFS outer space orbital bed across 31 satellites"),
        ]),
        ("are circling the Earth twice a day.", "scene:g10_1.jpg", []),
    ],
    9: [
        ("They're spaced out in tilted rings so that wherever you stand—", "scene:g10_2.jpg", []),
        ("a busy downtown street,", "scene:g04_3.jpg", [
            ("139_city_traffic_bed.mp3", "t3", 0.0, 2.80, 0.05, "Subtle -37dBFS city street ambience for downtown scene"),
        ]),
        ("a remote mountain trail,", "scene:g04_4.jpg", []),
        ("or the middle of the Pacific—at least four of them are always in view above the horizon.", "scene:g05_1.jpg", [
            ("105_gps_locator_ping.mp3", "t1", 0.0, 0.60, 0.40, "Four satellites pinging cleanly over Pacific horizon"),
        ]),
    ],
    10: [
        ("Every fraction of a second, each satellite broadcasts", "scene:g05_2.jpg", []),
        ("one simple message in every direction:", "scene:g10_3.jpg", [
            ("102_digital_watch_beep.mp3", "t1", 0.0, 0.45, 0.20, "Satellite dish beaming digital 12:00:00.000 clock pulse"),
        ]),
        ("Here is where I am in space, and here is the exact time I sent this.", "scene:g05_3.jpg", []),
    ],
    11: [
        ("That's all it does.", "host:04_pose_eureka_point_up.png", []),
        ("It works just like an old FM radio station.", "scene:g05_4.jpg", [
            ("110_radio_dial_clicks.mp3", "t2_soft", 0.0, 0.65, 0.30, "Old FM radio tower broadcasting concentric sound waves"),
        ]),
    ],
    12: [
        ("A million cars can listen to the same radio tower at once", "scene:g06_1.jpg", []),
        ("without the tower knowing a single driver is tuned in.", "scene:g10_4.jpg", []),
    ],
    13: [
        ("Because GPS is strictly one-way,", "scene:g06_4.jpg", []),
        ("billions of phones can use it at the exact same moment—", "scene:g06_2.jpg", [
            ("01_pop_appear.mp3", "t1", 0.0, 0.25, 0.20, "Billions of stickmen popping up raising phones around Earth"),
        ]),
        ("without overloading anything, and without needing Wi-Fi or a cell tower.", "scene:g06_3.jpg", [
            ("16_correct_chime.mp3", "t2_soft", 0.0, 0.65, 1.45, "Crossed Wi-Fi/cell towers beside green GPS OK checkmark"),
        ]),
    ],

    # ================= ACT III: HOW GPS MEASURES DISTANCE (1:23 - 2:16) =================
    14: [
        ("Turning those quiet timestamps into a blue dot on your screen", "scene:g11_1.jpg", [
            ("80_iphone_ding.mp3", "t2_soft", 0.0, 0.55, 0.30, "Smartphone screen lighting up TIME RECEIVED from satellite"),
        ]),
        ("comes down to one simple fact: radio waves travel at the speed of light.", "scene:g07_1.jpg", [
            ("14_swoosh_fast.mp3", "t1", 0.0, 0.36, 1.35, "Golden SPEED OF LIGHT arrow streaking across deep space"),
        ]),
    ],
    15: [
        ("When a signal from Satellite One hits your phone,", "scene:g07_2.jpg", [
            ("106_sonar_satellite_ping.mp3", "t1", 0.0, 0.70, 0.30, "SAT 1 signal hitting smartphone with 0.067 SEC stopwatch"),
        ]),
        ("your phone checks how long the message spent traveling through space.", "scene:g38_1.jpg", []),
    ],
    16: [
        ("Travel time multiplied by the speed of light", "scene:g07_3.jpg", []),
        ("gives you one thing—your exact distance from that satellite.", "scene:g07_4.jpg", [
            ("107_microscope_tech_click.mp3", "t1", 0.0, 0.35, 0.55, "Taut blue measuring tape locking exact SAT 1 distance"),
        ]),
    ],
    17: [
        ("On a map, one distance doesn't pinpoint you.", "scene:g08_1.jpg", [
            ("45_bubble_pop_soft.mp3", "t1", 0.0, 0.26, 1.45, "SAT 1 blue distance ring drawn across world map"),
        ]),
        ("It just draws a giant ring of every possible spot you could be standing.", "scene:g38_2.jpg", []),
    ],
    18: [
        ("So your phone listens to Satellite Two. Now two rings overlap,", "scene:g08_2.jpg", [
            ("01_pop_appear.mp3", "t1", 0.0, 0.25, 1.15, "SAT 2 green ring overlapping to mark 2 SPOTS"),
        ]),
        ("narrowing your location down to just two possible spots on Earth.", "scene:g38_3.jpg", []),
    ],
    19: [
        ("Add Satellite Three, and only one spot matches all three rings at once.", "scene:g08_3.jpg", [
            ("03_ding_eureka.mp3", "t2_soft", 0.0, 0.65, 1.10, "SAT 3 orange ring snapping cleanly to 1 SPOT checkmark"),
        ]),
    ],
    20: [
        ("Clean, simple geometry.", "scene:g11_2.jpg", [
            ("52_paper_slide.mp3", "t1", 0.0, 0.45, 0.05, "Crisp 3 SATS = 1 DOT geometry compass blueprint"),
        ]),
        ("On paper, three satellites", "scene:g08_4.jpg", []),
        ("should be enough to find anyone on the planet.", "scene:g11_3.jpg", []),
    ],
    21: [
        ("In real life, three satellites", "scene:g11_4.jpg", [
            ("05_record_scratch.mp3", "t2_soft", 0.0, 0.52, 0.10, "Plot twist red warning map jumping wildly across states"),
        ]),
        ("would drop your blue dot in the wrong state.", "scene:g09_4.jpg", [
            ("130_cartoon_deflate_fail.mp3", "t2_soft", 0.0, 0.65, 0.40, "Sticky-Note Exec dismayed at WRONG STATE phone screen"),
        ]),
    ],

    # ================= ACT IV: THE CLOCK PROBLEM & SAT #4 (2:16 - 3:19) =================
    22: [
        ("Here's why: light moves absurdly fast.", "scene:g12_1.jpg", [
            ("14_swoosh_fast.mp3", "t2_soft", 0.0, 0.36, 0.60, "Blinding 186,000 MI/S light beam blowing stickman back"),
        ]),
        ("Which means one tiny timing error", "scene:g12_3.jpg", []),
        ("becomes a massive location error.", "scene:g09_2.jpg", [
            ("15_stamp_thud.mp3", "t2", 0.25, 0.50, 0.25, "TINY TIME ERROR -> HUGE MAP ERROR rule impact"),
        ]),
    ],
    23: [
        ("If your phone's clock is off by just a single thousandth of a second,", "scene:g12_2.jpg", [
            ("87_stopwatch_beep.mp3", "t1", 0.0, 0.45, 0.85, "Magnifying glass zooming onto tiny 0.001 SEC tick"),
        ]),
        ("your distance calculation misses the mark", "scene:g09_3.jpg", []),
        ("by nearly two hundred miles.", "scene:g12_4.jpg", []),
    ],
    24: [
        ("You'd open your map in New York", "scene:g13_1.jpg", []),
        ("and watch your blue dot", "scene:g09_1.jpg", []),
        ("show up near Boston.", "scene:g13_2.jpg", [
            ("132_suction_pop_pull.mp3", "t1", 0.0, 0.35, 0.15, "BOSTON?! lobster waving beside misplaced harbor blue pin"),
        ]),
    ],
    25: [
        ("GPS satellites solve this by carrying atomic clocks on board—", "scene:g13_3.jpg", []),
        ("instruments worth hundreds of thousands of dollars", "scene:g13_4.jpg", [
            ("06_cash_register.mp3", "t2_soft", 0.0, 0.70, 0.25, "$200,000+ green price tag dangling off golden atomic clock"),
        ]),
        ("that stay accurate down to a few billionths of a second.", "scene:g14_1.jpg", [
            ("104_digital_signal_hum.mp3", "t1", 0.0, 0.65, 0.15, "Glowing cesium atom pulsing BILLIONTH OF A SEC precision"),
        ]),
    ],
    26: [
        ("Your phone? It has a cheap quartz clock", "scene:g14_4.jpg", []),
        ("that costs less than a dollar", "scene:g14_2.jpg", []),
        ("and drifts every single day.", "scene:g14_3.jpg", [
            ("127_clock_wind_mechanical.mp3", "t1", 0.0, 0.70, 0.15, "Sweating DRIFTS DAILY quartz wristwatch wobbling off-beat"),
        ]),
    ],
    27: [
        ("So engineers added a fourth satellite.", "scene:g15_1.jpg", [
            ("133_tympani_bing_reveal.mp3", "t2", 0.0, 0.80, 0.35, "Dramatic SAT #4! golden sunburst reveal in night sky"),
        ]),
    ],
    28: [
        ("With four satellites instead of three,", "scene:g38_4.jpg", []),
        ("your phone compares all four distance rings at once.", "scene:g15_2.jpg", []),
        ("If its own cheap clock is slightly off,", "scene:g15_4.jpg", []),
        ("the four rings won't quite meet—there'll be an awkward gap right in the middle.", "scene:g15_3.jpg", [
            ("64_error_buzzer_short.mp3", "t1", 0.0, 0.45, 0.70, "Red arrow pointing to misaligned white diamond GAP!"),
        ]),
    ],
    29: [
        ("So your phone nudges its own clock", "scene:g16_1.jpg", [
            ("107_microscope_tech_click.mp3", "t1", 0.0, 0.35, 0.35, "Tiny silver wrench nudging phone clock hand +0.001s"),
        ]),
        ("forward or backward", "scene:g16_2.jpg", []),
        ("until all four rings snap cleanly", "scene:g16_3.jpg", [
            ("119_deadbolt_lock_snap.mp3", "t2", 0.0, 0.45, 0.25, "All 4 colored rings locking cleanly onto PERFECT LOCK!"),
        ]),
        ("onto one single point.", "scene:g16_4.jpg", []),
    ],
    30: [
        ("Without ever carrying an atomic clock,", "scene:g17_1.jpg", []),
        ("your phone borrows atomic accuracy", "scene:g17_2.jpg", [
            ("16_correct_chime.mp3", "t2_soft", 0.0, 0.60, 0.15, "Crowned smartphone glowing with ATOMIC ACCURACY"),
        ]),
        ("straight from space.", "scene:g17_3.jpg", []),
    ],

    # ================= ACT V: EINSTEIN'S RELATIVITY (3:19 - 5:05) =================
    31: [
        ("At this point, you've got four satellites,", "scene:g17_4.jpg", [
            ("128_chapter_whoosh_clean.mp3", "t1", 0.0, 0.65, 0.02, "Act V transition across four synced orbiting satellites"),
        ]),
        ("pinpoint geometry, and atomic clocks synced across the sky.", "scene:g18_1.jpg", []),
        ("It should work flawlessly.", "scene:g18_2.jpg", [
            ("121_glass_shatter_small.mp3", "t2_soft", 0.0, 0.65, 0.40, "Green FLAWLESS? ribbon snapping right down the middle"),
        ]),
    ],
    32: [
        ("Except time itself doesn't tick at the same speed in orbit", "scene:g18_3.jpg", [
            ("07_clock_ticking.mp3", "t1", 0.0, 1.15, 0.20, "Split-screen ORBIT TIME != GROUND TIME clocks ticking"),
        ]),
        ("as it does down here on the ground.", "scene:g18_4.jpg", []),
    ],
    33: [
        ("More than a hundred years ago, Albert Einstein", "scene:g19_1.jpg", [
            ("20_chalk_draw.mp3", "t1", 0.0, 0.95, 0.45, "Stickman Einstein pointing to 1905 / 1915 chalkboard"),
        ]),
        ("proved two strange things about time.", "scene:g19_2.jpg", []),
    ],
    34: [
        ("First, moving fast slows time down.", "scene:g20_3.jpg", []),
        ("GPS satellites whip around Earth", "scene:g19_3.jpg", [
            ("14_swoosh_fast.mp3", "t1", 0.0, 0.36, 0.15, "9,000 MPH GPS satellite streaking across starry space"),
        ]),
        ("at nearly nine thousand miles an hour,", "scene:g19_4.jpg", []),
        ("and that sheer speed makes their onboard clocks", "scene:g20_1.jpg", [
            ("97_clock_tick_slow.mp3", "t1", 0.35, 1.15, 0.15, "Icy blue SLOWER satellite clock dragging sluggishly"),
        ]),
        ("tick slightly slower than clocks", "scene:g20_4.jpg", []),
        ("sitting still on your kitchen counter.", "scene:g20_2.jpg", []),
    ],
    35: [
        ("Second, gravity slows time down too—", "scene:g21_1.jpg", [
            ("34_bass_drop.mp3", "t2_soft", 0.0, 0.95, 0.15, "Heavy Earth bending purple spacetime gravity well"),
        ]),
        ("the closer you are to a massive planet, the slower your clock runs.", "scene:g21_2.jpg", []),
        ("Because GPS satellites sit twelve thousand miles up in much weaker gravity,", "scene:g21_3.jpg", []),
        ("their clocks actually tick faster than ours.", "scene:g21_4.jpg", [
            ("74_bell_desk_ding.mp3", "t1", 0.0, 0.70, 0.25, "Golden FASTER! high-orbit clock sparkling rapidly"),
        ]),
    ],
    36: [
        ("So you end up with a cosmic tug-of-war.", "scene:g22_3.jpg", []),
        ("Speed pulls satellite time slightly backward.", "scene:g22_1.jpg", []),
        ("Weaker gravity pushes it", "scene:g22_2.jpg", [
            ("131_balloon_inflate_expand.mp3", "t1", 0.0, 0.70, 0.15, "Giant muscular orange GRAVITY yanking tug-of-war rope"),
        ]),
        ("much further forward.", "scene:g22_4.jpg", []),
    ],
    37: [
        ("When you add both effects together,", "scene:g23_1.jpg", [
            ("03_ding_eureka.mp3", "t2_soft", 0.0, 0.65, 0.55, "-7 + +45 = +38 MICROSECONDS glowing balance reveal"),
        ]),
        ("every GPS satellite clock naturally runs ahead of Earth clocks", "scene:g23_3.jpg", []),
        ("by about thirty-eight millionths of a second every single day.", "scene:g23_2.jpg", []),
    ],
    38: [
        ("Thirty-eight millionths of a second sounds completely harmless.", "scene:g23_4.jpg", [
            ("59_cartoon_blink.mp3", "t1", 0.0, 0.45, 1.30, "Stickman squinting playfully HARMLESS? through magnifying glass"),
        ]),
        ("Remember the rule, though:", "scene:g24_2.jpg", []),
        ("one tiny timing error", "scene:g24_3.jpg", [
            ("113_go_stone_woodblock.mp3", "t1", 0.0, 0.40, 0.20, "38 us domino chain tipping toward MILES OFF tower"),
        ]),
        ("becomes a massive location error.", "scene:g24_1.jpg", []),
    ],
    39: [
        ("Left uncorrected, that tiny daily gap", "scene:g24_4.jpg", []),
        ("would push your GPS location off by six to seven miles every single day.", "scene:g25_1.jpg", [
            ("64_error_buzzer_short.mp3", "t1", 0.0, 0.48, 0.55, "+6-7 MILES / DAY drift gauge surging into red zone"),
        ]),
        ("Day one, you're across town.", "scene:g25_2.jpg", []),
        ("By day five, your map thinks", "scene:g25_3.jpg", [
            ("130_cartoon_deflate_fail.mp3", "t2_soft", 0.0, 0.65, 0.35, "Bewildered convertible driver staring at cow in wheat field"),
        ]),
        ("you're thirty miles off the highway.", "scene:g25_4.jpg", []),
        ("Within a week, the entire system would be unusable.", "scene:g26_1.jpg", [
            ("15_stamp_thud.mp3", "t2", 0.25, 0.50, 1.10, "Huge red DAY 7 UNUSABLE! rubber stamp slamming map"),
        ]),
    ],
    40: [
        ("So before a GPS satellite ever leaves the launchpad,", "scene:g26_2.jpg", []),
        ("engineers deliberately tune its atomic clock", "scene:g26_3.jpg", [
            ("127_clock_wind_mechanical.mp3", "t1", 0.0, 0.70, 0.25, "Engineer screwdriver dialing atomic clock PRE-TUNED SLOW"),
        ]),
        ("to tick slightly too slow on Earth.", "scene:g26_4.jpg", [
            ("134_suspense_riser_clean.mp3", "t2_soft", 0.0, 0.95, 0.20, "Rocket roaring off launchpad into twilight sky"),
        ]),
        ("The moment it settles into orbit,", "scene:g27_1.jpg", []),
        ("Einstein's gravity shift", "scene:g27_2.jpg", []),
        ("speeds it right back up", "scene:g27_3.jpg", [
            ("16_correct_chime.mp3", "t2_soft", 0.0, 0.60, 0.15, "Orbit and Earth clocks pulsing in PERFECT SYNC"),
        ]),
        ("to match clocks on the ground.", "scene:g27_4.jpg", []),
    ],

    # ================= ACT VI: OFFLINE GPS & MAY 2000 (5:05 - 6:00) =================
    41: [
        ("One everyday question still throws people off:", "scene:g28_3.jpg", [
            ("128_chapter_whoosh_clean.mp3", "t1", 0.0, 0.65, 0.02, "Act VI transition to Sticky-Note Exec asking WAIT-WHY?"),
        ]),
        ("if GPS doesn't need the internet,", "scene:g28_4.jpg", []),
        ("why does your map screen turn blank", "scene:g28_2.jpg", []),
        ("the moment you lose cell service?", "scene:g28_1.jpg", [
            ("108_power_down_mute_sweep.mp3", "t2_soft", 0.0, 0.65, 0.20, "Forest hiker losing signal bars to NO SERVICE"),
        ]),
    ],
    42: [
        ("Because GPS only hands your phone raw coordinates—", "scene:g29_1.jpg", [
            ("103_computer_data_process.mp3", "t1", 0.0, 0.85, 0.30, "Satellite beaming raw 37.77N 122.41W coordinates onto grid"),
        ]),
        ("latitude, longitude, and elevation straight from space.", "scene:g29_2.jpg", []),
        ("The roads, street names, and live traffic are separate map files", "scene:g29_3.jpg", []),
        ("downloaded through your data plan.", "scene:g29_4.jpg", [
            ("52_paper_slide.mp3", "t1", 0.0, 0.45, 0.25, "Two transparent coordinate and road map layers sliding together"),
        ]),
    ],
    43: [
        ("If you save an offline map before a hike or a flight,", "scene:g30_1.jpg", [
            ("111_button_push_click.mp3", "t1", 0.0, 0.25, 0.45, "Stickman tapping green SAVE OFFLINE MAP button"),
        ]),
        ("flip on airplane mode, and open the app,", "scene:g30_2.jpg", [
            ("76_light_switch_click.mp3", "t1", 0.0, 0.16, 0.25, "Thumb flipping orange AIRPLANE MODE ON switch"),
        ]),
        ("that little blue dot will still glide down every road", "scene:g30_3.jpg", []),
        ("without a single bar of signal.", "scene:g30_4.jpg", [
            ("105_gps_locator_ping.mp3", "t2_soft", 0.0, 0.65, 0.35, "0 BARS paired cleanly with green GPS LOCKED badge"),
        ]),
    ],
    44: [
        ("And it's free for the exact same reason FM radio is free.", "scene:g31_1.jpg", []),
        ("The U.S. military built the constellation starting in the seventies", "scene:g31_2.jpg", [
            ("94_projector_film.mp3", "t1", 0.32, 1.15, 0.20, "Retro 1970s military radar command room flashback"),
        ]),
        ("and originally scrambled the public signal", "scene:g31_3.jpg", []),
        ("on purpose", "scene:g31_4.jpg", [
            ("35_electric_spark.mp3", "t2_soft", 0.0, 0.55, 0.10, "Red SIGNAL BLUR: ON switch zapping golden radio waves"),
        ]),
        ("so civilian receivers could only get within a football field.", "scene:g32_1.jpg", []),
    ],
    45: [
        ("In May of 2000,", "scene:g32_2.jpg", [
            ("09_page_flip.mp3", "t2_soft", 0.0, 0.39, 0.10, "Dramatic calendar flipping crisply to MAY 2000"),
        ]),
        ("they turned that blur off permanently,", "scene:g32_3.jpg", [
            ("76_light_switch_click.mp3", "t2", 0.0, 0.16, 0.40, "Hand flipping SIGNAL BLUR breaker firmly OFF CLICK!"),
        ]),
        ("opening pinpoint accuracy to the whole world.", "scene:g32_4.jpg", [
            ("03_ding_eureka.mp3", "t2_soft", 0.0, 0.65, 0.35, "Blurry red error zone snapping down to PINPOINT checkmark"),
        ]),
    ],

    # ================= ACT VII: THE POCKET-SIZED MIRACLE (6:00 - 6:35) =================
    46: [
        ("Now think about that ordinary", "scene:g33_1.jpg", [
            ("128_chapter_whoosh_clean.mp3", "t1", 0.0, 0.65, 0.02, "Gentle Act VII transition to denim pocket smartphone"),
        ]),
        ("slab of glass", "scene:g33_3.jpg", []),
        ("sitting in your pocket right now.", "scene:g33_2.jpg", [
            ("32_footsteps.mp3", "t1", 0.0, 0.90, 0.10, "Stickman strolling calmly down golden-hour sidewalk"),
        ]),
    ],
    47: [
        ("The next time you pull it out in a strange city,", "scene:g34_1.jpg", []),
        ("or glance down at that quiet blue dot", "scene:g34_2.jpg", []),
        ("while turning onto a side street,", "scene:g34_3.jpg", []),
        ("remember what's actually happening", "scene:g33_4.jpg", [
            ("104_digital_signal_hum.mp3", "t1", 0.0, 0.85, 0.15, "Glowing cyan-gold orbital circuitry awakening beneath glass"),
        ]),
        ("behind the screen.", "scene:g34_4.jpg", [
            ("109_outer_space_orbit_bed.mp3", "t3", 0.0, 12.50, 0.05, "Subtle -37dBFS cosmic orbital bed across grand finale"),
        ]),
    ],
    48: [
        ("Your phone isn't asking anyone where you are.", "scene:g35_1.jpg", []),
        ("It's silently catching faint whispers of light", "scene:g35_2.jpg", [
            ("106_sonar_satellite_ping.mp3", "t1", 0.0, 0.70, 0.20, "Golden starlight radio whispers drifting through night clouds"),
        ]),
        ("from thirty-one falling atomic clocks", "scene:g35_3.jpg", []),
        ("twelve thousand miles overhead,", "scene:g35_4.jpg", []),
        ("solving a four-way geometry puzzle in real time,", "scene:g36_1.jpg", [
            ("107_microscope_tech_click.mp3", "t1", 0.0, 0.35, 0.45, "Holographic 4-ring geometry puzzle snapping over phone"),
        ]),
        ("and correcting for the warping", "scene:g36_2.jpg", []),
        ("of space and time itself—", "scene:g36_3.jpg", []),
        ("all just so", "scene:g36_4.jpg", [
            ("02_whoosh_card.mp3", "t1", 0.0, 0.55, 0.05, "Cinematic zoom back from space onto phone turn arrow"),
        ]),
        ("you don't miss your left turn.", "scene:g37_1.jpg", []),
    ],
    # Segment 49 = Visual-only warm outro tail (3.55s) after voice ends
    49: [
        ("", "scene:g37_2.jpg", []),
        ("", "scene:g37_3.jpg", []),
        ("", "scene:g37_4.jpg", [
            ("100_calm_chime_end.mp3", "t2_soft", 0.0, 1.35, 0.08, "Starry KAIRO SPARK outro card with winking GPS satellite"),
        ]),
    ],
}

# Preemptive subtitle-safe vertical headroom lifts (seamless edge-extended so multi-tone BGs have ZERO seams!)
HEADROOM_LIFT = {
    "g09_1.jpg": 145,  # Keep "NEW YORK" / "200 MILES OFF!" cleanly above subtitles
    "g09_2.jpg": 195,  # Keep "TINY TIME ERROR -> HUGE MAP ERROR" cleanly above subtitles
    "g09_3.jpg": 185,  # Keep "200 MILES" red ruler cleanly above subtitles
    "g19_2.jpg": 115,  # Keep chalk "SPEED / GRAVITY" cleanly above subtitles
    "g19_4.jpg": 140,  # Keep "9,000 MPH" speedometer readout cleanly above subtitles
    "g24_1.jpg": 200,  # Keep "TINY TIME ERROR / HUGE MAP ERROR" cleanly above subtitles
    "g28_4.jpg": 175,  # Keep "GPS SIGNAL ✓ / MAP TILES ✕" pills cleanly above subtitles
    "g29_2.jpg": 100,  # Keep glowing "ELEVATION" pill cleanly above subtitles
    "g30_4.jpg": 155,  # Keep "0 BARS / GPS LOCKED ✓" cleanly above subtitles
    "g32_3.jpg": 155,  # Keep green "OFF" breaker text cleanly above subtitles
}


def load_visual(spec):
    kind, name = spec.split(":", 1)
    if kind == "scene":
        p = os.path.join(SCENES_HD, name)
        if not os.path.exists(p):
            p = os.path.join(SCENES_RAW, name)
        im = Image.open(p).convert("RGB")
        if im.size != (1920, 1080):
            im = im.resize((1920, 1080), Image.Resampling.LANCZOS)
        if name in HEADROOM_LIFT:
            lift_px = HEADROOM_LIFT[name]
            nh = 1080 - lift_px
            nw = int(round(1920 * (nh / 1080.0)))
            scaled = im.resize((nw, nh), Image.Resampling.LANCZOS)
            ox = (1920 - nw) // 2
            # Seamless edge-replicated canvas: preserves split-color backgrounds with ZERO horizontal/vertical seams!
            canvas = Image.new("RGB", (1920, 1080))
            canvas.paste(scaled, (ox, 0))
            if ox > 0:
                left_col = scaled.crop((0, 0, 2, nh)).resize((ox, nh), Image.Resampling.BILINEAR)
                right_col = scaled.crop((nw - 2, 0, nw, nh)).resize((1920 - ox - nw, nh), Image.Resampling.BILINEAR)
                canvas.paste(left_col, (0, 0))
                canvas.paste(right_col, (ox + nw, 0))
            bot_strip = canvas.crop((0, nh - 3, 1920, nh)).resize((1920, 1080 - nh), Image.Resampling.BILINEAR)
            canvas.paste(bot_strip, (0, nh))
            return canvas
        return im
    if kind == "host":
        # Pure #FFFFFF white-background Host deadpan reaction intercut (Rule 5, capped <=5!)
        canvas = Image.new("RGB", (1920, 1080), (255, 255, 255))
        sp = Image.open(os.path.join(HOST_DIR, name)).convert("RGBA")
        bbox = sp.getbbox()
        if bbox:
            sp = sp.crop(bbox)
        target_h = 740
        target_w = int(round(sp.width * (target_h / sp.height)))
        sp = sp.resize((target_w, target_h), Image.Resampling.LANCZOS)
        canvas.paste(sp, ((1920 - target_w) // 2, 75), sp)
        return canvas
    raise ValueError(f"Unknown visual spec: {spec}")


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
            if l1 <= 52 and l2 <= 52 and abs(l1 - l2) < best_diff:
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
        return json.load(open(WORDS_JSON))
    from faster_whisper import WhisperModel
    wm = WhisperModel("base.en", device="cpu", compute_type="int8")
    wsegs, _ = wm.transcribe(VOICE_MP3, word_timestamps=True)
    words = []
    for s in wsegs:
        for w in s.words:
            words.append({"w": w.word.strip(), "nw": norm_w(w.word), "s": round(w.start, 3), "e": round(w.end, 3)})
    with open(WORDS_JSON, "w") as f:
        json.dump(words, f, indent=2)
    return words


def validate_sfx_governance(sfx_list):
    cat = json.load(open(SFX_CATALOG))
    by_file = {it["file"]: it for it in cat["items"]}
    discrete_times = []
    last_used = {}
    rare_count = 0
    for s in sorted(sfx_list, key=lambda x: x["time"]):
        fn = s["file"]
        assert fn in by_file, f"SFX NOT IN CATALOG: {fn}"
        meta = by_file[fn]
        assert meta.get("auditioned") is True and meta.get("status") == "VERIFIED_CLEAN", f"UNAUDITIONED SFX BLOCKED: {fn}"
        assert s.get("reason") and len(s["reason"].strip()) >= 12, f"MISSING VISUAL MOTIVATION REASON: {fn}"
        if meta.get("category") == "comedy_meme_rare":
            rare_count += 1
        cd = meta.get("cooldownSec", 18)
        if fn in last_used:
            gap_cd = s["time"] - last_used[fn]
            assert gap_cd >= cd, f"SFX COOLDOWN VIOLATION: {fn} at {s['time']:.2f}s (gap {gap_cd:.1f}s < {cd}s)"
        last_used[fn] = s["time"]
        if s["tier"] != "t3":
            if discrete_times:
                gap = s["time"] - discrete_times[-1]
                assert gap >= 1.2, f"DISCRETE SFX STACKED ({gap:.2f}s < 1.2s) at {s['time']:.2f}s ({fn})"
            discrete_times.append(s["time"])
    assert rare_count <= 2, f"RARE MEME QUOTA EXCEEDED: {rare_count} > 2"
    print(f"SFX GOVERNANCE GATE PASSED: {len(discrete_times)} discrete + {len(sfx_list)-len(discrete_times)} ambience beds, {rare_count} rare memes, 100% VERIFIED_CLEAN!")


def probe_sfx(path, trim_start=0.0, use_dur=None):
    af = f"atrim={trim_start:.3f}" + (f":{trim_start + use_dur:.3f}" if use_dur else "") + ",asetpts=PTS-STARTPTS,volumedetect"
    r = subprocess.run(["ffmpeg", "-i", path, "-af", af, "-f", "null", "-"], capture_output=True, text=True)
    m_mean = re.search(r"mean_volume:\s*([-\d.]+)", r.stderr)
    m_max = re.search(r"max_volume:\s*([-\d.]+)", r.stderr)
    m_dur = re.search(r"Duration:\s*(\d+):(\d+):([\d.]+)", r.stderr)
    dur = int(m_dur.group(1)) * 3600 + int(m_dur.group(2)) * 60 + float(m_dur.group(3)) if m_dur else 1.0
    return max(0.05, dur - trim_start), (float(m_mean.group(1)) if m_mean else -20.0), (float(m_max.group(1)) if m_max else -3.0)


def compute_sfx_gain_db(tier, mean_db, max_db):
    if tier == "t3":
        return round(max(-34.0, min(-3.0, -37.0 - mean_db)), 1)
    if tier == "t2":
        return round(max(-24.0, min(6.0, -10.5 - max_db)), 1)
    if tier == "t2_soft":
        return round(max(-24.0, min(6.0, -14.0 - max_db)), 1)
    return round(max(-24.0, min(6.0, -15.5 - max_db)), 1)


def build_frames_and_qa():
    sdata = json.load(open(SEGS_JSON))
    segs_by_id = {s["id"]: s for s in sdata["segments"]}
    all_words = run_whisper()
    voice_dur = sdata["duration"]
    total_dur = round(voice_dur + OUTRO_CUSHION_SEC, 3)

    frames = []
    sfx_list = []
    for sid in sorted(BEATS.keys()):
        beats = BEATS[sid]
        if sid == 49:
            # Visual-only warm 3-shot outro tail after narration finishes (3.55s total)
            bounds = [voice_dur, round(voice_dur + 1.15, 3), round(voice_dur + 2.25, 3), total_dur]
        else:
            seg = segs_by_id[sid]
            s0, s1 = seg["start"], seg["end"]
            seg_end = round(s1 + seg["pause"], 3) if sid < 48 else voice_dur
            seg_words = [w for w in all_words if w["s"] >= s0 - 0.20 and w["e"] <= s1 + 0.30]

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
                            if ok2 and d < 2.4 and d < best_d and seg_words[wi]["s"] > bounds[-1] + 0.45:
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

    # RULE 18 HARD ASSERTIONS
    specs = [f["spec"] for f in frames]
    dups = [s for s in set(specs) if specs.count(s) > 1]
    assert not dups, f"REUSED VISUAL PANELS: {dups}"
    assert all("+reveal_left" not in s and "+closeup" not in s for s in specs), "BANNED HACK!"
    host_count = sum(1 for s in specs if s.startswith("host:"))
    assert host_count <= 5, f"HOST POSE SPAM: {host_count} > 5"
    validate_sfx_governance(sfx_list)

    # Verify all 148 scene panels exist
    used_scenes = sorted([s.split(":", 1)[1] for s in specs if s.startswith("scene:")])
    avail_scenes = sorted([f for f in os.listdir(SCENES_HD) if f.endswith(".jpg")])
    unused = sorted(set(avail_scenes) - set(used_scenes))
    print(f"PANEL COVERAGE: {len(used_scenes)}/{len(avail_scenes)} HD panels used (unused={unused})")

    long_shots = [(i + 1, f["seg"], f["dur"], f["spec"], f["sub"]) for i, f in enumerate(frames) if f["dur"] > 4.50]
    avg_d = round(sum(f["dur"] for f in frames) / len(frames), 2)
    max_d = round(max(f["dur"] for f in frames), 2)
    print(f"SHOT STATS: {len(frames)} 100%-unique shots | host={host_count} | avg={avg_d}s | max={max_d}s | >4.5s count={len(long_shots)}")
    for ls in long_shots:
        print(f"  NOTE LONG SHOT #{ls[0]:03d} S{ls[1]:02d} ({ls[2]:.2f}s) {ls[3]} | {ls[4]}")

    concat_lines = []
    for idx, item in enumerate(frames, 1):
        im = burn_sub(load_visual(item["spec"]), item["sub"])
        fp = os.path.join(FRAMES_DIR, f"f_{idx:03d}.jpg")
        im.save(fp, quality=94)
        item["file"] = fp
        concat_lines.append(f"file '{fp}'")
        concat_lines.append(f"duration {max(0.05, item['dur']):.3f}")
    concat_lines.append(f"file '{frames[-1]['file']}'")

    cpath = os.path.join(EP_DIR, "concat_full.txt")
    with open(cpath, "w") as f:
        f.write("\n".join(concat_lines) + "\n")

    # Build Act-by-Act QA Contact Sheets (Rule 13 — ALL 7 ACTS)
    fl = ImageFont.truetype(FONT_BOLD, 17)
    tw, th = 480, 270
    for act_idx, (act_name, s_lo, s_hi) in enumerate(ACT_RANGES, 1):
        act_frames = [(i + 1, fr) for i, fr in enumerate(frames) if s_lo <= fr["seg"] <= s_hi]
        cols = 5
        rows = (len(act_frames) + cols - 1) // cols
        sheet = Image.new("RGB", (cols * tw, rows * th), (24, 24, 28))
        ds = ImageDraw.Draw(sheet)
        for ti, (fnum, fr) in enumerate(act_frames):
            r, c = divmod(ti, cols)
            sheet.paste(Image.open(fr["file"]).resize((tw, th), Image.Resampling.LANCZOS), (c * tw, r * th))
            ds.rectangle([c * tw + 4, r * th + 4, c * tw + 245, r * th + 28], fill=(0, 0, 0))
            ds.text((c * tw + 8, r * th + 5), f"#{fnum:03d} S{fr['seg']:02d} ({fr['dur']:.1f}s) {fr['spec'].split(':')[1][:9]}", font=fl, fill=(255, 224, 102))
        sp = os.path.join(QA_DIR, f"verify_act{act_idx}_sheet.jpg")
        sheet.save(sp, quality=90)
        print(f"  Saved QA Sheet {act_idx}/7 ({len(act_frames)} shots) -> {sp}")

    srt_lines = []
    srt_idx = 1
    for fr in frames:
        if fr["sub"].strip():
            srt_lines.append(f"{srt_idx}\n{fmt_srt(fr['start'])} --> {fmt_srt(fr['end'])}\n{fr['sub']}\n")
            srt_idx += 1
    with open(OUT_SRT, "w") as f:
        f.write("\n".join(srt_lines))

    meta = {"duration": total_dur, "voice_duration": voice_dur, "total_shots": len(frames), "host_count": host_count, "avg_dur": avg_d, "max_dur": max_d, "concat": cpath, "frames": frames, "sfx": sfx_list}
    with open(os.path.join(EP_DIR, "plan_full.json"), "w") as f:
        json.dump(meta, f, indent=2)
    print(f"DONE FRAMES & QA! {len(frames)} 100%-unique HD shots ({total_dur:.2f}s / {total_dur/60:.2f} min), {len(sfx_list)} governed SFX.")


def encode_master():
    m = json.load(open(os.path.join(EP_DIR, "plan_full.json")))
    validate_sfx_governance(m["sfx"])
    dur = m["duration"]
    aud_out = os.path.join(AUD_DIR, "ep05_full_mixed_audio.mp3")
    cmd = ["ffmpeg", "-y", "-i", VOICE_MP3]
    valid = []
    for s in m["sfx"]:
        p = os.path.join(SFX_DIR, s["file"])
        avail_dur, smean, smax = probe_sfx(p, s["trim_start"], s["max_dur"])
        use_dur = min(s["max_dur"], avail_dur)
        gdb = compute_sfx_gain_db(s["tier"], smean, smax)
        cmd.extend(["-i", p])
        valid.append((s, use_dur, gdb))

    # Pad voice track cleanly with apad so total audio reaches exact dur (including 2.6s outro card!)
    filters = [f"[0:a]aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur={dur:.3f}[v]"]
    mix_ins = ["[v]"]
    for i, (s, use_dur, gdb) in enumerate(valid, 1):
        d_ms = max(0, int(round(s["time"] * 1000)))
        ts = s["trim_start"]
        if s["tier"] == "t3":
            fin = min(0.35, round(use_dur * 0.15, 3))
            fout_d = min(0.45, round(use_dur * 0.20, 3))
        else:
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
    filters.append(f"{''.join(mix_ins)}amix=inputs={len(mix_ins)}:duration=first:dropout_transition=0:normalize=0,loudnorm=I=-14.0:TP=-1.0:LRA=11[aout]")
    fc_path = os.path.join(AUD_DIR, "sfx_filtergraph.txt")
    with open(fc_path, "w") as f:
        f.write(";\n".join(filters))
    cmd.extend(["-filter_complex", ";".join(filters), "-map", "[aout]", "-c:a", "libmp3lame", "-b:a", "192k", "-t", f"{dur:.3f}", aud_out])
    print(f"Mixing {len(valid)} calibrated SFX with full voiceover...", flush=True)
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    print(f"Encoding 1080p master MP4 -> {OUT_MP4}...", flush=True)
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
    print(f"DONE FULL EP #5 MASTER -> {OUT_MP4} ({dur:.2f}s / {dur/60:.2f} min)", flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--frames-only", action="store_true")
    ap.add_argument("--encode", action="store_true")
    args = ap.parse_args()
    if args.frames_only:
        build_frames_and_qa()
    elif args.encode:
        encode_master()
    else:
        build_frames_and_qa()
        encode_master()
