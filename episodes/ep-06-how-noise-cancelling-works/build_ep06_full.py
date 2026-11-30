#!/usr/bin/env python3
"""
Kairo Spark — Episode #6 ("How Does Noise Cancelling Actually Work?") — FULL MASTER BUILDER
Enforces ALL locked standards (Rules 0–19 + Section 3 Governed SFX Architecture):
  - 100% UNIQUE Real-ESRGAN 4x HD full-frame artwork (136 .jpg panels + 4 Host poses = 140 unique shots)
  - ZERO repeats, ZERO +reveal_left, ZERO +closeup, <=5 white-BG Host poses
  - Self-contained font (public/kairo-stickman/fonts/BeVietnamPro-Bold.ttf) & single venv (.venv-chatterbox)
  - Dead-air-trimmed voiceover (0 pauses >0.45s) + crisp visual pacing (~2.59s avg)
  - Governed 94-verified-SFX engine (auditioned=True ONLY, visual-trigger reason required, >=1.2s gap, cooldowns)
  - Act-by-Act QA contact sheets (verify_act1_sheet.jpg .. verify_act7_sheet.jpg) + cinema_boxless subtitles + .srt
"""

import os
import re
import json
import argparse
import subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter

EP_DIR = "/Applications/code/science-knowledge/ytb-tools/episodes/ep-06-how-noise-cancelling-works"
SCENES_HD = os.path.join(EP_DIR, "scenes_hd")
SCENES_RAW = os.path.join(EP_DIR, "scenes_raw")
AUD_DIR = os.path.join(EP_DIR, "audio")
FRAMES_DIR = os.path.join(EP_DIR, "frames_full")
QA_DIR = os.path.join(EP_DIR, "qa_sheets")
HOST_DIR = "/Applications/code/science-knowledge/ytb-tools/public/kairo-stickman/flash-pack"
SFX_DIR = "/Applications/code/science-knowledge/ytb-tools/public/kairo-stickman/sfx"
SFX_CATALOG = os.path.join(SFX_DIR, "sfx_catalog.json")
FONT_BOLD = "/Applications/code/science-knowledge/ytb-tools/public/kairo-stickman/fonts/BeVietnamPro-Bold.ttf"

VOICE_MP3 = os.path.join(AUD_DIR, "ep06_full_voice_14lufs.mp3")
SEGS_JSON = os.path.join(AUD_DIR, "ep06_full_segments.json")
WORDS_JSON = os.path.join(AUD_DIR, "ep06_full_words.json")
OUT_MP4 = os.path.join(EP_DIR, "ep06_how_noise_cancelling_works_master.mp4")
OUT_SRT = os.path.join(EP_DIR, "ep06_how_noise_cancelling_works_subtitles.srt")

OUTRO_CUSHION_SEC = 3.55  # Clean 1.15s twilight notes + 1.10s mascot tie + 1.30s KAIRO SPARK card

os.makedirs(FRAMES_DIR, exist_ok=True)
os.makedirs(QA_DIR, exist_ok=True)

_SUB_FONT = ImageFont.truetype(FONT_BOLD, 52)
HIGHLIGHT_WORDS = {
    "airplane", "headphones", "button", "jet", "engines", "vanish", "gone", "blocking",
    "noise", "silence", "mirror", "waves", "cancel", "erase", "mute", "talking",
    "sound", "air", "ripples", "pond", "crest", "valley", "eardrum", "brain", "foam",
    "passive", "isolation", "keyboards", "cups", "rumbles", "feet", "wide", "pillows",
    "backwards", "pool", "collide", "splash", "twice", "flip", "upside", "down", "equal",
    "force", "flat", "active", "cancelling", "microphones", "chip", "twin", "speaker",
    "anti", "plus", "one", "minus", "stops", "quiet", "paper", "race", "time", "golden",
    "rule", "late", "double", "seven", "hundred", "miles", "hour", "earbud", "half",
    "inch", "microscopic", "blink", "record", "analyze", "fire", "thumb", "music",
    "blends", "song", "signal", "cabin", "pressure", "vibrations", "disappear", "mystery",
    "chatting", "plate", "crashing", "café", "two", "reasons", "timing", "steady",
    "predictable", "pattern", "lock", "voices", "claps", "chaotic", "pitch", "volume",
    "higher", "pitched", "narrow", "extra", "tips", "second", "microphone", "inside",
    "thousands", "mop", "leftovers", "sci", "fi", "1978", "mit", "amar", "bose", "zurich",
    "boston", "classical", "pen", "equations", "napkin", "opposite", "blueprint", "decade",
    "prototypes", "pilots", "voyager", "1986", "hearing", "microchips", "nickel", "train",
    "coffee", "calm", "empty", "space", "silicon", "math", "peace",
}

ACT_RANGES = [
    ("Act 1 — The Airplane Silence Trick", 1, 7),
    ("Act 2 — What Sound Is & Why Foam Fails", 8, 14),
    ("Act 3 — Fighting Sound With Sound", 15, 23),
    ("Act 4 — The Half-Inch Speed Race", 24, 29),
    ("Act 5 — Why Voices Still Sneak Through", 30, 35),
    ("Act 6 — The 1978 Airplane Napkin", 36, 41),
    ("Act 7 — The Invisible Shield in Your Ear", 42, 45),
]

# Every segment -> list of (subtitle_text, visual_spec, [sfx_tuples])
# sfx tuple: (filename, tier, trim_start, max_dur, offset_from_shot_start, reason)
BEATS = {
    # ================= ACT I: THE AIRPLANE SILENCE TRICK (0:00 - 0:34.4) =================
    1: [
        ("You're sitting on a roaring airplane.", "scene:g01_1.jpg", [
            ("136_airplane_cabin_drone.mp3", "t3", 0.0, 4.30, 0.05, "Subtle -37dBFS jet cabin roar across opening airplane shots"),
        ]),
    ],
    2: [
        ("You put on a pair of headphones,", "scene:g30_1.jpg", []),
        ("press one tiny button,", "scene:g01_2.jpg", [
            ("76_light_switch_click.mp3", "t2", 0.0, 0.13, 0.45, "Crisp CLICK! as finger presses tiny ANC power button"),
        ]),
        ("and suddenly—the jet engines vanish.", "scene:g01_3.jpg", [
            ("108_power_down_mute_sweep.mp3", "t2_soft", 0.13, 0.72, 0.25, "Smooth mute drop as roaring red waves dissolve to cyan calm"),
        ]),
    ],
    3: [
        ("Not muffled, not turned down—almost completely gone.", "scene:g01_4.jpg", []),
    ],
    4: [
        ("But here's the strange part.", "scene:g02_1.jpg", []),
    ],
    5: [
        ("Your headphones aren't just blocking the noise out.", "scene:g02_2.jpg", [
            ("04_stamp_red_x.mp3", "t2_soft", 0.0, 0.45, 0.35, "Red X slamming over brick wall NOT JUST BLOCKING"),
        ]),
    ],
    6: [
        ("To give you silence,", "host:01_pose_shrug_question.png", []),
        ("they're actually pumping more noise straight into your ears—", "scene:g02_3.jpg", [
            ("05_record_scratch.mp3", "t2_soft", 0.06, 0.52, 0.25, "Plot-twist PUMPING MORE NOISE?! cutaway inside earcup"),
        ]),
        ("built from real-time mirror waves that cancel the outside world mid-air.", "scene:g02_4.jpg", [
            ("104_digital_signal_hum.mp3", "t1", 0.34, 0.75, 0.35, "Glowing red and cyan MIRROR WAVES colliding cleanly mid-air"),
        ]),
    ],
    7: [
        ("And once you see how that trick works, you'll also understand why your headphones can erase a jet engine,", "scene:g03_1.jpg", [
            ("16_correct_chime.mp3", "t2_soft", 0.05, 0.55, 2.55, "Green JET ENGINE ERASED checkmark split against chatter"),
        ]),
        ("yet still can't mute the guy talking next to you.", "scene:g32_3.jpg", []),
    ],

    # ================= ACT II: WHAT SOUND IS & WHY FOAM FAILS (0:34.4 - 1:25.2) =================
    8: [
        ("To erase a sound, you first have to picture what sound actually is.", "host:06_pose_thinking_lookup.png", [
            ("128_chapter_whoosh_clean.mp3", "t1", 0.0, 0.65, 0.02, "Act II chapter transition to Sticky-Note Exec thinking pose"),
        ]),
    ],
    9: [
        ("Sound isn't an invisible cloud floating around you.", "scene:g03_2.jpg", [
            ("04_stamp_red_x.mp3", "t1", 0.0, 0.42, 0.35, "Red cross over cartoon SOUND? cloud floating in air"),
        ]),
        ("It's just air getting shoved back and forth in ripples—", "scene:g03_4.jpg", []),
        ("like waves rolling across a pond.", "scene:g03_3.jpg", [
            ("45_bubble_pop_soft.mp3", "t1", 0.0, 0.26, 0.35, "Pebble splash ripples spreading across calm blue pond"),
        ]),
    ],
    10: [
        ("Every ripple has a high crest pushing air inward,", "scene:g04_1.jpg", []),
        ("followed by a low valley pulling air back out.", "scene:g30_2.jpg", []),
        ("When those ripples hit your eardrum, your brain hears a sound.", "scene:g04_2.jpg", [
            ("01_pop_appear.mp3", "t1", 0.0, 0.25, 0.85, "Vibrating eardrum transmitting crisp sound signal to brain"),
        ]),
    ],
    11: [
        ("Ordinary headphones try to block those ripples the brute-force way:", "host:02_pose_walk_idea.png", []),
        ("thick foam cushions and plastic shells. That's passive isolation.", "scene:g04_3.jpg", [
            ("113_go_stone_woodblock.mp3", "t1", 0.38, 0.42, 0.45, "Solid thick cushion foam shell diagram PASSIVE ISOLATION"),
        ]),
    ],
    12: [
        ("It handles sharp, rapid sounds pretty well—", "scene:g30_3.jpg", []),
        ("like clacking keyboards or clinking cups.", "scene:g04_4.jpg", [
            ("10_keyboard_type.mp3", "t1", 0.25, 1.15, 0.15, "Mechanical keyboard clacks bouncing off passive earcup foam"),
        ]),
    ],
    13: [
        ("Deep rumbles are a different story.", "scene:g30_4.jpg", [
            ("34_bass_drop.mp3", "t2_soft", 0.0, 0.90, 0.18, "Giant towering red bass tsunami wave dwarfing tiny headphones"),
        ]),
        ("An airplane engine creates huge, lazy sound waves several feet wide", "scene:g05_1.jpg", [
            ("136_airplane_cabin_drone.mp3", "t3", 0.0, 5.20, 0.10, "Subtle -37dBFS jet drone under huge lazy engine waves"),
        ]),
        ("that roll right through thin foam as if it weren't even there.", "scene:g05_2.jpg", []),
    ],
    14: [
        ("To block a jet engine with foam alone,", "scene:g05_3.jpg", []),
        ("you'd have to strap two giant pillows to your head.", "scene:g05_4.jpg", [
            ("129_cartoon_pop_clean.mp3", "t1", 0.40, 0.45, 0.35, "Comedic stickman wearing giant white PILLOW HEADPHONES?!"),
        ]),
    ],

    # ================= ACT III: FIGHTING SOUND WITH SOUND (1:25.2 - 2:25.3) =================
    15: [
        ("So engineers tried something that sounds completely backwards:", "scene:g06_1.jpg", [
            ("128_chapter_whoosh_clean.mp3", "t1", 0.0, 0.65, 0.02, "Act III chapter transition to upside-down BACKWARDS IDEA"),
        ]),
        ("using waves against themselves.", "scene:g31_3.jpg", [
            ("02_whoosh_card.mp3", "t1", 0.05, 0.45, 0.25, "Golden curved arrows flipping red crest 180 degrees to cyan"),
        ]),
    ],
    16: [
        ("Picture two ripples rolling toward each other across a calm pool.", "scene:g06_2.jpg", [
            ("45_bubble_pop_soft.mp3", "t1", 0.0, 0.26, 0.45, "Two smooth blue pool ripples rolling inward toward center"),
        ]),
    ],
    17: [
        ("If two high crests collide at the exact same moment,", "host:04_pose_eureka_point_up.png", []),
        ("they stack together into one splash twice as tall.", "scene:g06_3.jpg", [
            ("15_stamp_thud.mp3", "t2_soft", 0.25, 0.50, 0.35, "Two blue crests stacking dramatically into 2x SPLASH!"),
        ]),
    ],
    18: [
        ("Now flip one wave upside down.", "scene:g06_4.jpg", [
            ("14_swoosh_fast.mp3", "t1", 0.0, 0.36, 0.20, "Glowing flip arrow inverting sine wave cleanly upside down"),
        ]),
    ],
    19: [
        ("When a high crest meets an identical deep valley,", "scene:g07_1.jpg", []),
        ("they push in opposite directions with equal force.", "scene:g07_2.jpg", []),
        ("The crest fills the valley—", "scene:g07_3.jpg", []),
        ("and the water goes flat.", "scene:g31_1.jpg", [
            ("108_power_down_mute_sweep.mp3", "t1", 0.13, 0.65, 0.10, "Pool snapping completely mirror-flat under motionless green leaf"),
        ]),
    ],
    20: [
        ("Active noise cancelling pulls off that exact collision inside your headphones.", "scene:g08_1.jpg", [
            ("107_microscope_tech_click.mp3", "t1", 0.0, 0.30, 0.55, "Sleek cutaway diagram revealing ACTIVE NOISE CANCELLING internals"),
        ]),
    ],
    21: [
        ("First, tiny microphones on the outside", "scene:g31_2.jpg", [
            ("meme_click.mp3", "t1", 0.05, 0.30, 0.35, "Macro magnifying ring locking onto golden outer earbud mic"),
        ]),
        ("listen to the engine roar heading toward your ear.", "scene:g08_2.jpg", []),
    ],
    22: [
        ("Second, a miniature chip reads that wave", "scene:g08_3.jpg", [
            ("103_computer_data_process.mp3", "t1", 0.0, 0.85, 0.25, "Miniature cyan silicon chip analyzing incoming red roar wave"),
        ]),
        ("and builds its exact upside-down twin—", "scene:g08_4.jpg", []),
        ("every crest flipped into a valley, every valley into a crest.", "scene:g07_4.jpg", [
            ("03_ding_eureka.mp3", "t2_soft", 0.10, 0.65, 0.55, "Glowing green +1 + (-1) = 0 wave cancellation formula"),
        ]),
    ],
    23: [
        ("Third, the speaker plays that anti-noise wave", "scene:g09_1.jpg", []),
        ("right as the real rumble slips through the cushion.", "scene:g09_2.jpg", []),
        ("Crest meets valley.", "scene:g09_3.jpg", [
            ("119_deadbolt_lock_snap.mp3", "t2_soft", 0.10, 0.42, 0.25, "Aligned red crest and cyan valley snapping into phase lock"),
        ]),
        ("Plus one", "scene:g10_1.jpg", []),
        ("meets minus one.", "scene:g10_2.jpg", []),
        ("The air stops moving—", "scene:g10_3.jpg", []),
        ("and you hear quiet.", "scene:g09_4.jpg", [
            ("16_correct_chime.mp3", "t2_soft", 0.05, 0.60, 0.25, "Flat green QUIET checkmark reaching peaceful pink eardrum"),
        ]),
    ],

    # ================= ACT IV: THE HALF-INCH SPEED RACE (2:25.3 - 3:24.1) =================
    24: [
        ("On paper, flipping a wave looks easy.", "scene:g11_1.jpg", [
            ("52_paper_slide.mp3", "t1", 0.0, 0.45, 0.08, "Act IV neat green whiteboard sliding in ON PAPER"),
        ]),
        ("In real life, it's an absurdly tight race against time.", "scene:g11_2.jpg", [
            ("87_stopwatch_beep.mp3", "t2_soft", 0.42, 0.45, 0.35, "Frantic racing track stopwatch exploding SPEED RACE!"),
        ]),
    ],
    25: [
        ("Remember the golden rule: if the mirror wave arrives even a hair too late,", "scene:g11_3.jpg", []),
        ("silence turns into", "scene:g11_4.jpg", [
            ("64_error_buzzer_short.mp3", "t2_soft", 0.0, 0.45, 0.25, "Misaligned red waves stacking up shaking stickman's head"),
        ]),
        ("double the noise.", "scene:g32_1.jpg", []),
    ],
    26: [
        ("Sound travels through air at over seven hundred miles an hour.", "scene:g12_1.jpg", [
            ("14_swoosh_fast.mp3", "t2_soft", 0.0, 0.36, 0.55, "Blazing 700+ MPH sonic sound wave streaking rightward"),
        ]),
        ("From the outer microphone on your earbud", "scene:g12_2.jpg", []),
        ("to your eardrum is only about half an inch.", "scene:g31_4.jpg", [
            ("102_digital_watch_beep.mp3", "t1", 0.0, 0.42, 0.30, "Red sound rocket racing cyan chip toward 0.5 IN finish flag"),
        ]),
    ],
    27: [
        ("In that microscopic blink,", "scene:g12_4.jpg", []),
        ("your headphones have to record the noise,", "scene:g13_1.jpg", [
            ("107_microscope_tech_click.mp3", "t1", 0.0, 0.30, 0.25, "Step 1 red microphone icon snapping RECORD"),
        ]),
        ("analyze its wave,", "scene:g13_2.jpg", []),
        ("flip it upside down,", "scene:g13_3.jpg", [
            ("02_whoosh_card.mp3", "t1", 0.05, 0.38, 0.15, "Step 3 cyan wave flipping vertically FLIP"),
        ]),
        ("and fire it out of the speaker—", "scene:g13_4.jpg", []),
        ("before the real sound crosses the width of your thumb.", "scene:g12_3.jpg", [
            ("01_pop_appear.mp3", "t1", 0.0, 0.25, 0.35, "Thumb held right next to tiny earbud WIDTH OF A THUMB"),
        ]),
    ],
    28: [
        ("And your music? It plays through the exact same speaker", "scene:g14_1.jpg", [
            ("74_bell_desk_ding.mp3", "t1", 0.0, 0.55, 0.45, "Cheerful golden musical notes entering headphone speaker"),
        ]),
        ("at the exact same instant.", "scene:g32_2.jpg", []),
        ("The chip blends your song and the invisible anti-noise into one signal—", "scene:g14_2.jpg", [
            ("104_digital_signal_hum.mp3", "t1", 0.34, 0.75, 0.30, "Mixer chip blending colorful music and cyan anti-noise wave"),
        ]),
        ("so you hear the music,", "scene:g14_3.jpg", []),
        ("while the rumble erases itself.", "scene:g14_4.jpg", []),
    ],
    29: [
        ("That's also why some people feel a weird cabin pressure feeling in a quiet room.", "scene:g15_1.jpg", [
            ("59_cartoon_blink.mp3", "t1", 0.18, 0.45, 0.90, "Puzzled Sticky-Note Exec touching ears asking CABIN PRESSURE?"),
        ]),
        ("No air pressure is changing—", "scene:g15_2.jpg", []),
        ("your brain is just confused", "scene:g15_3.jpg", []),
        ("when low vibrations suddenly disappear.", "scene:g15_4.jpg", [
            ("108_power_down_mute_sweep.mp3", "t1", 0.13, 0.65, 0.25, "Low rumbling vibration lines vanishing around confused brain"),
        ]),
    ],

    # ================= ACT V: WHY VOICES STILL SNEAK THROUGH (3:24.1 - 4:31.7) =================
    30: [
        ("Which brings us back to that annoying mystery: if these tiny chips can wipe out a jet engine,", "scene:g10_4.jpg", [
            ("128_chapter_whoosh_clean.mp3", "t1", 0.0, 0.65, 0.02, "Act V chapter transition to blissful quiet stickman in clouds"),
        ]),
        ("why can you still hear someone chatting two rows behind you,", "scene:g16_1.jpg", [
            ("05_record_scratch.mp3", "t2_soft", 0.06, 0.52, 0.20, "Annoyed airplane passenger glaring back WHY CAN I HEAR HIM?!"),
        ]),
        ("or a plate crashing in a café?", "scene:g16_2.jpg", [
            ("121_glass_shatter_small.mp3", "t2_soft", 0.0, 0.68, 0.35, "Cafe waiter dropping ceramic plate CRASH! shattering silence"),
        ]),
    ],
    31: [
        ("Two reasons—", "scene:g16_3.jpg", []),
        ("both tied to that exact same timing rule.", "scene:g16_4.jpg", [
            ("15_stamp_thud.mp3", "t1", 0.25, 0.45, 0.35, "Callback card stamping TIMING RULE! onto screen"),
        ]),
    ],
    32: [
        ("First, steady rumbles like engines,", "scene:g17_1.jpg", [
            ("137_ac_hum_room_noise.mp3", "t3", 0.0, 4.40, 0.05, "Subtle -37dBFS steady low room hum under predictable rumbles"),
        ]),
        ("air conditioners, and train tracks are predictable.", "scene:g17_2.jpg", []),
        ("Their waves repeat smoothly,", "scene:g32_4.jpg", [
            ("07_clock_ticking.mp3", "t1", 1.10, 0.95, 0.15, "Steady wooden metronome ticking over smooth repeating wave"),
        ]),
        ("giving the chip an easy pattern", "scene:g17_3.jpg", [
            ("105_gps_locator_ping.mp3", "t1", 0.0, 0.55, 0.25, "Cyan target crosshair locking cleanly onto EASY LOCK pattern"),
        ]),
        ("to lock onto.", "scene:g17_4.jpg", []),
    ],
    33: [
        ("Human voices and", "scene:g18_1.jpg", []),
        ("sudden claps are chaotic.", "scene:g18_2.jpg", [
            ("126_hand_claps_applause.mp3", "t2_soft", 0.32, 0.55, 0.25, "Sudden sharp hand CLAP! blasting erratic vertical wave spike"),
        ]),
        ("They jump wildly in pitch and volume from moment to moment—", "scene:g18_3.jpg", []),
        ("leaving almost no time to predict the next ripple.", "scene:g18_4.jpg", [
            ("130_cartoon_deflate_fail.mp3", "t2_soft", 0.33, 0.65, 0.45, "Overwhelmed sweating microchip waving TOO UNPREDICTABLE flag"),
        ]),
    ],
    34: [
        ("Second, higher-pitched sounds pack hundreds of tiny ripples tightly together.", "scene:g19_1.jpg", []),
        ("When ripples are that narrow,", "scene:g19_2.jpg", []),
        ("arriving even a hair too late turns silence into extra noise.", "scene:g19_3.jpg", [
            ("64_error_buzzer_short.mp3", "t1", 0.0, 0.45, 1.35, "Narrow purple waves stacking out of phase into EXTRA NOISE!"),
        ]),
        ("So engineers tell the chip to back off on sharp highs", "scene:g19_4.jpg", [
            ("110_radio_dial_clicks.mp3", "t1", 0.50, 0.65, 0.55, "Engineer stickman turning frequency knob BACK OFF HIGHS"),
        ]),
        ("and let the physical ear tips block those instead.", "scene:g33_1.jpg", [
            ("132_suction_pop_pull.mp3", "t1", 0.05, 0.35, 0.35, "Snug white silicone ear tip sealing canal against sharp darts"),
        ]),
    ],
    35: [
        ("Modern headphones even hide", "scene:g20_1.jpg", [
            ("03_ding_eureka.mp3", "t2_soft", 0.10, 0.55, 0.35, "Secret golden dot spotlighted deep inside earbud MIC #2"),
        ]),
        ("a second microphone on the inside,", "scene:g21_2.jpg", []),
        ("right next to your ear canal—", "scene:g20_2.jpg", []),
        ("listening for whatever stray", "scene:g33_2.jpg", [
            ("106_sonar_satellite_ping.mp3", "t1", 0.0, 0.65, 0.15, "Emerald inner mic emitting concentric green sonar rings"),
        ]),
        ("rumble slipped through", "scene:g20_3.jpg", []),
        ("and tweaking the mirror wave", "scene:g21_3.jpg", [
            ("103_computer_data_process.mp3", "t1", 0.0, 0.70, 0.15, "FINE-TUNED oscilloscope smoothing stray rumble into flat line"),
        ]),
        ("thousands of times a second", "scene:g21_1.jpg", []),
        ("to mop up the leftovers.", "scene:g20_4.jpg", [
            ("16_correct_chime.mp3", "t2_soft", 0.05, 0.60, 0.35, "Microchip mopping up leftover stray noise cleanly"),
        ]),
    ],

    # ================= ACT VI: THE 1978 AIRPLANE NAPKIN (4:31.7 - 5:30.2) =================
    36: [
        ("For tech that feels straight out of sci-fi,", "scene:g22_1.jpg", []),
        ("active noise cancelling", "scene:g21_4.jpg", []),
        ("began with one frustrated passenger.", "scene:g22_2.jpg", [
            ("09_page_flip.mp3", "t2_soft", 0.0, 0.39, 0.45, "Vintage 1978 sepia calendar page flipping crisply open"),
        ]),
    ],
    37: [
        ("In 1978, MIT professor Amar Bose", "scene:g22_3.jpg", [
            ("94_projector_film.mp3", "t1", 0.32, 1.15, 0.15, "Warm vintage 1978 film flashback as Professor Bose boards jet"),
        ]),
        ("boarded a flight from Zurich to Boston.", "scene:g33_3.jpg", []),
        ("Excited to try the airline's", "scene:g22_4.jpg", [
            ("136_airplane_cabin_drone.mp3", "t3", 0.0, 6.20, 0.20, "Subtle -37dBFS vintage 1978 cabin engine roar on flight"),
        ]),
        ("new electronic headphones, he put them on—", "scene:g23_1.jpg", [
            ("76_light_switch_click.mp3", "t1", 0.0, 0.13, 1.10, "Bose clicking clunky 1978 electronic airline headphones on"),
        ]),
        ("and couldn't hear a quiet note of his classical music", "scene:g23_2.jpg", []),
        ("over the screaming cabin roar.", "scene:g23_3.jpg", [
            ("04_stamp_red_x.mp3", "t2_soft", 0.0, 0.45, 0.35, "Frustrated Bose ripping headphones off CAN'T HEAR A NOTE!"),
        ]),
    ],
    38: [
        ("So Bose pulled out a pen,", "scene:g23_4.jpg", [
            ("03_ding_eureka.mp3", "t2_soft", 0.10, 0.65, 0.10, "Bright golden eureka lightbulb flashing above Bose mid-flight"),
        ]),
        ("started scribbling wave equations", "scene:g24_1.jpg", []),
        ("on a paper napkin,", "scene:g33_4.jpg", [
            ("11_pencil_write.mp3", "t1", 0.18, 1.05, 0.10, "Fountain pen nib scribbling ink sine wave equations on napkin"),
        ]),
        ("and worked out how a headphone could erase", "scene:g24_2.jpg", []),
        ("cabin noise with an opposite sound wave.", "scene:g24_3.jpg", []),
    ],
    39: [
        ("By the time the plane landed in Boston, he had the blueprint.", "scene:g24_4.jpg", [
            ("16_correct_chime.mp3", "t2_soft", 0.05, 0.65, 0.95, "Bose holding finished napkin on Boston sunset runway BLUEPRINT DONE"),
        ]),
    ],
    40: [
        ("It still took over a decade", "scene:g25_1.jpg", [
            ("09_page_flip.mp3", "t1", 0.0, 0.39, 0.25, "10+ YEARS calendar pages flying across electronics workbench"),
        ]),
        ("of clunky prototypes,", "scene:g25_2.jpg", []),
        ("and the first headsets weren't built for commuters—they were built for pilots,", "scene:g25_3.jpg", [
            ("107_microscope_tech_click.mp3", "t1", 0.0, 0.30, 1.45, "Split card locking green checkmark on BUILT FOR PILOTS"),
        ]),
        ("including the historic non-stop Voyager flight", "scene:g25_4.jpg", [
            ("14_swoosh_fast.mp3", "t1", 0.0, 0.36, 0.30, "Twin-boom 1986 VOYAGER aircraft soaring high above Earth"),
        ]),
        ("around the world in 1986,", "scene:g34_1.jpg", []),
        ("where engine roar could permanently", "scene:g26_1.jpg", []),
        ("damage hearing.", "scene:g26_2.jpg", [
            ("119_deadbolt_lock_snap.mp3", "t2_soft", 0.10, 0.42, 0.15, "Green ear shield locking safely HEARING SAVED"),
        ]),
    ],
    41: [
        ("Decades of shrinking microchips later,", "scene:g26_3.jpg", []),
        ("that entire cockpit survival system shrank down", "scene:g34_2.jpg", [
            ("132_suction_pop_pull.mp3", "t1", 0.05, 0.35, 0.45, "Microscopic black-and-gold ANC chip resting on fingertip"),
        ]),
        ("until it weighed less than a single nickel.", "scene:g26_4.jpg", [
            ("116_coins_jingle_shuffle.mp3", "t2_soft", 0.0, 0.70, 0.45, "US nickel clinking onto balance scale outweighing wireless earbud"),
        ]),
    ],

    # ================= ACT VII: THE INVISIBLE SHIELD IN YOUR EAR (5:30.2 - 6:02.3) =================
    42: [
        ("So the next time you slip an earbud into your ear", "scene:g27_1.jpg", [
            ("128_chapter_whoosh_clean.mp3", "t1", 0.0, 0.65, 0.02, "Gentle Act VII finale transition as earbud slips into ear"),
        ]),
        ("on a crowded train,", "scene:g27_2.jpg", [
            ("138_subway_train_motion.mp3", "t3", 0.06, 2.20, 0.05, "Subtle -37dBFS crowded commuter train motion bed"),
        ]),
        ("a noisy coffee shop, or a packed flight—", "scene:g27_3.jpg", [
            ("96_crowd_murmur_cafe.mp3", "t3", 0.15, 2.30, 0.05, "Subtle -37dBFS cafe murmur strictly under speech"),
        ]),
        ("and watch the room drop into sudden calm—pause for a second.", "scene:g27_4.jpg", [
            ("108_power_down_mute_sweep.mp3", "t2_soft", 0.13, 0.75, 0.35, "Calm pale-blue ripple freezing noisy room into serene stillness"),
        ]),
    ],
    43: [
        ("That quiet isn't empty space.", "scene:g28_1.jpg", []),
    ],
    44: [
        ("Half an inch from your eardrum,", "scene:g28_2.jpg", []),
        ("two tiny microphones and a silicon chip are locked in a nonstop speed race—", "scene:g28_3.jpg", [
            ("104_digital_signal_hum.mp3", "t1", 0.34, 0.85, 0.45, "Dual glowing mics and pulsing silicon chip NONSTOP SPEED RACE"),
        ]),
        ("sculpting thousands of invisible mirror waves every second,", "scene:g28_4.jpg", []),
        ("fighting chaos with math,", "scene:g29_1.jpg", [
            ("133_tympani_bing_reveal.mp3", "t2_soft", 0.18, 0.78, 0.25, "Red chaos bolts colliding with golden math curves into stardust"),
        ]),
        ("and turning roaring noise into silence—", "scene:g34_4.jpg", []),
        ("all so you can finally hear your thoughts in peace.", "scene:g34_3.jpg", []),
    ],
    # Segment 45 = Visual-only warm 3-shot outro tail (3.55s) — ZERO ambience beds!
    45: [
        ("", "scene:g29_2.jpg", []),
        ("", "scene:g29_3.jpg", []),
        ("", "scene:g29_4.jpg", [
            ("100_calm_chime_end.mp3", "t2_soft", 0.10, 1.35, 0.08, "Starry KAIRO SPARK outro card with glowing headphones sparkle"),
        ]),
    ],
}

# Subtitle-safe vertical headroom lifts (seamless edge-extended so multi-tone BGs have ZERO seams!)
HEADROOM_LIFT = {
    "g01_4.jpg": 100,  # Lift dB chart baseline & "0" cleanly above subtitle
    "g04_1.jpg": 175,  # Lift "VALLEY (PULL)" cleanly above subtitle
    "g12_2.jpg": 175,  # Lift "0.5 INCHES" cleanly above subtitle
    "g19_2.jpg": 115,  # Lift lower purple high-pitch wave cleanly above subtitle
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
        if sid == 45:
            bounds = [voice_dur, round(voice_dur + 1.15, 3), round(voice_dur + 2.25, 3), total_dur]
        else:
            seg = segs_by_id[sid]
            s0, s1 = seg["start"], seg["end"]
            seg_end = round(s1 + seg["pause"], 3) if sid < 44 else voice_dur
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

    used_scenes = sorted([s.split(":", 1)[1] for s in specs if s.startswith("scene:")])
    avail_scenes = sorted([f for f in os.listdir(SCENES_HD) if f.endswith(".jpg")])
    unused = sorted(set(avail_scenes) - set(used_scenes))
    print(f"PANEL COVERAGE: {len(used_scenes)}/{len(avail_scenes)} HD panels used (unused={unused})")
    assert not unused, f"UNUSED HD PANELS: {unused}"

    long_shots = [(i + 1, f["seg"], f["dur"], f["spec"], f["sub"]) for i, f in enumerate(frames) if f["dur"] > 4.60]
    short_shots = [(i + 1, f["seg"], f["dur"], f["spec"], f["sub"]) for i, f in enumerate(frames) if f["dur"] < 0.80]
    avg_d = round(sum(f["dur"] for f in frames) / len(frames), 2)
    max_d = round(max(f["dur"] for f in frames), 2)
    min_d = round(min(f["dur"] for f in frames), 2)
    print(f"SHOT STATS: {len(frames)} 100%-unique shots | host={host_count} | avg={avg_d}s | min={min_d}s | max={max_d}s | >4.6s={len(long_shots)} | <0.8s={len(short_shots)}")
    for ls in long_shots:
        print(f"  NOTE LONG SHOT #{ls[0]:03d} S{ls[1]:02d} ({ls[2]:.2f}s) {ls[3]} | {ls[4]}")
    for ss in short_shots:
        print(f"  WARN MICRO SHOT #{ss[0]:03d} S{ss[1]:02d} ({ss[2]:.2f}s) {ss[3]} | {ss[4]}")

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
    aud_out = os.path.join(AUD_DIR, "ep06_full_mixed_audio.mp3")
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
    print(f"DONE FULL EP #6 MASTER -> {OUT_MP4} ({dur:.2f}s / {dur/60:.2f} min)", flush=True)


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
