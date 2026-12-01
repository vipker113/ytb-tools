# Production Spec — Episode 01: House-Sitting Rules (`3D RicksClips3000 Horror`)

- **Final Approved Script:** [`script_en_final.txt`](./script_en_final.txt) (US English, continuity-audited & spoken-optimized)
- **Vietnamese Reference:** [`script_vi_parallel.md`](./script_vi_parallel.md)
- **Target Duration:** `~5m 00s – 6m 00s` (at calm eerie `~155–170 WPM` + intentional horror silences — or trim optional middle transitions if aiming strictly for `4m 30s`).
- **Format:** `1920×1080` (`16:9` horizontal, `30 fps`, deterministic `three.js` + Playwright parallel render).

---

## 1. Cast (`public/kairo-stickman/3d/characters.js` — `RicksClips3000` Style, NO Yellow Sticky Note)
1. **`narrator` ("I"):** `createPerson({ shirt: '#4a607a', hair: 'bowl', hairColor: '#3a2a1d', tie: false, noteless: true, scale: 0.72 })` — glossy round white head, crisp black dot eyes/brows, dark jacket/hoodie tones.
2. **`arthur` (Owner):** `createPerson({ shirt: '#2b303a', hair: 'side', hairColor: '#8d9299', glasses: true, mustache: true, mustacheColor: '#8d9299', tie: false, width: 1.15, noteless: true, scale: 0.74 })`.
3. **`mimic_arthur` (Night 2 Peephole):** Identical `arthur` rig, locked stiff posture, `face: 'uncannySmile'` (wide frozen grin, unblinking pinpoint/staring eyes under yellow porch light).
4. **`mimic_narrator` (Night 3 Twist CCTV):** Identical `narrator` rig, crouched on hardwood hallway floor outside the closed guest bedroom door peering down into the floor gap with `face: 'uncannySmile'` — rendered through a grainy monochrome CCTV canvas/post-overlay (`02:16:12 AM`).

---

## 2. Spatial Floorplan Contract (Strict Continuity Match for `three.js`)
Build ONE connected modular interior set (`scenes-horror/house_interior.js`):
- **Kitchen (`x: -6..0`):** Clean center island/counter (`cash` + `keys` + `folded note`), pantry door on back wall with **old black wall phone** mounted right beside it.
- **Long Hardwood Hallway (`x: 0..+10`):**
  - **Front Door (`x = +10`):** Brass deadbolt, glass peephole, exterior porch with warm yellow porch light + dark rain backdrop.
  - **Staircase (`x = +3.5`, back wall):** Wooden stairs leading up to dark second floor.
  - **Downstairs Guest Bedroom (`x = +3.5`, front/opposite side directly across from bottom step):** Lockable brass doorknob, visible floor gap (`~3.5 cm`) under door, bedframe with clear under-bed space, nightstand with small yellow bedside lamp, window with blinds.
  - **Ceiling Security Camera (`x = +9.4, y = 2.65`, far end of hallway near front door):** Small white camera pointed straight down the corridor (`-X`) with unobstructed sightline of **both the stairs and the guest bedroom door**!
- **Exterior Driveway (`x > +12` or separate mini set):** Car parked in driveway for Friday arrival, Sunday daylight hesitation, Monday sunrise escape + dashboard/phone red-light finale!

---

## 3. Required `three.js` Engine Additions (Build on Mac)
1. **Horror Expressions (`kairo3d.js` → `drawFace`):**
   - `uneasy`: sideways glancing pupils + subtle furrow + small sweat drop.
   - `dread`: dark top-down gradient shadow covering upper forehead/eyes + tiny pinpoint pupils + tight straight mouth.
   - `terror`: huge wide white eye rings + tiny pinpoint pupils + open trembling mouth.
   - `uncannySmile`: overly wide stiff curved grin + wide unblinking eyes (zero blink!).
2. **Horror Acting Poses (`public/kairo-stickman/3d/acting-horror.js`):**
   - `checkPhoneBed`, `reachDeadbolt`, `peepholeLean`, `backAwayQuiet`, `bedSitTense`, `switchLampOff`, `underBedHide` (lying flat on stomach peering forward, both hands clamping mouth!), `crouchPeerDoor` (kneeling on hands & knees peering under door crack for CCTV shot!), `stiffPorchStand` (completely frozen shoulders for mimic Arthur).
3. **Atmospheric Night Lighting & Post Effects:**
   - `THREE.FogExp2('#070a12', 0.08)` for exterior night/rain.
   - Warm low `PointLight` for small yellow bedside lamp; instant darkness toggle when narrator clicks lamp off on Night 3.
   - Hallway ceiling `PointLight` that snaps ON automatically on Night 3, sending a sharp yellow light strip under the bedroom door gap (simple `SpotLight` / glowing light plane + animated shadow blocker silhouette!).
   - Peephole circular vignette mask + slight fisheye FOV (`fov: 68`) for Night 2 peephole POV.
   - Grainy monochrome CCTV overlay with timestamp (`02:16:14 AM` + `HALLWAY CAM 01`) for Monday morning phone screen reveal!

---

## 4. 5-Act Audio, Lighting & Shot Architecture

| Act | Story Beats | Visual & Camera Style | Audio & Sound Design (`-14 LUFS`) |
| :--- | :--- | :--- | :--- |
| **Act 1: Setup & 4 Rules** | Financial struggle → Friday driveway arrival → Kitchen + black wall phone + hallway + stairs + ceiling security camera → Arthur pays `$1,250` cash + promises Monday bank transfer + taps folded note → Unfolding & reading Rules 1–4. | Warm late-afternoon sun (`3.5–5.5s` smooth dolly/pan shots). Clean insert shots of cash, keys, folded note, dusty black phone, hallway camera corner, and each rule visualized cleanly. | Calm, grounded US male narration (`~160 WPM`, Chatterbox low exaggeration `0.38–0.45`). Soft subtle ambient room tone (`-32 dB`), paper fold, cash tap, car pulling away. |
| **Act 2: Night 1 (Friday)** | 10:50 PM flips hallway switch off → Guest bedroom under yellow bedside lamp → `2:15 AM` on phone → Heater clicks off → Room turns cold → **6 slow footsteps upstairs** → 4 min silence → Heater clicks back on. | Hard light drop on hallway switch. Blue phone glow + warm yellow bedside lamp. Slow upward dolly on dark ceiling (`4–6s` shots) matching each thump `1..2..3..4..5..6`. | Heater hum stops abruptly with sharp *click* → unnaturally quiet room → **6 heavy wooden footsteps (`0.65s` apart)** → dead silence → heater hum returns. |
| **Act 3: Night 2 (Saturday)** | 10:50 PM hallway dark → Midnight heavy rain → `12:40 AM` 3 slow knocks → Arthur's tired voice on porch → Hand hesitates at deadbolt → **Peephole POV: stiff unblinking smiling Arthur** → Quiet retreat → **Disconnected black kitchen phone rings** → Runs to bedroom, locks door → `2:15 AM` heater off + 6 footsteps → Awake till sunrise. | Rain streaks on dark window. Over-the-shoulder walk down dark hall. Circular peephole POV with frozen `uncannySmile` Arthur. Hard cut to vibrating black wall phone in pitch-dark kitchen. | Steady rain on glass (`-28 dB`) + 3 slow wooden knocks + muffled Arthur voice (separate calm-slightly-flat voice chunk) → rain drops low on peephole reveal → harsh vintage mechanical telephone ring! |
| **Act 4: Night 3 (Sunday)** | Daylight car hesitation → 10:30 PM hallway off, locked in bedroom under bedside lamp → `2:15 AM` heater clicks off → `1..2..3..4..5..6` → **[1.2s DEAD SILENCE]** → ***THUMP. Seven.*** → Wooden stairs creak down → **Clicks bedside lamp OFF** + slides under bed → Hallway light snaps ON → Brass handle creaks & stops against lock → **Dark shadows kneel into yellow door crack** → Kitchen phone rings again → 7 min later heater clicks on, hallway dark/empty. | Tight tense framing (`Dutch 6°–8°` during counting). Snap-cut `terror` eyes on step 7. Lamp clicks off → pitch-dark room → floor-level camera under bed watching bright yellow door crack + dark shadow dropping to peer in! | **TOTAL DEAD SILENCE (`1.2s`)** before step 7 → slow creaking stairs → lamp switch *click* → metallic doorknob straining against deadbolt → muffled shaking breath + distant shrill kitchen phone ring → heater hum relief. |
| **Act 5: Monday Sunrise & CCTV Twist** | 6:30 AM daylight → Grabs backpack, leaves keys on counter, pulls front door shut, runs to car → Drives to main road → Red light phone buzz: `$1,250` bank deposit + Arthur's text + **black-and-white hallway CCTV photo** → **FINAL SHOT (`2.8s`):** Grainy CCTV screen showing `mimic_narrator` crouched in the lit hallway outside the closed bedroom door with `uncannySmile` staring under the gap → **Hard cut to black (`0.35s` tail)**. | Bright crisp morning contrast (false sense of safety). Car interior + red traffic light glow. Close-up phone screen (`+$1,250` → Arthur text → full-frame CCTV reveal). | Subtle morning birds + car engine + phone buzz (`bzz-bzz`) → audio drops to faint CCTV static hum + 1 low eerie piano note → abrupt black cut (`<= 0.35s`). |
