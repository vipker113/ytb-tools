# Stickman Explainer Studio (8–12 Phút) — Canonical Character, Production & Human Writing Standard (Always On)

These rules are mandatory for every Stickman Explainer video (8–12 minutes, 16:9 horizontal) produced in this workspace.

---

## 1. Canonical Main Character Avatar ("The Red-Tie `?` Sticky-Note Office Worker")
Always use the user-approved reference sheets before generating or compositing any Stickman character frame:
- **Reference Images (MUST read via `read_file` whenever generating new poses or scenes):**
  - Original Reference: `public/stickman-avatar-master/reference_original_avatar.jpg`
  - Approved Tall 4×2 Pose Sheet 1 (`#01`–`#08`): `public/stickman-avatar-master/stickman_tall_poses_sheet1_4x2.jpg`
  - Approved Tall 4×2 Pose Sheet 2 (`#09`–`#16`): `public/stickman-avatar-master/stickman_tall_poses_sheet2_4x2.jpg`
  - Combined Numbered 16-Pose Sheet: `public/stickman-avatar-master/stickman_tall_16_poses_numbered.jpg`
- **Strict Visual Proportions (`1 : 3.1` Tall & Lanky Ratio — NEVER Chibi/Short):**
  - **Head (`1/3` of total height):** Medium round pure-white head with organic hand-inked black brush outline and soft cel-shaded rim shadow.
  - **Forehead Accessory:** Small square yellow sticky note (`#F5DF65`) stuck near the top-center of his forehead, slightly tilted with a lifted bottom corner, containing a single bold black question mark `?`.
  - **Facial Style (Zero Clipart / Zero AI Slop):** Deadpan minimalist expressions using ONLY two solid black vertical oval dot eyes (`• •`), two expressive hand-drawn black eyebrow strokes, and a simple hand-drawn mouth line. **NEVER** draw rigid OpenCV math primitives (`cv2.circle`/`cv2.line`), hollow bullseye rings, `@_@` spiral eyes, or 5-finger cartoon gloves.
  - **Torso & Necktie (`1/3` of total height):** Single slender vertical black stick spine wearing a long, slender crimson-red necktie (`#B83A32` with dark-red fold shading) hanging all the way down to the hip. No boxy shirt torso.
  - **Legs & Arms (`1/3` of total height):** Long, slender straight black stick legs forming a tall inverted-V stance, ending in flat white oval feet; thin curved black stick arms ending in simple flat white oval hands.
  - **Secondary Characters (NPCs):** Plain white round-headed stickmen without the yellow `?` sticky note and without the crimson necktie.

---

## 2. The 5-Pillar Human Writing Standard (Mandatory Pre-Production Script Gate)

Every script MUST pass the 5-Pillar Human Writing Standard (`scripts/human_writing_standard_linter.py`) before voice synthesis or visual production.

### Core Principle
Do NOT try to make a script sound "human" by stuffing in slang (`"bro"`, `"man"`, `"seriously"`, `"crazy"`), forced jokes, or ornate metaphors (`"hacking through the jungle with a machete"`, `"WD-40 of civilization"`, `"predictive text on a keyboard"`).
Instead, write like a thoughtful, observant person talking about a subject they genuinely care about—someone with a point of view who is occasionally dryly funny, sometimes serious, and often simply explaining an interesting idea clearly without manufacturing drama.

### Pillar 1 — AI-Style Transitions & Ornate Metaphor Control
- **Sentence 1 (`0.0s`) Thumbnail Hook Lock:** The first sentence states the core Title/Thumbnail question directly.
- **Ban Fake-Hype Signposting:** Never announce that an idea is interesting before saying it.
  - ❌ `"And here's the crazy / wild / interesting part..."`
  - ❌ `"But here's the catch / thing..."`
  - ❌ `"Now, you might be thinking / wondering..."`
  - ❌ `"Reason number one is something you might not expect..."`
  - ❌ `"Because here's the funny irony behind all of this..."`
- **Ban Try-Hard Metaphors & Double-Adverb Hyperbole:**
  - ❌ `"Your brain is aggressively, brilliantly lazy. It's choosing the paved highway over hacking through the jungle with a machete."`
  - ✅ `"Sometimes, telling the truth is just more trouble than it's worth. Not because you're afraid of getting caught. You just don't feel like explaining yourself."`
- **Ban Staccato Question-Fragment Drama:**
  - ❌ `"The second time? The spike was smaller. By the fifth time? The alarm barely registered at all."`
  - ✅ `"As people repeatedly benefited from dishonesty, their emotional response to it gradually weakened. In other words, something that felt uncomfortable at first could become easier to do over time."`

### Pillar 2 — Punchline Density & Humor Restraint
- **No End-of-Paragraph Mic-Drop Quota:** Do NOT end every paragraph with a snappy one-liner or comedic punchline. When every paragraph ends on a joke, the rhythm becomes mechanical.
- **Earned, Observational Humor:** Humor should come from quiet recognition of real life (max `1` light observational moment per `45–75 seconds`). Let analytical and explanatory paragraphs end on a straightforward, clear thought.

### Pillar 3 — Honest Scientific Authority (Zero Manufactured Drama)
- **Measured Reporting:** Never sensationalize research findings with words like `"wild"`, `"shocked everyone"`, `"landmark"`, `"bizarre glitch"`, or `"uncomfortable numbers"`.
- **Plain-Spoken Clarification (`"In other words..."`):** State what the researchers tested, what they observed, and translate the mechanism into plain everyday cause-and-effect (*"What they found was interesting. As people repeatedly benefited from dishonesty, their emotional response to it gradually weakened. In other words, something that felt uncomfortable at first could become easier to do over time."*).

### Pillar 4 — Storytelling Rhythm & Tonal Modulation
- **Asymmetric Paragraph Flow:** Avoid repeating the 7-step loop (`Question -> Vignette -> Joke -> Study -> Mechanism -> Punchline -> Transition`).
- **Tonal Variety:** Let the script breathe across three natural registers:
  1. *Quiet everyday recognition* (plain, specific situations).
  2. *Straightforward explanation* (calmly unpacking how a psychological mechanism works without rushing to a joke).
  3. *Genuine perspective* (sharing a thoughtful point of view on why this matters in daily life).

### Pillar 5 — Narrator Personality & Voice Direction
- **Persona:** An observant, level-headed friend who respects the listener's intelligence.
- **No Forced Slang or Filler:** Avoid `"seriously"`, `"boom, done"`, `"man"`, `"bro"`, `"praying to God"`, `"insane"`, `"unhinged"`, or `"stupidly simple"`.
- **Natural Vocal Annotations:** Use understated, human vocal cues (`[calm, conversational]`, `[pause 0.35s]`, `[matter-of-fact]`, `[slightly slower, thoughtful]`, `[quiet, reflective]`) rather than theatrical acting directions (`[sudden dead stop]`, `[conspiratorial whisper]`).

---

## 3. Visual Pacing, Dual-Layer Typography & 20s Pilot-First Workflow
- **Pacing (`100%` Ink Explainer Hard-Cut Rhythm):** Static 2D hand-inked frames cutting decisively on every spoken clause (`mean ~2.6–3.2s per panel`). No pointless Ken Burns zoom/pan.
- **Dual-Layer Typography:** Upper canvas (`y = 8%–76%`) for clean vector diagram callouts; bottom safe zone (`y = 82%–93%`) for MoneyPrinterTurbo-style subtitles (bold white text with thick black outline + golden-yellow `#F6D348` keyword highlights).
- **2-Stage Approval Gate:**
  1. Audit and approve the full script + voiceover against the **5-Pillar Human Writing Standard**.
  2. Render the **first 20–30 seconds (`Pilot Hook`)** for visual/audio inspection before full 8–12 minute production.
