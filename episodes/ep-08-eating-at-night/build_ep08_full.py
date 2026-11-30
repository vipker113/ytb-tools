#!/usr/bin/env python3
"""
Kairo Spark — Episode #8 ("Does Eating at Night Really Cause Weight Gain?") — FULL MASTER BUILDER
Enforces ALL locked standards (Rules 0–20 + Section 3 Governed SFX Architecture):
  - Rule 1B: Opens at 0:00 with exact slower/calmer Thumbnail hook ("Does eating at night, really cause weight gain?")
    over Mute/No-Subtitle high-impact 2-shot hook (g00v2_1 11:45 PM pizza/noodles -> g00v2_2 +5 LBS?! red scale!)
  - Rule 12 UPGRADED — SILKY 30FPS ZERO-FLICKER SMOOTH WORD-SYNC PROGRESSIVE SUBTITLES:
      * True 30fps rendering piped directly via rawvideo into FFmpeg (ZERO disk frame bloat!)
      * LOCKED y=922 and LOCKED stroke_width=5 for ALL words -> ZERO vertical bounce / outline flicker!
      * Independent pre-rendered per-word shadow tiles -> ZERO shadow blur breathing on settled words!
      * Smooth 100ms cubic ease-out word arrival + 140ms smoothstep gold (#FFE05C) -> white (#FCFDFD) handoff + 90ms fade-out!
  - Rule 18: 100% UNIQUE Real-ESRGAN 4x HD artwork (135/135 panels + 4 Host poses = 139 unique shots),
    ZERO repeats, ZERO +reveal_left/+closeup, <=5 Host poses, 100% VERIFIED_CLEAN governed SFX,
    7 Act QA Contact Sheets (peak populated subtitle frame per shot) + clean .srt export!
"""

import os
import re
import json
import time
import difflib
import argparse
import subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

EP_DIR = "/Applications/code/science-knowledge/ytb-tools/episodes/ep-08-eating-at-night"
SCENES_HD = os.path.join(EP_DIR, "scenes_hd")
SCENES_RAW = os.path.join(EP_DIR, "scenes_raw")
AUD_DIR = os.path.join(EP_DIR, "audio")
QA_DIR = os.path.join(EP_DIR, "qa_sheets")
HOST_DIR = "/Applications/code/science-knowledge/ytb-tools/public/kairo-stickman/flash-pack"
SFX_DIR = "/Applications/code/science-knowledge/ytb-tools/public/kairo-stickman/sfx"
SFX_CATALOG = os.path.join(SFX_DIR, "sfx_catalog.json")
FONT_BOLD = "/Applications/code/science-knowledge/ytb-tools/public/kairo-stickman/fonts/BeVietnamPro-Bold.ttf"

VOICE_MP3 = os.path.join(AUD_DIR, "ep08_full_voice_14lufs.mp3")
SEGS_JSON = os.path.join(AUD_DIR, "ep08_full_segments.json")
WORDS_JSON = os.path.join(AUD_DIR, "ep08_full_words.json")
OUT_MP4 = os.path.join(EP_DIR, "ep08_eating_at_night_master.mp4")
OUT_SRT = os.path.join(EP_DIR, "ep08_eating_at_night_subtitles.srt")

FPS = 30
OUTRO_CUSHION_SEC = 3.55  # 1.15s sunny morning breakfast + 1.10s winking Sticky-Note Exec + 1.30s KAIRO SPARK card

os.makedirs(QA_DIR, exist_ok=True)

_SUB_FONT = ImageFont.truetype(FONT_BOLD, 54)
_VIS_CACHE = {}

# Seamless inset edge-replicated bottom-headroom lift for panels whose lower artwork/text nears y=922
# Verified via visual inspection of ALL 7 Act QA Contact Sheets!
HEADROOM_LIFT = {
    "g03_2.jpg": 0.87,  # Keep "FAT" jar cleanly above y=922 subtitle line
    "g22_4.jpg": 0.88,  # Keep "80% DAYTIME" pie rim cleanly above y=922 subtitle line
    "g28_2.jpg": 0.88,  # Keep glowing sleeping moon inside silhouette above "in you."
}

ACT_RANGES = [
    ("Act 1 — The Midnight Fridge Myth", 1, 1),
    ("Act 2 — Why Your Body Doesn't Shut Off at 8 PM", 6, 12),
    ("Act 3 — The 2022 Harvard Clock Experiment", 13, 21),
    ("Act 4 — The Real Villain: What Happens at 11 PM", 22, 29),
    ("Act 5 — How Late Meals Quietly Wreck Your Sleep", 30, 36),
    ("Act 6 — The Two-Hour Buffer Rule", 37, 41),
    ("Act 7 — Calories Count, Timing Nudges + Outro", 42, 46),
]

# Every segment -> list of (spoken_text, visual_spec, [sfx_tuples])
# sfx tuple: (filename, tier, trim_start, max_dur, offset_from_shot_start, reason)
BEATS = {
    # ================= ACT I: THE MIDNIGHT FRIDGE MYTH (exact user-approved v2 Act I!) =================
    1: [
        ("Does eating at night,", "scene:g00v2_1.jpg", [
            ("30_crickets_night.mp3", "t3", 0.00, 4.90, 0.08, "Subtle -37dBFS quiet midnight kitchen ambience"),
        ]),
        ("really cause weight gain?", "scene:g00v2_2.jpg", [
            ("59_cartoon_blink.mp3", "t2_soft", 0.19, 0.45, 0.02, "Playful comedic snap as Sticky-Note Exec panics on +5 LBS?! bathroom scale"),
        ]),
        ("It's eleven forty-five at night.", "scene:g00v2_3.jpg", [
            ("97_clock_tick_slow.mp3", "t1", 0.36, 1.45, 0.08, "Slow analog wall clock ticking over 11:45 PM close-up"),
        ]),
        ("You're hungry, you grab a snack from the fridge,", "scene:g00v2_4.jpg", [
            ("01_pop_appear.mp3", "t1", 0.00, 0.25, 0.35, "Warm pop as hungry stickman grabs midnight pizza and noodles from fridge"),
        ]),
        ("and suddenly a voice in your head whispers: don't do it—", "scene:g00_4.jpg", [
            ("45_bubble_pop_soft.mp3", "t1", 0.00, 0.26, 0.80, "Tiny warning voice popping up on midnight noodle bowl"),
        ]),
        ("after eight P.M., everything turns straight into fat.", "scene:g01_1.jpg", [
            ("119_deadbolt_lock_snap.mp3", "t2_soft", 0.13, 0.45, 0.12, "Heavy red padlock slamming shut on 8:00 PM CURFEW stomach"),
        ]),
        ("Almost everyone has heard that rule.", "scene:g01_2.jpg", []),
        ("And for years, nutritionists said it was pure myth.", "scene:g01_3.jpg", [
            ("16_correct_chime.mp3", "t2_soft", 0.07, 0.55, 1.35, "Clean positive checkmark chime on CALORIE = CALORIE whiteboard"),
        ]),
        ("A calorie is a calorie, no matter what the clock says.", "scene:g01_4.jpg", [
            ("113_go_stone_woodblock.mp3", "t1", 0.40, 0.42, 0.25, "Balanced tap as 12 PM = 11 PM golden balance scale settles level"),
        ]),
        ("Turns out, both sides", "scene:g02_1.jpg", [
            ("02_whoosh_card.mp3", "t1", 0.08, 0.42, 0.05, "Split-screen card whoosh contrasting 8 PM CURSE vs JUST CALORIES"),
        ]),
        ("missed half the story.", "scene:g02_3.jpg", [
            ("133_tympani_bing_reveal.mp3", "t2_soft", 0.20, 0.72, 0.12, "Intriguing reveal sting on HALF THE STORY split pie chart"),
        ]),
    ],

    # ================= ACT II: WHY YOUR BODY DOESN'T SHUT OFF AT 8 PM =================
    6: [
        ("Start with simple physics.", "scene:g03_1.jpg", [
            ("128_chapter_whoosh_clean.mp3", "t1", 0.00, 0.65, 0.05, "Act II chapter transition to SIMPLE PHYSICS chalkboard"),
        ]),
    ],
    7: [
        ("Your body does not have a magical trapdoor", "scene:g29_2.jpg", []),
        ("that slams shut at eight o'clock and dumps every late-night bite straight into body fat.", "scene:g03_2.jpg", [
            ("04_stamp_red_x.mp3", "t2_soft", 0.00, 0.45, 0.45, "Bold red X slamming across NO 8 PM TRAPDOOR diagram"),
        ]),
    ],
    8: [
        ("Even when you're fast asleep, your heart is still pumping,", "scene:g03_3.jpg", [
            ("33_heartbeat.mp3", "t3", 0.07, 4.50, 0.25, "Ultra-soft -37dBFS calm heartbeat pulse under sleeping body"),
        ]),
        ("your lungs are still drawing breath,", "scene:g30_1.jpg", []),
        ("your brain is busy sorting memories,", "scene:g03_4.jpg", [
            ("09_page_flip.mp3", "t1", 0.00, 0.39, 0.35, "NIGHTTIME BRAIN neatly filing colorful memory folders"),
        ]),
        ("and trillions of cells are repairing tissue.", "scene:g04_1.jpg", [
            ("107_microscope_tech_click.mp3", "t1", 0.00, 0.30, 0.40, "Tiny hard-hat workers repairing CELL REPAIR brick wall"),
        ]),
    ],
    9: [
        ("Sleeping burns roughly forty to sixty calories every single hour—", "scene:g04_2.jpg", [
            ("76_light_switch_click.mp3", "t1", 0.00, 0.13, 0.55, "Warm lightbulb glowing softly above 40-60 KCAL/HR sleeper"),
        ]),
        ("just to keep the lights on.", "scene:g07_1.jpg", []),
    ],
    10: [
        ("And your stomach doesn't clock out either.", "scene:g04_3.jpg", [
            ("74_bell_desk_ding.mp3", "t1", 0.00, 0.55, 0.45, "Friendly stomach shopkeeper flipping OPEN 24/7 green sign"),
        ]),
        ("If you eat a bowl of rice at ten P.M.,", "scene:g04_4.jpg", []),
        ("your digestive tract still breaks it down,", "scene:g05_1.jpg", [
            ("45_bubble_pop_soft.mp3", "t1", 0.00, 0.26, 0.45, "Golden nutrient orbs flowing gently out of smiling digestive tract"),
        ]),
        ("absorbs the nutrients,", "scene:g07_2.jpg", []),
        ("and feeds your cells the exact same energy it would have at noon.", "scene:g05_2.jpg", [
            ("03_ding_eureka.mp3", "t2_soft", 0.14, 0.60, 0.50, "Cheering blue cells catching glowing SAME ENERGY orbs"),
        ]),
    ],
    11: [
        ("In strict controlled trials", "scene:g07_3.jpg", [
            ("52_paper_slide.mp3", "t1", 0.00, 0.45, 0.10, "Scientist CONTROLLED TRIALS clipboard sliding cleanly into frame"),
        ]),
        ("where people eat the exact same total daily calories—just shifted earlier or later—", "scene:g05_3.jpg", []),
        ("weight loss looks remarkably similar on the scale.", "scene:g05_4.jpg", [
            ("16_correct_chime.mp3", "t2_soft", 0.07, 0.55, 0.65, "Green equals sign confirming SIMILAR RESULTS trend lines"),
        ]),
    ],
    12: [
        ("So if midnight calories aren't secretly worth double,", "scene:g06_1.jpg", [
            ("04_stamp_red_x.mp3", "t1", 0.00, 0.42, 0.50, "Red X over yellow 2x MIDNIGHT CALORIES sticker"),
        ]),
        ("why do late-night eaters", "scene:g07_4.jpg", []),
        ("consistently gain more weight", "scene:g06_3.jpg", []),
        ("in real life?", "scene:g06_4.jpg", [
            ("59_cartoon_blink.mp3", "t1", 0.19, 0.45, 0.10, "Curiosity beat on REAL LIFE: MATH vs midnight fridge"),
        ]),
    ],

    # ================= ACT III: THE 2022 HARVARD CLOCK EXPERIMENT =================
    13: [
        ("In 2022, researchers at Harvard and Brigham and Women's Hospital", "scene:g08_1.jpg", [
            ("128_chapter_whoosh_clean.mp3", "t1", 0.00, 0.65, 0.02, "Act III chapter transition to HARVARD 2022 brick campus"),
        ]),
        ("put that exact question under a microscope.", "scene:g06_2.jpg", []),
    ],
    14: [
        ("They brought volunteers into a tightly controlled sleep lab—", "scene:g08_2.jpg", [
            ("107_microscope_tech_click.mp3", "t1", 0.00, 0.30, 0.55, "Precision lab checkmarks lighting up CONTROLLED LAB room"),
        ]),
        ("same rooms, same light, same exercise,", "scene:g30_2.jpg", []),
        ("and the exact same meals", "scene:g08_3.jpg", []),
        ("down to the gram.", "scene:g30_3.jpg", [
            ("101_scanner_beep_clean.mp3", "t1", 0.06, 0.38, 0.25, "Digital kitchen scale locking cleanly at 0.0 g"),
        ]),
    ],
    15: [
        ("The only variable was timing.", "host:02_pose_walk_idea.png", []),
        ("One week, volunteers ate their meals on a normal daytime schedule.", "scene:g08_4.jpg", []),
        ("Another week, they ate the exact same food four hours later into the evening.", "scene:g12_1.jpg", [
            ("127_clock_wind_mechanical.mp3", "t1", 0.00, 0.55, 0.45, "Scientist shifting clock forward +4 HOURS LATER"),
        ]),
    ],
    16: [
        ("The results were surprisingly clear.", "scene:g09_1.jpg", [
            ("01_pop_appear.mp3", "t1", 0.00, 0.25, 0.45, "Scientist holding up CLEAR RESULTS checked clipboard"),
        ]),
    ],
    17: [
        ("Eating late didn't bend the laws of thermodynamics—", "scene:g02_2.jpg", []),
        ("but it nudged three quiet biological switches inside the body.", "scene:g09_2.jpg", [
            ("111_button_push_click.mp3", "t2_soft", 0.61, 0.38, 0.55, "Three crisp glowing toggles clicking ON in 3 BIOLOGICAL SWITCHES"),
        ]),
    ],
    18: [
        ("First, late eaters woke up measurably hungrier the next morning.", "scene:g09_3.jpg", []),
        ("Their levels of leptin—", "scene:g12_3.jpg", []),
        ("the hormone that tells your brain you're full—", "scene:g09_4.jpg", [
            ("108_power_down_mute_sweep.mp3", "t1", 0.13, 0.65, 0.40, "Downward sweep as FULLNESS LEPTIN gauge needle drops low"),
        ]),
        ("dropped significantly across twenty-four hours.", "scene:g30_4.jpg", []),
    ],
    19: [
        ("Second, they burned calories slightly slower.", "scene:g10_1.jpg", []),
        ("Digesting food takes energy—called the thermic effect of food—", "scene:g10_2.jpg", [
            ("104_digital_signal_hum.mp3", "t1", 0.34, 0.72, 0.50, "Warm steady energy glow on daytime THERMIC EFFECT furnace"),
        ]),
        ("and your body simply runs that furnace a little cooler late at night than in the morning.", "scene:g10_3.jpg", []),
    ],
    20: [
        ("Third, fat tissue biopsies showed", "scene:g10_4.jpg", [
            ("107_microscope_tech_click.mp3", "t1", 0.00, 0.30, 0.35, "Lab microscope lens clicking onto golden FAT CELLS"),
        ]),
        ("gene pathways gently tilting away from burning fat and toward storing it.", "scene:g11_1.jpg", []),
    ],
    21: [
        ("Not a huge overnight explosion—", "scene:g11_2.jpg", [
            ("04_stamp_red_x.mp3", "t2_soft", 0.00, 0.45, 0.35, "Bold red X crossing out dynamite NOT OVERNIGHT"),
        ]),
        ("just a quiet biological nudge,", "scene:g11_3.jpg", [
            ("113_go_stone_woodblock.mp3", "t1", 0.40, 0.40, 0.40, "Gentle click of finger tapping first domino A QUIET NUDGE"),
        ]),
        ("stacking up week after week.", "scene:g11_4.jpg", [
            ("09_page_flip.mp3", "t1", 0.00, 0.39, 0.35, "Calendar pages stepping upward WK 1 through WK 4"),
        ]),
    ],

    # ================= ACT IV: THE REAL VILLAIN: WHAT HAPPENS AT 11 PM =================
    22: [
        ("Still, biology is only", "scene:g12_4.jpg", [
            ("128_chapter_whoosh_clean.mp3", "t1", 0.00, 0.65, 0.02, "Act IV chapter transition summarizing THREE SHIFTS biology"),
        ]),
        ("the smaller piece of the puzzle.", "scene:g13_1.jpg", []),
    ],
    23: [
        ("The much bigger reason late-night eating shows up on the scale has nothing to do with magic clocks—", "scene:g00_1.jpg", []),
        ("and everything to do with what happens in your kitchen at eleven P.M.", "scene:g13_2.jpg", [
            ("88_spotlight_turn_on.mp3", "t2_soft", 0.08, 0.72, 0.45, "Bright open refrigerator beam illuminating 11:00 PM KITCHEN"),
        ]),
    ],
    24: [
        ("Think honestly about your last midnight snack.", "scene:g00_2.jpg", []),
        ("Was it a balanced plate of steamed broccoli and grilled chicken?", "scene:g13_3.jpg", [
            ("59_cartoon_blink.mp3", "t1", 0.19, 0.45, 0.65, "Comedic question mark next to BROCCOLI AT MIDNIGHT? plate"),
        ]),
    ],
    25: [
        ("Probably not.", "scene:g13_4.jpg", [
            ("129_cartoon_pop_clean.mp3", "t1", 0.41, 0.42, 0.12, "Laughing stickman waving NOPE! pushing broccoli plate away"),
        ]),
    ],
    26: [
        ("Late at night, almost nobody snacks because they missed dinner.", "scene:g14_1.jpg", []),
        ("Those midnight bowls of noodles,", "scene:g17_3.jpg", [
            ("01_pop_appear.mp3", "t1", 0.00, 0.25, 0.35, "Steaming cute midnight instant noodle cup popping in"),
        ]),
        ("chips, cookies,", "scene:g17_1.jpg", []),
        ("and ice cream", "scene:g16_4.jpg", []),
        ("are usually pure bonus calories—", "scene:g14_2.jpg", [
            ("15_stamp_thud.mp3", "t2_soft", 0.25, 0.48, 0.35, "Heavy BONUS CALORIES! snack mountain landing on dinner plate"),
        ]),
        ("stacked right on top of a full day's meals.", "scene:g17_4.jpg", []),
    ],
    27: [
        ("Worse, willpower behaves like a phone battery.", "scene:g14_3.jpg", [
            ("102_digital_watch_beep.mp3", "t1", 0.00, 0.42, 0.55, "Low-battery warning beep on blinking red WILLPOWER: 5% bar"),
        ]),
        ("After twelve hours of work,", "scene:g16_3.jpg", []),
        ("decisions, and stress,", "scene:g14_4.jpg", [
            ("10_keyboard_type.mp3", "t1", 0.27, 0.90, 0.10, "Busy office laptop typing and incoming emails overwhelming desk"),
        ]),
        ("the decision-making part of your brain is running on five percent.", "scene:g17_2.jpg", []),
    ],
    28: [
        ("When you're tired, your brain stops caring about next month's health goals", "scene:g31_1.jpg", []),
        ("and reaches straight for fast sugar, salt, and fat—", "scene:g15_1.jpg", [
            ("45_bubble_pop_soft.mp3", "t1", 0.00, 0.26, 0.50, "Tired brain reaching eagerly for glowing donut, fries, and chips"),
        ]),
        ("often while staring at a glowing screen", "scene:g16_2.jpg", []),
        ("so you don't even notice", "scene:g15_2.jpg", []),
        ("half the bag disappearing.", "scene:g15_3.jpg", [
            ("85_paper_rip.mp3", "t1", 0.08, 0.48, 0.20, "Crinkly empty potato chip bag surprise with falling crumbs"),
        ]),
    ],
    29: [
        ("Eating five hundred extra calories at midnight", "scene:g15_4.jpg", [
            ("15_stamp_thud.mp3", "t2_soft", 0.25, 0.50, 0.40, "Chunky red +500 EXTRA KCAL block slamming onto bathroom scale"),
        ]),
        ("doesn't make you gain weight because it's midnight.", "scene:g16_1.jpg", []),
        ("It makes you gain weight because you just ate five hundred extra calories.", "scene:g31_2.jpg", [
            ("03_ding_eureka.mp3", "t2_soft", 0.14, 0.55, 0.70, "Clear punchline chime on glowing MIDNIGHT SNACK fridge shelf"),
        ]),
    ],

    # ================= ACT V: HOW LATE MEALS QUIETLY WRECK YOUR SLEEP =================
    30: [
        ("There's a second domino nobody talks about:", "scene:g18_1.jpg", [
            ("128_chapter_whoosh_clean.mp3", "t1", 0.00, 0.65, 0.02, "Act V chapter transition to DOMINO #2: SLEEP falling onto pillow"),
        ]),
        ("what a heavy late meal does to your pillow.", "scene:g21_2.jpg", []),
    ],
    31: [
        ("Normally, as bedtime approaches, your core body temperature drops by about one degree Celsius—", "scene:g18_2.jpg", [
            ("108_power_down_mute_sweep.mp3", "t1", 0.13, 0.65, 0.85, "Cool gentle drop as thermometer falls -1°C under crescent moon"),
        ]),
        ("a signal telling your brain it's time for deep sleep.", "scene:g18_3.jpg", []),
    ],
    32: [
        ("Drop a heavy, greasy meal into your stomach right before bed,", "scene:g18_4.jpg", [
            ("120_glass_set_on_table.mp3", "t1", 0.44, 0.48, 0.35, "Heavy double cheeseburger and fries dropping toward stomach"),
        ]),
        ("and digestion cranks internal heat right back up", "scene:g19_1.jpg", []),
        ("while forcing blood flow to your gut.", "scene:g19_2.jpg", [
            ("14_swoosh_fast.mp3", "t1", 0.00, 0.36, 0.30, "Red circulation arrows rushing downward in BLOOD FLOW SHIFT"),
        ]),
    ],
    33: [
        ("Lying flat too soon also makes stomach acid much more likely to creep upward,", "scene:g19_3.jpg", []),
        ("triggering heartburn", "scene:g31_3.jpg", [
            ("35_electric_spark.mp3", "t1", 0.00, 0.35, 0.02, "Sharp orange HEARTBURN spark rising inside chest cutaway"),
        ]),
        ("or restless tossing and turning.", "scene:g19_4.jpg", [
            ("07_clock_ticking.mp3", "t1", 1.10, 0.90, 0.65, "Restless 2:30 AM bedside clock ticking while tossing awake"),
        ]),
    ],
    34: [
        ("Even if you still fall asleep,", "scene:g21_3.jpg", []),
        ("your deep restorative sleep gets choppier.", "scene:g20_1.jpg", [
            ("64_error_buzzer_short.mp3", "t1", 0.00, 0.38, 0.45, "Jagged broken red CHOPPY SLEEP wave vs smooth blue sleep wave"),
        ]),
    ],
    35: [
        ("And here's the sneaky chain reaction: just one rough night of broken sleep", "scene:g31_4.jpg", [
            ("alarm-clock-short-sound-effect.mp3", "t2_soft", 0.00, 0.85, 0.95, "Ringing red 7:00 AM alarm clock next to groggy MORNING CRASH stickman"),
        ]),
        ("spikes your hunger hormone ghrelin the very next morning,", "scene:g20_3.jpg", [
            ("87_stopwatch_beep.mp3", "t1", 0.44, 0.45, 0.45, "Hunger needle blasting into red STARVING! zone on GHRELIN SPIKES!"),
        ]),
        ("blunts your sense of fullness,", "scene:g20_2.jpg", []),
        ("and makes high-calorie snacks look twice as tempting", "scene:g20_4.jpg", []),
        ("by three P.M.", "scene:g32_1.jpg", [
            ("06_cash_register.mp3", "t1", 0.06, 0.55, 0.15, "Sparkling 3:00 PM snack vending machine beckoning tired stickman"),
        ]),
    ],
    36: [
        ("One heavy midnight meal doesn't just add calories tonight—", "scene:g21_1.jpg", [
            ("02_whoosh_card.mp3", "t1", 0.08, 0.42, 0.55, "Red arrow linking TONIGHT burger straight to TOMORROW cravings"),
        ]),
        ("it quietly sabotages your appetite tomorrow.", "scene:g21_4.jpg", []),
    ],

    # ================= ACT VI: THE TWO-HOUR BUFFER RULE =================
    37: [
        ("So does that mean you have to starve yourself if you work late", "scene:g22_1.jpg", [
            ("128_chapter_whoosh_clean.mp3", "t1", 0.00, 0.65, 0.02, "Act VI chapter transition to WORK LATE? night office walk"),
        ]),
        ("or hit the gym at nine P.M.?", "scene:g22_2.jpg", []),
    ],
    38: [
        ("Not at all.", "host:01_pose_shrug_question.png", []),
    ],
    39: [
        ("If you genuinely haven't hit your daily calories, eating a late dinner won't magically betray you.", "scene:g25_1.jpg", [
            ("16_correct_chime.mp3", "t2_soft", 0.07, 0.55, 0.90, "Green checkmark approving balanced 8:30 PM late dinner"),
        ]),
        ("Going to bed with your stomach growling", "scene:g22_3.jpg", []),
        ("can wreck your sleep just as badly as overeating.", "scene:g12_2.jpg", []),
    ],
    40: [
        ("What researchers actually recommend", "scene:g25_4.jpg", [
            ("01_pop_appear.mp3", "t1", 0.00, 0.25, 0.30, "Clean green SIMPLE & REALISTIC advice badge popping in"),
        ]),
        ("is far simpler than a strict eight P.M. curfew:", "scene:g24_3.jpg", [
            ("04_stamp_red_x.mp3", "t1", 0.00, 0.42, 0.40, "Red X crossing out strict 8 PM CURFEW wall calendar"),
        ]),
        ("align most of your calories with daylight", "scene:g22_4.jpg", []),
        ("when your metabolism", "scene:g23_1.jpg", []),
        ("and insulin sensitivity peak,", "scene:g32_2.jpg", [
            ("119_deadbolt_lock_snap.mp3", "t1", 0.13, 0.40, 0.30, "Green INSULIN key unlocking smiling blue cell door cleanly"),
        ]),
        ("and aim to finish heavy meals", "scene:g23_2.jpg", []),
        ("two to three hours before bed.", "scene:g24_4.jpg", []),
    ],
    41: [
        ("If genuine hunger hits late anyway,", "host:06_pose_thinking_lookup.png", []),
        ("skip the endless bag of chips", "scene:g23_3.jpg", [
            ("85_paper_rip.mp3", "t1", 0.08, 0.45, 0.30, "Bold red X crossing out giant oversized CHIPS bag"),
        ]),
        ("and go for something small, light, and high in protein or fiber—", "scene:g24_1.jpg", []),
        ("like Greek yogurt, a handful of nuts, or a banana.", "scene:g23_4.jpg", [
            ("45_bubble_pop_soft.mp3", "t1", 0.00, 0.26, 0.45, "Trio of LIGHT SNACKS yogurt, almonds, and banana appearing cleanly"),
        ]),
        ("Enough to quiet your stomach", "scene:g25_2.jpg", []),
        ("without keeping your digestive system", "scene:g24_2.jpg", []),
        ("working the night shift.", "scene:g25_3.jpg", [
            ("16_correct_chime.mp3", "t1", 0.07, 0.55, 0.30, "Five golden stars glowing peacefully over deep sleeper"),
        ]),
    ],

    # ================= ACT VII: CALORIES COUNT, TIMING NUDGES + CLEAN VISUAL OUTRO =================
    42: [
        ("So the next time the fridge light hits your face at midnight,", "scene:g26_1.jpg", [
            ("128_chapter_whoosh_clean.mp3", "t1", 0.00, 0.65, 0.02, "Act VII finale transition to calm smiling stickman by open fridge"),
        ]),
        ("you don't need to panic about an imaginary eight P.M. curse.", "scene:g29_4.jpg", [
            ("118_door_close_clean.mp3", "t1", 0.89, 0.55, 0.45, "Gentle calm closing of white refrigerator door at night"),
        ]),
    ],
    43: [
        ("Food doesn't suddenly turn toxic when the sun goes down.", "scene:g26_2.jpg", [
            ("132_suction_pop_pull.mp3", "t1", 0.07, 0.35, 0.45, "Peeling scary TOXIC AT SUNSET skull sticker cleanly off healthy bowl"),
        ]),
        ("Total daily calories still drive the bus—", "scene:g26_3.jpg", []),
        ("always have, always will.", "scene:g02_4.jpg", [
            ("03_ding_eureka.mp3", "t2_soft", 0.14, 0.55, 0.30, "Balanced moon-flame-clock THE REAL ANSWER confirmation chime"),
        ]),
    ],
    44: [
        ("Late-night eating just makes it much easier to accidentally step on the gas:", "scene:g26_4.jpg", []),
        ("a slightly slower internal furnace,", "scene:g27_1.jpg", [
            ("104_digital_signal_hum.mp3", "t1", 0.34, 0.65, 0.25, "Warm gentle hum on SLOWER FURNACE night flame"),
        ]),
        ("choppier sleep,", "scene:g27_2.jpg", []),
        ("tired decision-making,", "scene:g27_3.jpg", []),
        ("and a kitchen full of easy snacks.", "scene:g27_4.jpg", [
            ("01_pop_appear.mp3", "t1", 0.00, 0.25, 0.40, "Counter lined with colorful EASY SNACKS bags and cookies"),
        ]),
    ],
    45: [
        ("It's not the clock on the wall", "scene:g28_1.jpg", []),
        ("that changes the food.", "scene:g32_3.jpg", []),
        ("It's what the late hour", "scene:g29_3.jpg", [
            ("105_gps_locator_ping.mp3", "t1", 0.00, 0.55, 0.20, "Gentle cyan glow illuminating DAILY RHYTHM circadian dial"),
        ]),
        ("quietly changes", "scene:g32_4.jpg", []),
        ("in you.", "scene:g28_2.jpg", []),
    ],

    # ================= CLEAN 3.55s POST-VOICE VISUAL OUTRO (ZERO AMBIENCE BEDS!) =================
    46: [
        ("", "scene:g28_3.jpg", [
            ("100_calm_chime_end.mp3", "t2_soft", 0.13, 3.20, 0.08, "Warm peaceful wind-chime sign-off across sunny breakfast and KAIRO SPARK outro"),
        ]),
        ("", "scene:g28_4.jpg", []),
        ("", "scene:g29_1.jpg", []),
    ],
}

# Exact waveform-calibrated Act I phrases (preserving exact approved ep08_preview_20s.mp4 feel!)
ACT1_EXACT_SHOT_BOUNDS = [
    0.000, 1.430, 3.400, 5.200, 7.950, 11.750, 15.500, 17.950, 21.850, 25.450, 26.820, 28.730
]
ACT1_EXACT_PHRASES = [
    (3.15, [("Does", 0.00), ("eating", 0.24), ("at", 0.66), ("night,", 0.90), ("really", 1.45), ("cause", 1.72), ("weight", 2.12), ("gain?", 2.36)]),
    (5.05, [("It's", 3.46), ("11:45", 3.56), ("at", 4.24), ("night.", 4.54)]),
    (6.10, [("You're", 5.32), ("hungry,", 5.54)]),
    (7.85, [("you", 6.22), ("grab", 6.40), ("a", 6.60), ("snack", 6.74), ("from", 6.94), ("the", 7.24), ("fridge,", 7.38)]),
    (10.35, [("and", 8.06), ("suddenly", 8.20), ("a", 8.72), ("voice", 8.92), ("in", 9.18), ("your", 9.42), ("head", 9.52), ("whispers:", 9.70)]),
    (11.68, [("don't", 10.58), ("do", 10.88), ("it—", 11.06)]),
    (13.06, [("after", 11.88), ("8", 12.14), ("P.M.,", 12.36)]),
    (15.25, [("everything", 13.10), ("turns", 13.30), ("straight", 13.68), ("into", 14.10), ("fat.", 14.52)]),
    (17.75, [("Almost", 15.66), ("everyone", 15.78), ("has", 16.26), ("heard", 16.60), ("that", 16.86), ("rule.", 17.10)]),
    (19.05, [("And", 18.06), ("for", 18.14), ("years,", 18.28)]),
    (21.65, [("nutritionists", 19.30), ("said", 19.86), ("it", 20.22), ("was", 20.32), ("pure", 20.46), ("myth.", 20.80)]),
    (23.35, [("A", 21.96), ("calorie", 22.02), ("is", 22.28), ("a", 22.68), ("calorie,", 22.76)]),
    (25.25, [("no", 23.42), ("matter", 23.64), ("what", 23.88), ("the", 24.14), ("clock", 24.26), ("says.", 24.40)]),
    (28.32, [("Turns", 25.54), ("out,", 25.68), ("both", 26.04), ("sides", 26.44), ("missed", 26.86), ("half", 27.16), ("the", 27.50), ("story.", 27.74)]),
]


def norm_w(w):
    return re.sub(r"[^a-z0-9]", "", w.lower())


def fmt_srt(sec):
    ms = int(round(sec * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def load_visual_np(spec):
    if spec in _VIS_CACHE:
        return _VIS_CACHE[spec]
    kind, name = spec.split(":", 1)
    if kind == "scene":
        im = Image.open(os.path.join(SCENES_HD, name)).convert("RGB")
        if im.size != (1920, 1080):
            im = im.resize((1920, 1080), Image.Resampling.LANCZOS)
        lift = HEADROOM_LIFT.get(name)
        if lift:
            nw, nh = int(round(1920 * lift)), int(round(1080 * lift))
            scaled = im.resize((nw, nh), Image.Resampling.LANCZOS)
            ox = (1920 - nw) // 2
            canvas = Image.new("RGB", (1920, 1080))
            canvas.paste(scaled, (ox, 0))
            if ox > 0:
                left_col = scaled.crop((8, 0, 12, nh)).resize((ox, nh), Image.Resampling.BILINEAR)
                right_col = scaled.crop((nw - 12, 0, nw - 8, nh)).resize((1920 - ox - nw, nh), Image.Resampling.BILINEAR)
                canvas.paste(left_col, (0, 0))
                canvas.paste(right_col, (ox + nw, 0))
            bot_strip = canvas.crop((0, nh - 16, 1920, nh - 12)).resize((1920, 1080 - nh + 12), Image.Resampling.BILINEAR)
            canvas.paste(bot_strip, (0, nh - 12))
            im = canvas
    elif kind == "host":
        im = Image.new("RGB", (1920, 1080), (255, 255, 255))
        sp = Image.open(os.path.join(HOST_DIR, name)).convert("RGBA")
        bb = sp.getbbox()
        if bb:
            sp = sp.crop(bb)
        th = 740
        tw = int(round(sp.width * (th / sp.height)))
        sp = sp.resize((tw, th), Image.Resampling.LANCZOS)
        im.paste(sp, ((1920 - tw) // 2, 75), sp)
    else:
        raise ValueError(f"Unknown visual spec: {spec}")
    arr = np.asarray(im, dtype=np.uint8)
    _VIS_CACHE[spec] = arr
    return arr


def chunk_into_single_line_phrases(tokens, max_chars=43, max_words=7):
    if not tokens:
        return []
    if len(tokens) <= max_words and len(" ".join(tokens)) <= max_chars:
        return [tokens]
    phrases = []
    cur = []
    for tok in tokens:
        cand = cur + [tok]
        if cur and (len(cand) > max_words or len(" ".join(cand)) > max_chars):
            phrases.append(cur)
            cur = [tok]
        else:
            cur = cand
            if len(cur) >= 3 and (tok.endswith((".", "?", "!", "—", ":")) or (tok.endswith(",") and len(cur) >= 4)):
                phrases.append(cur)
                cur = []
    if cur:
        if len(cur) == 1 and phrases and len(phrases[-1]) + 1 <= max_words + 1 and len(" ".join(phrases[-1] + cur)) <= max_chars + 5:
            phrases[-1].extend(cur)
        elif len(cur) == 1 and phrases and len(phrases[-1]) >= 4:
            cur.insert(0, phrases[-1].pop())
            phrases.append(cur)
        else:
            phrases.append(cur)
    return phrases


def align_segment_tokens(seg_start, seg_end, shot_texts, seg_whisper_words):
    flat = []
    script_norm = []
    token_to_norm_span = []
    for si, text in enumerate(shot_texts):
        toks = [t for t in text.strip().split() if t]
        for ti, tok in enumerate(toks):
            parts = [norm_w(p) for p in re.split(r"[-—/]", tok) if norm_w(p)]
            if not parts:
                parts = [norm_w(tok)]
            lo = len(script_norm)
            script_norm.extend(parts)
            hi = len(script_norm)
            flat.append((si, ti, tok))
            token_to_norm_span.append((lo, hi))
    if not flat:
        return [[] for _ in shot_texts]

    w_norm = [w["nw"] for w in seg_whisper_words]
    sm = difflib.SequenceMatcher(None, script_norm, w_norm, autojunk=False)
    norm_s = [None] * len(script_norm)
    norm_e = [None] * len(script_norm)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal" or (tag == "replace" and (i2 - i1) == (j2 - j1)):
            for k in range(i2 - i1):
                norm_s[i1 + k] = seg_whisper_words[j1 + k]["s"]
                norm_e[i1 + k] = seg_whisper_words[j1 + k]["e"]

    tok_s = [None] * len(flat)
    tok_e = [None] * len(flat)
    for idx, (lo, hi) in enumerate(token_to_norm_span):
        ss = [norm_s[k] for k in range(lo, hi) if norm_s[k] is not None]
        ee = [norm_e[k] for k in range(lo, hi) if norm_e[k] is not None]
        if ss:
            tok_s[idx] = min(ss)
            tok_e[idx] = max(ee)

    n = len(flat)
    for i in range(n):
        if tok_s[i] is not None:
            continue
        l_idx = i - 1
        while l_idx >= 0 and tok_s[l_idx] is None:
            l_idx -= 1
        r_idx = i + 1
        while r_idx < n and tok_s[r_idx] is None:
            r_idx += 1
        t_left = tok_e[l_idx] if l_idx >= 0 else seg_start
        t_right = tok_s[r_idx] if r_idx < n else seg_end
        gap_len = r_idx - l_idx - 1
        step = max(0.05, (t_right - t_left) / max(1, gap_len))
        k_in_gap = i - (l_idx + 1)
        tok_s[i] = round(t_left + k_in_gap * step, 3)
        tok_e[i] = round(min(t_right, tok_s[i] + step), 3)

    for i in range(n):
        tok_s[i] = max(seg_start, min(seg_end - 0.04, tok_s[i]))
        if i > 0 and tok_s[i] < tok_s[i - 1] + 0.04:
            tok_s[i] = round(min(seg_end - 0.04, tok_s[i - 1] + 0.04), 3)
        tok_e[i] = max(tok_s[i] + 0.04, min(seg_end, tok_e[i]))

    per_shot = [[] for _ in shot_texts]
    for idx, (si, ti, tok) in enumerate(flat):
        per_shot[si].append({"tok": tok, "s": round(tok_s[idx], 3), "e": round(tok_e[idx], 3)})
    return per_shot


def compile_phrase_assets(phrase_timeline):
    """
    Pre-render INDEPENDENT zero-flicker RGBA word tiles (shadow, gold, white) for all phrases.
    Locks y=922 and stroke_width=5 identically for every word!
    """
    BAND_Y0 = 860
    BAND_H = 170
    Y_LOC = 922 - BAND_Y0
    PAD = 34

    dummy = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    compiled = []
    for p_end, word_list in phrase_timeline:
        if not word_list:
            continue
        words = [w for w, _ in word_list]
        full_str = " ".join(words)
        font = _SUB_FONT
        bb_full = dummy.textbbox((0, 0), full_str, font=font)
        full_w = bb_full[2] - bb_full[0]
        if full_w > 1720:
            font = ImageFont.truetype(FONT_BOLD, max(42, int(54 * (1700.0 / full_w))))
            bb_full = dummy.textbbox((0, 0), full_str, font=font)
            full_w = bb_full[2] - bb_full[0]

        start_x = (1920 - full_w) // 2
        sp = dummy.textlength(" ", font=font)

        cx = float(start_x)
        tiles = []
        for idx, (tok, t_start) in enumerate(word_list):
            t_next = word_list[idx + 1][1] if idx + 1 < len(word_list) else p_end + 1.0
            tw = int(np.ceil(dummy.textlength(tok, font=font)))
            tile_w = tw + PAD * 2
            x0 = int(round(cx)) - PAD

            sh_img = Image.new("RGBA", (tile_w, BAND_H), (0, 0, 0, 0))
            ImageDraw.Draw(sh_img).text(
                (PAD, Y_LOC + 4), tok, font=font,
                fill=(0, 0, 0, 215), stroke_width=10, stroke_fill=(0, 0, 0, 215),
            )
            sh_img = sh_img.filter(ImageFilter.GaussianBlur(radius=10))

            gd_img = Image.new("RGBA", (tile_w, BAND_H), (0, 0, 0, 0))
            ImageDraw.Draw(gd_img).text(
                (PAD, Y_LOC), tok, font=font,
                fill=(255, 224, 92, 255), stroke_width=5, stroke_fill=(6, 10, 16, 255),
            )

            wh_img = Image.new("RGBA", (tile_w, BAND_H), (0, 0, 0, 0))
            ImageDraw.Draw(wh_img).text(
                (PAD, Y_LOC), tok, font=font,
                fill=(252, 253, 255, 255), stroke_width=5, stroke_fill=(6, 10, 16, 255),
            )

            cl_l = max(0, -x0)
            cl_r = min(tile_w, 1920 - x0)
            gx0 = max(0, x0)
            gx1 = gx0 + (cl_r - cl_l)

            def to_f32(im_rgba):
                a = np.asarray(im_rgba, dtype=np.float32) / 255.0
                return a[:, cl_l:cl_r, :]

            tiles.append({
                "tok": tok,
                "t_start": t_start,
                "t_next": t_next,
                "gx0": gx0,
                "gx1": gx1,
                "sh": to_f32(sh_img),
                "gd": to_f32(gd_img),
                "wh": to_f32(wh_img),
            })
            cx += dummy.textlength(tok, font=font) + sp

        compiled.append({
            "t_start": max(0.0, word_list[0][1] - 0.02),
            "t_end": p_end,
            "tiles": tiles,
            "band_y0": BAND_Y0,
            "band_h": BAND_H,
        })
    return compiled


def alpha_over_rgb(dst_rgb_f, src_rgba_f, alpha_scale=1.0):
    if alpha_scale <= 1e-4:
        return
    sa = src_rgba_f[..., 3:4] * alpha_scale
    dst_rgb_f *= (1.0 - sa)
    dst_rgb_f += src_rgba_f[..., :3] * sa


def render_frame_with_phrase(t, base_rgb_u8, active_p):
    if active_p is None:
        return base_rgb_u8

    FADE_OUT = 0.09
    p_alpha = 1.0
    if t > active_p["t_end"] - FADE_OUT:
        u = max(0.0, min(1.0, (active_p["t_end"] - t) / FADE_OUT))
        p_alpha = u * u * (3.0 - 2.0 * u)
    if p_alpha <= 1e-4:
        return base_rgb_u8

    y0 = active_p["band_y0"]
    y1 = y0 + active_p["band_h"]
    out = base_rgb_u8.copy()
    strip = out[y0:y1, :, :].astype(np.float32) / 255.0

    FADE_IN = 0.10
    COLOR_XF = 0.14

    word_states = []
    for tile in active_p["tiles"]:
        dt = t - (tile["t_start"] - 0.02)
        if dt < 0.0:
            continue
        u_in = min(1.0, dt / FADE_IN)
        w_alpha = (1.0 - (1.0 - u_in) ** 3) * p_alpha

        dt_next = t - (tile["t_next"] - 0.02)
        if dt_next <= 0.0:
            w_white = 0.0
        else:
            uc = min(1.0, dt_next / COLOR_XF)
            w_white = uc * uc * (3.0 - 2.0 * uc)

        word_states.append((tile, w_alpha, w_white))
        alpha_over_rgb(strip[:, tile["gx0"]:tile["gx1"], :], tile["sh"], w_alpha)

    for tile, w_alpha, w_white in word_states:
        roi = strip[:, tile["gx0"]:tile["gx1"], :]
        if w_white <= 1e-4:
            alpha_over_rgb(roi, tile["gd"], w_alpha)
        elif w_white >= 1.0 - 1e-4:
            alpha_over_rgb(roi, tile["wh"], w_alpha)
        else:
            blended_rgb = tile["gd"][..., :3] * (1.0 - w_white) + tile["wh"][..., :3] * w_white
            sa = tile["gd"][..., 3:4] * w_alpha
            roi *= (1.0 - sa)
            roi += blended_rgb * sa

    out[y0:y1, :, :] = np.clip(strip * 255.0 + 0.5, 0, 255).astype(np.uint8)
    return out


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


def static_check():
    specs = []
    sfx_files = []
    for sid in sorted(BEATS.keys()):
        for sub, spec, sfxs in BEATS[sid]:
            specs.append(spec)
            for tup in sfxs:
                sfx_files.append((sid, tup))
    dups = [s for s in set(specs) if specs.count(s) > 1]
    assert not dups, f"DUPLICATE SPECS: {dups}"
    assert all("+reveal_left" not in s and "+closeup" not in s for s in specs), "BANNED HACK!"
    host_count = sum(1 for s in specs if s.startswith("host:"))
    assert host_count <= 5, f"HOST POSE SPAM: {host_count} > 5"
    used_scenes = sorted(s.split(":", 1)[1] for s in specs if s.startswith("scene:"))
    avail_raw = sorted(f for f in os.listdir(SCENES_RAW) if f.endswith(".jpg"))
    missing = sorted(set(avail_raw) - set(used_scenes))
    extra = sorted(set(used_scenes) - set(avail_raw))
    assert not missing and not extra, f"SCENE COVERAGE MISMATCH: missing={missing}, extra={extra}"

    cat = json.load(open(SFX_CATALOG))
    by_file = {it["file"]: it for it in cat["items"]}
    for sid, (fn, tier, ts, md, off, reason) in sfx_files:
        assert fn in by_file, f"SFX NOT IN CATALOG (S{sid}): {fn}"
        meta = by_file[fn]
        assert meta.get("auditioned") is True and meta.get("status") == "VERIFIED_CLEAN", f"UNAUDITIONED SFX (S{sid}): {fn}"
        assert len(reason.strip()) >= 12, f"SHORT REASON (S{sid}): {fn}"

    import importlib.util
    spec_mod = importlib.util.spec_from_file_location("gv", os.path.join(EP_DIR, "gen_ep08_full_voice.py"))
    gv = importlib.util.module_from_spec(spec_mod)
    spec_mod.loader.exec_module(gv)
    for sid, text, _, _ in gv.CHUNKS:
        joined = " ".join(b[0] for b in BEATS[sid]).strip()
        assert norm_w(joined) == norm_w(text), f"TEXT MISMATCH S{sid}:\n  BEATS : {joined}\n  CHUNKS: {text}"
    print(f"STATIC CHECK 100% PASSED! {len(specs)} unique shots ({len(used_scenes)}/135 scenes + {host_count} host), {len(sfx_files)} VERIFIED_CLEAN SFX cues, 100% script fidelity!")


def build_plan_and_qa():
    sdata = json.load(open(SEGS_JSON))
    segs_by_id = {s["id"]: s for s in sdata["segments"]}
    all_words = json.load(open(WORDS_JSON))
    if isinstance(all_words, dict) and "words" in all_words:
        all_words = all_words["words"]
    voice_dur = sdata["duration"]
    total_dur = round(voice_dur + OUTRO_CUSHION_SEC, 3)

    shots = []
    phrase_timeline = []  # (phrase_end_t, [(tok, start_t), ...])
    sfx_list = []

    for sid in sorted(BEATS.keys()):
        beats = BEATS[sid]
        if sid == 1:
            # Exact user-approved Act I timing!
            seg = segs_by_id[1]
            act1_end = round(seg["end"] + seg["pause"], 3)
            bounds = ACT1_EXACT_SHOT_BOUNDS[:-1] + [act1_end]
            for bi, (sub, spec, sfxs) in enumerate(beats):
                t0, t1 = round(bounds[bi], 3), round(bounds[bi + 1], 3)
                shots.append({"start": t0, "end": t1, "dur": round(t1 - t0, 3), "sub": sub, "spec": spec, "seg": sid})
                for fn, tier, ts, mdur, off, reason in sfxs:
                    sfx_list.append({"time": max(0.0, round(t0 + off, 3)), "file": fn, "tier": tier, "trim_start": ts, "max_dur": mdur, "reason": reason})
            phrase_timeline.extend(ACT1_EXACT_PHRASES)
            continue

        if sid == 46:
            bounds = [voice_dur, round(voice_dur + 1.15, 3), round(voice_dur + 2.25, 3), total_dur]
            for bi, (sub, spec, sfxs) in enumerate(beats):
                t0, t1 = round(bounds[bi], 3), round(bounds[bi + 1], 3)
                shots.append({"start": t0, "end": t1, "dur": round(t1 - t0, 3), "sub": "", "spec": spec, "seg": sid})
                for fn, tier, ts, mdur, off, reason in sfxs:
                    sfx_list.append({"time": max(0.0, round(t0 + off, 3)), "file": fn, "tier": tier, "trim_start": ts, "max_dur": mdur, "reason": reason})
            continue

        seg = segs_by_id[sid]
        s0, s1 = seg["start"], seg["end"]
        seg_end = round(s1 + seg["pause"], 3) if sid < 45 else voice_dur
        seg_words = [w for w in all_words if w["s"] >= s0 - 0.18 and w["e"] <= s1 + 0.28]

        per_shot_aligned = align_segment_tokens(s0, s1, [b[0] for b in beats], seg_words)
        bounds = [s0]
        for bi in range(1, len(beats)):
            if per_shot_aligned[bi]:
                t_cut = max(bounds[-1] + 0.45, round(per_shot_aligned[bi][0]["s"] - 0.03, 3))
            else:
                t_cut = round(s0 + (s1 - s0) * (bi / len(beats)), 3)
            bounds.append(min(round(s1 - 0.35 * (len(beats) - bi), 3), t_cut))
        bounds.append(seg_end)

        for bi, (sub, spec, sfxs) in enumerate(beats):
            t0, t1 = round(bounds[bi], 3), round(bounds[bi + 1], 3)
            shots.append({"start": t0, "end": t1, "dur": round(t1 - t0, 3), "sub": sub, "spec": spec, "seg": sid})
            for fn, tier, ts, mdur, off, reason in sfxs:
                sfx_list.append({"time": max(0.0, round(t0 + off, 3)), "file": fn, "tier": tier, "trim_start": ts, "max_dur": mdur, "reason": reason})

            aligned_toks = per_shot_aligned[bi]
            if not aligned_toks:
                continue
            phrases = chunk_into_single_line_phrases([x["tok"] for x in aligned_toks])
            ti_cursor = 0
            for p_words in phrases:
                p_slice = aligned_toks[ti_cursor:ti_cursor + len(p_words)]
                ti_cursor += len(p_words)
                next_s = aligned_toks[ti_cursor]["s"] - 0.03 if ti_cursor < len(aligned_toks) else min(t1, p_slice[-1]["e"] + 0.22)
                p_end = round(max(p_slice[-1]["s"] + 0.14, min(t1, next_s)), 3)
                phrase_timeline.append((p_end, [(x["tok"], x["s"]) for x in p_slice]))

    # Ensure strictly non-overlapping phrase timeline (prevent overlap during 90ms fade-out!)
    phrase_timeline.sort(key=lambda x: x[1][0][1])
    for i in range(len(phrase_timeline) - 1):
        next_start = phrase_timeline[i + 1][1][0][1] - 0.025
        if phrase_timeline[i][0] > next_start:
            phrase_timeline[i] = (round(max(phrase_timeline[i][1][-1][1] + 0.08, next_start), 3), phrase_timeline[i][1])

    shots[0]["start"] = 0.0
    for i in range(1, len(shots)):
        shots[i]["start"] = shots[i - 1]["end"]
    shots[-1]["end"] = total_dur
    for s in shots:
        s["dur"] = round(s["end"] - s["start"], 3)

    # RULE 18 HARD ASSERTIONS
    specs = [s["spec"] for s in shots]
    dups = [s for s in set(specs) if specs.count(s) > 1]
    assert not dups, f"REUSED VISUAL PANELS: {dups}"
    assert all("+reveal_left" not in s and "+closeup" not in s for s in specs), "BANNED HACK!"
    host_count = sum(1 for s in specs if s.startswith("host:"))
    assert host_count <= 5, f"HOST POSE SPAM: {host_count} > 5"
    validate_sfx_governance(sfx_list)

    used_scenes = sorted([s.split(":", 1)[1] for s in specs if s.startswith("scene:")])
    avail_scenes = sorted([f for f in os.listdir(SCENES_HD) if f.endswith(".jpg")])
    unused = sorted(set(avail_scenes) - set(used_scenes))
    print(f"PANEL COVERAGE: {len(used_scenes)}/{len(avail_scenes)} HD panels used (unused={unused})")
    assert not unused, f"UNUSED HD PANELS: {unused}"

    long_shots = [(i + 1, f["seg"], f["dur"], f["spec"], f["sub"]) for i, f in enumerate(shots) if f["dur"] > 4.90]
    short_shots = [(i + 1, f["seg"], f["dur"], f["spec"], f["sub"]) for i, f in enumerate(shots) if f["dur"] < 0.80]
    avg_d = round(sum(f["dur"] for f in shots) / len(shots), 2)
    max_d = round(max(f["dur"] for f in shots), 2)
    min_d = round(min(f["dur"] for f in shots), 2)
    print(f"SHOT STATS: {len(shots)} 100%-unique shots | host={host_count} | avg={avg_d}s | min={min_d}s | max={max_d}s | >4.9s={len(long_shots)} | <0.8s={len(short_shots)}")
    for ls in long_shots:
        print(f"  NOTE LONG SHOT #{ls[0]:03d} S{ls[1]:02d} ({ls[2]:.2f}s) {ls[3]} | {ls[4]}")
    for ss in short_shots:
        print(f"  WARN MICRO SHOT #{ss[0]:03d} S{ss[1]:02d} ({ss[2]:.2f}s) {ss[3]} | {ss[4]}")

    # Compile phrase tiles and build ALL 7 Act QA sheets (peak populated subtitle state per shot!)
    print(f"Compiling {len(phrase_timeline)} smooth word-sync phrases & generating 7 Act QA Contact Sheets...", flush=True)
    compiled = compile_phrase_assets(phrase_timeline)

    def find_peak_phrase_for_shot(s0, s1):
        best_p, best_score = None, -1
        for p in compiled:
            if p["t_end"] >= s0 + 0.08 and p["t_start"] <= s1 - 0.08:
                sc = sum(len(tl["tok"]) for tl in p["tiles"])
                if sc >= best_score:
                    best_score = sc
                    best_p = p
        return best_p

    fl = ImageFont.truetype(FONT_BOLD, 17)
    tw, th = 480, 270
    for act_idx, (act_name, s_lo, s_hi) in enumerate(ACT_RANGES, 1):
        act_shots = [(i, sh) for i, sh in enumerate(shots) if s_lo <= sh["seg"] <= s_hi]
        cols = 5
        rows = (len(act_shots) + cols - 1) // cols
        sheet = Image.new("RGB", (cols * tw, rows * th), (24, 24, 28))
        ds = ImageDraw.Draw(sheet)
        for ti, (s_idx, sh) in enumerate(act_shots):
            r, c = divmod(ti, cols)
            base_np = load_visual_np(sh["spec"])
            p = find_peak_phrase_for_shot(sh["start"], sh["end"])
            if p is not None:
                # Sample right when last word of the phrase is freshly golden & fully visible!
                t_sample = min(p["t_end"] - 0.11, p["tiles"][-1]["t_start"] + 0.09)
                t_sample = max(p["t_start"] + 0.02, t_sample)
                fr_np = render_frame_with_phrase(t_sample, base_np, p)
            else:
                fr_np = base_np
            sheet.paste(Image.fromarray(fr_np).resize((tw, th), Image.Resampling.LANCZOS), (c * tw, r * th))
            ds.rectangle([c * tw + 4, r * th + 4, c * tw + 265, r * th + 28], fill=(0, 0, 0))
            ds.text((c * tw + 8, r * th + 5), f"#{s_idx+1:03d} S{sh['seg']:02d} ({sh['dur']:.1f}s) {sh['spec'].split(':')[1][:10]}", font=fl, fill=(255, 224, 102))
        sp = os.path.join(QA_DIR, f"verify_act{act_idx}_sheet.jpg")
        sheet.save(sp, quality=90)
        print(f"  Saved QA Sheet {act_idx}/7 ({len(act_shots)} shots) -> {sp}")

    # Export clean phrase-level .srt subtitles
    srt_lines = []
    for idx_s, (p_end, wlist) in enumerate(phrase_timeline, 1):
        p_start = max(0.0, wlist[0][1] - 0.02)
        ptxt = " ".join(w for w, _ in wlist)
        srt_lines.append(f"{idx_s}\n{fmt_srt(p_start)} --> {fmt_srt(p_end)}\n{ptxt}\n")
    with open(OUT_SRT, "w") as f:
        f.write("\n".join(srt_lines))

    meta = {
        "duration": total_dur,
        "voice_duration": voice_dur,
        "total_shots": len(shots),
        "total_phrases": len(phrase_timeline),
        "host_count": host_count,
        "avg_dur": avg_d,
        "min_dur": min_d,
        "max_dur": max_d,
        "shots": shots,
        "phrases": [[pe, [[w, ts] for w, ts in wl]] for pe, wl in phrase_timeline],
        "sfx": sfx_list,
    }
    with open(os.path.join(EP_DIR, "plan_full.json"), "w") as f:
        json.dump(meta, f, indent=2)
    print(f"DONE PLAN & 7 ACT QA SHEETS! {len(shots)} unique HD shots ({total_dur:.2f}s / {total_dur/60:.2f} min), {len(phrase_timeline)} phrases, {len(sfx_list)} governed SFX.")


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


def encode_master():
    m = json.load(open(os.path.join(EP_DIR, "plan_full.json")))
    validate_sfx_governance(m["sfx"])
    dur = m["duration"]
    aud_out = os.path.join(AUD_DIR, "ep08_full_mixed_audio.mp3")

    # 1. Mix all calibrated VERIFIED_CLEAN SFX with full voiceover -> -14.0 LUFS
    cmd = ["ffmpeg", "-y", "-i", VOICE_MP3]
    valid = []
    for s in m["sfx"]:
        p = os.path.join(SFX_DIR, s["file"])
        avail_dur, smean, smax = probe_sfx(p, s["trim_start"], s["max_dur"])
        use_dur = min(s["max_dur"], avail_dur)
        gdb = compute_sfx_gain_db(s["tier"], smean, smax)
        cmd.extend(["-i", p])
        valid.append((s, use_dur, gdb))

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
    cmd.extend(["-filter_complex", ";".join(filters), "-map", "[aout]", "-c:a", "libmp3lame", "-b:a", "192k", "-t", f"{dur:.3f}", aud_out])
    print(f"Mixing {len(valid)} calibrated VERIFIED_CLEAN SFX with full voiceover...", flush=True)
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    # 2. Stream ALL silky 30fps zero-flicker frames directly into FFmpeg via rawvideo pipe!
    shots = m["shots"]
    phrase_timeline = [(pe, [(w, ts) for w, ts in wl]) for pe, wl in m["phrases"]]
    compiled = compile_phrase_assets(phrase_timeline)

    total_frames = int(round(dur * FPS))
    print(f"Streaming {total_frames} silky 30fps zero-flicker frames directly into FFmpeg -> {OUT_MP4}...", flush=True)
    t0 = time.time()

    ff = subprocess.Popen([
        "ffmpeg", "-y",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1920x1080", "-r", str(FPS), "-i", "pipe:0",
        "-i", aud_out,
        "-vf", "setsar=1,format=yuv420p",
        "-c:v", "libx264", "-preset", "medium", "-crf", "16",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
        "-t", f"{dur:.3f}",
        "-movflags", "+faststart",
        OUT_MP4,
    ], stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    si_ptr = 0
    pi_ptr = 0
    n_shots = len(shots)
    n_phrases = len(compiled)

    for fi in range(total_frames):
        t = fi / FPS
        while si_ptr + 1 < n_shots and t >= shots[si_ptr]["end"]:
            si_ptr += 1
        while pi_ptr < n_phrases and t > compiled[pi_ptr]["t_end"]:
            pi_ptr += 1

        active_p = compiled[pi_ptr] if (pi_ptr < n_phrases and compiled[pi_ptr]["t_start"] <= t <= compiled[pi_ptr]["t_end"]) else None
        base_np = load_visual_np(shots[si_ptr]["spec"])
        frame_np = render_frame_with_phrase(t, base_np, active_p)
        ff.stdin.write(frame_np.tobytes())

        if (fi + 1) % 2400 == 0 or fi + 1 == total_frames:
            print(f"  Streamed {fi+1}/{total_frames} frames ({(fi+1)/total_frames*100:.0f}%, {time.time()-t0:.1f}s)", flush=True)

    ff.stdin.close()
    ret = ff.wait()
    assert ret == 0, f"FFmpeg exited with code {ret}"
    print(f"DONE FULL EP #8 SILKY 30FPS MASTER -> {OUT_MP4} ({dur:.2f}s / {dur/60:.2f} min) in {time.time()-t0:.1f}s!", flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--static-check", action="store_true")
    ap.add_argument("--qa-only", action="store_true")
    ap.add_argument("--encode", action="store_true")
    args = ap.parse_args()
    if args.static_check:
        static_check()
    elif args.qa_only:
        build_plan_and_qa()
    elif args.encode:
        encode_master()
    else:
        build_plan_and_qa()
        encode_master()
