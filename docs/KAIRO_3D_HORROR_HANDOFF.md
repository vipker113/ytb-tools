# Kairo Spark 3D Horror — Mac Handoff Context (Bàn giao sang máy Mac để Render)

> **Cập nhật lần cuối:** `02/12/2026` — Đã chốt hoàn chỉnh kịch bản Tập 1 Kinh dị `3–5 phút` phong cách **`RicksClips3000`** + luật biên tập kinh dị 10 mục + bản thiết kế sản xuất 3D.
> **Đọc theo thứ tự trên máy Mac:**
> 1. File này (`docs/KAIRO_3D_HORROR_HANDOFF.md`).
> 2. `episodes/horror-01-house-sitting-rules/PRODUCTION_SPEC.md` & `episodes/horror-01-house-sitting-rules/script_en_final.txt` (kịch bản Tiếng Anh US đã khóa 100%, đã qua Continuity Audit & US Spoken Optimization).
> 3. `.agents/rules/horror-storytelling-editor.md` (10 chuẩn biên tập truyện kinh dị chống AI slop).
> 4. `docs/KAIRO_3D_PRODUCTION_STANDARD.md` & `docs/KAIRO_3D_HANDOFF.md` (quy ước 3D v2.0, 7 cổng kiểm duyệt, kiến trúc `kairo3d.js` + `characters.js` + `audit_3d_scene.mjs`).
> 5. `docs/LONGFORM_3D_YOUTUBE_RESEARCH.md` (số liệu thị trường kênh 3D dài `01/12/2026`).

---

## 1. Hướng Đi Đã Chốt Với Chủ Kênh (`02/12/2026`)

- **Phong cách hình ảnh:** Hoạt ảnh 3D toon giống **`@RicksClips3000`** (đầu cầu trắng bóng, mắt chấm đen + lông mày biểu cảm, thân áo 3D toon, tay chân que đen, viền mực *inverted hull* — **dùng nhân vật người từ `public/kairo-stickman/3d/characters.js`, KHÔNG dán giấy nhớ vàng, KHÔNG dùng mặt meme gấu hài** để giữ trọn không khí kinh dị nghiêm túc).
- **Chủ đề & Định dạng:** Truyện kinh dị **Rules Horror / True Scary Stories** dài **`3–5 phút`** (`16:9` ngang, `1920×1080 @ 30fps`), tiếng Anh Mỹ ngôi thứ nhất, 100% an toàn kiếm tiền (*Zero Gore* — đánh vào tâm lý, ánh sáng tối/sương mù, khoảng lặng và cú twist).
- **Kênh đối thủ đã kiểm chứng trực tiếp qua YouTube Data API v3 (`01/12/2026`):**
  - `@LlamaArts` (`2.57M` subs, `325M` views, trung vị `594K`/video)
  - `@WanseeEntertainment` (`1.84M` subs, `517M` views, tập lẻ `4m35s` đạt `658K` views)
  - `@HorrorShortsParty` (`1.71M` subs, `369M` views, trung vị `472K`/video)
  - `@IMRScaryTales` (`1.25M` subs, `312M` views), `@MJVAnimations` (`608K` subs, `132M` views), `@BroccoliAnimations` (`257K` subs, `51.8M` views).

---

## 2. Trạng Thái Hiện Tại Của Tập 1 (`episodes/horror-01-house-sitting-rules/`)

- ✅ **Đã hoàn thành 100%:**
  - Kịch bản Tiếng Anh US hoàn chỉnh: `episodes/horror-01-house-sitting-rules/script_en_final.txt` (đã qua đủ 10 bước biên tập, Continuity Audit 6 chiều và Spoken American English Audit — không còn lỗi đèn pin thừa, đã khóa góc camera hành lang nhìn thẳng cửa phòng ngủ + cầu thang, đã có đủ nhịp 2:15 AM cả 3 đêm, đã chỉnh Rule 1 nhất quán với việc tắt đèn ngủ đêm 3, đã chỉnh tin nhắn Arthur logic 100%).
  - Bản dịch song song Tiếng Việt: `episodes/horror-01-house-sitting-rules/script_vi_parallel.md`.
  - Spec sản xuất 5 hồi, mặt bằng nhà, dàn nhân vật & sound design: `episodes/horror-01-house-sitting-rules/PRODUCTION_SPEC.md`.
- ⏳ **Việc cần làm ngay trên máy Mac (theo quy tắc Pilot-First):**
  1. **Bước 1 — Tạo Voiceover & Word Timestamps (`gen_voice_horror01.py`):**
     - Dùng `.venv-chatterbox/bin/python` trên Apple Silicon MPS (nhanh gấp 10× Windows CPU!).
     - Đọc `episodes/horror-01-house-sitting-rules/script_en_final.txt`, chia chunk theo đoạn văn, chỉnh Chatterbox **`exaggeration = 0.36 – 0.45`**, **`cfg_weight = 0.42`** (trầm, điềm tĩnh, tự nhiên kiểu kể chuyện thật — KHÔNG nói nhanh dồn kiểu Shorts hài!), chèn đúng khoảng lặng kinh dị (`0.45s` giữa từng tiếng đếm `1..6`, **`1.2s` Dead Silence** trước `"Seven."`).
     - Dùng riêng 1 giọng hơi trầm/mệt + lọc nhẹ qua cửa gỗ (`lowpass=f=1800`) cho câu thoại giả giọng Arthur ngoài cửa đêm 2.
     - Chạy `faster-whisper` (`base.en`, `int8`) xuất `public/kairo-stickman/3d/story-data/horror01_rules.json` (word timestamps + envelope + `events` cho 5 hồi).
  2. **Bước 2 — Nâng cấp lõi `three.js` cho Kinh Dị (`public/kairo-stickman/3d/`):**
     - `kairo3d.js`: thêm 4 biểu cảm kinh dị (`uneasy`, `dread`, `terror`, `uncannySmile` không chớp mắt).
     - `acting-horror.js`: thêm các dáng `checkPhoneBed`, `reachDeadbolt`, `peepholeLean`, `backAwayQuiet`, `bedSitTense`, `switchLampOff`, `underBedHide`, `crouchPeerDoor`, `stiffPorchStand`.
     - `scenes-horror/house_interior.js`: dựng 1 căn nhà nối liền 3 khu (Bếp + điện thoại đen cạnh tủ; Hành lang gỗ + cửa chính có mắt thần + cầu thang lên tầng 2 + camera trắng góc trần đầu hành lang chĩa thẳng cầu thang & cửa phòng ngủ; Phòng ngủ tầng trệt có giường chừa gầm + đèn ngủ vàng + khe cửa sáng + rèm cửa sổ).
     - `horror_01.html`: trang render 16:9 bám `story-data/horror01_rules.json` (hỗ trợ `?preview=1`, `?at=`, `?sheet=`, `?render=1`, `?start=&end=` để render song song).
  3. **Bước 3 — Dựng Pilot `45–60 giây` trước (Đêm 2 Soi mắt thần + Điện thoại chết HOẶC Đêm 3 Bước thứ 7 + Gầm giường + Twist CCTV):**
     - Chạy `node scripts/audit_3d_scene.mjs` (đảm bảo vượt qua đủ 7 cổng kiểm duyệt v2.0: không xuyên hình, không đạo cụ bay, sạch vùng phụ đề, soi cận 1:1).
     - Sinh âm thanh kinh dị (`gen_horror_audio_01.py`: tiếng máy sưởi tắt *tạch*, mưa nền, 6–7 bước chân gỗ, chuông điện thoại bàn cơ học, tiếng tay nắm đồng xoay, **Dead Silence 1.2s**, drone trầm nhẹ) → encode pilot `.mp4` (`-14.0 LUFS`) để chủ kênh duyệt chất kinh dị.
  4. **Bước 4 — Render Full Tập 1 (`~5 phút`, `~9,000 frames`) bằng Playwright đa luồng (`4–6 workers`):**
     - Chia khoảng frame song song trên máy Mac (`render_bear_3d.mjs` mở rộng hỗ trợ `--start` / `--end`) → ghép FFmpeg → đo `ebur128` (`-14.0 ± 0.5 LUFS`, `TP <= -1.0 dBFS`) + tạo Thumbnail 16:9.

---

## 3. Lệnh Đồng Bộ Nhanh Trên Máy Mac Sáng Mai

```bash
cd /Applications/code/science-knowledge/ytb-tools
git pull origin main
```

---

## 4. Prompt Khởi Động Nhanh Cho Agent Trên Máy Mac (Copy & Paste)

> *"Hãy đọc `docs/KAIRO_3D_HORROR_HANDOFF.md`, `episodes/horror-01-house-sitting-rules/PRODUCTION_SPEC.md`, `episodes/horror-01-house-sitting-rules/script_en_final.txt` và `docs/KAIRO_3D_PRODUCTION_STANDARD.md`. Kịch bản Tập 1 kinh dị 3D phong cách RicksClips3000 ('House-Sitting 4 Rules') đã được duyệt và kiểm tra nhất quán 100%. Hãy bắt đầu bước 1 & bước 2 trên máy Mac: thu giọng đọc thử bằng Chatterbox MPS + căn mốc `faster-whisper`, sau đó nâng cấp lõi `three.js` (`kairo3d.js`, `acting-horror.js`, `house_interior.js`, `horror_01.html`) và render bản Pilot 45–60 giây qua đủ 7 cổng kiểm duyệt để tôi duyệt trước khi render trọn tập. Trả lời tôi bằng tiếng Việt."*
