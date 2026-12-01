# Kairo Spark 3D — Permanent Zero-Defect 3D Production Rulebook (v2.0)

> **Scope:** Applies to ALL 3D animations built in `three.js` (`ytb-tools/public/kairo-stickman/3d/`). Does NOT modify the locked 2D Flash rulebook (`kairo-stickman-style.md`).
> **Hard Principle:** A single floating prop, interpenetrating mesh, broken outline, or physically absurd detail destroys viewer trust instantly. Every rule below is a **HARD BLOCKING GATE** — NEVER render a final MP4 if ANY rule is violated.

---

## 1. LAW OF ZERO FLOATING PROPS (Mandatory Rig Hand-Sockets)
1. **ZERO World-Space Handheld Props — EVER:**
   - You are **STRICTLY FORBIDDEN** from positioning handheld props (`shaker`, `fan`, `ladle`, `strawCup`, `cone`, `cash`, `paper`, `tool`) by manually adding magic `(dx, dy, dz)` offsets to `localToWorld(...)` in the frame loop.
   - Every character rig (`createKairo`, `createBear`, `createPerson`) MUST expose dedicated **`sockets.handR`**, **`sockets.handL`**, and **`sockets.head`** `THREE.Group` nodes **parented directly at the exact hand sphere center** (`(0, -foreArm - 0.02, 0)`).
   - Every handheld prop MUST be built with its **local origin `(0, 0, 0)` = exact grip handle point**, and attached as a **child** of `char.sockets.handR` / `handL`.
   - **Automated Assertion (Gate 1B):** Distance between prop grip world position and the owning hand sphere center MUST be **`<= 0.015m`** on every frame where the prop is visible.
2. **NO Split-Mesh `THREE.Shape` Construction Bugs:**
   - NEVER build pie wedges/fans using `shape.moveTo(0, 0); shape.absarc(...)` alone (Three.js omits the line to `(0, 0)` and creates a detached floating crescent!). Always explicitly connect `lineTo(cos(a0)*r, sin(a0)*r)` → `absarc(...)` → `lineTo(0, 0)` and verify every sub-part of a prop (`blade` + `handle`) overlaps solidly by at least `0.01m` at the join.
3. **Sweat / Emotion VFX Anchoring:**
   - Sweat drops MUST originate from the **actual forehead/temple surface** (`head` socket radius `R_head + 0.01m`, **BELOW any hat brim**), never floating as disconnected ovals outside a hat rim!

---

## 2. LAW OF PARAMETRIC CLEARANCE & ZERO INTERPENETRATION
1. **Container Interior Frustum Formula (NEVER hardcode interior radii!):**
   - Any liquid disc, ice layer, or inner contents placed at height `y` inside a tapered cylinder (`rBot` → `rTop`, height `h`) MUST compute its maximum allowed radius strictly as:
     `r_max(y) = lerp(rBot, rTop, y / h) - 0.025`
   - Never let water/liquid discs slice out through outer bucket/cup walls!
2. **Zero Solid-Mesh Interpenetration (`Box3` Clearance >= `0.03m`):**
   - Adjacent rigid props (`bucket + icicles` vs `thermometer`, `cart wheels` vs `cart sign`, `character hands/body` vs `cart edge`) MUST NEVER overlap!
   - **Cart / Furniture Z-Layer & Zone Contract:**
     - **Wheels:** Mounted strictly in the bottom chassis zone (`y <= 0.24`) or outboard of the sign width (`|x| > signHalfWidth + wheelRadius + 0.04`), NEVER overlapping front signage!
     - **Front Signage:** Dedicated unobstructed panel band (`x` strictly between wheels, `y` strictly clear of wheels and top-edge drips).
     - **Liquid Overflow / Drips:** Must stop **ABOVE** signage top edge or flow along outer side edges — **NEVER** hang vertical capsules across readable text, and NEVER use identical copy-pasted sausage capsules (vary width, taper with teardrop tips, and contour snugly to the surface).
   - **Automated Assertion (Gate 1B):** Every registered pair of non-parented solid props MUST pass `Box3.intersectsBox() === false` on every frame.

---

## 3. LAW OF PHYSICAL & SCIENTIFIC CONTINUITY (Story Logic Check)
1. **State Must Match the Narrative Across ALL Objects:**
   - If the story says *"his rival was selling soup"*, the rival's bucket (`bucketR`) MUST physically transform: **hide/shrink solid ice cubes, flatten/remove the solid ice cream scoop, fill the bucket with glossy melted liquid pink soup**! Never leave solid white ice cubes + a solid round scoop sitting inside a "melted soup" bucket!
   - If the story says *"poured salt all over his ice"*, **cap/cover the inner ice cream canister with a metal lid** and pour salt specifically onto the **outer ring of ice cubes** — NEVER pour salt directly onto exposed edible ice cream!
2. **Realistic Micro-Prop Scale (Zero "Giant Tofu Cubes"):**
   - Fine granular materials (salt, sand, snow, sparks) MUST use appropriately scaled micro-particles (`0.008m–0.014m` crisp tapered grains or sparkling fine-stream sprites with high-contrast color against a darker inner bucket background) — NEVER giant `3.6cm` blocks that look like dice or tofu cubes!
3. **Clean Gauge / Dial Typography (Zero `--20` Double-Minus Bugs):**
   - On thermometers, clocks, and gauges, tick marks MUST stay strictly on the **scale-bar side** (left of tube or separated by `>= 18px` clear whitespace from numeric labels) with `textAlign = 'right'` or clean positive/negative prefixes (`+40`, `+20`, `0`, `-20`) so a tick mark NEVER merges visually with a digit to look like `-40` or `--20`!

---

## 4. LAW OF CLEAN TOON OUTLINES & MATERIALS (Zero Broken Back-Face Spikes)
1. **NO Inverted-Hull `withOutline()` on Sharp-Tipped Cones or Open Thin Shells:**
   - Inverted-hull (`position + normal * w`) breaks apart at sharp vertices (`ConeGeometry` icicles, flat plane rims, thin open cylinders).
   - For sharp icicles / crystals: use smooth beveled `LatheGeometry` / rounded-tip faceted prisms with smooth vertex normals OR subtle dark rim-shaded toon material without fractured inverted-hull spikes.
   - Never stack overlapping `withOutline()` on concentric touching pieces (`wall` + `rim` + `icicles`) — outline only the clean outer silhouette or use welded/continuous geometry.
2. **Zero Translucent Soap-Bubble "Mist":**
   - Cold vapor / steam must use soft radial-gradient billboard puff textures (alpha feather to `0` at edges, `depthWrite: false`) drifting gently — NEVER hard-edged unlit `SphereGeometry` soap bubbles!
3. **Character Neck/Collar/Apron Fit:**
   - When widening torso (`width > 1`), neck cylinder and collar MUST bridge smoothly into the head bottom with zero floating black gap (`neck` extends `+0.08m` inside head sphere and `-0.04m` into torso).

---

## 5. LAW OF CAMERA, STAGING & SUBTITLE DEAD-ZONE
1. **Camera-to-Head Clearance:** Distance from camera to every visible character's `headWorldPos` MUST be **`>= headWorldRadius + 0.55m`** (`>= 1.25m` for Gấu Kairo) on every frame.
2. **Container Overhead Rule:** When viewing inside a bucket/bowl/pot, `camera.y >= rim.y + 0.45m`.
3. **Zero Photobombing Walkers:** `WALKERS` are **strictly hidden (`visible = false`)** in every `CU`, `INSERT`, `2-SHOT`, and `DIAGRAM` shot; allowed ONLY in `WIDE` shots at deep background `z <= -4.5`.
4. **Hard Subtitle Dead-Zone (Zero Caption-Over-Prop Collisions!):**
   - **`16:9`:** Bottom `18%` (`y = 82%..100%`, i.e., `ndc.y < -0.64`) is **STRICTLY RESERVED FOR CAPTIONS**. No face/mouth, no cart sign, no bucket focal point, and no gauge text may extend below `ndc.y = -0.60` (`y = 80%`)!
   - **`9:16`:** `y = 66%..78%` is strictly reserved for captions (clear of bottom YouTube Shorts UI AND clear of character faces/hero props).
   - **Automated Assertion (Gate 1C):** Every shot's `focus` object bounding box bottom (`minY_ndc`) MUST satisfy `minY_ndc >= -0.62` (in `16:9`) so subtitles NEVER collide with the hero prop or readable text!

---

## 6. LAW OF SNAPPY ACTING, COMEDY CRAFT & CLEAN AUDIO
1. **Snappy Pose-to-Pose:** Low idle sway (`<= 30%`), 2-frame anticipation + 4–6 frame snap + 2-frame arm/tie overlap + clear hold (`>= 0.35s`). Never bend Gấu Kairo past `spine.x = 15°` in close-ups.
2. **Dry Comedy First:** Every episode needs at least **2 hyper-literal props**, **1 deadpan-vs-chaos contrast beat**, **1 clean 3-element X-Ray cutaway**, and **1 Hard Music Drop (`0.20–0.30s` total silence)** right before the punchline.
3. **Audio Standards:**
   - Distinct character voice treatment for direct quotes + `0.15s` beat before sarcastic punchwords; zero clipped fricatives (`S`/`s`) or splice stutters (cut strictly at waveform RMS silence valleys!).
   - Multi-mood score (no monotonous single MIDI arpeggio loop).
   - **100% `VERIFIED_CLEAN` or original material-accurate physical foley ONLY.** Permanently banned: sitcom laugh/applause tracks (`mk_crowd_laugh*`), sad trombone (`mk_trombone*`), falling bomb whistles (`mk_falling_whistle`), toy whistles (`mk_toy_whistle`), unmotivated boings (`mk_boing_hit`), mismatched liquid/dry foley (`coffee_pour` for salt), unlicensed memes (`56_vine_boom`, `yeah-boy`).
   - Broadcast target: **`I = -14.0 ± 0.5 LUFS`**, **`TP <= -1.0 dBFS`**, Cliff-Drop Ending **`<= 0.40s`** after last spoken syllable.

---

## 7. MANDATORY 1:1 HERO-PROP MACRO QA PROTOCOL (WHY BUGS NEVER SLIP THROUGH AGAIN!)
Low-resolution `640×360` contact sheets HIDE thin clipping rings, detached handles, broken cone outlines, and `--20` typos. Before ANY full video render, `audit_3d_scene.mjs` MUST run ALL 3 gates and PASS with `0` failures:

1. **Gate 1 — Automated Frame-by-Frame Math Audit (`audit_3d_scene.mjs`):**
   - `1A` Camera-to-head clearance (`>= R_head + 0.55m`) & zero walkers in non-wide shots.
   - `1B` **Prop Socket Distance Check (`<= 0.015m`)** + **Solid Mesh Interpenetration Check (`Box3` overlap = false)** for all declared prop pairs (`bucket` vs `thermo`, `wheels` vs `sign`, `water` vs `bucket wall`, `kid` vs `cart`).
   - `1C` **Focus & Caption Safe-Zone Check:** Every `focus` bounding box 100% inside `[-0.88, +0.88]` horizontal AND above the caption dead-zone (`minY_ndc >= -0.62` for 16:9).
2. **Gate 2 — FULL-RES 1:1 HERO-PROP MACRO INSPECTION (Mandatory Visual Audit!):**
   - Export **full-resolution (`1920×1080` or 1:1 pixel crops)** PNG/JPGs for **EVERY shot containing a handheld prop, signage, gauge, liquid/container, or cutaway** (not just tiny `640×360` contact tiles!).
   - Inspect EVERY full-res hero frame with this explicit 6-point checklist before rendering:
     1. *Contact:* Is every handheld prop visibly gripped INSIDE the character's hand sphere? Zero floating handles/cups/bottles?
     2. *Clipping:* Zero blue water rings poking out of buckets, zero rims/icicles stabbing gauges, zero wheels covering signs, zero limbs stabbing furniture?
     3. *Physical Logic:* Does every container's interior match the spoken state (capped tub when salting ice; actually melted liquid when selling soup)? Are particle sizes realistic?
     4. *Typography:* Are all signs and gauge numbers 100% unobstructed, right-side-up, and free of double-minus (`--20`) or overlapping drips?
     5. *Outlines & VFX:* Zero fractured black spikes on cones/rims? Zero soap-bubble mist spheres? Sweat anchored below hat brim?
     6. *Captions:* Zero overlap between bottom subtitles and faces, signs, or hero buckets?
3. **Gate 3 — Full Master Playback Audit:**
   - Measure `ebur128`, verify Cliff-Drop ending (`<= 0.40s`), and directly watch + listen to the finished MP4 end-to-end before delivering to the user.
