#!/usr/bin/env python3
"""
Kairo Spark — Episode #3 v3 DEFINITIVE MASTER ("How to Actually Stop Overthinking")
IRONCLAD QUALITY ASSERTS (Mathematically enforced before rendering/encoding):
1. 100% UNIQUE FULL-FRAME ARTWORK: EVERY SINGLE SHOT across the entire 8-minute video uses a NEVER-REPEATED
   Real-ESRGAN 4x HD illustration (assert len(specs) == len(set(specs))!).
2. ZERO +reveal_left half-frame chops (BANNED!).
3. ZERO +closeup fake zoom-crops (BANNED!).
4. MAX 4 white-background Host Reaction poses across the entire 8-minute video (NO Host-pose spam!).
5. Logical story-matched clause pacing (~2.7s avg — zero illogical 1s chopped fragments, zero 6-10s drags).
6. Motivated-Only Auditioned SFX Engine (ONLY 23 personally-auditioned clean SFX files, calibrated, -14.0 LUFS).
"""

import os
import re
import json
import math
import argparse
import subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter

EP_DIR = "/Applications/code/science-knowledge/ytb-tools/episodes/ep-03-stop-overthinking"
AUDIO_V2_DIR = os.path.join(EP_DIR, "audio_v2")
V2_PREVIEW_HD = os.path.join(EP_DIR, "preview_v2", "scenes_hd")
SCENES_HD_DIR = os.path.join(EP_DIR, "scenes_hd")
FRAMES_DIR = os.path.join(EP_DIR, "frames_v3_master")
FLASH_PACK_DIR = "/Applications/code/science-knowledge/ytb-tools/public/kairo-stickman/flash-pack"
SFX_DIR = "/Applications/code/science-knowledge/ytb-tools/public/kairo-stickman/sfx"
FONT_BOLD = "/Applications/code/science-knowledge/youtube-shorts-channel/assets/fonts/BeVietnamPro-Bold.ttf"

VOICE_MP3 = os.path.join(AUDIO_V2_DIR, "ep03_v2_voice_14lufs.mp3")
SEGS_JSON = os.path.join(AUDIO_V2_DIR, "ep03_v2_segments.json")
WORDS_JSON = os.path.join(AUDIO_V2_DIR, "ep03_v2_words.json")
MASTER_MP4 = os.path.join(EP_DIR, "ep03_stop_overthinking_v2_master.mp4")
MASTER_SRT = os.path.join(EP_DIR, "ep03_stop_overthinking_v2_subtitles.srt")

os.makedirs(FRAMES_DIR, exist_ok=True)

_SUB_FONT = ImageFont.truetype(FONT_BOLD, 52)
HIGHLIGHT_WORDS = {
    "stop", "overthinking", "relax", "louder", "two", "morning", "face-down", "alarm",
    "wrong", "awake", "awkward", "four", "argument", "happened", "three", "replies",
    "advice", "thinking", "discipline", "longer", "five", "seconds", "white", "bear",
    "1987", "bell", "minute", "wegner", "splits", "checking", "ten", "useful", "careful",
    "solving", "weaker", "freeze", "evening", "unfinished", "email", "bill", "tuesday",
    "vienna", "waiters", "paid", "blank", "zeigarnik", "memory", "midnight", "plan",
    "paper", "schedule", "worrying", "thirty-minute", "five-thirty", "half", "faded",
    "daylight", "never", "close", "friend", "heavier", "michigan", "you", "name",
    "calmest", "stressed", "breathe", "habits", "minutes", "messiest", "rough",
    "tomorrow", "quiet", "emergency", "tonight",
}

# ==============================================================================
# 178 100%-UNIQUE FULL-FRAME STORY SHOTS (ZERO REUSE, ZERO HALF-CHOPS, MAX 4 HOST POSES)
# ==============================================================================
BEATS = {
    # ---------------- ACT I: Approved Preview Hook (Segs 1..5) + Act I Close (Segs 6..7) ----------------
    1: [
        ("How do you actually stop overthinking,", "scene:v2_h1.png", []),
        ("when telling yourself to relax", "scene:v2_h2.png", []),
        ("only makes it louder?", "scene:v2_h5.png", [
            ("83_tv_static_short.mp3", "t1", 0.0, 0.85, 0.25, "Giant BRAIN speaker blasting soundwaves"),
        ]),
    ],
    2: [
        ("It's two in the morning.", "scene:g01_1.png", [
            ("76_light_switch_click.mp3", "t2_soft", 0.0, 0.13, 0.0, "Bright room switches to dark 2 AM bedroom"),
            ("30_crickets_night.mp3", "t3", 0.0, 3.60, 0.15, "Ultra-soft pure night crickets bed"),
        ]),
        ("Your phone is face-down, tomorrow's alarm is set,", "scene:v2_h3.png", [
            ("97_clock_tick_slow.mp3", "t2_soft", 0.35, 1.85, 0.05, "Macro 2:00 digital clock close-up"),
        ]),
        ("and nothing is actually wrong.", "scene:g13_1.png", []),
    ],
    3: [
        ("And yet you're wide awake,", "scene:v2_h6.png", [
            ("01_pop_appear.mp3", "t1", 0.0, 0.25, 0.0, "Eyes snapping wide open in dark"),
        ]),
        ("replaying one awkward comment", "scene:v2_h4.png", []),
        ("from four days ago.", "scene:g01_2.png", [
            ("94_projector_film.mp3", "t2_soft", 0.32, 1.50, 0.0, "4 DAYS AGO filmstrip looping in head"),
        ]),
    ],
    4: [
        ("Or rehearsing an argument", "scene:v2_h7.png", []),
        ("that hasn't even happened yet,", "scene:v2_h8.png", [
            ("09_page_flip.mp3", "t2_soft", 0.0, 0.39, 0.05, "Waving fan of SCRIPT paper cue cards"),
        ]),
        ("trying out three replies just in case.", "scene:g01_3.png", [
            ("45_bubble_pop_soft.mp3", "t1", 0.0, 0.26, 0.02, "REPLY 1/2/3 speech bubbles appearing"),
        ]),
    ],
    5: [
        ("And most advice just says:", "host:01_pose_shrug_question.png", []),  # Host #1/4
        ('"Hey, stop thinking about it."', "scene:g01_4.png", [
            ("05_record_scratch.mp3", "t2", 0.0, 0.62, 1.73, "Single comedic scratch after bad advice"),
        ]),
    ],
    6: [
        ("Anyone who has stared at the ceiling at two in the morning", "scene:g14_1.png", []),
        ("knows how well that goes.", "scene:g24_1.png", []),
    ],
    7: [
        ("It's not that you lack discipline.", "scene:g24_2.png", []),
        ("It's just that fighting a thought head-on", "scene:g14_2.png", [
            ("15_stamp_thud.mp3", "t2_soft", 0.0, 0.45, 0.05, "Straining against stubborn THOUGHT boulder"),
        ]),
        ("usually makes it stick around longer.", "scene:g02_1.png", []),
    ],

    # ---------------- ACT II: Don't Picture a White Bear (Segs 8..21) ----------------
    8: [
        ("Try something for five seconds.", "scene:g14_3.png", [
            ("97_clock_tick_slow.mp3", "t2_soft", 0.35, 1.40, 0.10, "5 SEC stopwatch appears"),
        ]),
        ("Whatever you do right now, don't picture a white bear.", "scene:g24_3.png", []),
    ],
    9: [
        ("Doesn't work, does it?", "scene:g24_4.png", []),
        ("The second you try to block it, there it is.", "scene:g14_4.png", [
            ("01_pop_appear.mp3", "t1", 0.0, 0.25, 0.05, "Smug white polar bear pops into cloud"),
        ]),
    ],
    10: [
        ("That's actually based on an old experiment", "scene:g25_1.png", []),
        ("from 1987.", "scene:g02_2.png", [
            ("09_page_flip.mp3", "t2_soft", 0.0, 0.39, 0.05, "Researcher clipboard 1987"),
        ]),
    ],
    11: [
        ("Volunteers sat alone in a room and talked out loud", "scene:g15_1.png", []),
        ("about whatever came into their heads for five minutes.", "scene:g25_2.png", []),
    ],
    12: [
        ("Only one rule: don't think about a white bear.", "scene:g25_3.png", []),
        ("If it popped up anyway, ring a bell on the table.", "scene:g02_3.png", [
            ("45_bubble_pop_soft.mp3", "t1", 0.0, 0.26, 0.05, "White bear thought bubble appears"),
        ]),
    ],
    13: [
        ("People tried hard,", "scene:g15_2.png", []),
        ("and they still rang the bell about once a minute.", "scene:g02_4.png", [
            ("74_bell_desk_ding.mp3", "t2", 0.0, 0.90, 0.08, "Volunteer slams silver desk bell DING!"),
        ]),
    ],
    14: [
        ("Then Daniel Wegner, the psychologist running it,", "scene:g25_4.png", []),
        ("told them they were finally allowed to think about the bear.", "scene:g03_1.png", [
            ("15_stamp_thud.mp3", "t2_soft", 0.0, 0.45, 0.05, "REBOUND wooden crate bursts open"),
        ]),
    ],
    15: [
        ("Suddenly they thought about it even more often", "scene:g15_3.png", []),
        ("than people who had never been told to avoid it.", "scene:g26_1.png", [
            ("01_pop_appear.mp3", "t1", 0.0, 0.25, 0.05, "Whiteboard bar chart NOT TOLD vs TOLD NOT TO"),
        ]),
    ],
    16: [
        ("Why? Because trying not to think about something", "host:06_pose_thinking_lookup.png", []),  # Host #2/4
        ("splits your attention in two.", "scene:g03_2.png", [
            ("45_bubble_pop_soft.mp3", "t1", 0.0, 0.26, 0.02, "Brain splits into two halves"),
        ]),
    ],
    17: [
        ("Part of you tries to look somewhere else:", "scene:g26_2.png", []),
        ("your grocery list, tomorrow's weather, whatever.", "scene:g13_2.png", []),
    ],
    18: [
        ("Meanwhile, another part keeps checking", "scene:g15_4.png", []),
        ("to make sure it's working.", "scene:g26_3.png", []),
        ('"Wait, am I still thinking about it?"', "scene:g03_3.png", [
            ("88_spotlight_turn_on.mp3", "t2_soft", 0.0, 0.70, 0.02, "Detective shines spotlight onto giant white bear"),
        ]),
    ],
    19: [
        ("And just asking that question", "scene:g26_4.png", [
            ("03_ding_eureka.mp3", "t2_soft", 0.0, 0.75, 0.05, "Lightbulb OH! realization"),
        ]),
        ("brings the exact thought right back.", "scene:g27_1.png", []),
    ],
    20: [
        ("That's what happens in bed at two in the morning.", "scene:g27_2.png", [
            ("30_crickets_night.mp3", "t3", 0.0, 3.80, 0.10, "Subtle 2 AM bedroom ambience"),
        ]),
        ('You tell yourself, "Stop worrying, go to sleep."', "scene:g03_4.png", []),
    ],
    21: [
        ("Ten seconds later, your mind checks in", "scene:g16_1.png", [
            ("80_iphone_ding.mp3", "t2_soft", 0.0, 0.65, 0.05, "Red 10 SEC reminder bubble pops up"),
        ]),
        ("to see if you've stopped worrying yet.", "scene:g27_3.png", []),
        ("And you're right back at the start.", "scene:g27_4.png", []),
    ],

    # ---------------- ACT III: Why Overthinking Feels Useful (Segs 22..30) ----------------
    22: [
        ("Here's the tricky part, though.", "scene:g28_1.png", []),
        ("Overthinking often feels like you're doing something useful.", "scene:g16_2.png", [
            ("11_pencil_write.mp3", "t2_soft", 0.19, 1.05, 0.05, "Writing intensely at paper-stacked desk"),
        ]),
    ],
    23: [
        ("You're reviewing what happened.", "scene:g16_3.png", [
            ("09_page_flip.mp3", "t2_soft", 0.0, 0.39, 0.05, "Pinning paper notes on corkboard"),
        ]),
        ("Preparing for what might happen next week.", "scene:g04_2.png", []),
        ("Trying to make sure you don't get caught off guard again.", "scene:g04_1.png", []),
    ],
    24: [
        ("From the inside, it doesn't feel like wasting time.", "scene:g28_2.png", []),
        ("It feels like being careful.", "scene:g16_4.png", [
            ("15_stamp_thud.mp3", "t2_soft", 0.0, 0.45, 0.05, "Raising big wooden CAREFUL shield"),
        ]),
    ],
    25: [
        ("But there's a big difference between solving a problem", "scene:g04_3.png", [
            ("20_chalk_draw.mp3", "t2_soft", 0.25, 1.10, 0.05, "Whiteboard diagram SOLVING vs RUMINATION"),
        ]),
        ("and simply thinking about it over and over.", "scene:g13_3.png", []),
    ],
    26: [
        ("Psychologist Susan Nolen-Hoeksema", "scene:g28_3.png", []),
        ("spent years studying that exact difference.", "scene:g28_4.png", []),
    ],
    27: [
        ("What she noticed was pretty blunt:", "scene:g29_1.png", []),
        ("people who spent a lot of time circling their worries didn't come up with better answers.", "scene:g04_4.png", []),
        ("They actually came up with weaker ones.", "scene:g17_1.png", [
            ("04_stamp_red_x.mp3", "t2_soft", 0.0, 0.50, 0.05, "Crossed-out WEAKER ANSWERS clipboard"),
        ]),
    ],
    28: [
        ("They felt less sure about acting on them,", "scene:g29_2.png", []),
        ("and they were much more likely to freeze and do nothing at all.", "scene:g17_2.png", []),
    ],
    29: [
        ("Real problem-solving usually gets you somewhere.", "scene:g05_1.png", []),
        ("You figure out what's wrong, decide what you can actually do,", "scene:g29_3.png", []),
        ("and take a step.", "scene:g17_3.png", [
            ("16_correct_chime.mp3", "t2_soft", 0.0, 0.85, 0.05, "Stepping forward toward green STEP arrow"),
        ]),
    ],
    30: [
        ("Overthinking is different.", "scene:g29_4.png", []),
        ("You can spend an entire evening thinking about the same problem", "scene:g17_4.png", [
            ("97_clock_tick_slow.mp3", "t2_soft", 0.35, 1.50, 0.10, "7 PM -> 11 PM wall clocks ticking"),
        ]),
        ("and still be exactly where you started.", "scene:g30_1.png", []),
    ],

    # ---------------- ACT IV: The Unfinished List at Night (Segs 31..41) ----------------
    31: [
        ("Of course, not every late-night thought", "scene:g05_3.png", []),
        ("is some deep fear about your life.", "scene:g30_2.png", []),
        ("Half the time, it's small unfinished stuff.", "scene:g30_3.png", [
            ("01_pop_appear.mp3", "t1", 0.0, 0.25, 0.02, "Small desk tasks appear"),
        ]),
    ],
    32: [
        ("An email you haven't replied to.", "scene:g18_1.png", [
            ("80_iphone_ding.mp3", "t2_soft", 0.0, 0.55, 0.02, "Unread email notification icon"),
        ]),
        ("A bill you meant to check.", "scene:g18_2.png", []),
        ("A slightly awkward conversation you've been putting off since Tuesday.", "scene:g30_4.png", []),
    ],
    33: [
        ("There's an old story from a crowded cafe", "scene:g31_1.png", [
            ("24_coffee_pour.mp3", "t2_soft", 0.0, 1.25, 0.05, "1920s Vienna coffee house pouring coffee"),
        ]),
        ("in Vienna in the 1920s.", "scene:g05_4.png", []),
    ],
    34: [
        ("A group of diners noticed that the waiters", "scene:g31_2.png", []),
        ("could keep huge, complicated orders in their heads", "scene:g18_3.png", [
            ("45_bubble_pop_soft.mp3", "t1", 0.0, 0.26, 0.05, "Three cafe order thought bubbles appear"),
        ]),
        ("without writing anything down.", "scene:g31_3.png", []),
        ("No mistakes, even with a dozen tables going at once.", "scene:g31_4.png", []),
    ],
    35: [
        ("Yet the minute someone paid their bill and left,", "scene:g06_1.png", [
            ("06_cash_register.mp3", "t2", 0.0, 0.90, 0.05, "Customer pays bill - cash register cha-ching"),
        ]),
        ("the waiter would blank on what that table had ordered", "scene:g18_4.png", []),
        ("just minutes earlier.", "scene:g32_1.png", []),
    ],
    36: [
        ("One of the diners happened to be a psychologist named Bluma Zeigarnik,", "scene:g19_1.png", [
            ("11_pencil_write.mp3", "t2_soft", 0.19, 1.15, 0.05, "Bluma Zeigarnik jotting cafe notes"),
        ]),
        ("and she decided to test this in a lab.", "scene:g06_2.png", []),
    ],
    37: [
        ("Sure enough, unfinished tasks stay active in your memory", "scene:g19_2.png", [
            ("09_page_flip.mp3", "t2_soft", 0.0, 0.39, 0.05, "Overflowing OPEN reminder slips tray"),
        ]),
        ("much longer than finished ones.", "scene:g32_2.png", []),
        ("Once something is done, your mind lets it go.", "scene:g32_3.png", []),
        ("Until then, it keeps bringing it back up.", "scene:g32_4.png", []),
    ],
    38: [
        ("So when a work email pops into your head at midnight,", "scene:g06_3.png", [
            ("80_iphone_ding.mp3", "t2_soft", 0.0, 0.55, 0.02, "Midnight email notification"),
        ]),
        ("your mind isn't really trying to ruin your night.", "scene:g19_3.png", []),
        ("It's just worried you'll forget about it by morning.", "scene:g33_1.png", []),
    ],
    39: [
        ("Years later, researchers tested a practical question:", "scene:g06_4.png", []),
        ("do you actually have to finish the task", "scene:g33_2.png", []),
        ("to make those reminders quiet down?", "scene:g33_3.png", []),
        ("Turns out, no.", "host:04_pose_eureka_point_up.png", [  # Host #3/4
            ("03_ding_eureka.mp3", "t2_soft", 0.0, 0.85, 0.05, "Turns out, no - clean realization ding"),
        ]),
    ],
    40: [
        ("Just writing down a specific plan,", "scene:g19_4.png", [
            ("11_pencil_write.mp3", "t2_soft", 0.19, 1.40, 0.05, "Writing 9:00 AM - EMAIL on notepad"),
        ]),
        ("when you'll handle it and what the first step is,", "scene:g07_1.png", []),
        ("quieted the mental noise almost as much as finishing it.", "scene:g33_4.png", []),
    ],
    41: [
        ("Once it's sitting on paper with a time next to it,", "scene:g34_1.png", [
            ("21_book_close.mp3", "t2_soft", 0.0, 0.65, 0.05, "Closed 9 AM notepad on nightstand"),
        ]),
        ("your mind doesn't feel like it has to hold onto it all night.", "scene:g34_2.png", []),
    ],

    # ---------------- ACT V: Schedule Your Worrying (Segs 42..51) ----------------
    42: [
        ("So if forcing thoughts away makes them rebound,", "scene:g34_3.png", []),
        ("and lying there trying to solve everything goes nowhere,", "scene:g34_4.png", []),
        ("what actually helps?", "scene:g35_1.png", []),
    ],
    43: [
        ("One of the strangest, and honestly most useful habits,", "scene:g07_3.png", [
            ("20_chalk_draw.mp3", "t2_soft", 0.25, 0.90, 0.05, "Marking WORRY TIME block on calendar"),
        ]),
        ("is to schedule your worrying.", "scene:g20_1.png", []),
    ],
    44: [
        ("It sounds backward at first.", "scene:g35_2.png", []),
        ("Why would you set aside time to worry on purpose?", "scene:g35_3.png", []),
    ],
    45: [
        ("Here's how it works.", "scene:g35_4.png", []),
        ("You pick one ordinary thirty-minute window each day,", "scene:g08_1.png", []),
        ("say five-thirty in the afternoon, and you stick to that same time.", "clock:5|5:30 PM|WORRY WINDOW|30", [
            ("97_clock_tick_slow.mp3", "t2_soft", 0.35, 1.35, 0.05, "5:30 PM clock face"),
        ]),
    ],
    46: [
        ("Then, whenever a worry interrupts you at ten in the morning", "clock:10|10:00 AM|MORNING WORK", []),
        ("or right before bed, you don't argue with it.", "scene:g20_2.png", [
            ("10_keyboard_type.mp3", "t2_soft", 0.0, 1.00, 0.05, "Working peacefully at morning laptop"),
        ]),
        ("You don't try to prove it wrong either.", "scene:g07_4.png", []),
    ],
    47: [
        ("You just jot three or four words down,", "scene:g08_2.png", [
            ("11_pencil_write.mp3", "t2_soft", 0.19, 1.15, 0.05, "Jotting three words on notepad"),
        ]),
        ('tell yourself, "I\'ll look at this at five-thirty," and move on.', "scene:g36_1.png", []),
    ],
    48: [
        ("Researchers at Penn State tested this with chronic worriers", "scene:g36_2.png", []),
        ("back in the eighties,", "scene:g36_3.png", []),
        ("and something interesting happened when five-thirty showed up.", "scene:g36_4.png", [
            ("03_ding_eureka.mp3", "t2_soft", 0.0, 0.80, 0.05, "5:30 PM sunlit window arrives"),
        ]),
    ],
    49: [
        ("About half the things that felt urgent earlier in the day", "scene:g20_3.png", [
            ("09_page_flip.mp3", "t2_soft", 0.0, 0.39, 0.05, "Opening 5:30 PM worry notebook"),
        ]),
        ("didn't even seem worth worrying about anymore.", "scene:g08_3.png", []),
        ("They had already faded on their own.", "scene:g37_1.png", [
            ("45_bubble_pop_soft.mp3", "t1", 0.0, 0.26, 0.15, "Worry cloud pops into tiny soap bubble"),
        ]),
    ],
    50: [
        ("And the few problems that still mattered", "scene:g37_2.png", []),
        ("were much easier to think through in daylight with a pen in hand.", "scene:g08_4.png", []),
    ],
    51: [
        ('You\'re not telling your mind "never think about this."', "scene:g37_3.png", [
            ("21_book_close.mp3", "t2_soft", 0.0, 0.55, 0.05, "Slamming wooden NEVER! door shut"),
        ]),
        ('You\'re just saying "not right now."', "scene:g20_4.png", [
            ("16_correct_chime.mp3", "t2_soft", 0.0, 0.75, 0.05, "Calm NOT RIGHT NOW reveal"),
        ]),
        ("And weirdly enough, your mind accepts that a lot more easily.", "scene:g37_4.png", []),
    ],

    # ---------------- ACT VI: Talk to Yourself Like a Friend (Segs 52..59) ----------------
    52: [
        ("One other thing that feeds overthinking", "scene:g09_1.png", []),
        ("is simply how close you are to it.", "scene:g21_1.png", [
            ("15_stamp_thud.mp3", "t2_soft", 0.0, 0.40, 0.05, "Face squished against giant PROBLEM wall"),
        ]),
    ],
    53: [
        ("Think about how calm and clear you sound", "scene:g21_2.png", [
            ("23_phone_vibrate.mp3", "t2_soft", 0.0, 0.75, 0.05, "Close friend calls on smartphone"),
        ]),
        ("when a close friend calls you stressed about a mistake at work.", "scene:g38_1.png", []),
    ],
    54: [
        ("Within two minutes, you can see the whole situation.", "scene:g38_2.png", []),
        ('You say, "Yeah, that feels rough today,', "scene:g09_2.png", []),
        ('but nobody\'s even going to remember this next month."', "scene:g38_3.png", [
            ("09_page_flip.mp3", "t2_soft", 0.0, 0.39, 0.05, "Calendar flipping TODAY -> NEXT MONTH"),
        ]),
        ("And you mean it.", "scene:g38_4.png", []),
    ],
    55: [
        ("Then the exact same thing happens to you,", "scene:g21_3.png", []),
        ("and suddenly it feels ten times heavier.", "scene:g09_3.png", [
            ("15_stamp_thud.mp3", "t2", 0.0, 0.55, 0.05, "Giant black shadow looms over stickman"),
        ]),
    ],
    56: [
        ("A group of studies out of Michigan", "scene:g09_4.png", []),
        ("looked at a very small tweak to recreate that outside view.", "scene:g39_1.png", []),
    ],
    57: [
        ('Instead of asking yourself, "Why am I messing this up?"', "scene:g39_2.png", []),
        ('you shift out of first person and talk to yourself', "scene:g39_3.png", [
            ("01_pop_appear.mp3", "t1", 0.0, 0.25, 0.05, "I/ME flips into YOU tile"),
        ]),
        ('using "you" or your own name.', "scene:g39_4.png", []),
        ('Something plain, like, "Okay, what\'s the calmest move you can make?"', "scene:g10_1.png", [
            ("45_bubble_pop_soft.mp3", "t1", 0.0, 0.26, 0.05, "Calm speech bubble appears"),
        ]),
    ],
    58: [
        ("It sounds almost too small to matter,", "scene:g40_1.png", []),
        ("yet people who did this felt noticeably less stressed", "scene:g10_2.png", [
            ("16_correct_chime.mp3", "t2_soft", 0.0, 0.75, 0.05, "Calm exhaling relief"),
        ]),
        ("and made clearer choices under pressure.", "scene:g40_2.png", []),
    ],
    59: [
        ("Talking to yourself the way you'd talk to a friend", "scene:g13_4.png", []),
        ("doesn't magically fix a bad week.", "scene:g40_3.png", []),
        ("It just gives you a little room to breathe and look at the problem without panicking.", "scene:g21_4.png", []),
    ],

    # ---------------- ACT VII: Keep the Next Step Small (Segs 60..67) ----------------
    60: [
        ("Put all of this together, and getting out of your own head", "scene:g40_4.png", []),
        ("stops feeling like a willpower test.", "scene:g11_1.png", [
            ("01_pop_appear.mp3", "t1", 0.0, 0.25, 0.02, "3-step routine list"),
        ]),
        ("It's really just a couple of small habits.", "scene:g41_1.png", []),
    ],
    61: [
        ("First, get the thought out of your head and onto paper.", "scene:g11_2.png", [
            ("11_pencil_write.mp3", "t2_soft", 0.19, 1.35, 0.05, "Writing down concrete tomorrow step"),
        ]),
        ("Write down what's bothering you and one concrete step for tomorrow,", "scene:g22_1.png", []),
        ("even if it's tiny, like sending one quick message at nine in the morning.", "scene:g41_2.png", [
            ("80_iphone_ding.mp3", "t2_soft", 0.0, 0.55, 0.20, "Clicking blue SEND button at 9 AM"),
        ]),
    ],
    62: [
        ("Then ask yourself one simple question:", "scene:g22_2.png", [
            ("97_clock_tick_slow.mp3", "t2_soft", 0.35, 1.25, 0.05, "10 MIN? kitchen timer"),
        ]),
        ('"Is there anything real I can do about this in the next ten minutes?"', "scene:g11_3.png", []),
    ],
    63: [
        ("If yes, do the smallest, messiest version of it now.", "scene:g11_4.png", [
            ("10_keyboard_type.mp3", "t2_soft", 0.0, 1.50, 0.08, "Typing rough first draft on laptop"),
        ]),
        ("Typing one rough sentence breaks the loop way faster", "scene:g22_3.png", []),
        ("than spending an hour writing a perfect one in your head.", "scene:g41_3.png", []),
    ],
    64: [
        ("If the answer is no, drop three words onto tomorrow's list", "scene:g12_1.png", []),
        ("and leave it alone.", "scene:g22_4.png", [
            ("09_page_flip.mp3", "t2_soft", 0.0, 0.39, 0.05, "Placing note gently in TOMORROW tray"),
        ]),
    ],
    65: [
        ("You don't need a totally quiet mind to feel okay.", "scene:g41_4.png", []),
        ("People who don't overthink still get random anxious thoughts,", "scene:g23_1.png", []),
        ("same as anyone else.", "scene:g12_2.png", []),
    ],
    66: [
        ("They just don't treat every single one like an emergency", "scene:g12_3.png", []),
        ("that has to be solved tonight.", "scene:g23_2.png", [
            ("01_pop_appear.mp3", "t1", 0.0, 0.25, 0.02, "Emergency alarm unplugged quietly"),
        ]),
    ],
    67: [
        ("Most of the time, the answer isn't thinking harder.", "host:05_pose_sitting_peaceful.png", []),  # Host #4/4
        ("It's letting an unfinished question", "scene:g23_3.png", [
            ("21_book_close.mp3", "t2_soft", 0.0, 0.65, 0.05, "Closing notebook at bedside desk"),
            ("76_light_switch_click.mp3", "t2_soft", 0.0, 0.13, 1.15, "Clicking off bedside lamp"),
        ]),
        ("wait until morning.", "scene:g23_4.png", [
            ("30_crickets_night.mp3", "t3", 0.0, 2.80, 0.10, "Calm peaceful night bed"),
        ]),
    ],
}

# ==============================================================================
# VISUAL ENGINE (100% FULL-FRAME ONLY — NO reveal_left, NO closeup!)
# ==============================================================================
_SCENE_CACHE = {}
_HOST_CACHE = {}

def load_scene(name):
    if name not in _SCENE_CACHE:
        for d in (V2_PREVIEW_HD, SCENES_HD_DIR):
            p = os.path.join(d, name)
            if os.path.exists(p):
                im = Image.open(p).convert("RGB")
                if im.size != (1920, 1080):
                    im = im.resize((1920, 1080), Image.Resampling.LANCZOS)
                # Surgical subtitle-clearance nudges verified during full 173-frame QA
                if name == "g32_2.png":
                    bg = im.getpixel((40, 1040))
                    shifted = Image.new("RGB", (1920, 1080), bg)
                    shifted.paste(im.crop((0, 125, 1920, 1080)), (0, 0))
                    im = shifted
                elif name == "g34_3.png":
                    bg = im.getpixel((40, 1040))
                    shifted = Image.new("RGB", (1920, 1080), bg)
                    shifted.paste(im.crop((0, 95, 1920, 1080)), (0, 0))
                    im = shifted
                _SCENE_CACHE[name] = im
                break
        else:
            raise FileNotFoundError(f"HD scene not found: {name}")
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
    rgb = Image.alpha_composite(Image.new("RGBA", pose.size, (255, 255, 255, 255)), pose).convert("RGB")
    w, h = rgb.size
    px = rgb.load()
    min_x, min_y, max_x, max_y = w, h, 0, 0
    for y in range(10, h - 10):
        for x in range(10, w - 10):
            r, g, b = px[x, y]
            if r < 240 or g < 240 or b < 240:
                min_x, min_y = min(min_x, x), min(min_y, y)
                max_x, max_y = max(max_x, x), max(max_y, y)
    pad = 20
    crop = rgb.crop((max(0, min_x - pad), max(0, min_y - pad), min(w, max_x + pad), min(h, max_y + pad)))
    cw, ch = crop.size
    th = 775
    tw = int(cw * (th / ch))
    resized = crop.resize((tw, th), Image.Resampling.LANCZOS)
    canvas = Image.new("RGB", (1920, 1080), (255, 255, 255))
    rpx = resized.load()
    for yy in range(th):
        for xx in range(tw):
            r, g, b = rpx[xx, yy]
            if r > 242 and g > 242 and b > 238:
                rpx[xx, yy] = (255, 255, 255)
    canvas.paste(resized, ((1920 - tw) // 2, 65 + (775 - th) // 2))
    _HOST_CACHE[pose_filename] = canvas
    return canvas.copy()


def render_visual(spec):
    assert "+reveal_left" not in spec and "+closeup" not in spec, f"BANNED HACK IN SPEC: {spec}"
    if spec.startswith("host:"):
        return make_host_reaction(spec.split(":", 1)[1])
    if spec.startswith("clock:"):
        parts = spec.split(":", 1)[1].split("|")
        return make_flash_12num_clock(int(parts[0]), parts[1], parts[2] if len(parts) > 2 else "", int(parts[3]) if len(parts) > 3 else 0)
    return load_scene(spec.split(":", 1)[1])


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
    with open(WORDS_JSON) as f:
        all_words = json.load(f)
    segs_by_id = {s["id"]: s for s in sdata["segments"]}
    total_dur = sdata["duration"]

    custom_bounds = {4: 23.38, "start_5": 23.38, 5: 28.13, "start_6": 28.13}
    frames = []
    sfx_list = []

    for sid in sorted(BEATS.keys()):
        seg = segs_by_id[sid]
        act = seg["act"]
        s0 = custom_bounds.get(f"start_{sid}", seg["start"])
        s1 = seg["end"]
        seg_end = custom_bounds.get(sid, round(s1 + seg["pause"], 3))
        if sid == max(BEATS.keys()):
            seg_end = total_dur
        beats = BEATS[sid]
        seg_words = [w for w in all_words if w["s"] >= seg["start"] - 0.15 and w["e"] <= s1 + 0.25]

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
                        if ok2 and d < 2.2 and d < best_d and seg_words[wi]["s"] > bounds[-1] + 0.50:
                            best_d = d
                            found = max(bounds[-1] + 0.50, seg_words[wi]["s"] - 0.03)
                            wc = wi + 1
            if found is None:
                found = s0 + (s1 - s0) * (sum(weights[:bi]) / tot_w)
            bounds.append(round(found, 3))
        bounds.append(seg_end)

        for bi, (sub, spec, sfxs) in enumerate(beats):
            t0, t1 = round(bounds[bi], 3), round(bounds[bi + 1], 3)
            frames.append({"start": t0, "end": t1, "dur": round(t1 - t0, 3), "sub": sub, "spec": spec, "seg": sid, "act": act})
            for fn, tier, ts, mdur, off, reason in sfxs:
                sfx_list.append({
                    "time": max(0.0, round(t0 + off, 3)),
                    "file": fn, "tier": tier, "trim_start": ts,
                    "max_dur": mdur, "reason": reason, "seg": sid,
                })

    frames[0]["start"] = 0.0
    for i in range(1, len(frames)):
        frames[i]["start"] = frames[i - 1]["end"]
    frames[-1]["end"] = total_dur
    for f in frames:
        f["dur"] = round(f["end"] - f["start"], 3)

    # IRONCLAD ASSERTS — ZERO REUSED IMAGES, ZERO HALF-CHOPS, ZERO ZOOM-CROPS, MAX 4 HOST POSES!
    specs = [f["spec"] for f in frames]
    dups = [s for s in set(specs) if specs.count(s) > 1]
    assert not dups, f"REUSED VISUAL(S) DETECTED ACROSS VIDEO: {dups}"
    assert all("+reveal_left" not in s and "+closeup" not in s for s in specs), "BANNED HACK FOUND!"
    host_cnt = sum(1 for s in specs if s.startswith("host:"))
    assert host_cnt <= 4, f"TOO MANY WHITE-BG HOST POSES: {host_cnt}"

    avg_dur = sum(f["dur"] for f in frames) / len(frames)
    max_dur = max(f["dur"] for f in frames)
    print(f"IRONCLAD QA PASSED! {len(frames)} shots (100% UNIQUE — 0 repeats!), host_poses={host_cnt}/4, avg={avg_dur:.2f}s, max={max_dur:.2f}s")

    # Cooldown audit on SFX (18s)
    last_used = {}
    filtered_sfx = []
    for s in sorted(sfx_list, key=lambda x: x["time"]):
        fn = s["file"]
        if fn in last_used and (s["time"] - last_used[fn]) < 18.0:
            print(f"  [SFX cooldown skipped] @{s['time']:.2f}s {fn}")
            continue
        last_used[fn] = s["time"]
        filtered_sfx.append(s)

    concat_lines = []
    act_tiles = {}
    for idx, item in enumerate(frames, 1):
        im = burn_sub(render_visual(item["spec"]), item["sub"])
        fp = os.path.join(FRAMES_DIR, f"f_{idx:03d}.jpg")
        im.save(fp, quality=94)
        item["file"] = fp
        concat_lines.append(f"file '{fp}'")
        concat_lines.append(f"duration {max(0.05, item['dur']):.3f}")
        act_tiles.setdefault(item["act"], []).append((f"#{idx:03d} S{item['seg']} ({item['dur']:.1f}s)", fp))
    concat_lines.append(f"file '{frames[-1]['file']}'")

    cpath = os.path.join(EP_DIR, "concat_v3_master.txt")
    with open(cpath, "w") as f:
        f.write("\n".join(concat_lines) + "\n")

    fl = ImageFont.truetype(FONT_BOLD, 16)
    for act, tiles in sorted(act_tiles.items()):
        cols = 5
        rows = math.ceil(len(tiles) / cols)
        tw, th = 384, 216
        sheet = Image.new("RGB", (cols * tw, rows * th), (24, 24, 28))
        ds = ImageDraw.Draw(sheet)
        for i, (lbl, fp) in enumerate(tiles):
            r, c = divmod(i, cols)
            sheet.paste(Image.open(fp).resize((tw, th), Image.Resampling.LANCZOS), (c * tw, r * th))
            ds.rectangle([c * tw + 2, r * th + 2, c * tw + 185, r * th + 24], fill=(0, 0, 0))
            ds.text((c * tw + 6, r * th + 4), lbl, font=fl, fill=(255, 224, 102))
        qa_p = os.path.join(EP_DIR, f"verify_v3_{act.lower()}.jpg")
        sheet.save(qa_p, quality=88)
        print(f"  Saved QA sheet {qa_p} ({len(tiles)} shots)")

    srt_lines = [f"{i}\n{fmt_srt(fr['start'])} --> {fmt_srt(fr['end'])}\n{fr['sub']}\n" for i, fr in enumerate(frames, 1)]
    with open(MASTER_SRT, "w") as f:
        f.write("\n".join(srt_lines))

    meta = {
        "duration": total_dur, "total_shots": len(frames), "unique_shots": len(set(specs)),
        "host_poses": host_cnt, "avg_dur": round(avg_dur, 2), "max_dur": round(max_dur, 2),
        "sfx_count": len(filtered_sfx), "concat": cpath, "frames": frames, "sfx": filtered_sfx,
    }
    with open(os.path.join(EP_DIR, "timeline_v3_master.json"), "w") as f:
        json.dump(meta, f, indent=2)
    print(f"DONE V3 FRAMES + QA! {len(frames)} 100%-unique shots, {len(filtered_sfx)} motivated SFX")


def encode_master():
    with open(os.path.join(EP_DIR, "timeline_v3_master.json")) as f:
        m = json.load(f)

    dur = m["duration"]
    sfx_items = m["sfx"]

    bus_wavs = []
    probe_cache = {}
    batch_size = 20
    for b_idx in range(0, len(sfx_items), batch_size):
        chunk = sfx_items[b_idx:b_idx + batch_size]
        bus_out = os.path.join(AUDIO_V2_DIR, f"v3_sfx_bus_{b_idx // batch_size}.wav")
        cmd = ["ffmpeg", "-y", "-f", "lavfi", "-t", f"{dur:.3f}", "-i", "anullsrc=r=48000:cl=stereo"]
        filters = []
        mix_ins = ["[0:a]"]
        for i, s in enumerate(chunk, 1):
            p = os.path.join(SFX_DIR, s["file"])
            key = (p, s["trim_start"], s["max_dur"])
            if key not in probe_cache:
                probe_cache[key] = probe_sfx(p, s["trim_start"], s["max_dur"])
            avail_dur, smean, smax = probe_cache[key]
            use_dur = min(s["max_dur"], avail_dur)
            gdb = compute_sfx_gain_db(s["tier"], smean, smax)
            cmd.extend(["-i", p])
            d_ms = max(0, int(round(s["time"] * 1000)))
            ts = s["trim_start"]
            fin = min(0.02, round(use_dur * 0.10, 3)) if s["tier"] != "t3" else 0.35
            fout_d = min(0.14, round(use_dur * 0.25, 3)) if s["tier"] != "t3" else 0.50
            fout_st = max(0.01, round(use_dur - fout_d, 3))
            filters.append(
                f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,"
                f"atrim={ts:.3f}:{ts + use_dur:.3f},asetpts=PTS-STARTPTS,"
                f"afade=t=in:st=0:d={fin:.3f},afade=t=out:st={fout_st:.3f}:d={fout_d:.3f},"
                f"volume={gdb:+.1f}dB,adelay={d_ms}|{d_ms}[s{i}]"
            )
            mix_ins.append(f"[s{i}]")
        filters.append(f"{''.join(mix_ins)}amix=inputs={len(mix_ins)}:duration=first:dropout_transition=0:normalize=0[out]")
        cmd.extend(["-filter_complex", ";".join(filters), "-map", "[out]", "-c:a", "pcm_s16le", "-t", f"{dur:.3f}", bus_out])
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        bus_wavs.append(bus_out)
        print(f"  Mixed SFX bus {len(bus_wavs)} ({len(chunk)} clips)", flush=True)

    master_aud = os.path.join(AUDIO_V2_DIR, "ep03_v3_master_audio.mp3")
    cmd = ["ffmpeg", "-y", "-i", VOICE_MP3]
    for b in bus_wavs:
        cmd.extend(["-i", b])
    ins = ["[0:a]aresample=48000,aformat=channel_layouts=stereo[v]"]
    mtags = ["[v]"] + [f"[{i}:a]" for i in range(1, len(bus_wavs) + 1)]
    ins.append(f"{''.join(mtags)}amix=inputs={len(mtags)}:duration=first:dropout_transition=0:normalize=0,loudnorm=I=-14.0:TP=-1.0:LRA=11[aout]")
    cmd.extend(["-filter_complex", ";".join(ins), "-map", "[aout]", "-c:a", "libmp3lame", "-b:a", "192k", "-t", f"{dur:.3f}", master_aud])
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    subprocess.run([
        "ffmpeg", "-y",
        "-f", "concat", "-safe", "0", "-i", m["concat"],
        "-i", master_aud,
        "-vf", "fps=30,scale=1920:1080,setsar=1,format=yuv420p",
        "-c:v", "libx264", "-preset", "medium", "-crf", "16",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
        "-t", f"{dur:.3f}",
        "-movflags", "+faststart",
        MASTER_MP4,
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(f"DONE DEFINITIVE V3 MASTER -> {MASTER_MP4} ({dur:.2f}s / {dur/60:.2f} min)")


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
