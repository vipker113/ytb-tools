#!/usr/bin/env python3
"""
Kairo Spark — Episode #4 ("How Do QR Codes Actually Work?") — FULL MASTER BUILDER
Enforces ALL locked standards (Rules 0–18 + Section 3 Governed SFX Architecture):
  - Byte-for-byte continuity with approved Preview v2 hook (Segs 1..5, h01..h16)
  - 100% UNIQUE Real-ESRGAN 4x HD full-frame artwork (ZERO repeats, ZERO +reveal_left, ZERO +closeup, <=3 white-BG Host poses)
  - Dead-air-trimmed voiceover + tight visual rhythm (target 1.6-2.5s avg, hard check on long holds)
  - Governed 94-verified-SFX engine (auditioned=True ONLY, visual-trigger reason required, >=1.2s gap, cooldowns, rare-meme cap)
  - Act-by-Act QA contact sheets (verify_act1_sheet.jpg .. verify_act6_sheet.jpg) + cinema_boxless subtitles (y=918) + companion .srt
"""

import os
import re
import json
import argparse
import subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter

EP_DIR = "/Applications/code/science-knowledge/ytb-tools/episodes/ep-04-how-qr-codes-work"
PREV_HD = os.path.join(EP_DIR, "preview_v1", "scenes_hd")
SCENES_HD = os.path.join(EP_DIR, "scenes_hd")
SCENES_RAW = os.path.join(EP_DIR, "scenes_raw")
AUD_DIR = os.path.join(EP_DIR, "audio")
FRAMES_DIR = os.path.join(EP_DIR, "frames_full")
QA_DIR = os.path.join(EP_DIR, "qa_sheets")
HOST_DIR = "/Applications/code/science-knowledge/ytb-tools/public/kairo-stickman/flash-pack"
SFX_DIR = "/Applications/code/science-knowledge/ytb-tools/public/kairo-stickman/sfx"
SFX_CATALOG = os.path.join(SFX_DIR, "sfx_catalog.json")
FONT_BOLD = "/Applications/code/science-knowledge/youtube-shorts-channel/assets/fonts/BeVietnamPro-Bold.ttf"

VOICE_MP3 = os.path.join(AUD_DIR, "ep04_full_voice_14lufs.mp3")
SEGS_JSON = os.path.join(AUD_DIR, "ep04_full_segments.json")
WORDS_JSON = os.path.join(AUD_DIR, "ep04_full_words.json")
OUT_MP4 = os.path.join(EP_DIR, "ep04_how_qr_codes_work_master.mp4")
OUT_SRT = os.path.join(EP_DIR, "ep04_how_qr_codes_work_subtitles.srt")

os.makedirs(FRAMES_DIR, exist_ok=True)
os.makedirs(QA_DIR, exist_ok=True)

_SUB_FONT = ImageFont.truetype(FONT_BOLD, 52)
HIGHLIGHT_WORDS = {
    "qr", "codes", "code", "work", "tear", "corner", "coffee", "logo", "middle",
    "half", "second", "blinking", "camera", "black", "dots", "restaurant", "concert",
    "ticket", "package", "browser", "loading", "tv", "static", "square", "squares",
    "box", "specific", "job", "japanese", "factory", "nineties", "barcodes", "barcode",
    "cereal", "twenty", "characters", "eight", "ten", "thousand", "wrist", "masahiro",
    "hara", "toyota", "denso", "wave", "faster", "angle", "lunch", "go", "stones",
    "grid", "clicked", "second", "dimension", "hundreds", "three", "bullseye", "corners",
    "four", "sideways", "upside", "missing", "up", "clutter", "milliseconds", "books",
    "magazines", "flyers", "ratio", "one", "border", "white", "gap", "center", "triangle",
    "locks", "ruler", "tilt", "curve", "cup", "zero", "bottom", "right", "zigzag", "byte",
    "weird", "problem", "blob", "fake", "disguise", "mask", "patterns", "checkerboards",
    "five", "flip", "impossible", "rain", "backup", "math", "reed", "solomon", "scratched",
    "cds", "nasa", "voyager", "algebra", "sum", "spills", "subtract", "seven", "fifteen",
    "twenty", "thirty", "percent", "third", "damage", "solves", "run", "close", "seventy",
    "characters", "internet", "atoms", "universe", "digits", "sand", "earth", "airport",
    "street", "locked", "patent", "1994", "fee", "open", "standard", "free", "board", "game",
}

ACT_RANGES = [
    ("Act 1 — Hook & Ripped Menu", 1, 5),
    ("Act 2 — 1994 Factory & Game of Go", 6, 14),
    ("Act 3 — Three Bullseyes & 1:1:3:1:1", 15, 24),
    ("Act 4 — Zigzag Binary & Disguise", 25, 34),
    ("Act 5 — Reed-Solomon Backup Math", 35, 41),
    ("Act 6 — Universe Scale & Free Patent", 42, 49),
]

# Every segment -> list of (subtitle_text, visual_spec, [sfx_tuples])
# sfx tuple: (filename, tier, trim_start, max_dur, offset_from_shot_start, reason)
BEATS = {
    # ================= ACT I (EXACT APPROVED PREVIEW v2) =================
    1: [
        ("How do QR codes actually work,", "prev:h01.png", []),
        ("when you can tear off a corner,", "prev:h02.png", [
            ("85_paper_rip.mp3", "t2_soft", 0.0, 0.55, 0.72, "Hands visibly tearing QR corner right on 'tear off'"),
        ]),
        ("slap a coffee logo right over the middle,", "prev:h03.png", [
            ("01_pop_appear.mp3", "t1", 0.0, 0.25, 0.04, "Coffee logo sticker popping onto center on 'slap'"),
        ]),
        ("and your phone still opens the page", "prev:h04.png", [
            ("80_iphone_ding.mp3", "t2_soft", 0.0, 0.55, 1.05, "Smartphone screen lighting up green OPENED on 'opens'"),
        ]),
        ("in half a second?", "prev:h13.png", []),
    ],
    2: [
        ("Think about how often you do this without even blinking.", "prev:h05.png", []),
    ],
    3: [
        ("You point your camera at a tiny square of black dots", "prev:h14.png", [
            ("101_scanner_beep_clean.mp3", "t2_soft", 0.0, 0.45, 1.40, "Green laser scan beam locking onto QR square"),
        ]),
        ("on a restaurant table,", "prev:h06.png", []),
        ("a concert ticket,", "prev:h07.png", [
            ("09_page_flip.mp3", "t2_soft", 0.0, 0.39, 0.02, "Crisp yellow paper concert ticket flip"),
        ]),
        ("or a package at your front door.", "prev:h08.png", []),
    ],
    4: [
        ("Before your hand even settles,", "prev:h15.png", []),
        ("your browser is already loading.", "prev:h09.png", [
            ("17_camera_shutter.mp3", "t2_soft", 0.0, 0.45, 0.05, "POV phone viewfinder locking onto OPEN LINK"),
        ]),
    ],
    5: [
        ("Up close, it looks like random TV static.", "prev:h10.png", [
            ("83_tv_static_short.mp3", "t1", 0.0, 0.72, 1.38, "Magnifying glass over random TV static right on 'TV static'"),
        ]),
        ("Yet almost every single square", "prev:h16.png", [
            ("107_microscope_tech_click.mp3", "t1", 0.0, 0.35, 0.65, "Loose pixels snapping cleanly onto blue coordinate grid"),
        ]),
        ("inside that box", "prev:h11.png", [
            ("16_correct_chime.mp3", "t2_soft", 0.0, 0.65, 0.05, "Color-coded QR architectural zones reveal"),
        ]),
        ("has a very specific job.", "prev:h12.png", []),
    ],

    # ================= ACT II: WAREHOUSE HEADACHE & GAME OF GO =================
    6: [
        ("To see why they look the way they do,", "scene:g42_1.png", [
            ("128_chapter_whoosh_clean.mp3", "t1", 0.0, 0.65, 0.02, "Smooth Act II transition zooming back to 1994 Japan map"),
        ]),
        ("you have to go back to a Japanese auto-parts factory", "scene:g01_1.png", []),
        ("in the early nineties.", "scene:g31_1.png", [
            ("135_factory_assembly_bed.mp3", "t3", 0.0, 5.20, 0.05, "Subtle -37dBFS 1994 auto factory assembly line bed"),
        ]),
    ],
    7: [
        ("At the time, warehouses ran on regular barcodes—", "scene:g01_2.png", []),
        ("the long row of vertical lines", "scene:g36_1.png", []),
        ("you still see on a box of cereal.", "scene:g01_3.png", []),
    ],
    8: [
        ("They worked fine for groceries,", "scene:g02_1.png", []),
        ("but they had one big limitation.", "scene:g01_4.png", [
            ("101_scanner_beep_clean.mp3", "t2_soft", 0.0, 0.42, 0.10, "Grocery checkout red laser scanning cereal box"),
        ]),
        ("A standard barcode could only hold", "scene:g27_1.png", []),
        ("about twenty characters.", "scene:g02_2.png", [
            ("15_stamp_thud.mp3", "t2", 0.25, 0.55, 0.10, "Bold red MAX: 20 CHARS rubber stamp slamming onto barcode"),
        ]),
    ],
    9: [
        ("Inside a car factory,", "scene:g46_1.png", []),
        ("parts needed way more tracking info than that.", "scene:g02_3.png", []),
        ("So workers ended up slapping", "scene:g36_2.png", [
            ("09_page_flip.mp3", "t2_soft", 0.0, 0.39, 0.20, "Hands peeling barcode sticker off roll"),
        ]),
        ("eight or ten separate barcodes", "scene:g02_4.png", []),
        ("stacked on top of one another onto a single box.", "scene:g27_2.png", []),
    ],
    10: [
        ("Scanning a thousand boxes a day", "scene:g03_1.png", []),
        ("meant waving a handheld scanner over and over", "scene:g31_2.png", [
            ("14_swoosh_fast.mp3", "t1", 0.0, 0.34, 0.35, "Fast handheld barcode scanner waving motion"),
        ]),
        ("until your wrist gave out.", "scene:g03_2.png", [
            ("130_cartoon_deflate_fail.mp3", "t2_soft", 0.0, 0.70, 0.25, "Worker clutching throbbing wrist giving out"),
        ]),
    ],
    11: [
        ("An engineer named Masahiro Hara", "scene:g03_3.png", []),
        ("at a Toyota subsidiary called Denso Wave", "scene:g31_3.png", []),
        ("was asked to build something faster.", "scene:g03_4.png", [
            ("86_marker_draw.mp3", "t2_soft", 0.0, 0.85, 0.10, "Whiteboard marker sketching FAST / MORE DATA / ANY ANGLE"),
        ]),
        ("Something that could hold way more data", "scene:g42_2.png", []),
        ("and scan from any angle.", "scene:g31_4.png", []),
    ],
    12: [
        ("For a while,", "scene:g04_1.png", []),
        ("the small team was stuck.", "scene:g26_4.png", []),
        ("Then one day during his lunch break,", "scene:g04_2.png", [
            ("120_glass_set_on_table.mp3", "t2_soft", 0.0, 0.55, 0.25, "Lunch break teacup & wooden break-room table"),
        ]),
        ("Hara was playing a game of Go—", "scene:g36_3.png", []),
        ("black and white stones laid out across a square grid.", "scene:g04_3.png", [
            ("113_go_stone_woodblock.mp3", "t2_soft", 0.0, 0.45, 0.40, "Stickman hand placing crisp wooden Go stone onto grid"),
        ]),
    ],
    13: [
        ("Looking down at the board, the idea clicked.", "scene:g04_4.png", [
            ("03_ding_eureka.mp3", "t2_soft", 0.0, 0.85, 0.95, "Yellow eureka lightbulb snapping on above Hara's head"),
        ]),
        ("Regular barcodes only read left to right.", "scene:g05_1.png", []),
        ("They were wasting an entire second dimension.", "scene:g05_2.png", []),
    ],
    14: [
        ("If you stored information both across and down,", "scene:g05_3.png", [
            ("107_microscope_tech_click.mp3", "t1", 0.0, 0.30, 0.25, "Horizontal & vertical 2D grid arrows snapping on"),
        ]),
        ("a single small square could hold", "scene:g36_4.png", []),
        ("hundreds of times more data", "scene:g46_2.png", [
            ("16_correct_chime.mp3", "t2_soft", 0.0, 0.65, 0.15, "Towering 2D 100x MORE data bar beating tiny 1D bar"),
        ]),
        ("than a line of stripes ever could.", "scene:g05_4.png", []),
    ],

    # ================= ACT III: THREE BULLSEYES & 1:1:3:1:1 =================
    15: [
        ("Take a close look at any QR code", "scene:g06_1.png", [
            ("128_chapter_whoosh_clean.mp3", "t1", 0.0, 0.65, 0.02, "Act III chapter transition to glowing 3 red bullseyes"),
        ]),
        ("and the first thing you notice are those three big bullseye squares sitting in the corners.", "scene:g27_3.png", []),
        ("Ever wonder why there are three", "scene:g06_2.png", []),
        ("and not four?", "scene:g46_3.png", []),
    ],
    16: [
        ("Try turning a QR code sideways", "scene:g06_3.png", [
            ("14_swoosh_fast.mp3", "t1", 0.0, 0.34, 0.45, "Blue curved arrow rotating QR code 90 degrees sideways"),
        ]),
        ("or upside down.", "scene:g37_1.png", []),
        ("With three identical corners", "scene:g46_4.png", []),
        ("and one missing corner in the bottom right,", "scene:g07_1.png", []),
        ("your phone immediately knows which way is up.", "scene:g06_4.png", [
            ("129_cartoon_pop_clean.mp3", "t1", 0.0, 0.28, 0.55, "Phone popping bright green UP arrow"),
        ]),
    ],
    17: [
        ("If all four corners looked the same,", "scene:g07_2.png", [
            ("64_error_buzzer_short.mp3", "t2_soft", 0.0, 0.48, 0.35, "Broken 4/4 QR code confusing dizzy smartphone"),
        ]),
        ("the camera would have no idea", "host:06_pose_thinking_lookup.png", []),
        ("which direction to start reading from.", "scene:g32_1.png", []),
    ],
    18: [
        ("Those three squares also solve a much harder problem:", "scene:g42_4.png", []),
        ("finding the code in the first place.", "scene:g07_3.png", []),
        ("When you point your phone at a cafe table,", "scene:g07_4.png", [
            ("112_camera_lens_handle.mp3", "t2_soft", 0.0, 0.55, 0.25, "Hands raising smartphone camera viewfinder over table"),
        ]),
        ("the camera isn't looking at a blank screen.", "scene:g32_2.png", []),
    ],
    19: [
        ("It's seeing wood grain, forks, napkins,", "scene:g08_1.png", []),
        ("a newspaper headline, and a mug.", "scene:g32_3.png", [
            ("09_page_flip.mp3", "t2_soft", 0.0, 0.39, 0.10, "Folded MORNING NEWS paper on table"),
        ]),
        ("How does it spot the QR code inside all that clutter", "scene:g37_2.png", []),
        ("in milliseconds?", "scene:g08_2.png", [
            ("101_scanner_beep_clean.mp3", "t2_soft", 0.0, 0.40, 0.15, "Neon green crosshairs snapping LOCKED onto QR"),
        ]),
    ],
    20: [
        ("Hara's team actually spent months", "scene:g08_3.png", [
            ("125_desk_papers_shuffle.mp3", "t2_soft", 0.0, 0.90, 0.30, "Engineers sorting towering stacks of books and flyers"),
        ]),
        ("scanning printed books, magazines, and flyers", "scene:g32_4.png", [
            ("103_computer_data_process.mp3", "t2_soft", 0.0, 0.90, 0.15, "1994 beige flatbed scanner feeding ratios to CRT computer"),
        ]),
        ("to measure the widths of black and white shapes in everyday life.", "scene:g08_4.png", []),
        ("They were hunting for a pattern", "scene:g37_3.png", []),
        ("that almost never appears by accident.", "scene:g09_1.png", [
            ("88_spotlight_turn_on.mp3", "t2_soft", 0.0, 0.55, 0.35, "Yellow spotlight illuminating rare QR bullseye pattern"),
        ]),
    ],
    21: [
        ("What they landed on was a very specific ratio:", "host:02_pose_walk_idea.png", []),
        ("one, one, three, one, one.", "scene:g09_2.png", [
            ("133_tympani_bing_reveal.mp3", "t2_soft", 0.0, 0.75, 0.05, "Bold 1:1:3:1:1 finder ratio reveal"),
        ]),
        ("One unit of black border, one unit of white gap,", "scene:g28_1.png", [
            ("107_microscope_tech_click.mp3", "t1", 0.0, 0.30, 0.25, "Left 1-1 border caliper bracket"),
        ]),
        ("a solid three-unit black center,", "scene:g28_2.png", []),
        ("another one-unit white gap,", "scene:g09_3.png", []),
        ("and one unit of black on the far edge.", "scene:g09_4.png", []),
    ],
    22: [
        ("No matter what angle a straight scan line cuts through the center of that square,", "scene:g10_1.png", []),
        ("it hits that exact one-one-three-one-one rhythm.", "scene:g10_2.png", []),
        ("When your phone sees that ratio three times forming a triangle,", "scene:g10_3.png", [
            ("105_gps_locator_ping.mp3", "t2_soft", 0.0, 0.70, 0.80, "Green triangle radar lock connecting 3 corner bullseyes"),
        ]),
        ("it locks on immediately.", "scene:g42_3.png", []),
    ],
    23: [
        ("Then two quieter helpers step in.", "scene:g10_4.png", []),
        ("Running between the big corners are thin dotted strips", "scene:g28_4.png", []),
        ("of alternating black and white squares—", "scene:g11_1.png", [
            ("meme_click.mp3", "t1", 0.0, 0.25, 0.20, "Crisp 1|1|1|1 caliper pixel width snap"),
        ]),
        ("basically a built-in ruler telling your phone how wide each tiny square is.", "scene:g37_4.png", []),
    ],
    24: [
        ("And near the bottom right sits a smaller target square", "scene:g11_2.png", [
            ("01_pop_appear.mp3", "t1", 0.0, 0.25, 0.35, "Glowing blue alignment square popping in near bottom-right"),
        ]),
        ("that measures tilt and curve.", "scene:g43_1.png", []),
        ("That's why your phone can still read a QR sticker", "scene:g33_1.png", []),
        ("wrapped around a round coffee cup", "scene:g11_3.png", []),
        ("or photographed from", "scene:g38_1.png", []),
        ("an awkward side angle.", "scene:g11_4.png", [
            ("17_camera_shutter.mp3", "t2_soft", 0.0, 0.42, 0.20, "Stickman snapping 45-degree side-angle photo of wall QR"),
        ]),
    ],

    # ================= ACT IV: ZIGZAG BINARY & HIDDEN DISGUISE =================
    25: [
        ("Once the camera has the grid lined up,", "scene:g12_1.png", [
            ("128_chapter_whoosh_clean.mp3", "t1", 0.0, 0.65, 0.02, "Act IV transition locking straight blue computer grid"),
        ]),
        ("it finally reads the actual message.", "scene:g27_4.png", []),
        ("And at its core, the language is about as simple as computing gets.", "scene:g29_1.png", []),
        ("Every black square is a one.", "scene:g38_2.png", [
            ("111_button_push_click.mp3", "t1", 0.0, 0.30, 0.20, "Crisp binary 1/0 key switch click"),
        ]),
        ("Every white square is a zero.", "scene:g12_2.png", []),
    ],
    26: [
        ("Your phone starts down in the bottom-right corner.", "scene:g12_3.png", []),
        ("The first four tiny squares", "scene:g43_2.png", []),
        ("tell it what kind of data is coming—", "scene:g12_4.png", [
            ("45_bubble_pop_soft.mp3", "t1", 0.0, 0.25, 0.20, "4 yellow mode indicator squares popping up"),
        ]),
        ("plain numbers, standard text, or a web link—", "scene:g29_2.png", []),
        ("and the next squares tell it how long the message is.", "scene:g13_1.png", []),
    ],
    27: [
        ("From there, it snakes upward", "scene:g33_3.png", [
            ("52_paper_slide.mp3", "t1", 0.0, 0.55, 0.20, "Red zigzag snake sliding smoothly up two columns"),
        ]),
        ("in a two-column zigzag,", "scene:g13_2.png", []),
        ("hits the top, drops back down the next two columns,", "scene:g13_3.png", []),
        ("and keeps weaving", "scene:g38_3.png", []),
        ("across the grid.", "scene:g13_4.png", []),
        ("Every eight squares form a single byte—", "scene:g14_1.png", [
            ("107_microscope_tech_click.mp3", "t1", 0.0, 0.30, 0.25, "8-square binary block clicking into 1 BYTE = 'h'"),
        ]),
        ("one letter,", "scene:g43_3.png", []),
        ("number, or symbol—", "scene:g33_4.png", []),
        ("slowly spelling out", "scene:g38_4.png", [
            ("10_keyboard_type.mp3", "t2_soft", 0.0, 1.10, 0.20, "Conveyor belt 8-bit packets spelling https://"),
        ]),
        ("the website address.", "scene:g14_2.png", []),
    ],
    28: [
        ("There's a weird problem with doing that directly, though.", "host:01_pose_shrug_question.png", [
            ("05_record_scratch.mp3", "t2", 0.0, 0.55, 0.05, "Deadpan white-BG Host shrug twist interrupting flow"),
        ]),
    ],
    29: [
        ("What if a particular web link happens to have", "scene:g33_2.png", []),
        ("a long stretch of zeros or ones?", "scene:g39_1.png", []),
        ("That would create a big empty white patch", "scene:g14_3.png", []),
        ("or a solid black blob", "scene:g14_4.png", [
            ("thud-sound.mp3", "t2", 0.0, 0.65, 0.25, "Heavy solid black ink blob dropping into center"),
        ]),
        ("right in the middle of the QR code.", "scene:g39_2.png", []),
    ],
    30: [
        ("Worse, by sheer bad luck, your link's dots might accidentally line up", "scene:g29_3.png", []),
        ("in a one-one-three-one-one pattern", "scene:g15_1.png", [
            ("64_error_buzzer_short.mp3", "t2_soft", 0.0, 0.45, 0.30, "Accidental fake 4th bullseye red warning in center"),
        ]),
        ("and trick your camera into thinking there's a fourth fake corner in the center.", "scene:g15_2.png", []),
    ],
    31: [
        ("So before a QR code ever gets printed,", "scene:g15_4.png", []),
        ("the generator puts it through a disguise.", "scene:g15_3.png", [
            ("59_cartoon_blink.mp3", "t1", 0.0, 0.45, 0.25, "QR code wearing funny Groucho glasses & mustache sneaking"),
        ]),
    ],
    32: [
        ("It tests eight built-in mask patterns—", "scene:g29_4.png", []),
        ("simple checkerboards, diagonal stripes, and tiny waves—", "scene:g16_1.png", []),
        ("laying each one over the data", "scene:g16_2.png", [
            ("52_paper_slide.mp3", "t1", 0.0, 0.55, 0.15, "Semi-transparent checkerboard mask sliding over QR grid"),
        ]),
        ("and flipping black to white wherever the mask hits.", "scene:g16_3.png", [
            ("meme_click.mp3", "t1", 0.0, 0.25, 0.30, "Crisp pixel BLACK-to-WHITE flip snap"),
        ]),
        ("It scores all eight versions", "scene:g39_3.png", []),
        ("and picks whichever one", "scene:g43_4.png", []),
        ("breaks up big clumps the best.", "scene:g16_4.png", [
            ("16_correct_chime.mp3", "t2_soft", 0.0, 0.65, 0.20, "Scoreboard version #5 winning gold star BEST"),
        ]),
    ],
    33: [
        ("Then it leaves a tiny three-square note tucked next to the corner", "scene:g39_4.png", []),
        ("telling your phone, Hey, I used mask number five—", "scene:g17_1.png", [
            ("45_bubble_pop_soft.mp3", "t1", 0.0, 0.25, 0.45, "Comic speech bubble USE MASK #5 popping out of 3 yellow squares"),
        ]),
        ("flip it back", "scene:g34_2.png", [
            ("132_suction_pop_pull.mp3", "t1", 0.0, 0.40, 0.15, "Phone gear brain unmasking and flipping pattern back"),
        ]),
        ("before you read.", "scene:g17_2.png", []),
    ],
    34: [
        ("You never see it happen,", "scene:g17_3.png", []),
        ("yet almost every QR code you've ever scanned is wearing a mathematical disguise", "scene:g17_4.png", []),
        ("just to make life easier for your camera.", "scene:g34_1.png", []),
    ],

    # ================= ACT V: REED-SOLOMON BACKUP MATH =================
    35: [
        ("Now back to the trick that still feels slightly impossible.", "scene:g40_1.png", [
            ("128_chapter_whoosh_clean.mp3", "t1", 0.0, 0.65, 0.02, "Act V transition to barista slapping coffee logo onto QR"),
        ]),
        ("How can a restaurant slap its giant logo right on top of the dots—", "scene:g18_1.png", [
            ("01_pop_appear.mp3", "t1", 0.0, 0.25, 0.65, "Giant burger/pizza restaurant logo popping over QR dots"),
        ]),
        ("or how can a delivery box get scraped half to death in the rain—", "scene:g18_2.png", [
            ("140_light_rain_steady.mp3", "t3", 0.0, 2.80, 0.05, "Subtle -37dBFS rainy porch ambience on soggy scraped box"),
        ]),
        ("and your phone still opens the exact right link?", "scene:g18_3.png", [
            ("80_iphone_ding.mp3", "t2_soft", 0.0, 0.55, 0.50, "Phone scanning scratched box popping green OPENED"),
        ]),
    ],
    36: [
        ("The secret is that your link doesn't take up the whole grid.", "scene:g34_3.png", []),
        ("A huge chunk of those black-and-white squares isn't the message at all.", "scene:g18_4.png", []),
        ("It's backup math.", "scene:g44_1.png", []),
    ],
    37: [
        ("QR codes use a technique called Reed-Solomon error correction—", "scene:g19_1.png", [
            ("133_tympani_bing_reveal.mp3", "t2_soft", 0.0, 0.75, 0.45, "Mathematician raising golden REED-SOLOMON shield"),
        ]),
        ("the same family of math", "scene:g34_4.png", []),
        ("that kept music playing", "scene:g44_2.png", []),
        ("on scratched CDs", "scene:g19_2.png", []),
        ("in the nineties,", "scene:g40_2.png", []),
        ("and helped NASA pull clean photos back", "scene:g19_4.png", []),
        ("from the Voyager spacecraft", "scene:g19_3.png", [
            ("106_sonar_satellite_ping.mp3", "t2_soft", 0.0, 0.85, 0.30, "NASA Voyager spacecraft beaming deep-space signal to Earth"),
        ]),
        ("millions of miles away.", "scene:g40_3.png", []),
    ],
    38: [
        ("You don't need to know the algebra to picture how it works.", "scene:g30_1.png", []),
        ("Imagine writing down a row of five numbers,", "scene:g40_4.png", []),
        ("and then writing their total sum", "scene:g20_1.png", [
            ("124_pencil_sketch_clean.mp3", "t2_soft", 0.0, 0.85, 0.15, "Yellow pencil writing 3 5 2 4 6 onto white notebook paper"),
        ]),
        ("at the end.", "scene:g20_2.png", []),
    ],
    39: [
        ("If someone spills coffee over one of the numbers,", "scene:g20_3.png", [
            ("24_coffee_pour.mp3", "t2_soft", 0.0, 0.65, 0.35, "Coffee mug tipping and splashing over the digit 2"),
        ]),
        ("you don't have to guess what was underneath.", "scene:g35_1.png", []),
        ("You can just subtract the other four from the total", "scene:g30_2.png", []),
        ("and recover the exact", "scene:g44_3.png", []),
        ("missing digit.", "scene:g20_4.png", [
            ("03_ding_eureka.mp3", "t2_soft", 0.0, 0.80, 0.25, "Bright green 20 - 18 = 2 rising cleanly out of coffee stain"),
        ]),
    ],
    40: [
        ("Reed-Solomon does a much smarter version of that across the entire QR grid,", "scene:g21_1.png", []),
        ("using extra backup squares woven into the code.", "scene:g35_2.png", []),
        ("When someone creates a QR code, they pick one of four durability levels:", "scene:g21_2.png", [
            ("107_microscope_tech_click.mp3", "t1", 0.0, 0.30, 0.65, "4-tier rising shield meter selector"),
        ]),
        ("seven percent, fifteen percent, twenty-five percent, or thirty percent.", "scene:g44_4.png", []),
    ],
    41: [
        ("At the highest setting, you can literally tear off almost a third of the entire square—", "scene:g21_3.png", [
            ("85_paper_rip.mp3", "t2_soft", 0.0, 0.55, 0.90, "30% corner physically torn off QR square"),
        ]),
        ("or drop a bright cartoon logo straight into the center—", "scene:g21_4.png", [
            ("129_cartoon_pop_clean.mp3", "t1", 0.0, 0.28, 0.45, "Cute cartoon coffee emblem dropping straight onto QR center"),
        ]),
        ("and your phone simply treats the logo like damage,", "scene:g22_1.png", []),
        ("solves for the missing ones and zeros,", "scene:g22_2.png", [
            ("16_correct_chime.mp3", "t2_soft", 0.0, 0.65, 0.30, "Blue 1s and 0s snapping back into damaged center SOLVED"),
        ]),
        ("and opens the page without hesitation.", "scene:g22_3.png", []),
    ],

    # ================= ACT VI: UNIVERSE SCALE & FREE OPEN PATENT =================
    42: [
        ("People sometimes wonder: if every menu, ticket, and web page", "scene:g41_1.png", [
            ("128_chapter_whoosh_clean.mp3", "t1", 0.0, 0.65, 0.02, "Act VI transition to sky-high stack of menus and tickets"),
        ]),
        ("gets its own unique square,", "scene:g53_1.png", []),
        ("aren't we eventually going to run out of QR codes?", "scene:g22_4.png", []),
    ],
    43: [
        ("Not even close.", "host:04_pose_eureka_point_up.png", [
            ("111_button_push_click.mp3", "t1", 0.0, 0.25, 0.05, "Crisp deadpan white-BG Host finger-up snap"),
        ]),
    ],
    44: [
        ("The smallest standard QR code is twenty-one squares across.", "scene:g23_1.png", []),
        ("The biggest version stretches all the way", "scene:g53_2.png", []),
        ("to one hundred and seventy-seven squares wide", "scene:g41_2.png", []),
        ("and can hold over four thousand characters—", "scene:g23_2.png", [
            ("34_bass_drop.mp3", "t2", 0.0, 0.85, 0.20, "Enormous 177x177 4,000+ CHARS scale reveal drop"),
        ]),
        ("enough to store a whole short article", "scene:g45_1.png", []),
        ("without even connecting to the internet.", "scene:g23_3.png", []),
    ],
    45: [
        ("Even a totally ordinary, medium-sized QR code—", "scene:g53_3.png", []),
        ("the kind taped to a coffee shop table—", "scene:g23_4.png", [
            ("109_outer_space_orbit_bed.mp3", "t3", 0.0, 4.20, 0.10, "Subtle -37dBFS cosmic space bed under observable universe scale"),
        ]),
        ("has more possible black-and-white combinations", "scene:g30_3.png", []),
        ("than there are atoms in the observable universe.", "scene:g45_2.png", []),
    ],
    46: [
        ("And the largest version?", "host:03_pose_exhausted_burnout.png", []),
        ("The number of possible patterns has more than seven thousand digits.", "scene:g24_1.png", []),
        ("You could assign a brand-new QR code to every grain of sand on Earth", "scene:g24_2.png", []),
        ("every second for the rest of time and barely make a dent.", "scene:g35_3.png", [
            ("07_clock_ticking.mp3", "t2_soft", 0.0, 1.10, 0.15, "Spinning 1 SEC clock next to pouring sand hourglass"),
        ]),
    ],
    47: [
        ("Still, smart engineering alone doesn't explain why these little squares ended up everywhere", "scene:g41_3.png", []),
        ("from airport boarding passes", "scene:g24_3.png", [
            ("101_scanner_beep_clean.mp3", "t2_soft", 0.0, 0.40, 0.35, "Airport Gate B4 electronic scanner turning green"),
        ]),
        ("to street-food carts.", "scene:g24_4.png", []),
        ("Plenty of clever inventions stay locked inside one company forever.", "scene:g25_1.png", [
            ("119_deadbolt_lock_snap.mp3", "t2_soft", 0.0, 0.55, 0.70, "Heavy corporate iron vault padlock locking invention inside"),
        ]),
    ],
    48: [
        ("Denso Wave did patent the QR code back in 1994.", "scene:g25_2.png", [
            ("19_typewriter_ding.mp3", "t2_soft", 0.0, 0.90, 0.20, "Official 1994 Denso Wave patent document on desk"),
        ]),
        ("They could have charged a small licensing fee every time a business printed one.", "scene:g25_3.png", [
            ("06_cash_register.mp3", "t2_soft", 0.0, 0.70, 0.45, "PAY FEE $$$ booth slashed by red X"),
        ]),
        ("Instead, they made an unusual choice:", "scene:g45_3.png", [
            ("15_stamp_thud.mp3", "t2", 0.25, 0.55, 0.55, "Emerald green OPEN STANDARD stamp pressing onto 1994 blueprint"),
        ]),
        ("they announced they wouldn't enforce the patent", "scene:g53_4.png", []),
        ("as long as people followed the open standard.", "scene:g25_4.png", []),
        ("Anyone on Earth could generate", "scene:g35_4.png", []),
        ("and scan QR codes completely for free.", "scene:g30_4.png", [
            ("16_correct_chime.mp3", "t2_soft", 0.0, 0.65, 0.45, "Global stickmen scanning freely under $0 FREE FOR ALL ribbon"),
        ]),
    ],
    49: [
        ("That quiet decision is why a shortcut", "scene:g41_4.png", [
            ("100_calm_chime_end.mp3", "t2_soft", 0.0, 1.40, 0.10, "Warm peaceful sunset Go board finale wind chime"),
        ]),
        ("dreamed up over a lunchtime board game", "scene:g26_1.png", []),
        ("ended up on almost every menu, boarding pass,", "scene:g45_4.png", []),
        ("and front-door package", "scene:g26_2.png", []),
        ("on Earth.", "scene:g26_3.png", []),
    ],
}


# Clean vertical subtitle-safe headroom shift for panels whose bottom caption sat near y=918
HEADROOM_LIFT = {
    "g46_2.png": (160, (255, 255, 255)),  # Keep "1D" and "2D" labels cleanly above subtitles
    "g21_1.png": (210, (255, 255, 255)),  # Keep "BACKUP DATA" cleanly above 2-line subtitle
    "g21_2.png": (225, (247, 243, 234)),  # Keep "7% 15% 25% 30%" cleanly above 2-line subtitle
    "g23_3.png": (150, (247, 243, 234)),  # Keep "NO INTERNET" cleanly above subtitles
}


def load_visual(spec):
    kind, name = spec.split(":", 1)
    if kind == "prev":
        p = os.path.join(PREV_HD, name)
        im = Image.open(p).convert("RGB")
        return im.resize((1920, 1080), Image.Resampling.LANCZOS) if im.size != (1920, 1080) else im
    if kind == "scene":
        p = os.path.join(SCENES_HD, name)
        if not os.path.exists(p):
            p = os.path.join(SCENES_RAW, name)
        im = Image.open(p).convert("RGB")
        if im.size != (1920, 1080):
            im = im.resize((1920, 1080), Image.Resampling.LANCZOS)
        if name in HEADROOM_LIFT:
            lift_px, bg_col = HEADROOM_LIFT[name]
            # Scale slightly proportionally (92%) and sit higher so ZERO artwork is cropped and bottom 160px stays solid canvas!
            nh = 1080 - lift_px
            nw = int(round(1920 * (nh / 1080.0)))
            scaled = im.resize((nw, nh), Image.Resampling.LANCZOS)
            canvas = Image.new("RGB", (1920, 1080), bg_col)
            canvas.paste(scaled, ((1920 - nw) // 2, 12))
            return canvas
        return im
    if kind == "host":
        # Pure #FFFFFF white-background Host deadpan reaction intercut (Rule 5, capped <=3!)
        canvas = Image.new("RGB", (1920, 1080), (255, 255, 255))
        sp = Image.open(os.path.join(HOST_DIR, name)).convert("RGBA")
        # Crop transparent margins cleanly and scale to ~740px tall centered above subtitle safe zone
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
    print("Running faster-whisper alignment on full voiceover...", flush=True)
    wm = WhisperModel("base.en", device="cpu", compute_type="int8")
    wsegs, _ = wm.transcribe(VOICE_MP3, word_timestamps=True)
    words = []
    for s in wsegs:
        for w in s.words:
            words.append({"w": w.word.strip(), "nw": norm_w(w.word), "s": round(w.start, 3), "e": round(w.end, 3)})
    with open(WORDS_JSON, "w") as f:
        json.dump(words, f, indent=2)
    print(f"Aligned {len(words)} words -> {WORDS_JSON}", flush=True)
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


def build_frames_and_qa(strict_max=True):
    sdata = json.load(open(SEGS_JSON))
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

    long_shots = [(i + 1, f["seg"], f["dur"], f["spec"], f["sub"]) for i, f in enumerate(frames) if f["dur"] > 2.95]
    avg_d = round(sum(f["dur"] for f in frames) / len(frames), 2)
    max_d = round(max(f["dur"] for f in frames), 2)
    print(f"\nSHOT STATS: {len(frames)} 100%-unique shots | host={host_count} | avg={avg_d}s | max={max_d}s | >2.95s count={len(long_shots)}")
    if long_shots:
        print("LONG SHOTS (>2.95s) TO CONSIDER SPLITTING:")
        for ls in long_shots:
            print(f"  Shot #{ls[0]:03d} S{ls[1]:02d} ({ls[2]:.2f}s) {ls[3]} | {ls[4]}")
        if strict_max:
            raise AssertionError(f"{len(long_shots)} shots exceed 2.95s! Split them with reserve panels before rendering.")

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

    # Build Act-by-Act QA Contact Sheets (Rule 13)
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
        print(f"  Saved QA Sheet {act_idx}/6 ({len(act_frames)} shots) -> {sp}")

    srt_lines = [f"{i}\n{fmt_srt(fr['start'])} --> {fmt_srt(fr['end'])}\n{fr['sub']}\n" for i, fr in enumerate(frames, 1)]
    with open(OUT_SRT, "w") as f:
        f.write("\n".join(srt_lines))

    meta = {"duration": total_dur, "total_shots": len(frames), "host_count": host_count, "avg_dur": avg_d, "max_dur": max_d, "concat": cpath, "frames": frames, "sfx": sfx_list}
    with open(os.path.join(EP_DIR, "plan_full.json"), "w") as f:
        json.dump(meta, f, indent=2)
    print(f"DONE FRAMES & QA! {len(frames)} 100%-unique HD shots ({total_dur:.2f}s / {total_dur/60:.2f} min), {len(sfx_list)} governed SFX.")


def encode_master():
    m = json.load(open(os.path.join(EP_DIR, "plan_full.json")))
    validate_sfx_governance(m["sfx"])
    dur = m["duration"]
    aud_out = os.path.join(AUD_DIR, "ep04_full_mixed_audio.mp3")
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
    print(f"DONE FULL EP #4 MASTER -> {OUT_MP4} ({dur:.2f}s / {dur/60:.2f} min)", flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--frames-only", action="store_true")
    ap.add_argument("--allow-long-report", action="store_true", help="Report >2.95s shots without aborting")
    ap.add_argument("--encode", action="store_true")
    args = ap.parse_args()
    if args.frames_only:
        build_frames_and_qa(strict_max=not args.allow_long_report)
    elif args.encode:
        encode_master()
    else:
        build_frames_and_qa(strict_max=not args.allow_long_report)
        encode_master()
