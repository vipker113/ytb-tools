# Project Rules — `ytb-tools` & Stickman Explainer Studio

Always load and follow `.agents/rules/stickman-explainer-rules.md` whenever creating, scripting, illustrating, or rendering Stickman Explainer videos (8–12 minutes).

Key non-negotiable defaults:
1. **Canonical Stickman Avatar:** Read `public/stickman-avatar-master/reference_original_avatar.jpg`, `stickman_tall_poses_sheet1_4x2.jpg`, and `stickman_tall_poses_sheet2_4x2.jpg` (`1:3.1` tall lanky ratio, white round head with tilted yellow `?` sticky note on forehead, solid black oval dot eyes, long slender red necktie on thin black stick spine, long inverted-V stick legs, flat white oval hands/feet). Never use rigid OpenCV `cv2.circle`/`cv2.line` programmer art or chibi short-legged proportions.
2. **Script & Voiceover:** Sentence 1 (`0.0s`) must state the Thumbnail/Title Hook question directly. Write in a warm, witty, candid "chatting with a close friend" tone (never a dry teacher lecture) with explicit human pause and intonation markers (`[pause 0.3s]`, `[wry smile]`, `[lower voice]`, etc.).
3. **20s Pilot-First Gate:** Always let the user approve the script & voiceover first, then render the first 20–30 seconds for visual/audio inspection before full-length rendering.
