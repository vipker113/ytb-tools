#!/usr/bin/env python3
"""
Kairo Spark — Episode #7 ("Is Your Phone REALLY Listening to You?") — FULL MASTER BUILDER
Enforces ALL locked standards (Rules 0–20 + Section 3 Governed SFX Architecture):
  - Rule 1B: Opens at 0:00 with exact thumbnail question ("Is your phone really listening to you?")
    paired with bespoke 2-shot animated opening gag (g00_1 sneaky ear -> g00_2 caught innocent!)
  - Rule 12: TRUE WORD-BY-WORD SPOKEN-SYNC PROGRESSIVE SUBTITLES across the ENTIRE 6-minute episode!
      * Words pop in 1-by-1 at exact faster-whisper spoken timestamps (aligned per segment via SequenceMatcher)
      * Pre-computed centered single-line phrase slots (3-7 words, <=43 chars at y=922) -> ZERO horizontal jitter
      * Active spoken word pops in warm gold #FFE05C (y-3, 6px stroke); prior words settle crisp pure white #FCFDFD
      * Fast 1920x220 bottom-strip RGBA blur composite -> renders ~1,050 progressive frames in ~12s!
  - Rule 18: 100% UNIQUE Real-ESRGAN 4x HD artwork (136 .jpg panels + 4 Host poses = 140 unique shots),
    ZERO repeats, ZERO +reveal_left/+closeup, <=5 Host poses, 100% VERIFIED_CLEAN governed SFX,
    7 Act QA Contact Sheets (peak subtitle frame per shot), clean .srt export!
"""

import os
import re
import json
import difflib
import argparse
import subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter

EP_DIR = "/Applications/code/science-knowledge/ytb-tools/episodes/ep-07-is-your-phone-listening"
SCENES_HD = os.path.join(EP_DIR, "scenes_hd")
SCENES_RAW = os.path.join(EP_DIR, "scenes_raw")
AUD_DIR = os.path.join(EP_DIR, "audio")
FRAMES_DIR = os.path.join(EP_DIR, "frames_full")
QA_DIR = os.path.join(EP_DIR, "qa_sheets")
HOST_DIR = "/Applications/code/science-knowledge/ytb-tools/public/kairo-stickman/flash-pack"
SFX_DIR = "/Applications/code/science-knowledge/ytb-tools/public/kairo-stickman/sfx"
SFX_CATALOG = os.path.join(SFX_DIR, "sfx_catalog.json")
FONT_BOLD = "/Applications/code/science-knowledge/ytb-tools/public/kairo-stickman/fonts/BeVietnamPro-Bold.ttf"

VOICE_MP3 = os.path.join(AUD_DIR, "ep07_full_voice_14lufs.mp3")
SEGS_JSON = os.path.join(AUD_DIR, "ep07_full_segments.json")
WORDS_JSON = os.path.join(AUD_DIR, "ep07_full_words.json")
OUT_MP4 = os.path.join(EP_DIR, "ep07_is_your_phone_listening_master.mp4")
OUT_SRT = os.path.join(EP_DIR, "ep07_is_your_phone_listening_subtitles.srt")

OUTRO_CUSHION_SEC = 3.55  # 1.15s peaceful cafe stickman + 1.10s mascot wink + 1.30s KAIRO SPARK card

os.makedirs(FRAMES_DIR, exist_ok=True)
os.makedirs(QA_DIR, exist_ok=True)

_SUB_FONT = ImageFont.truetype(FONT_BOLD, 54)
_VIS_CACHE = {}

# Seamless edge-replicated bottom-headroom lift for panels whose lower artwork/text nears y=922
# Verified via all 7 Act QA contact sheets!
HEADROOM_LIFT = {
    "g04_4.jpg": 0.87,  # Keep bottom row of 17,000+ app icons clear of y=922 subtitle line
    "g07_1.jpg": 0.87,  # Keep lower red "MB" audio folders clear of y=922 subtitle line
    "g12_1.jpg": 0.85,  # Keep "COINCIDENCE?" card cleanly above y=922 subtitle line
    "g24_4.jpg": 0.86,  # Keep "100ms" puzzle tile cleanly above y=922 subtitle line
    "g32_4.jpg": 0.85,  # Keep "999" label on trash bin cleanly above y=922 subtitle line
}

ACT_RANGES = [
    ("Act 1 — The Coffee Shop Coincidence", 1, 1),
    ("Act 2 — The 17,260-App Test", 6, 14),
    ("Act 3 — Your Friend Already Searched It", 15, 23),
    ("Act 4 — The Breadcrumbs You Don't Notice", 24, 31),
    ("Act 5 — The 100-Millisecond Auction", 32, 36),
    ("Act 6 — The Trick Inside Your Own Head", 37, 42),
    ("Act 7 — No Microphone Needed + Outro", 43, 47),
]

# Every segment -> list of (spoken_text, visual_spec, [sfx_tuples])
# sfx tuple: (filename, tier, trim_start, max_dur, offset_from_shot_start, reason)
BEATS = {
    # ================= ACT I: THE COFFEE SHOP COINCIDENCE (0:00 - 0:21.39) =================
    1: [
        ("Is your phone really", "scene:g00_1.jpg", []),
        ("listening to you?", "scene:g00_2.jpg", [
            ("59_cartoon_blink.mp3", "t2_soft", 0.19, 0.48, 0.05, "Comedic snap as Sticky-Note Exec catches phone playing innocent"),
        ]),
        ("Ever mention something random to a friend,", "scene:g01_1.jpg", [
            ("96_crowd_murmur_cafe.mp3", "t3", 0.15, 5.10, 0.05, "Subtle -37dBFS warm coffee shop chatter under cafe story"),
        ]),
        ("and ten minutes later it pops up in your feed as an ad?", "scene:g01_4.jpg", [
            ("80_iphone_ding.mp3", "t2_soft", 0.00, 0.55, 1.05, "Crisp smartphone notification ding as espresso ad pops up"),
        ]),
        ("Your phone stayed face down on the coffee table—", "scene:g01_2.jpg", [
            ("120_glass_set_on_table.mp3", "t1", 0.44, 0.48, 0.45, "Soft ceramic coffee cup resting on wooden cafe table"),
        ]),
        ("you never searched a single word.", "host:01_pose_shrug_question.png", []),
        ("You scroll three posts, and there's that exact espresso machine, on sale.", "scene:g01_3.jpg", [
            ("01_pop_appear.mp3", "t1", 0.00, 0.25, 1.95, "ON SALE! espresso machine ad popping up on phone feed"),
        ]),
        ("Most of us blame the microphone.", "scene:g02_1.jpg", []),
        ("Turns out, your phone didn't need", "scene:g02_2.jpg", [
            ("04_stamp_red_x.mp3", "t2_soft", 0.00, 0.45, 0.00, "Bold red X slamming across microphone NO MIC NEEDED"),
        ]),
        ("to hear a word.", "scene:g02_3.jpg", [
            ("104_digital_signal_hum.mp3", "t1", 0.34, 0.72, 0.12, "Glowing cyan Wi-Fi and GPS HIDDEN SIGNALS arc between phones"),
        ]),
    ],

    # ================= ACT II: THE 17,260-APP TEST =================
    6: [
        ("Start with simple engineering.", "scene:g03_1.jpg", [
            ("128_chapter_whoosh_clean.mp3", "t1", 0.00, 0.65, 0.28, "Act II chapter transition to SIMPLE ENGINEERING phone blueprint"),
        ]),
    ],
    7: [
        ("If major apps were quietly recording and uploading conversations from billions of phones all day,", "scene:g03_2.jpg", []),
        ("it would be almost impossible to hide.", "scene:g07_1.jpg", [
            ("15_stamp_thud.mp3", "t2_soft", 0.25, 0.50, 0.30, "Heavy stack of red MASSIVE AUDIO FILES folders slamming down"),
        ]),
    ],
    8: [
        ("Constant audio recording drains batteries,", "scene:g00_3.jpg", [
            ("108_power_down_mute_sweep.mp3", "t1", 0.13, 0.65, 0.45, "Power-down drain sweep as smartphone battery hits red 5%"),
        ]),
        ("burns noticeable amounts of mobile data,", "scene:g03_3.jpg", []),
        ("triggers the microphone indicator dots", "scene:g03_4.jpg", []),
        ("built into modern phones,", "scene:g28_2.jpg", [
            ("102_digital_watch_beep.mp3", "t1", 0.00, 0.42, 0.15, "Crisp indicator alert beep as green status-bar mic dot lights up"),
        ]),
        ("and leaves a giant trail for any security researcher", "scene:g28_1.jpg", []),
        ("watching network traffic.", "scene:g04_1.jpg", [
            ("103_computer_data_process.mp3", "t1", 0.00, 0.85, 0.15, "Telemetry data stream blips on researcher NETWORK TRAFFIC laptop"),
        ]),
    ],
    9: [
        ("In 2018, computer scientists at Northeastern University", "scene:g04_2.jpg", [
            ("52_paper_slide.mp3", "t1", 0.00, 0.45, 0.10, "Research study chapter card revealing NORTHEASTERN 2018 campus"),
        ]),
        ("decided to check anyway.", "host:06_pose_thinking_lookup.png", []),
    ],
    10: [
        ("They built an automated testing system", "scene:g04_3.jpg", [
            ("107_microscope_tech_click.mp3", "t1", 0.00, 0.30, 0.35, "Precision lab snap as row of test Android phones powers on"),
        ]),
        ("and monitored more than seventeen thousand popular Android apps—", "scene:g04_4.jpg", []),
        ("including over nine thousand that already had microphone permission—", "scene:g05_1.jpg", [
            ("01_pop_appear.mp3", "t1", 0.00, 0.25, 0.45, "Red microphone badge pop highlighting 9,000+ MIC ACCESS apps"),
        ]),
        ("watching every stream of data leaving the phones.", "scene:g05_2.jpg", [
            ("105_gps_locator_ping.mp3", "t1", 0.00, 0.55, 0.45, "Magnifying glass scanning cyan binary stream EVERY DATA STREAM"),
        ]),
    ],
    11: [
        ("They looked specifically for apps secretly recording background conversations", "scene:g05_3.jpg", [
            ("106_sonar_satellite_ping.mp3", "t1", 0.00, 0.65, 0.45, "Green radar sweep ping scanning for SECRET AUDIO?"),
        ]),
        ("and sending audio to advertisers.", "scene:g28_3.jpg", []),
    ],
    12: [
        ("They found zero—", "scene:g05_4.jpg", [
            ("16_correct_chime.mp3", "t2_soft", 0.07, 0.60, 0.15, "Clean positive chime for ZERO FOUND checkmark display"),
        ]),
        ("not one.", "scene:g07_2.jpg", []),
    ],
    13: [
        ("They did catch a handful of apps quietly recording people's screens", "scene:g06_1.jpg", [
            ("17_camera_shutter.mp3", "t2_soft", 0.07, 0.42, 0.55, "Camera flash shutter snap on cheeky SCREEN RECORDING app icon"),
        ]),
        ("without telling them,", "scene:g28_4.jpg", []),
        ("so privacy leaks are very real—", "scene:g06_2.jpg", [
            ("09_page_flip.mp3", "t1", 0.00, 0.39, 0.30, "Screenshots slipping into outgoing mail PRIVACY LEAKS ARE REAL"),
        ]),
        ("just not the microphone wiretap everyone suspects.", "scene:g06_3.jpg", [
            ("04_stamp_red_x.mp3", "t2_soft", 0.00, 0.45, 0.40, "Bold red X over vintage reel-to-reel tape NOT A WIRETAP"),
        ]),
    ],
    14: [
        ("So if your phone isn't eavesdropping through the mic,", "scene:g06_4.jpg", [
            ("59_cartoon_blink.mp3", "t1", 0.19, 0.45, 0.60, "Puzzled Sticky-Note Exec wondering THEN HOW?!"),
        ]),
        ("how does an ad for your exact conversation land on your screen ten minutes later?", "scene:g02_4.jpg", [
            ("133_tympani_bing_reveal.mp3", "t2_soft", 0.20, 0.70, 0.80, "Dramatic intrigue reveal on glowing HOW IT KNOWS espresso hologram"),
        ]),
    ],

    # ================= ACT III: YOUR FRIEND ALREADY SEARCHED IT =================
    15: [
        ("Pause and think about how that espresso machine", "scene:g08_1.jpg", [
            ("128_chapter_whoosh_clean.mp3", "t1", 0.00, 0.65, 0.02, "Act III chapter transition to OUT OF THIN AIR? thought cloud"),
        ]),
        ("even entered the conversation.", "scene:g29_3.jpg", [
            ("122_glass_toast_clink.mp3", "t1", 0.00, 0.55, 0.30, "Friendly coffee cups clinking in @CAFE photo between two friends"),
        ]),
    ],
    16: [
        ("Topics rarely drop out of thin air. If your friend brought up a specific model at coffee,", "host:02_pose_walk_idea.png", []),
        ("there's a good chance they were already looking at it—", "scene:g08_2.jpg", []),
        ("googling reviews the night before,", "scene:g07_3.jpg", [
            ("10_keyboard_type.mp3", "t1", 0.27, 1.05, 0.15, "Late-night 11:42 PM typing and browsing 5-star espresso reviews"),
        ]),
        ("watching a short clip about it,", "scene:g08_3.jpg", []),
        ("or leaving it sitting", "scene:g07_4.jpg", [
            ("meme_click.mp3", "t1", 0.07, 0.30, 0.25, "Sharp mouse click pressing orange ADD TO CART espresso button"),
        ]),
        ("in an online shopping cart.", "scene:g29_1.jpg", []),
    ],
    17: [
        ("You never searched for it—they did.", "scene:g08_4.jpg", [
            ("03_ding_eureka.mp3", "t2_soft", 0.14, 0.60, 0.45, "Split-screen reveal ding 0 SEARCHES vs FRIEND: SEARCHED IT!"),
        ]),
    ],
    18: [
        ("Now look at the table between you.", "scene:g09_1.jpg", [
            ("96_crowd_murmur_cafe.mp3", "t3", 0.15, 6.20, 0.05, "Subtle -37dBFS cafe table ambience as phones sit side by side"),
        ]),
        ("Both of your phones are connected to the same coffee shop Wi-Fi,", "scene:g09_2.jpg", []),
        ("sharing the exact same public IP address.", "scene:g09_3.jpg", [
            ("104_digital_signal_hum.mp3", "t1", 0.34, 0.72, 0.35, "Glowing cyan SAME IP ADDRESS 192.0.2.1 link across both phones"),
        ]),
    ],
    19: [
        ("Both phones are reporting nearly identical GPS coordinates.", "scene:g09_4.jpg", [
            ("105_gps_locator_ping.mp3", "t1", 0.00, 0.55, 0.45, "Twin red map pins pinging SAME GPS coordinates at the cafe"),
        ]),
        ("And you're probably already linked in app databases", "scene:g13_2.jpg", []),
        ("through saved contacts,", "scene:g10_1.jpg", []),
        ("tagged photos,", "scene:g10_2.jpg", [
            ("17_camera_shutter.mp3", "t1", 0.07, 0.38, 0.02, "Polaroid shutter snap for TAGGED PHOTOS location pins"),
        ]),
        ("and mutual messages.", "scene:g10_3.jpg", [
            ("80_iphone_ding.mp3", "t1", 0.00, 0.48, 0.55, "Message notification ping between phones MUTUAL MESSAGES"),
        ]),
    ],
    20: [
        ("Ad networks spend billions maintaining massive identity graphs—", "scene:g10_4.jpg", [
            ("103_computer_data_process.mp3", "t1", 0.00, 0.85, 0.55, "Glowing cyan IDENTITY GRAPH network connecting homes and phones"),
        ]),
        ("giant maps linking devices that live in the same home,", "scene:g11_1.jpg", []),
        ("work in the same office,", "scene:g11_2.jpg", []),
        ("or sit next to each other for an hour.", "scene:g11_3.jpg", [
            ("97_clock_tick_slow.mp3", "t1", 0.36, 0.90, 0.35, "Analog wall clock ticking steadily above HOUR TOGETHER cafe table"),
        ]),
    ],
    21: [
        ("When one phone shows strong buying interest", "scene:g11_4.jpg", []),
        ("and spends an afternoon beside a second phone,", "scene:g29_2.jpg", [
            ("106_sonar_satellite_ping.mp3", "t1", 0.00, 0.65, 0.35, "Cyan Wi-Fi proximity ring enclosing both stickmen at cafe table"),
        ]),
        ("the algorithm doesn't treat it as a coincidence.", "scene:g12_1.jpg", [
            ("04_stamp_red_x.mp3", "t2_soft", 0.00, 0.45, 0.55, "Robot slapping bold red X onto COINCIDENCE? card"),
        ]),
    ],
    22: [
        ("It assumes you share tastes or might be shopping for the same thing—", "scene:g12_2.jpg", [
            ("45_bubble_pop_soft.mp3", "t1", 0.00, 0.26, 0.35, "Robot thought cloud popping up SHARED TASTES coffee friends"),
        ]),
        ("so it pushes that product onto your feed too.", "scene:g12_3.jpg", [
            ("02_whoosh_card.mp3", "t1", 0.08, 0.48, 0.30, "Espresso ad card whooshing from friend phone AD SPILLOVER!"),
        ]),
    ],
    23: [
        ("Your phone didn't hear your friend mention the espresso machine.", "scene:g13_1.jpg", []),
        ("It just knew who you were sitting with—", "scene:g12_4.jpg", []),
        ("and what they searched last night.", "scene:g29_4.jpg", [
            ("16_correct_chime.mp3", "t2_soft", 0.07, 0.60, 0.25, "Clean resolution chime bridging FRIEND'S SEARCH to YOUR FEED"),
        ]),
    ],

    # ================= ACT IV: THE BREADCRUMBS YOU DON'T NOTICE =================
    24: [
        ("Of course, sometimes you swear neither of you searched for the product at all.", "scene:g13_3.jpg", [
            ("128_chapter_whoosh_clean.mp3", "t1", 0.00, 0.65, 0.02, "Act IV chapter transition to NEITHER OF US SEARCHED! oath pose"),
        ]),
        ("That's where the quieter layer of tracking takes over.", "scene:g13_4.jpg", [
            ("119_deadbolt_lock_snap.mp3", "t1", 0.13, 0.42, 0.45, "Red curtain opening to reveal hidden QUIETER TRACKING gears"),
        ]),
    ],
    25: [
        ("Almost every major website and shopping app contains tiny invisible pieces of tracking code—", "scene:g18_1.jpg", []),
        ("often called pixels or embedded trackers.", "scene:g14_1.jpg", [
            ("01_pop_appear.mp3", "t1", 0.00, 0.25, 0.45, "Magnifying glass zooming into glowing red TRACKING PIXEL"),
        ]),
    ],
    26: [
        ("They follow which pages you visit,", "scene:g14_2.jpg", [
            ("32_footsteps.mp3", "t1", 0.28, 0.85, 0.25, "Cyan digital footsteps trailing browser tabs PAGES VISITED"),
        ]),
        ("what you hover over,", "scene:g14_3.jpg", []),
        ("and what you abandon in a cart,", "scene:g14_4.jpg", [
            ("120_glass_set_on_table.mp3", "t1", 0.44, 0.48, 0.35, "Cart resting quietly under spotlight ABANDONED CART"),
        ]),
        ("tying your phone and laptop", "scene:g30_1.jpg", []),
        ("back to one anonymous advertising ID.", "scene:g15_1.jpg", [
            ("101_scanner_beep_clean.mp3", "t2_soft", 0.06, 0.38, 0.45, "Barcode scanner beep locking onto ADVERTISING ID #8492 tag"),
        ]),
    ],
    27: [
        ("Even without clicking a single link,", "scene:g18_2.jpg", []),
        ("apps measure dwell time:", "scene:g15_2.jpg", [
            ("87_stopwatch_beep.mp3", "t2_soft", 0.44, 0.45, 0.30, "Stopwatch click measuring thumb slowdown DWELL TIME"),
        ]),
        ("how many tenths of a second your thumb slows down", "scene:g15_3.jpg", []),
        ("as you scroll past a video of someone pouring latte art.", "scene:g30_2.jpg", [
            ("24_coffee_pour.mp3", "t1", 0.05, 1.05, 0.45, "Warm latte art milk pour playing inside vertical phone video"),
        ]),
    ],
    28: [
        ("You forget you paused for two seconds.", "host:04_pose_eureka_point_up.png", []),
        ("The algorithm writes it down.", "scene:g15_4.jpg", [
            ("11_pencil_write.mp3", "t2_soft", 0.19, 0.90, 0.20, "Robot scribbling NOTED checkmark on clipboard behind oblivious walker"),
        ]),
    ],
    29: [
        ("On top of that, offline data brokers legally buy and merge", "scene:g16_1.jpg", [
            ("135_factory_assembly_bed.mp3", "t3", 0.27, 5.80, 0.10, "Subtle -37dBFS conveyor factory hum under DATA BROKERS merger"),
        ]),
        ("loyalty card records,", "scene:g16_2.jpg", [
            ("101_scanner_beep_clean.mp3", "t1", 0.06, 0.38, 0.35, "Checkout red laser scanning blue LOYALTY CARD"),
        ]),
        ("store receipts,", "scene:g16_3.jpg", []),
        ("neighborhood buying trends,", "scene:g16_4.jpg", []),
        ("and seasonal patterns.", "scene:g17_1.jpg", [
            ("09_page_flip.mp3", "t1", 0.00, 0.39, 0.25, "Autumn calendar flipping pages for SEASONAL PATTERNS"),
        ]),
    ],
    30: [
        ("Put enough of those tiny signals together,", "scene:g30_3.jpg", [
            ("125_desk_papers_shuffle.mp3", "t1", 1.75, 0.70, 0.25, "Paper receipts and folders bursting out of DATA BROKER cabinet"),
        ]),
        ("and an ad engine doesn't need to wait until you search for something.", "scene:g17_2.jpg", []),
    ],
    31: [
        ("By comparing you to millions of people with similar ages, cities, routines,", "scene:g17_3.jpg", []),
        ("and browsing habits,", "scene:g18_3.jpg", []),
        ("it can predict what you're about to get interested in—", "scene:g30_4.jpg", [
            ("86_marker_draw.mp3", "t1", 0.08, 0.75, 0.40, "Upward green prediction arrow drawing from TODAY into TOMORROW"),
        ]),
        ("sometimes days before you say it out loud.", "scene:g17_4.jpg", [
            ("03_ding_eureka.mp3", "t2_soft", 0.14, 0.60, 0.55, "Sparkling crystal-ball prediction chime PREDICTED EARLY!"),
        ]),
    ],

    # ================= ACT V: THE 100-MILLISECOND AUCTION =================
    32: [
        ("All of that data turns into an ad", "scene:g21_3.jpg", [
            ("128_chapter_whoosh_clean.mp3", "t1", 0.00, 0.65, 0.02, "Act V chapter transition to SEAMLESS espresso card loading"),
        ]),
        ("faster than you can blink.", "scene:g18_4.jpg", [
            ("14_swoosh_fast.mp3", "t2_soft", 0.00, 0.36, 0.20, "High-speed streak across FASTER THAN A BLINK stopwatch"),
        ]),
    ],
    33: [
        ("The instant you open an app or load a webpage,", "scene:g19_1.jpg", [
            ("meme_click.mp3", "t2_soft", 0.07, 0.30, 0.45, "Crisp finger TAP! launching smartphone app icon"),
        ]),
        ("a silent automated marketplace kicks off behind the screen. It's called Real-Time Bidding.", "scene:g19_2.jpg", [
            ("88_spotlight_turn_on.mp3", "t2_soft", 0.08, 0.75, 0.55, "Stage spotlight clunk opening crimson REAL-TIME BIDDING curtains"),
        ]),
    ],
    34: [
        ("Before the page even finishes appearing, your advertising profile—", "scene:g19_3.jpg", [
            ("02_whoosh_card.mp3", "t1", 0.08, 0.45, 0.70, "Glowing YOUR PROFILE envelope rocketing out of smartphone"),
        ]),
        ("your rough location, recent browsing trails, dwell signals,", "scene:g00_4.jpg", [
            ("104_digital_signal_hum.mp3", "t1", 0.34, 0.72, 0.35, "Cyan Wi-Fi and GPS cloud telemetry streaming upward from phone"),
        ]),
        ("and nearby friend or household clusters—", "scene:g20_1.jpg", []),
        ("gets broadcast to hundreds of automated ad buyers at once.", "scene:g19_4.jpg", [
            ("103_computer_data_process.mp3", "t1", 0.00, 0.85, 0.35, "Digital broadcast fanning out across HUNDREDS OF BUYERS robot grid"),
        ]),
    ],
    35: [
        ("Each buyer's software checks your profile,", "scene:g20_2.jpg", []),
        ("calculates what your attention is worth right now,", "scene:g31_2.jpg", [
            ("14_swoosh_fast.mp3", "t1", 0.00, 0.36, 0.55, "Competing coffee, shoe, and travel brands firing dollar rockets"),
        ]),
        ("and fires back a bid.", "scene:g20_3.jpg", [
            ("06_cash_register.mp3", "t2_soft", 0.06, 0.65, 0.20, "Crisp cha-ching as competing robot bidders raise $0.09! paddle"),
        ]),
        ("The highest bidder wins,", "scene:g31_3.jpg", []),
        ("and their ad drops into your feed.", "scene:g20_4.jpg", [
            ("113_go_stone_woodblock.mp3", "t2_soft", 0.40, 0.42, 0.20, "Wooden auction gavel striking SOLD! beside winning espresso card"),
        ]),
    ],
    36: [
        ("A human eye blink takes", "scene:g31_4.jpg", []),
        ("about three hundred milliseconds.", "scene:g21_2.jpg", [
            ("59_cartoon_blink.mp3", "t1", 0.19, 0.42, 0.25, "Blink comparison 300 ms human eye vs < 100 ms neon gavel"),
        ]),
        ("That entire global auction—", "scene:g21_4.jpg", []),
        ("from page tap to winning ad—", "scene:g21_1.jpg", [
            ("45_bubble_pop_soft.mp3", "t1", 0.00, 0.26, 0.35, "Winning espresso ad parachuting cleanly down into phone feed"),
        ]),
        ("finishes in under a hundred milliseconds.", "scene:g31_1.jpg", [
            ("87_stopwatch_beep.mp3", "t2_soft", 0.44, 0.45, 0.45, "Glowing cyan stopwatch locking sharply at 098 ms"),
        ]),
    ],

    # ================= ACT VI: THE TRICK INSIDE YOUR OWN HEAD =================
    37: [
        ("There's one last piece of the puzzle, and it doesn't live in a server farm.", "scene:g22_1.jpg", [
            ("128_chapter_whoosh_clean.mp3", "t1", 0.00, 0.65, 0.02, "Act VI chapter transition to IN YOUR HEAD server vs brain split"),
        ]),
        ("It lives in your own attention.", "scene:g24_4.jpg", [
            ("16_correct_chime.mp3", "t2_soft", 0.07, 0.60, 0.35, "Four glowing THE FULL PICTURE puzzle tiles locking together"),
        ]),
    ],
    38: [
        ("Every week, you scroll past hundreds—sometimes thousands—of targeted ads.", "scene:g22_2.jpg", []),
        ("You ignore nearly all of them.", "scene:g32_1.jpg", [
            ("14_swoosh_fast.mp3", "t1", 0.00, 0.36, 0.25, "Fast upward thumb flick blurring past generic gray ad cards"),
        ]),
        ("Your eyes glide right over mattresses, sneakers, kitchen gadgets, and travel bags", "scene:g22_3.jpg", [
            ("32_footsteps.mp3", "t1", 0.28, 0.90, 0.30, "Stickman strolling casually past IGNORED mattress and shoe billboards"),
        ]),
        ("without storing a single memory.", "scene:g22_4.jpg", []),
    ],
    39: [
        ("That espresso machine might have already flashed across your screen on Tuesday,", "scene:g23_1.jpg", []),
        ("completely unnoticed.", "scene:g32_2.jpg", [
            ("76_light_switch_click.mp3", "t1", 0.00, 0.13, 0.25, "Sharp contrast switch between dim TUE gray card and glowing FRI card"),
        ]),
    ],
    40: [
        ("Then on Friday, your friend mentions espresso machines over coffee.", "scene:g23_2.jpg", [
            ("96_crowd_murmur_cafe.mp3", "t3", 0.15, 4.60, 0.05, "Subtle -37dBFS Friday cafe ambience under friends talking espresso"),
        ]),
        ("Suddenly, your brain flags that object as relevant.", "scene:g23_3.jpg", [
            ("03_ding_eureka.mp3", "t2_soft", 0.14, 0.60, 0.45, "Hard-hat brain worker raising glowing yellow ESPRESSO! flag"),
        ]),
    ],
    41: [
        ("Psychologists call this the frequency illusion:", "scene:g32_3.jpg", []),
        ("once something enters your awareness, you start spotting it everywhere—", "scene:g23_4.jpg", [
            ("129_cartoon_pop_clean.mp3", "t1", 0.41, 0.45, 0.65, "Pop-up espresso billboards lighting up around shocked stickman"),
        ]),
        ("even though it was already showing up at the exact same rate.", "scene:g24_3.jpg", []),
    ],
    42: [
        ("You vividly remember the one uncanny hit that matched your conversation.", "scene:g24_1.jpg", [
            ("88_spotlight_turn_on.mp3", "t2_soft", 0.08, 0.70, 0.45, "Golden stage spotlight illuminating 1 HIT! espresso card"),
        ]),
        ("You completely forget the nine hundred and ninety-nine", "scene:g24_2.jpg", []),
        ("random ads that missed.", "scene:g32_4.jpg", [
            ("85_paper_rip.mp3", "t1", 0.08, 0.55, 0.25, "Crumpled gray ad flyers overflowing giant 999 trash bin"),
        ]),
    ],

    # ================= ACT VII: NO MICROPHONE NEEDED + CLEAN VISUAL OUTRO =================
    43: [
        ("So the next time you mention a pair of boots,", "scene:g25_1.jpg", [
            ("01_pop_appear.mp3", "t1", 0.00, 0.25, 0.70, "Hiking boots ad card popping cleanly onto smartphone screen"),
        ]),
        ("a hotel,", "scene:g25_2.jpg", []),
        ("or an espresso machine to a friend—", "scene:g25_3.jpg", []),
        ("and watch it appear on your screen a few minutes later—", "scene:g33_1.jpg", []),
        ("you probably don't have a secret wiretap in your pocket.", "scene:g25_4.jpg", [
            ("132_suction_pop_pull.mp3", "t1", 0.07, 0.35, 0.45, "Laughing stickman peeling gray duct tape off mic NO WIRETAP"),
        ]),
    ],
    44: [
        ("What's happening is both less dramatic", "scene:g33_3.jpg", []),
        ("and far more revealing.", "scene:g33_2.jpg", [
            ("105_gps_locator_ping.mp3", "t1", 0.00, 0.55, 0.30, "Cyan city blueprint lighting up everyday home, cafe, and shop paths"),
        ]),
    ],
    45: [
        ("Ad networks don't need to listen to your conversations, because they've already mapped who sits across from you,", "scene:g26_1.jpg", []),
        ("where you go,", "scene:g26_2.jpg", [
            ("107_microscope_tech_click.mp3", "t1", 0.00, 0.30, 0.25, "Map pin snapping along Home-Office-Cafe route WHERE YOU GO"),
        ]),
        ("what slows your thumb down for two seconds,", "scene:g26_3.jpg", []),
        ("and what people just like you tend to buy next.", "scene:g26_4.jpg", [
            ("32_footsteps.mp3", "t1", 0.28, 0.90, 0.30, "Three matching shoppers walking toward glowing bags WHAT YOU BUY NEXT"),
        ]),
    ],
    46: [
        ("They don't have to hear what you say—", "scene:g33_4.jpg", []),
        ("when your everyday footprints already say it for you.", "scene:g27_1.jpg", [
            ("104_digital_signal_hum.mp3", "t1", 0.34, 0.72, 0.35, "Glowing cyan YOUR FOOTPRINTS dissolving into floating digital data dots"),
        ]),
    ],

    # ================= CLEAN 3.55s POST-VOICE VISUAL OUTRO (ZERO AMBIENCE BEDS!) =================
    47: [
        ("", "scene:g27_2.jpg", [
            ("100_calm_chime_end.mp3", "t2_soft", 0.13, 3.20, 0.08, "Warm peaceful wind-chime sign-off across quiet cafe and KAIRO SPARK outro"),
        ]),
        ("", "scene:g27_3.jpg", []),
        ("", "scene:g27_4.jpg", []),
    ],
}


def norm_w(w):
    return re.sub(r"[^a-z0-9]", "", w.lower())


def fmt_srt(sec):
    ms = int(round(sec * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def load_visual(spec):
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
                left_col = scaled.crop((6, 0, 10, nh)).resize((ox, nh), Image.Resampling.BILINEAR)
                right_col = scaled.crop((nw - 10, 0, nw - 6, nh)).resize((1920 - ox - nw, nh), Image.Resampling.BILINEAR)
                canvas.paste(left_col, (0, 0))
                canvas.paste(right_col, (ox + nw, 0))
            bot_strip = canvas.crop((0, nh - 14, 1920, nh - 10)).resize((1920, 1080 - nh + 10), Image.Resampling.BILINEAR)
            canvas.paste(bot_strip, (0, nh - 10))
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
    _VIS_CACHE[spec] = im
    return im


def burn_progressive_phrase(img, phrase_words, active_idx):
    """
    Draw words 0..active_idx in locked centered single-line positions (ZERO horizontal jitter!).
    Optimized: composites shadow blur ONLY over the 1920x240 bottom subtitle band (y=840..1080)
    -> pixel-identical to full-frame blur and 5x faster!
    """
    if not phrase_words or active_idx < 0:
        return img

    BAND_Y0 = 840
    BAND_H = 1080 - BAND_Y0  # 240px
    y_local_base = 922 - BAND_Y0  # 82px inside strip

    out = img.copy()
    strip_base = out.crop((0, BAND_Y0, 1920, 1080)).convert("RGBA")
    sh = Image.new("RGBA", (1920, BAND_H), (0, 0, 0, 0))
    tx = Image.new("RGBA", (1920, BAND_H), (0, 0, 0, 0))
    ds, dt = ImageDraw.Draw(sh), ImageDraw.Draw(tx)

    full_str = " ".join(phrase_words)
    bb_full = dt.textbbox((0, 0), full_str, font=_SUB_FONT)
    full_w = bb_full[2] - bb_full[0]
    # Guard against any edge-case super-wide phrase (>1720px) by gently scaling font down
    font = _SUB_FONT
    if full_w > 1720:
        scale_sz = max(42, int(54 * (1700.0 / full_w)))
        font = ImageFont.truetype(FONT_BOLD, scale_sz)
        bb_full = dt.textbbox((0, 0), full_str, font=font)
        full_w = bb_full[2] - bb_full[0]

    start_x = (1920 - full_w) // 2
    sp = dt.textlength(" ", font=font)

    cx = start_x
    for idx, tok in enumerate(phrase_words):
        if idx > active_idx:
            break
        is_active = (idx == active_idx)
        y = y_local_base - 3 if is_active else y_local_base
        ds.text((cx, y + 4), tok, font=font, fill=(0, 0, 0, 220), stroke_width=11, stroke_fill=(0, 0, 0, 220))
        col = (255, 224, 92, 255) if is_active else (252, 253, 255, 255)
        sw = 6 if is_active else 5
        dt.text((cx, y), tok, font=font, fill=col, stroke_width=sw, stroke_fill=(6, 10, 16, 255))
        cx += dt.textlength(tok, font=font) + sp

    comp = Image.alpha_composite(strip_base, sh.filter(ImageFilter.GaussianBlur(radius=12)))
    comp = Image.alpha_composite(comp, tx).convert("RGB")
    out.paste(comp, (0, BAND_Y0))
    return out


def chunk_into_single_line_phrases(tokens, max_chars=43, max_words=7):
    """
    Split a shot's word list into crisp single-line phrases (3-7 words, <=43 chars)
    preferring natural breaks at punctuation (.,?!;—) and balancing line lengths cleanly.
    """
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
            # Natural break right after sentence-ending punctuation or em-dash if >= 3 words
            if len(cur) >= 3 and (tok.endswith((".", "?", "!", "—", ":")) or (tok.endswith(",") and len(cur) >= 4)):
                phrases.append(cur)
                cur = []
    if cur:
        # Avoid tiny 1-word trailing orphan if mergeable into previous phrase cleanly
        if len(cur) == 1 and phrases and len(phrases[-1]) + 1 <= max_words + 1 and len(" ".join(phrases[-1] + cur)) <= max_chars + 5:
            phrases[-1].extend(cur)
        elif len(cur) == 1 and phrases and len(phrases[-1]) >= 4:
            # Rebalance: borrow 1 word from previous phrase
            cur.insert(0, phrases[-1].pop())
            phrases.append(cur)
        else:
            phrases.append(cur)
    return phrases


def align_segment_tokens(seg_start, seg_end, shot_texts, seg_whisper_words):
    """
    Align every display token across all shots of a segment to exact faster-whisper spoken timestamps
    using SequenceMatcher + smooth linear interpolation for any unmatched token.
    Returns list of per-shot lists of {"tok": str, "s": float, "e": float}.
    """
    flat = []  # (shot_idx, tok_idx, tok, norm_parts)
    script_norm = []
    token_to_norm_span = []
    for si, text in enumerate(shot_texts):
        toks = [t for t in text.strip().split() if t]
        for ti, tok in enumerate(toks):
            # Split internal hyphens / em-dashes ONLY for whisper matching while preserving exact display token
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
        if tag == "equal":
            for k in range(i2 - i1):
                norm_s[i1 + k] = seg_whisper_words[j1 + k]["s"]
                norm_e[i1 + k] = seg_whisper_words[j1 + k]["e"]
        elif tag == "replace" and (i2 - i1) == (j2 - j1):
            for k in range(i2 - i1):
                norm_s[i1 + k] = seg_whisper_words[j1 + k]["s"]
                norm_e[i1 + k] = seg_whisper_words[j1 + k]["e"]

    # Map norm matches back onto display tokens
    tok_s = [None] * len(flat)
    tok_e = [None] * len(flat)
    for idx, (lo, hi) in enumerate(token_to_norm_span):
        ss = [norm_s[k] for k in range(lo, hi) if norm_s[k] is not None]
        ee = [norm_e[k] for k in range(lo, hi) if norm_e[k] is not None]
        if ss:
            tok_s[idx] = min(ss)
            tok_e[idx] = max(ee)

    # Interpolate any unmatched display tokens smoothly between left & right anchors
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
        span_cnt = (r_idx - l_idx)
        pos = (i - l_idx)
        frac0 = (pos - 1) / max(1, span_cnt - 1) if l_idx < 0 else (pos / span_cnt)
        # Simpler uniform step across the gap [l_idx+1 .. r_idx-1]
        gap_len = r_idx - l_idx - 1
        step = max(0.05, (t_right - t_left) / max(1, gap_len))
        k_in_gap = i - (l_idx + 1)
        tok_s[i] = round(t_left + k_in_gap * step, 3)
        tok_e[i] = round(min(t_right, tok_s[i] + step), 3)

    # Enforce strict monotonic non-decreasing starts inside [seg_start, seg_end]
    for i in range(n):
        tok_s[i] = max(seg_start, min(seg_end - 0.04, tok_s[i]))
        if i > 0 and tok_s[i] < tok_s[i - 1] + 0.04:
            tok_s[i] = round(min(seg_end - 0.04, tok_s[i - 1] + 0.04), 3)
        tok_e[i] = max(tok_s[i] + 0.04, min(seg_end, tok_e[i]))

    per_shot = [[] for _ in shot_texts]
    for idx, (si, ti, tok) in enumerate(flat):
        per_shot[si].append({"tok": tok, "s": round(tok_s[idx], 3), "e": round(tok_e[idx], 3)})
    return per_shot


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
    """Verify panel coverage, zero duplicates, host cap, text match vs voice script, and SFX catalog validity."""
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

    # Verify exact spoken text matches gen_ep07_full_voice.py CHUNKS!
    import importlib.util
    spec_mod = importlib.util.spec_from_file_location("gv", os.path.join(EP_DIR, "gen_ep07_full_voice.py"))
    gv = importlib.util.module_from_spec(spec_mod)
    spec_mod.loader.exec_module(gv)
    for sid, text, _, _ in gv.CHUNKS:
        joined = " ".join(b[0] for b in BEATS[sid]).strip()
        assert norm_w(joined) == norm_w(text), f"TEXT MISMATCH S{sid}:\n  BEATS : {joined}\n  CHUNKS: {text}"
    print(f"STATIC CHECK 100% PASSED! {len(specs)} unique shots ({len(used_scenes)}/136 scenes + {host_count} host), {len(sfx_files)} VERIFIED_CLEAN SFX cues, 100% script fidelity!")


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
    all_words = json.load(open(WORDS_JSON))
    if isinstance(all_words, dict) and "words" in all_words:
        all_words = all_words["words"]
    voice_dur = sdata["duration"]
    total_dur = round(voice_dur + OUTRO_CUSHION_SEC, 3)

    shots = []       # 140 visual shots
    sub_events = []  # (start_t, end_t, phrase_words, active_idx)
    srt_cues = []    # (start_t, end_t, phrase_str)
    sfx_list = []

    for sid in sorted(BEATS.keys()):
        beats = BEATS[sid]
        if sid == 47:
            bounds = [voice_dur, round(voice_dur + 1.15, 3), round(voice_dur + 2.25, 3), total_dur]
            for bi, (sub, spec, sfxs) in enumerate(beats):
                t0, t1 = round(bounds[bi], 3), round(bounds[bi + 1], 3)
                shots.append({"start": t0, "end": t1, "dur": round(t1 - t0, 3), "sub": "", "spec": spec, "seg": sid})
                for fn, tier, ts, mdur, off, reason in sfxs:
                    sfx_list.append({"time": max(0.0, round(t0 + off, 3)), "file": fn, "tier": tier, "trim_start": ts, "max_dur": mdur, "reason": reason})
            sub_events.append((voice_dur, total_dur, [], -1))
            continue

        seg = segs_by_id[sid]
        s0, s1 = seg["start"], seg["end"]
        seg_end = round(s1 + seg["pause"], 3) if sid < 46 else voice_dur
        seg_words = [w for w in all_words if w["s"] >= s0 - 0.18 and w["e"] <= s1 + 0.28]

        per_shot_aligned = align_segment_tokens(s0, s1, [b[0] for b in beats], seg_words)

        # Shot boundaries snap cleanly to each shot's exact first aligned spoken word!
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
                sub_events.append((t0, t1, [], -1))
                continue

            # Split shot's tokens into crisp 1-line phrases (3-7 words, <=43 chars)
            phrases = chunk_into_single_line_phrases([x["tok"] for x in aligned_toks])
            ti_cursor = 0
            for pi, p_words in enumerate(phrases):
                p_slice = aligned_toks[ti_cursor:ti_cursor + len(p_words)]
                ti_cursor += len(p_words)
                p_end = round(aligned_toks[ti_cursor]["s"] - 0.02, 3) if ti_cursor < len(aligned_toks) else t1
                p_start = round(max(t0, p_slice[0]["s"] - 0.02), 3)
                p_end = max(p_start + 0.12, min(t1, p_end))
                srt_cues.append((p_start, p_end, " ".join(p_words)))

                for k, wt in enumerate(p_slice):
                    w_t0 = round(max(p_start, wt["s"] - 0.02), 3)
                    w_t1 = round(p_slice[k + 1]["s"] - 0.02, 3) if k + 1 < len(p_slice) else p_end
                    w_t1 = max(w_t0 + 0.04, min(p_end, w_t1))
                    sub_events.append((w_t0, w_t1, p_words, k))

    # Stitch exact contiguous visual shot timeline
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

    long_shots = [(i + 1, f["seg"], f["dur"], f["spec"], f["sub"]) for i, f in enumerate(shots) if f["dur"] > 4.80]
    short_shots = [(i + 1, f["seg"], f["dur"], f["spec"], f["sub"]) for i, f in enumerate(shots) if f["dur"] < 0.80]
    avg_d = round(sum(f["dur"] for f in shots) / len(shots), 2)
    max_d = round(max(f["dur"] for f in shots), 2)
    min_d = round(min(f["dur"] for f in shots), 2)
    print(f"SHOT STATS: {len(shots)} 100%-unique shots | host={host_count} | avg={avg_d}s | min={min_d}s | max={max_d}s | >4.8s={len(long_shots)} | <0.8s={len(short_shots)}")
    for ls in long_shots:
        print(f"  NOTE LONG SHOT #{ls[0]:03d} S{ls[1]:02d} ({ls[2]:.2f}s) {ls[3]} | {ls[4]}")
    for ss in short_shots:
        print(f"  WARN MICRO SHOT #{ss[0]:03d} S{ss[1]:02d} ({ss[2]:.2f}s) {ss[3]} | {ss[4]}")

    # Clean contiguous progressive subtitle event timeline
    sub_events.sort(key=lambda x: x[0])
    cleaned_subs = []
    for t0, t1, pw, ak in sub_events:
        if cleaned_subs:
            prev = cleaned_subs[-1]
            if t0 > prev[1] + 0.03:
                # Hold prior word cleanly up to next word if inside same shot, or clean blank across long pause
                if t0 - prev[1] <= 0.35:
                    prev[1] = round(t0, 3)
                else:
                    cleaned_subs.append([prev[1], round(t0, 3), [], -1])
            elif t0 < prev[1]:
                t0 = prev[1]
        if t1 > t0 + 0.025:
            cleaned_subs.append([round(t0, 3), round(t1, 3), pw, ak])
    if cleaned_subs and cleaned_subs[0][0] > 0.0:
        cleaned_subs.insert(0, [0.0, cleaned_subs[0][0], [], -1])
    if cleaned_subs and cleaned_subs[-1][1] < total_dur:
        cleaned_subs.append([cleaned_subs[-1][1], total_dur, [], -1])

    # Merge visual shot boundaries + word-by-word subtitle boundaries!
    cuts = sorted(set(
        [round(s["start"], 3) for s in shots] + [round(s["end"], 3) for s in shots] +
        [round(e[0], 3) for e in cleaned_subs] + [round(e[1], 3) for e in cleaned_subs]
    ))

    # Fast pointer lookup over sorted lists
    si_ptr = 0
    ei_ptr = 0
    concat_lines = []
    shot_rep = {}  # shot_idx -> frame path with longest/peak populated subtitle for QA sheet!
    shot_rep_score = {}
    # Clean old frame files so stale frames never linger
    for old_f in os.listdir(FRAMES_DIR):
        if old_f.endswith(".jpg"):
            os.remove(os.path.join(FRAMES_DIR, old_f))

    fidx = 0
    for ci in range(len(cuts) - 1):
        t0, t1 = cuts[ci], cuts[ci + 1]
        dur = round(t1 - t0, 3)
        if dur < 0.025:
            continue
        mid = (t0 + t1) / 2.0
        while si_ptr + 1 < len(shots) and mid >= shots[si_ptr]["end"] - 1e-6:
            si_ptr += 1
        while ei_ptr + 1 < len(cleaned_subs) and mid >= cleaned_subs[ei_ptr][1] - 1e-6:
            ei_ptr += 1
        sh = shots[si_ptr]
        pw, ak = cleaned_subs[ei_ptr][2], cleaned_subs[ei_ptr][3]

        fidx += 1
        im = burn_progressive_phrase(load_visual(sh["spec"]), pw, ak)
        fp = os.path.join(FRAMES_DIR, f"f_{fidx:04d}.jpg")
        im.save(fp, quality=93)
        concat_lines.append(f"file '{fp}'")
        concat_lines.append(f"duration {dur:.3f}")

        # Pick peak populated subtitle frame for this shot's QA thumbnail!
        score = len(" ".join(pw[:ak + 1])) if (pw and ak >= 0) else -1
        if si_ptr not in shot_rep or score >= shot_rep_score[si_ptr]:
            shot_rep[si_ptr] = fp
            shot_rep_score[si_ptr] = score

    concat_lines.append(f"file '{os.path.join(FRAMES_DIR, f'f_{fidx:04d}.jpg')}'")
    print(f"RENDERED {fidx} word-by-word progressive subtitle frames across {len(shots)} unique shots!")

    cpath = os.path.join(EP_DIR, "concat_full.txt")
    with open(cpath, "w") as f:
        f.write("\n".join(concat_lines) + "\n")

    # Build ALL 7 Act QA Contact Sheets (showing peak populated subtitle frame per shot!)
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
            sheet.paste(Image.open(shot_rep[s_idx]).resize((tw, th), Image.Resampling.LANCZOS), (c * tw, r * th))
            ds.rectangle([c * tw + 4, r * th + 4, c * tw + 265, r * th + 28], fill=(0, 0, 0))
            ds.text((c * tw + 8, r * th + 5), f"#{s_idx+1:03d} S{sh['seg']:02d} ({sh['dur']:.1f}s) {sh['spec'].split(':')[1][:10]}", font=fl, fill=(255, 224, 102))
        sp = os.path.join(QA_DIR, f"verify_act{act_idx}_sheet.jpg")
        sheet.save(sp, quality=90)
        print(f"  Saved QA Sheet {act_idx}/7 ({len(act_shots)} shots) -> {sp}")

    # Export clean phrase-level .srt subtitles
    srt_lines = []
    for idx_s, (p0, p1, ptxt) in enumerate(srt_cues, 1):
        srt_lines.append(f"{idx_s}\n{fmt_srt(p0)} --> {fmt_srt(p1)}\n{ptxt}\n")
    with open(OUT_SRT, "w") as f:
        f.write("\n".join(srt_lines))

    meta = {
        "duration": total_dur,
        "voice_duration": voice_dur,
        "total_shots": len(shots),
        "total_progressive_frames": fidx,
        "host_count": host_count,
        "avg_dur": avg_d,
        "min_dur": min_d,
        "max_dur": max_d,
        "concat": cpath,
        "shots": shots,
        "sfx": sfx_list,
    }
    with open(os.path.join(EP_DIR, "plan_full.json"), "w") as f:
        json.dump(meta, f, indent=2)
    print(f"DONE FRAMES & QA! {len(shots)} unique HD shots ({fidx} word-sync frames, {total_dur:.2f}s / {total_dur/60:.2f} min), {len(sfx_list)} governed SFX.")


def encode_master():
    m = json.load(open(os.path.join(EP_DIR, "plan_full.json")))
    validate_sfx_governance(m["sfx"])
    dur = m["duration"]
    aud_out = os.path.join(AUD_DIR, "ep07_full_mixed_audio.mp3")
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
    print(f"DONE FULL EP #7 MASTER -> {OUT_MP4} ({dur:.2f}s / {dur/60:.2f} min)", flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--static-check", action="store_true")
    ap.add_argument("--frames-only", action="store_true")
    ap.add_argument("--encode", action="store_true")
    args = ap.parse_args()
    if args.static_check:
        static_check()
    elif args.frames_only:
        build_frames_and_qa()
    elif args.encode:
        encode_master()
    else:
        build_frames_and_qa()
        encode_master()
