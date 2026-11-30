# Kairo Spark — Locked 2D Flash Stickman Visual, Subtitle, Verification & Publishing Rulebook (Permanent Standard)

## 1. Locked Mascot & 2D Flash Visual DNA ("Sticky-Note Exec")
When generating or rendering any visual asset, scene, pose, prop, or thumbnail for the **Kairo Spark** stickman explainer channel, you MUST strictly follow the locked **2D Adobe Flash / Adobe Animate (Non-AI)** visual standard:

- **Locked Reference Files & Self-Contained Paths in Repo:**
  - Scene Benchmark (2x2 2D Flash Frames): `/Applications/code/science-knowledge/ytb-tools/public/kairo-stickman/flash-pack/reference_flash_scenes_locked.jpg`
  - Poses & Props Benchmark: `/Applications/code/science-knowledge/ytb-tools/public/kairo-stickman/flash-pack/reference_flash_poses_props_locked.jpg`
  - Extracted Transparent RGBA Sprites (12 core PNGs): `/Applications/code/science-knowledge/ytb-tools/public/kairo-stickman/flash-pack/`
  - PyCairo Vector Hand-Drawn Pack: `/Applications/code/science-knowledge/ytb-tools/public/kairo-stickman/handdrawn-pack/`
  - Subtitle Font: `/Applications/code/science-knowledge/ytb-tools/public/kairo-stickman/fonts/BeVietnamPro-Bold.ttf`
  - Locked Cloned Voice Reference: `/Applications/code/science-knowledge/ytb-tools/public/kairo-stickman/voice/ref_kairo_voice_12s.wav`
  - Single Self-Contained Python Venv (Chatterbox TTS + Real-ESRGAN MPS + Whisper + Pillow): `/Applications/code/science-knowledge/ytb-tools/.venv-chatterbox/bin/python`

- **STRICT ANTI-AI VISUAL RULES (NEVER VIOLATE):**
  1. **NO warm sepia / yellow / vintage cream AI filter:** Heads and whiteboard cards MUST be pure crisp `#FFFFFF` white. Room walls, floors, and skies use flat 2D Flash bucket-fill colors (`#F6E2C6` beige wall, `#C49E72` wood floor planks, `#FDD5B1` peach sky, `#C29A6C` desert ground).
  2. **NO boxy white-shirt torso block:** Every stickman's torso MUST be a **SINGLE black ink stick line (`|`)** with single-line black stick arms and single-line black stick legs (`8–10px` uniform black marker stroke at 1080p), identical in construction to *Ink Explainer*.
  3. **ONLY two signature accessories on the pure stick figure (`Sticky-Note Exec`):**
     - A flat red necktie (`#E4442E`) hanging directly from the neck over the single black stick spine.
     - A small yellow sticky note (`#FFE600`) with a black ink symbol (`?`, `!`, `?!`, `zzz`, `X`) stuck on the forehead of the pure white round circle head.
  4. **NO 3D gradients, NO comic cross-hatching, NO photorealistic shading, NO internal character nickname labels (never write `"STICKY NOTE EXEC"` as text inside a scene).**
  5. **STRICT ZERO-HUD / ZERO-PIL-SLOP RULE:**
     - **NEVER** draw top-left Chapter HUD bars (`ACT I - ...`) or top-right Progress timers (`00:19`).
     - **NEVER** paste programmatic PIL rectangular text boxes (`make_stamp_card`, `make_split_card`), programmatic top-pill UI badges (`+badge:`), programmatic PIL comic speech bubbles (`+bubble`, `+bubble_right`), or programmatic PIL red `✕` / green `✓` stamps on top of artwork. All speech bubbles, signs, checkmarks, red X marks, and in-scene callouts MUST be drawn natively inside the 2D Adobe Flash artwork itself!
     - **ALWAYS** render sharp HD artwork (`1376×768` single full-bleed frames or `Real-ESRGAN x4v3` `dn=0.5` neural 4× upscaled → Lanczos `1920×1080`) saved as **`.jpg` (`quality=95, subsampling=0` 4:4:4 chroma)** — visually indistinguishable from PNG (zero black-ink chroma bleed) while **~8× smaller** (~35 MB vs 283 MB/episode).
     - **ALWAYS** burn in **`pow_studio` `cinema_boxless` subtitles** at `y = 918` (crisp white text + `5px` dark stroke + localized Gaussian optical shadow + warm gold `#FFDE76` keyword emphasis, with ZERO rectangular background box) AND export a companion `.srt` file.

---

## 2. The 18 Visual Storytelling, Pacing, Meme, Quality Gate & Publishing Rules

### Rule 0: MANDATORY 20-Second Preview & User Approval Gate (ZERO EXCEPTIONS)
- **NEVER** generate full 8–9 minute voiceover or render a full episode before building a **~20–24 second Opening Hook Preview** (`1920×1080`, Real-ESRGAN 4× HD, full multi-tier SFX, Vlipsy meme cut-in if applicable, `cinema_boxless` subtitles) and getting explicit user approval — unless the user explicitly commands to skip straight to full production.

### Rule 1: Logical Clause-Level Pacing & STRICT 100% UNIQUE FULL-FRAME ARTWORK (ZERO REPEATS, ZERO HALF-CROPS!)
- **NEVER** keep a single static frame on screen for `5–10 seconds`, **NEVER** fake motion by zooming/panning around one image, and **STRICTLY NEVER** reuse the same painted panel twice in the same episode (`assert len(specs) == len(set(specs))` across the ENTIRE video — generate enough bespoke 2×2 grids instead of recycling!).
- **PERMANENTLY BANNED HACKS:**
  - **ZERO `+reveal_left` half-frame masking:** NEVER chop an illustration in half with a solid rectangle (it slices heads, desks, and backgrounds awkwardly). Every frame MUST be a 100% complete, full-bleed 16:9 drawn illustration!
  - **ZERO lazy `+closeup` zoom-recycling:** Do NOT zoom into an already-shown panel just to fake a second shot — draw a brand-new bespoke angle or moment instead!
  - **ZERO white-BG Host-pose spam:** Pure `#FFFFFF` Host Reaction poses (`host:01..06`) are strictly capped at **MAX `4–5` appearances across an entire 8-minute video**, ONLY on deliberate deadpan setup lines (*"And most advice just says:"*, *"Doesn't work, does it?"*). NEVER insert Host poses as random filler to break up long lines!
- **Target Runtime & Visual Density (`6 – 7 min` / `950 – 1,050 words` → `1.6s – 2.5s` avg per thought, HARD MAX `<= 2.85s` per static frame, `~140–170` unique full-frame panels = `35–42` bespoke 2×2 grids):**
  - Cut ONLY on coherent visual thoughts/clauses (never chop `"an old / experiment from 1987"` into pointless 0.4s flashes, AND never let a single frame sit frozen for `3.5s–4.5s+`!). Every cut MUST directly illustrate the exact words being spoken right then.
  - Keeping episodes at **`6–7 minutes`** guarantees high retention, fast local voiceover, and zero image-quota exhaustion mid-episode!
- **MANDATORY CHATTERBOX SILENCE CALIBRATION (COMFORTABLE HUMAN BREATHING, ZERO 1-SECOND DEAD AIR!):**
  - Chatterbox TTS naturally appends `0.55s–0.70s` of hidden trailing silence to every generated chunk. Always apply `trim_chunk_edges()` and `compress_long_silences(trigger_sec=0.38, target_sec=0.26)` (in `/Applications/code/science-knowledge/ytb-tools/scripts/kairo_chatterbox_tts.py`) so pauses are clean and NEVER sluggish 1.0s dead air, while still letting every sentence breathe naturally:
    - Leading silence at `t=0.00s` is `<= 0.03s`
    - Opening hook pause right after `0:00` hook question: **`0.42s – 0.48s`**
    - Normal inter-sentence pauses: **`0.32s – 0.42s`** (gives +0.15s–0.22s extra breathing room vs rushed `<0.18s` cuts!)
    - Major Act-transition pauses: **`0.40s – 0.46s`**
    - Trailing silence at the end is `<= 0.22s`

### Rule 1B: Opening Hook Lock (`0.00s – 3.5s`) — Mute/No-Subtitle Visual Clarity + Calm Emphasized Delivery
- **EVERY VIDEO & PREVIEW MUST OPEN AT `0:00` WITH THE THUMBNAIL QUESTION HOOK:**
  - **Audio (`0.00s – ~2.8s`):** The **VERY FIRST SPOKEN SENTENCE** MUST directly ask or echo the exact question / promise printed on the Thumbnail (e.g., *"Does eating at night, really cause weight gain?"*), delivered **~8–10% slower than normal narration with calm, warm emphasis (ZERO vocal tension/shouting)**, followed by a **`0.42s – 0.48s`** breath pause so the premise sinks in cleanly.
  - **Visual (`0.00s – ~3.0s`) — MUTE / NO-SUBTITLE INSTANT TOPIC TEST:** Pair the `0:00` hook question with a bespoke 2-shot animated opening sequence (NEVER a static JPEG copy of the thumbnail!) engineered so that **a viewer watching on MUTE with ZERO subtitles immediately understands BOTH halves of the episode's exact topic from the opening visuals alone** (e.g., Shot 1 clearly shows `"11:45 PM"` eating midnight pizza/noodles by the fridge → Shot 2 clearly shows stepping onto a red bathroom scale spiking `+5 LBS?!` with a bold `"NIGHT SNACK = WEIGHT GAIN?!"` visual cue).

### Rule 2: Authentic Multi-State Micro-Acting on the Same Background (`State A → State B → State C`)
- When a sentence splits into 2–3 clauses on the same setting, create genuine visual state changes (`State A → State B`) using **100% full-bleed newly drawn panels** (NEVER `+reveal_left` masking!):
  1. **Pose / Action Toggle (`State A → State B`):** Generate consecutive full-frame states in the 2x2 grid where the room stays identical and the character changes pose/expression (e.g., sipping coffee → putting mug down nervously → clutching chest; casually lifting phone → POV phone screen lighting up green).
  2. **Progressive Visual Build (Full-Frame Sequence):** For multi-step explanations or comparisons, draw Panel A showing step 1 cleanly full-frame and Panel B showing step 2 cleanly full-frame — NEVER chop a single panel in half with a solid rectangle!
  3. **Hand-Drawn In-World Speech Bubbles & Signs (NO PIL Slop):** Draw speech bubbles, signs, arrows, red `✕` marks, and green `✓` checkmarks natively inside the 2D Adobe Flash artwork itself — NEVER stamp programmatic PIL boxes or bubbles on top.

### Rule 3: Multi-Camera Cinematic Coverage Within One Story Event (`Wide → Tight Bespoke Close-Up`)
- Cover story events with distinct camera framings across consecutive **bespoke newly drawn** panels (NEVER lazy `+closeup` zoom-recycling of an already-used panel!):
  - **Wide Establishing Shot** → **Medium Character Interaction** → **Bespoke Macro Prop Close-Up** (e.g., macro QR pixel grid, mechanical stopwatch `0.5 SEC!`, hand placing a Go stone on a wooden board, 12-number wall clock).

### Rule 4: Synchronized Negative List Cuts (`1 Listed Item = 1 Visual Cut`)
- Whenever the script lists 3+ items (*"with no tractors, no electricity, and no labor laws"* or *"more clothes, more variety of food, more transportation"*), **cut to a new drawn illustration on every single listed item (`1.0s – 1.5s` each)**.

### Rule 5: The 1-Second White-Background Host Reaction Intercut
- At rhetorical turning points (*"and yet,"*, *"There is just one problem with it."*, *"Wait, stop right there."*, *"There was just one catch."*, *"Read that again."*), cut for **`0.8s – 1.6s`** to a **100% pure `#FFFFFF` white background with ONLY the host stickman (`Sticky-Note Exec`)** scaled to ~75% frame height (`y = 65..840`) doing a deadpan reaction pose — **with ZERO text on screen**.

### Rule 6: Visual Metaphor Illustrations (`Literal Object → Drawn Metaphor`)
- When the narrator uses a metaphor (*"human bodies that behaved like gears"*, *"forced into a 6-day cage"*, *"work expands like gas to fill 40 hours"*), draw the literal visual metaphor with stickman characters (workers walking inside giant interlocking steel gears; workers trapped inside a `"72 HRS"` iron birdcage; a `"5H WORK"` pink balloon inflating to fill a `"40H"` glass box).

### Rule 7: Drawn Split Comparisons (`A | B`) — Always With Characters & Props
- Every `A | B` comparison MUST feature **drawn stickman characters and props on both sides** (e.g., happy peasant on a balance scale with a green `"150"` weight vs crushed office worker under a `"260"` iron weight; `$0` wooden handloom vs brick furnace burning dollar bills; peasant resting under a tree `✕` vs Sticky-Note Exec pushing a shopping cart `✓`).

### Rule 8: Visualized Numbers, Dates & Equations (NEVER Plain Text Boxes)
- Whenever the script announces a key date, study, vote, or math paradox (`24 HOURS / DAY`, `1991 • HARVARD`, `1967 • E. P. THOMPSON`, `FATAL MATH PROBLEM`, `53 TO 30`), **draw a 2D Flash scene where characters interact with the number/object**:
  - `24 HOURS / 7 DAYS` → Planet Earth rotating between a `24H` Sun and `7D` Moon.
  - `1991 • HARVARD` → Red brick `"HARVARD 1991"` building with economist holding a green `"150"` chart.
  - `FATAL MATH PROBLEM` → Automaker pointing at a green chalkboard equation `[Car Icon] + [Crossed-Out Clock] = $0` and an `"UNSOLD"` Model T parking lot.
  - `53 TO 30` → U.S. Senate chamber scoreboard showing green `"YES 53"` vs red `"NO 30"` above cheering senators.

### Rule 9: Geographic Map Traces & Multi-Step Cycle Diagrams
- For geographic spread (*"Across England, France, and early America"*), show a flat 2D vector map with highlighted red regions and dotted arrows (`- - - ->`).
- For multi-step loops (*"One day for rest on Sunday, one day to spend on Saturday, five days to earn it back"*), show a 3-panel visual comic strip (`1. SUN` church → `2. SAT` shopping cart → `3. MON-FRI` office desk) revealed column-by-column.

### Rule 10: Era Costumes & Props
- Keep stickman anatomy consistent (`|`) across all historical eras while differentiating roles via clean 2D props/hats (gold crown for feudal lord, straw hat / pitchfork for peasant, tall black top hat for 1800s factory boss, bowler hat + binoculars for Ford spy, glasses + pointer stick for 1955 professor).

### Rule 11: Instant-Readability Standard for Clocks (`12 Numbers Mandatory`, `< 0.5s` Glance Test)
- **NEVER** draw an analog clock with only 4 numbers (`12, 3, 6, 9`).
- Every clock frame MUST display **all 12 numbers (`1` through `12`) + 12 hour tick marks**, highlight the active spoken hour (`7`, `8`, `5`) with a yellow/red ring, point the red hour hand directly at that hour, AND show a clear digital time badge (`7:00 PM`, `8:00 PM`, `5:01 PM`) beside the clock.

### Rule 12: Bottom Subtitle Safe-Zone (`y <= 850` for Artwork; Silky 30fps Zero-Flicker Smooth Word-Sync Progressive `cinema_boxless` Subtitles)
- Every frame in the video MUST have **`pow_studio` `cinema_boxless` SILKY 30FPS ZERO-FLICKER WORD-BY-WORD PROGRESSIVE subtitles** burned in at `y = 922` (`BeVietnamPro-Bold`, `54px`, clean single-line phrases of `4–7` words max):
  - **Spoken-Sync Reveal (NEVER dump a full multi-line block statically at once!):** Reveal words **1-by-1 at exact `faster-whisper` spoken timestamps** inside pre-computed centered line slots (ZERO horizontal shifting/jitter!).
  - **ZERO-FLICKER SMOOTHNESS LOCK (Mandatory at 30fps!):**
    1. **Locked Pixel Geometry:** NEVER bounce `y` (`y - 3`) or jump `stroke_width` (`6 -> 5`) when words switch active state — keep `y = 922` and `stroke_width = 5` **100% identical** for every word so settled words never shift or shimmer!
    2. **Independent Pre-Rendered Word Layers + Smooth Ease-In:** Pre-render each word's crisp text + localized shadow (`radius=10`) independently so adding word `N+1` NEVER alters the shadow blur around words `0..N`. Fade each newly spoken word smoothly from `0% -> 100%` alpha over **`100ms` (3 frames at 30fps, cubic ease-out)**.
    3. **Smooth Gold → White Color Cross-Fade:** The active spoken word appears in warm gold `(255, 224, 92)` and smoothly cross-fades to crisp pure white `(252, 253, 255)` over **`130ms` (4 frames at 30fps)** once the next word begins — ZERO harsh 1-frame snap!
    4. **Smooth Phrase Exit Fade (`80–90ms`):** Cross-fade out the completed phrase smoothly right before the next phrase starts (no jarring single-frame blink), streaming `30fps rawvideo` directly to FFmpeg!
- All clock rims, chart labels, and important visual details MUST stay at **`y <= 850`** (`130px+` clear margin above the bottom edge) so they never collide with the subtitle.

### Rule 13: Mandatory Pre-Video Visual Verification Gate
- **NEVER** run final FFmpeg video encoding before generating Act-by-Act verification contact sheets (`verify_act1_frames_sheet.jpg` .. `verify_act5_frames_sheet.jpg`) and inspecting every single sheet with `read_file`.
- Any spelling typo in an AI-drawn header, clipped progressive reveal (`reveal_left`), hollow double-line stickman torso, 4-number clock, or subtitle overlap discovered on the contact sheets MUST be fixed and re-verified before encoding the MP4.

### Rule 14: Strict Ban on Programmatic Text-Box Cards ("AI Slop" Boards), Top-Pill Badges & Scene Repetition
- **ZERO Programmatic Text-Box Cards (`make_stamp_card` / `make_split_card`):** Plain rectangular PIL text cards are strictly forbidden.
- **ZERO Programmatic Top-Pill Badges (`+badge:`):** Slapping a rounded yellow/red/green pill box at the top of an existing image is strictly forbidden.
- **High Visual Density (120–140+ Unique Painted 2D Flash Panels per 9-Minute Episode):** Generate enough 2x2 grids (via parallel `image-generator` subagents) so that almost every sentence segment in the episode has its own dedicated painted 2D Flash illustration, and no static painting is recycled across multiple paragraphs.

### Rule 15: High-CTR Pure 2D Flash (Non-AI!) YouTube Thumbnail Standard
- **STRICTLY BANNED "AI THUMBNAIL" LOOK:** NEVER use dark neon-blue radial gradient voids, airbrushed neon glows, glowing outer-glow halos around waves/icons, shiny 3D gradients, or blurred dark shadow clouds behind text!
- **LOCKED HUMAN ADOBE FLASH BENCHMARK (`pilot_01_thumbnail_5days_final.jpg` & `ep02_thumbnail_final.jpg`):**
  - **Background:** 100% **FLAT SOLID** warm beige wall (`#F6E2C6`) + **FLAT SOLID** wood plank floor (`#C49E72`) with simple black perspective floor lines (or pure flat daylight bucket-fill color), keeping top `34%` completely blank and open!
  - **Foreground:** Sticky-Note Exec on the left reacting in shock (`?!` on yellow forehead sticky note, pure single-stroke black stick body & red tie) pointing at ONE giant, deadpan-funny, 100% flat-colored cel-shaded metaphor on the right (ZERO clutter, ZERO glow, 0.2s mobile read!). Keep bottom-right (`x > 1600, y > 900`) clear of text for the YouTube timestamp.
- **Typography (Crisp Hard-Edge Flash Block Lettering — ZERO Blur Glow!):** State the full curiosity question clearly in chunky 2D cartoon block lettering (`Arial Black` with thick solid black outline + crisp hard 2D offset shadow, NO soft Gaussian blur glow):
  - Line 1 (Crisp White `#FFFFFF` + optional `#FFE819` Yellow keyword): e.g., **`IS YOUR PHONE`** (White) + **`REALLY`** (Yellow)
  - Line 2 (Punchy Impact — `#FF5442` Red-Orange or `#FFE819` Yellow): e.g., **`LISTENING TO YOU?`**

### Rule 16: Short *Ink Explainer*-Style YouTube Metadata & Stickman-Focused Tags Standard
- **Category:** `People & Blogs` (matches all reference *Ink Explainer* hit videos).
- **Description Format (Keep Short & Clean):**
  1. Line 1: Repeat the core hook question (`Why Do We Work 5 Days a Week?`).
  2. Paragraph 1: 2 short sentences summarizing the counter-intuitive twist.
  3. `Time stamps👇🏾` with 6–7 concise chapter markers (`0:00 - ...`).
  4. Credit line: `🎨 Animation by Kairo Spark`
  5. Stickman-focused hashtags: `#stickman #stickmananimation #stickmanexplainer #animation #explainer #history`
- **Tags (Short & Laser-Focused on the Stickman Explainer Niche):**
  - `stickman, stickman explainer, stickman animation, stickman history, paint explainer, 2d stickman, <topic question>`

### Rule 17: STRICT ZERO WATERMARKED MEMES (Clean HD Cutaways Only)
- **NEVER embed watermarked or low-res (480p) reaction memes** (specifically **BANNED:** Vlipsy free-tier clips with the `VLIPSY` corner watermark — they look amateur next to razor-sharp 1080p Real-ESRGAN 2D Flash artwork).
- Default to **100% cohesive 2D Flash visual gags** for comedic payoffs. Only ever embed an external video reaction cutaway if we have a **verified clean, watermark-free 720p/1080p** source clip (zero logos, zero blurred 480p upscale) and it fits naturally (`1.5s – 2.5s`, clean voice pause, leveled to `-14.0 LUFS`).

### Rule 18: Mandatory Machine-Enforced Pre-Render Assertions & Post-Master Cleanup
- Every episode build script MUST enforce these hard Python assertions BEFORE generating frames or encoding MP4:
  1. `assert len(specs) == len(set(specs))` — **ZERO repeated visual panels** anywhere in the video.
  2. `assert all("+reveal_left" not in s and "+closeup" not in s for s in specs)` — **ZERO half-chops or zoom-crops**.
  3. `assert host_pose_count <= 5` — **MAX 5 white-BG Host poses** per video.
  4. `assert max_frame_dur <= 2.85` — **ZERO sluggish >2.85s static frame holds** (enforced together with Chatterbox silence trimming `0.15s–0.24s`).
  5. `validate_sfx_governance(sfx_list)` — checks `sfx_catalog.json` so **100% of SFX** have `auditioned == True`, non-empty visual-trigger `reason`, `>= 1.2s` gap between discrete hits, per-file cooldowns (`18s–300s`), and rare-meme quota (`<= 2` per video).
- **Post-Master Disk Hygiene:** Once a Master MP4 is verified & archived, clean heavy intermediate folders (`scenes_raw/`, `scenes_hd/`, `frames*/`, `audio/chunks/`, `*_raw.wav`, old `preview_*` drafts) — keeping ONLY the ~70 MB deliverable package (`*master.mp4`, `*thumbnail*.jpg`, `*.srt`, `script*.md`, `YOUTUBE_UPLOAD_INFO.md`, `qa_sheets/`, and build scripts).

---

## 3. Sound Effects & Audio Design Standard (Governed 94-Verified-SFX Architecture)
- **Master SFX Library & Governed Catalog:** `/Applications/code/science-knowledge/ytb-tools/public/kairo-stickman/sfx/` and `/Applications/code/science-knowledge/ytb-tools/public/kairo-stickman/sfx/sfx_catalog.json` (`148` total unique MP3s, **`94` personally auditioned `VERIFIED_CLEAN`**, `0` duplicates).
- **IRONCLAD RULE #1 — "NO VISUAL MOTIVATION = SILENCE" (ANTI-RANDOM-SFX LAW):**
  - **NEVER** slap an SFX onto a cut just to hit a quota, mask a scene cut, or "make it feel busy".
  - Every single SFX cue MUST pass the **1-Second Diegetic Motivation Check** (and MUST document its exact `reason` string in the render script!):
    > *"What EXACT visible object, physical action, lighting/environment shift, UI state change, or deliberate comic reaction on screen at THIS timestamp causes this sound?"*
  - If the answer is *"nothing — it's just a normal narrator sentence on a talking stickman or static explanation"*, **LEAVE IT SILENT!** Silence is what gives the real motivated sounds punch!
- **IRONCLAD RULE #2 — MANDATORY AUDITION WHITELIST (`auditioned: true` ONLY):**
  - **STRICTLY BANNED** from using any file in `sfx_catalog.json` where `"auditioned": false` (`status: "UNAUDITIONED_DO_NOT_USE_WITHOUT_LISTENING"`). Legacy third-party clips can hide screams/voices (previously caught on old `30`, `86`, `87`, `96` — all now replaced with studio-clean audio).
  - Any new SFX added in the future MUST be listened to directly via `read_file` BEFORE setting `"auditioned": true`.
  - ALWAYS audition the final rendered preview audio track via `read_file` before delivering to the user.
- **IRONCLAD RULE #3 — SITUATION → VISUAL TRIGGER → APPROVED SFX MATRIX:**
  Choose ONLY from the exact category matching the visible scene:
  1. **Tech / Scanning / Smartphones / UI (`tech_ui`):**
     - QR/barcode scan beam locking on → `101_scanner_beep_clean`
     - Phone screen lighting up / notification / `"OPENED ✓"` → `80_iphone_ding`
     - Camera lens / viewfinder snapping → `17_camera_shutter`, `112_camera_lens_handle`
     - Blueprint grid / pixel tiles snapping cleanly into place → `107_microscope_tech_click`, `meme_click`
     - Physical button / switch / rotary dial → `111_button_push_click`, `110_radio_dial_clicks`
     - Computer / mainframe decoding data → `103_computer_data_process`
     - TV static / fuzzy noise / interference → `83_tv_static_short`
     - Phone vibrating on desk → `23_phone_vibrate` | Typing on keyboard → `10_keyboard_type`
  2. **Science / Signals / Satellites / Soundwaves (`science_signal`):**
     - Map pin / GPS triangulation lock → `105_gps_locator_ping`, `106_sonar_satellite_ping`
     - Active noise-cancelling muting / shutting off sound → `108_power_down_mute_sweep`
     - Carrier frequency / radio wave diagram → `104_digital_signal_hum`
     - Electric zap / short circuit / neural spark → `35_electric_spark`
  3. **Office / Paper / Board / Props (`foley_office` & `foley_impact`):**
     - Paper corner ripping / tearing contract → `85_paper_rip`
     - Ticket / card / page turning → `09_page_flip`, `125_desk_papers_shuffle`
     - Blueprint / chart sliding onto desk → `52_paper_slide`
     - Writing/drawing with pencil/marker/chalk → `11_pencil_write`, `124_pencil_sketch_clean`, `86_marker_draw`, `20_chalk_draw`
     - Historical document / 1900s–1990s report typing → `19_typewriter_ding`
     - Go board stone / chess / wooden piece placement → `113_go_stone_woodblock`
     - Scissors cutting paper/budget → `114_scissors_snip_paper` | Book closing → `21_book_close`
     - Heavy logo / stamp slamming down → `15_stamp_thud` *(trim_start=0.25s)*, `thud-sound`
     - Money / payment / checkout → `06_cash_register`, `115_credit_card_swipe`, `116_coins_jingle_shuffle`
     - Desk service bell → `74_bell_desk_ding` | Film reel looping → `94_projector_film` *(trim_start=0.32s)*
  4. **Home / Clocks / Doors / Physical Actions (`foley_home`):**
     - Stopwatch / digital timer → `87_stopwatch_beep`, `102_digital_watch_beep`
     - Wall clock ticking / winding / alarm ringing → `97_clock_tick_slow` *(trim_start=0.35s)*, `07_clock_ticking`, `127_clock_wind_mechanical`, `alarm-clock-short-sound-effect`
     - Lights switching off/on or stage spotlight → `76_light_switch_click`, `88_spotlight_turn_on`
     - Door knock / close / deadbolt lock / drawer → `117_door_knock_wood`, `118_door_close_clean`, `119_deadbolt_lock_snap`, `123_drawer_open_close`
     - Coffee pour / setting cup on wood / glass clink / shatter → `24_coffee_pour`, `120_glass_set_on_table`, `122_glass_toast_clink`, `121_glass_shatter_small`
     - Walking / applause / balloon inflate / nervous heartbeat → `32_footsteps`, `126_hand_claps_applause`, `131_balloon_inflate_expand`, `33_heartbeat`
  5. **Clean Visual Punctuation & Transitions (`punctuation_clean` & `transition`):**
     - Sticker / bubble / prop popping onto canvas → `01_pop_appear`, `45_bubble_pop_soft`, `129_cartoon_pop_clean`, `132_suction_pop_pull`
     - Visible motion swing / fast card swipe / Act shift → `14_swoosh_fast`, `02_whoosh_card`, `128_chapter_whoosh_clean`
     - Lightbulb eureka / solved green check / clean reveal → `03_ding_eureka`, `16_correct_chime`, `133_tympani_bing_reveal`, `100_calm_chime_end`
     - Big drawn red `✕` / myth busted → `04_stamp_red_x`, `64_error_buzzer_short`
     - Abrupt deadpan turn (*"Wait, stop right there"*) → `05_record_scratch` | Deadpan blink → `59_cartoon_blink` | Deflating fail → `130_cartoon_deflate_fail`
     - Dramatic core twist / riser / scale drop → `34_bass_drop`, `134_suspense_riser_clean`, `72_suspense_dun_dun`
  6. **Ultra-Subtle Scene Ambience Beds (`ambience_bed` — Tier 3 at `-35 dBFS`):**
     - Restaurant/Cafe → `96_crowd_murmur_cafe` | 1994 Auto Factory → `135_factory_assembly_bed`
     - Airplane cabin → `136_airplane_cabin_drone` | Office AC drone → `137_ac_hum_room_noise`
     - Subway commute → `138_subway_train_motion` | Urban traffic → `139_city_traffic_bed`
     - Night crickets → `30_crickets_night` | Steady rain → `140_light_rain_steady` | Wind → `91_tornado_wind` | Orbit/Space → `109_outer_space_orbit_bed`
- **IRONCLAD RULE #4 — STRICT RARE COMEDY / MEME QUOTA (`comedy_meme_rare`):**
  - Files: `56_vine_boom`, `12_dramatic_dun`, `37_sad_trombone`, `73_cricket_awkward`, `meme_sus`, `bruh-sound`, `hello-there`, `yeah-boy`, `fart`.
  - **HARD CAP:** Maximum **1–2 meme/comedy SFX across an ENTIRE 8-minute video** (and **0** in tight 30s technical hooks unless there's an explicit comic punchline!).
  - **ZERO VOICE-OVER-VOICE CLASH:** Spoken voice memes (`bruh-sound`, `hello-there`, `yeah-boy`) MUST NEVER overlap the narrator's voice — ONLY fire inside a dedicated `>= 0.55s` clean visual-reaction pause, and NEVER inside serious science/technical diagrams (`fart` is strictly banned in science/tech explainers unless an explicit visual fart/deflate joke is drawn).
- **IRONCLAD RULE #5 — DENSITY, COOLDOWN, SILENCE-TRIMMING & PEAK/RMS CALIBRATION:**
  - **Density Target:** `1` motivated SFX every **`3.2s – 5.0s`** on average (`~6–9` clean cues in a ~28–30s preview; `~80–110` in an 8-minute video). Always keep deliberate silent beats (`1–2` quiet shots in a row) so the narrator's voice stays effortlessly dominant.
  - **Cooldown & Separation:** Minimum **`18–20s`** cooldown before repeating any Tier-1/Tier-2 SFX (`120–240s` for rare memes), and minimum **`1.2s`** gap between discrete SFX hits (only a Tier-3 ambience bed may layer gently underneath a foley hit).
  - **Leading-Silence Trimming & Short-Clip Fade Safety:** Always check `leadingSilenceSec` in `sfx_catalog.json` (e.g., `15_stamp_thud` = `0.25s`, `94_projector_film` = `0.32s`, `97_clock_tick_slow` = `0.35s`) and pass `trim_start` so hits land on the exact millisecond! Clamp fades safely (`fade_in = min(0.02s, dur*0.10)`, `fade_out = min(0.14s, dur*0.25)`).
  - **Peak/RMS-Calibrated Gain (NO flat `-18dB` guessing!):** Measure via `ffmpeg -af volumedetect`:
    - **Tier 1 (`t1`):** target peak `-15.5 dBFS` (subtle crisp pops/clicks/swipes)
    - **Tier 2 Soft (`t2_soft`):** target peak `-14.0 dBFS` (diegetic foley/props/beeps)
    - **Tier 2 Punch (`t2`):** target peak `-10.5 dBFS` (primary physical impacts/punchlines)
    - **Tier 3 (`t3`):** target mean `-35.0 dBFS` (soft `0.35s` fade-in/out ambience beds)
  - **Voice Always King:** Final master normalized cleanly to **`-14.0 LUFS`** (`TP = -1.0 dB`).

### Rule 19 — Native `9:16` YouTube Shorts Funnel Standard (Anti-Slop Lock)
- **STRICTLY BANNED "CLIP-FARM / AI SLOP" LAYOUTS:** NEVER trap a horizontal `16:9` clip inside a dark gradient void, fake Pillow starry background, neon horizontal borders, permanent static top clickbait banners, cheesy rounded-rectangle channel badges, or MS-Paint CTA boxes/arrows!
- **TRUE NATIVE `9:16` PORTRAIT ARTWORK (`4` Portrait `9:16` 2×2 Grids = `16` Full-Bleed `1080×1920` Scenes):**
  - Generate dedicated vertical `9:16` portrait 2×2 grids (`~768×1376`, each quadrant naturally `9:16`), slice cleanly border-free, and upscale via **Real-ESRGAN 4× HD** straight to **`1080×1920` FULL-BLEED** edge-to-edge!
  - Frame main subjects cleanly in the upper-center (`y = 18%..66%`) so the natural continuous background stays clean for subtitles (`y ≈ 68%..78%`) and stays clear of YouTube Shorts UI (right-side Like/Comment column `x > 82%, y > 52%`, bottom metadata/Related Video bar `y > 80%`).
  - **Organic In-Cartoon Related Video CTA:** Instead of fake UI boxes or arrows, draw **Sticky-Note Exec** smiling warmly in the final 2–3s naturally **pointing his stick hand toward the bottom-left corner** right where YouTube Shorts renders the native `Related Video` link button, paired with the explicit spoken CTA **`"Watch the full video below."`** (e.g., *"Watch the full video below to see how..."*).
  - **Mandatory Dedicated Vertical Shorts Thumbnail (`1080×1920`):** Every Short MUST also deliver a clean, high-CTR `1080×1920` vertical thumbnail (`epXX_shortYY_thumbnail.jpg`) with open top-sky composition + chunky 3D Kairo Spark title (visually verified with ZERO overlap).
- **Punchy Native Shorts Subtitles & Voice Continuity:**
  - Short, bold, crisp **`2–5` words per pop** synced tightly via `faster-whisper`, pure `cinema_boxless` white/yellow (`#FFDE76`) with crisp black stroke + soft shadow — NO tiny shrunken 16:9 subtitles, NO ugly opaque boxes!
  - Reuse the exact Episode Master audio (`S01..` hook + core insight) spliced cleanly with a 5–7s local Chatterbox cloned-voice **Open-Loop Cliffhanger** pointing viewers straight to the linked full-length episode (`Related Video`), normalized cleanly to `-14.0 LUFS` (`35–48s` total length).

### Rule 20 — Autonomous Image Generation Retry & Quota-Wait Policy
- **Auto-Retry Until Validated (Never Stop Halfway):** Whenever an `image-generator` call fails transiently (network/timeout/empty response) OR produces a style/content defect during visual QA (e.g., realistic human skin instead of `#FFFFFF` stickman, wrong text, bottom white bar, inverted physics), automatically retry/regenerate in paced batches (`<= 5` concurrent) until **100%** of planned panels pass visual inspection.
- **Smart `429 RESOURCE_EXHAUSTED` Quota Recovery:** If image generation hits a rate/quota reset window (`429`), NEVER spam blind retries before the reset timestamp and NEVER abandon the episode — automatically `schedule` a one-shot wakeup timer right after the reported reset time, then seamlessly resume generating all remaining grids until the full episode completes.


