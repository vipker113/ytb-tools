# Kairo Spark — Full Project Context & New-Machine Handoff Guide

> **Mục đích file này:** Khi chuyển sang máy mới (hoặc mở một phiên AI mới), chỉ cần đưa file này + 2 file rule trong `.agents/rules/` là AI hiểu **100% ngữ cảnh, phong cách hình ảnh, chuẩn kịch bản, quy trình giọng đọc miễn phí, bộ upscale Real-ESRGAN 4× HD, cấu trúc repo và lịch sử các tập đã làm** mà không cần giải thích lại từ đầu.

---

## 1. Nhận diện kênh & Định hướng nội dung

- **Tên kênh:** **Kairo Spark** (YouTube US English, ngách 2D Stickman Explainer dài chuẩn **`6–7 phút` / `950–1,050 từ`**).
- **Kênh chuẩn tham chiếu (Benchmark):** *Ink Explainer* (`@inkexplainer96`) — category `People & Blogs`, phong cách vẽ 2D Adobe Flash / Adobe Animate phẳng, nhịp cắt nhanh theo từng mệnh đề, không hiệu ứng zoom/pan giả, không màu mè AI.
- **Linh vật độc quyền (`Sticky-Note Exec` — KHÔNG BAO GIỜ viết tên nội bộ này lên trong tranh):**
  - Đầu tròn màu trắng tinh `#FFFFFF` (tuyệt đối không phủ màu kem/sepia cổ điển lên đầu).
  - Thân người que **1 nét đen liền (`|`)**, tay chân 1 nét đen đậm đều (tuyệt đối KHÔNG vẽ áo trắng dạng hình hộp hay bầu dục).
  - **Đúng 2 phụ kiện nhận diện:**
    1. Cà vạt đỏ phẳng (`#E4442E`) treo từ cổ dọc theo nét thân đen.
    2. Mẩu giấy nhớ vuông màu vàng (`#FFE600`) dán trên trán, mang ký hiệu mực đen (`?`, `!`, `?!`, `zzz`, `X`).
- **Giọng văn & Tư duy kịch bản:** Đời thường, điềm tĩnh, có quan điểm rõ ràng như một người thật đang kể điều họ thực sự quan tâm — **chống 100% văn phong AI** (cấm câu đùa gượng, cấm ẩn dụ phần mềm/tech sáo rỗng, cấm cấu trúc 7 bước lặp đều, cấm câu dẫn lố `"And here's the crazy part..."`).

---

## 2. Cấu trúc Repository & 2 File Luật Vĩnh Viễn (BẮT BUỘC ĐỌC TRƯỚC KHI LÀM TẬP MỚI)

Dự án được lưu trên GitHub repo `git@github.com:vipker113/ytb-tools.git` với 2 nhánh:
- Nhánh **`science-knowledge`**: Repo cha `science-knowledge` (chứa `.agents/rules/`, font phụ đề, và submodule `ytb-tools`).
- Nhánh **`main`**: Submodule `ytb-tools` (chứa toàn bộ pipeline, sprites, SFX, Real-ESRGAN weights, voice mẫu & episodes).

```text
science-knowledge/
├── KAIRO_SPARK_PROJECT_CONTEXT.md          # File ngữ cảnh tổng hợp này (cũng mirror trong ytb-tools/)
├── .agents/rules/
│   ├── kairo-stickman-style.md             # 18 luật hình ảnh, phụ đề, SFX quản trị, QA, thumbnail & cleanup
│   └── kairo-script-and-voice.md           # Bộ Human Writing Standard (6-7p) & 5 cổng kiểm duyệt kịch bản chống AI
└── ytb-tools/                              # Submodule chính tự chứa 100% production pipeline Kairo Spark
    ├── .venv-chatterbox/                   # 1 môi trường Python duy nhất (Chatterbox TTS + Real-ESRGAN MPS + faster-whisper + Pillow)
    ├── public/kairo-stickman/
    │   ├── flash-pack/                     # 12 sprite PNG trong suốt + 2 ảnh benchmark khóa phong cách 2D Flash
    │   ├── handdrawn-pack/                 # Bộ vector PyCairo
    │   ├── fonts/BeVietnamPro-Bold.ttf     # Font phụ đề pow_studio cinema_boxless
    │   ├── voice/ref_kairo_voice_12s.wav   # File giọng mẫu 12s chuẩn Kairo Spark để Chatterbox clone
    │   └── sfx/                            # 148 file MP3 độc nhất (94 đã nghe duyệt VERIFIED_CLEAN) + sfx_catalog.json
    ├── scripts/
    │   ├── kairo_chatterbox_tts.py         # TTS local miễn phí (MPS + tự động cắt khoảng lặng chết)
    │   ├── kairo_realesrgan_hd.py          # Upscale neural Real-ESRGAN x4v3 -> 1080p .jpg (q=95, 4:4:4) siêu nét, nhẹ 8×
    │   ├── kairo_flash_sprite_extractor.py # Tách sprite RGBA trong suốt từ sheet nhân vật
    │   ├── kairo_stickman_assets.py        # Bộ tiện ích vector stickman
    │   └── models/
    │       ├── realesr-general-x4v3.pth    # Weights Real-ESRGAN 4× sắc nét
    │       └── realesr-general-wdn-x4v3.pth# Weights Real-ESRGAN 4× khử nhiễu JPEG
    └── episodes/
        ├── pilot-01-why-5-days/            # Tập #1 (HOÀN TẤT 100%, đã dọn gọn ~84 MB)
        ├── ep-02-pointless-lies/           # Tập #2 (HOÀN TẤT 100%, đã dọn gọn ~84 MB)
        ├── ep-03-stop-overthinking/        # Tập #3 v3 Master (HOÀN TẤT 100%, đã dọn gọn ~88 MB)
        └── ep-04-how-qr-codes-work/        # Tập #4 Master (HOÀN TẤT 100%, đã dọn gọn ~74 MB)
```
            ├── ep02_thumbnail_final.jpg
            └── YOUTUBE_UPLOAD_INFO.md
```

> **Lưu ý git:** Các file nặng dẫn xuất (`.mp4`, `.wav` từng đoạn, `.mp3` full mix, `frames*/`, `scenes*/`, `.venv-chatterbox/`, `mcp-servers/`) được `.gitignore` để repo nhẹ và sạch. Toàn bộ tài sản cốt lõi (rules, scripts, 44 SFX, sprites, weights Real-ESRGAN, `ref_kairo_voice_12s.wav`, kịch bản, `.srt`, thumbnails, `YOUTUBE_UPLOAD_INFO.md`) đều đã được commit đầy đủ.

---

## 3. Các Tập Đã Sản Xuất (Episode Tracker)

| Tập | Chủ đề / Tiêu đề đề xuất | Thời lượng | Trạng thái | Ghi chú kỹ thuật |
| :--- | :--- | :--- | :--- | :--- |
| **Ep #1** | *Why Do We Work 5 Days a Week?* | `9m 01.5s` (`541.48s`) | **100% Ready to Publish** | 140 cảnh vẽ 2D Flash, 234 khung hình, 57 SFX, Thumbnail Variant 1 (`WHY DO WE HAVE TO WORK / 5 DAYS A WEEK?!`). |
| **Ep #2** | *Why Do We Lie For No Reason?* (`ep-02-pointless-lies`) | `7m 56.8s` (`476.80s`) | **100% Ready to Publish** | Kịch bản chuẩn Human Writing Standard (4 nghiên cứu: DePaulo 1996, Feldman 2002, Sharot & Garrett 2016, Aldert Vrij); giọng **Chatterbox TTS local miễn phí** clone từ `ref_kairo_voice_12s.wav`; **88 cảnh sáng tạo độc lập upscale Real-ESRGAN 4× HD (`dn=0.55`)**; **0% PIL AI slop** (bong bóng thoại vẽ tay trong tranh); `165` khung hình + `74` SFX; Thumbnail Variant 1 (`WHY DO WE LIE / FOR NO REASON?!`). |
| **Ep #3** | *How to Actually Stop Overthinking* (`ep-03-stop-overthinking`) | `8m 20.8s` (`500.75s`) | **100% Ready to Publish** | Kịch bản chuẩn Human Writing Standard (5 nghiên cứu thật: Wegner 1987 White Bear, Nolen-Hoeksema Rumination, Zeigarnik 1927 + Masicampo & Baumeister 2011, Borkovec 1983 Worry Time, Kross 2014 Distanced Self-Talk); giọng Chatterbox TTS local miễn phí; **52 cảnh sáng tạo độc lập upscale Real-ESRGAN 4× HD (`dn=0.55`)**; **0% PIL AI slop**; `159` khung hình + `47` SFX; Thumbnail Variant 1 (`HOW TO ACTUALLY / STOP OVERTHINKING!`). |

---

## 4. Pipeline Sản Xuất Chuẩn Mới Nhất (Áp dụng từ Tập #2 trở đi)

1. **Bước 1 — Kiểm duyệt kịch bản (`kairo-script-and-voice.md`):**
   - Chạy qua 5 cổng Anti-AI: không punchline cưỡng ép, không ẩn dụ tech/software, không lặp nhịp 7 bước, không câu transition lố, không spam thẻ `[pause 0.3s]`.
   - Độ dài lý tưởng: `1,250 – 1,450` từ (`~8 – 9.5 phút`).
2. **Bước 2 — Giọng đọc 100% miễn phí bằng Chatterbox TTS (`gen_ep02_full_voice.py`):**
   - Dùng file giọng mẫu khóa chuẩn: `ytb-tools/episodes/pilot-01-why-5-days/audio/ref_kairo_voice_12s.wav`.
   - Tham số khóa chất giọng đã được duyệt: `exaggeration = 0.52 – 0.64`, `cfg_weight = 0.40`, `sr = 24000`, chuẩn hóa `-14.0 LUFS` (`loudnorm=I=-14.0:TP=-1.2:LRA=11`).
   - Chia thành ~55–65 câu/đoạn ngắn, cache từng `seg_XX.wav` để có thể resume nếu ngắt giữa chừng.
   - Chạy `faster_whisper` (`base.en`, `int8`) xuất word-level timestamps (`*_words.json`).
3. **Bước 3 — Vẽ hình ảnh 2D Adobe Flash sáng tạo & ZERO PIL Slop (`kairo-stickman-style.md`):**
   - Tham chiếu phong cách khóa: `ytb-tools/public/kairo-stickman/flash-pack/reference_flash_scenes_locked.jpg`.
   - **CẤM TUYỆT ĐỐI:** thẻ chữ PIL (`make_stamp_card`, `make_split_card`), badge PIL (`+badge:`), bong bóng thoại PIL (`+bubble`, `+bubble_right`), dấu `X`/`✓` dán bằng PIL. Mọi bong bóng thoại, biển hiệu, ký hiệu đều vẽ tự nhiên ngay trong tranh 2D Flash!
   - Khuyến khích sáng tạo mạnh về ẩn dụ thị giác (bập bênh, tường gạch, sân tennis tin nhắn, não fMRI phát sáng, tung hứng 2 quyển sách, bảng điều tra dây đỏ, bìa các-tông...).
   - Vẽ ~18–22 bảng 2×2 (72–88 cảnh độc lập) song song nhiều luồng + 1 Thumbnail 16:9 full-bleed (để trống 32% phía trên cho chữ 3D Variant 1).
4. **Bước 4 — Làm nét chuẩn vector 1080p HD bằng Real-ESRGAN 4× (`kairo_realesrgan_hd.py`):**
   - Cắt các ô nguyên bản vào `scenes_raw/`, chạy `kairo_realesrgan_hd.py --dn 0.55` (pha 45% `realesr-general-x4v3.pth` + 55% `realesr-general-wdn-x4v3.pth` → phóng 4× khử sạch nhiễu JPEG và làm sắc nét đường viền đen rồi Lanczos về `1920×1080`). Chạy trên Apple Silicon MPS chỉ mất `~0.38s/ảnh`!
5. **Bước 5 — Kiểm duyệt trực quan bắt buộc (Rule 13) → Trộn SFX → Xuất Master MP4:**
   - Chạy `--frames-only` để xuất phụ đề `pow_studio` `cinema_boxless` (`y = 918`, `BeVietnamPro-Bold 52px`, highlight vàng kim `#FFDE76`, bóng Gaussian, không hộp nền) + file `.srt` + bảng contact sheet từng Act (`verify_act_1_sheet.jpg` ...).
   - **BẮT BUỘC mở mắt kiểm tra 100% contact sheet** trước khi chạy `--encode` (`libx264`, `CRF 16`, `30fps`, `yuv420p`, `+faststart`, AAC `48kHz 192k`, trộn SFX từ `public/kairo-stickman/sfx/` ở `-16dB` đến `-20dB`, master `-14.0 LUFS`).
6. **Bước 6 — Thumbnail Variant 1 & Metadata chuẩn Ink Explainer (Rule 15 & 16):**
   - Chữ 3D `Arial Black` dày viền đen đổ bóng: Dòng 1 Trắng `#FFFFFF`, Dòng 2 Vàng `#FFE819` + Đỏ cam `#FF5C48`.
   - Danh mục YouTube: `People & Blogs`, mô tả ngắn gọn kèm `Time stamps👇🏾`, credit `🎨 Animation by Kairo Spark`, tags tập trung ngách `stickman explainer`.

---

## 5. Hướng Dẫn Cài Đặt Nhanh Trên Máy Mới (macOS Apple Silicon / Linux)

```bash
# 1. Clone repo cha (nhánh science-knowledge) kèm submodule ytb-tools (nhánh main)
git clone -b science-knowledge --recurse-submodules git@github.com:vipker113/ytb-tools.git science-knowledge
cd science-knowledge

# Nếu đã clone rồi thì cập nhật cả repo cha + submodule:
git pull github-ytb science-knowledge && git submodule update --init --recursive

# 2. Cài FFmpeg (macOS)
brew install ffmpeg

# 3. Tạo venv cho Chatterbox TTS + Real-ESRGAN 4x (yêu cầu Python 3.11)
cd ytb-tools
uv venv .venv-chatterbox --python 3.11   # hoặc python3.11 -m venv .venv-chatterbox
uv pip install --python .venv-chatterbox/bin/python chatterbox-tts==0.1.7 torch==2.6.0 torchaudio==2.6.0 soundfile pillow numpy faster-whisper
```

> **Mẹo fix lỗi đã biết cho Chatterbox trên macOS MPS** (đã được code sẵn trong `ytb-tools/scripts/kairo_chatterbox_tts.py`):
> - Patch `torch.load` với `map_location=torch.device("mps")`.
> - Nếu `perth.PerthImplicitWatermarker is None`, gán fallback `perth.PerthImplicitWatermarker = perth.DummyWatermarker`.

---

## 6. Nâng Cấp Tương Lai Đã Kiểm Chứng (Tùy chọn: Google Flow MCP — 70/30 Hybrid Animation)

Chủ kênh có tài khoản **Google AI ULTRA (25,000 credits/tháng)** và đã test thành công tích hợp **Google Flow MCP** (`Mitanshp5/Google-Flow_MCP` v1.1.0) tạo clip hoạt hình 2D Flash `Omni 1.2 Flash` (`720p`, `8s`, `24 credits/clip`, giữ nguyên 100% nét stickman không bị méo hình!):

- **Cài trên máy mới (khi cần dùng cảnh động):**
  ```bash
  mkdir -p ytb-tools/mcp-servers && cd ytb-tools/mcp-servers
  git clone https://github.com/Mitanshp5/Google-Flow_MCP.git
  cd Google-Flow_MCP && npm install && npm run build
  ```
- **Lưu ý vận hành đã test thực chiến:**
  1. Chrome 136+ trên macOS chặn `--remote-debugging-port=9222` trên thư mục profile gốc → dùng script `ytb-tools/scripts/start_flow_profile5.sh` (tự copy profile sang `/tmp/chrome-flow-profile5-cdp`).
  2. Luôn mở URL kèm `/u/<account_index>/?hl=en` để giao diện tiếng Anh cho Playwright selector chạy 100%.
  3. Tài khoản ULTRA mặc định mở panel `Flow Agent` bên phải → cần tắt `Flow Agent` để lộ thanh tạo video trực tiếp (`Video · 720p · 8s · 16:9 · x1`).
  4. Dùng `reference_images` (chế độ Ingredients) với model `Omni 1.2 Flash` + prompt khóa: `"Flat 2D Adobe Flash stickman animation starting exactly from the reference frame, locked tripod camera, zero camera zoom or pan, crisp black outlines and solid flat colors, zero 3D shading..."`.

---

## 7. Prompt Khởi Động Nhanh Khi Chuyển Sang Máy Mới (Copy & Paste)

> *"Hãy đọc [KAIRO_SPARK_PROJECT_CONTEXT.md](KAIRO_SPARK_PROJECT_CONTEXT.md), [.agents/rules/kairo-stickman-style.md](.agents/rules/kairo-stickman-style.md), và [.agents/rules/kairo-script-and-voice.md](.agents/rules/kairo-script-and-voice.md) để nắm toàn bộ ngữ cảnh kênh YouTube stickman **Kairo Spark** (đã hoàn thành Tập #1 & Tập #2). Giờ hãy giúp tôi sản xuất **Tập #3** về chủ đề: `[nhập chủ đề]` theo đúng chuẩn Human Writing Standard + Chatterbox TTS local + 2D Flash sáng tạo + Real-ESRGAN 4× HD (0% PIL slop)."*

---

## 8. Thử Nghiệm Linh Vật 3D — Gấu Kairo (three.js, đang phát triển)

> **Agent mới làm phần 3D: đọc [ytb-tools/docs/KAIRO_3D_HANDOFF.md](ytb-tools/docs/KAIRO_3D_HANDOFF.md) trước** (trạng thái mới nhất v6, bản đồ file, quy trình chạy, quy tắc, việc tiếp theo), sau đó đọc `ytb-tools/docs/KAIRO_3D_PRODUCTION_STANDARD.md`.

Benchmark: `@RicksClips3000` (Shorts hoạt hình 3D toon). Chi tiết phân tích, tỉ lệ, thư viện dáng: [ytb-tools/docs/KAIRO_3D_CHARACTER_SPEC.md](ytb-tools/docs/KAIRO_3D_CHARACTER_SPEC.md).

- **Nhân vật:** Gấu trúc toon (đầu tròn trắng, tai/vai đen, cà vạt), **mặt vẽ kiểu meme "gấu trúc cười Trung Quốc"** — khuôn mặt vẽ gốc trên CanvasTexture, KHÔNG dùng ảnh người thật. 16 biểu cảm meme + 16 biểu cảm hoạt hình, 20 dáng (15 tĩnh + talk/walk/run/wave/cheer), giấy note `? ! ?! zzz X`.
- **Code** (`ytb-tools/public/kairo-stickman/3d/`): `kairo3d.js` (toon shading, rig khớp, controller dáng/biểu cảm, người que), `mascot-bear.js` (thân gấu), `face-meme.js` (mặt meme), `index.html` (viewer: chọn nhân vật/dáng/biểu cảm, xuất PNG/GLB, sheet), `render.html` (cảnh test 16:9 15s có timeline + camera).
- **Xem:** `python3 -m http.server 8765 --directory ytb-tools/public/kairo-stickman/3d` → `http://localhost:8765/` (không mở bằng `file://`, ES module bị chặn).
- **Render video:**
  ```bash
  node ytb-tools/scripts/render_bear_3d.mjs <framesDir>            # Playwright headless, 450 frame JPEG
  ytb-tools/scripts/encode_bear_3d.sh <framesDir> <out.mp4> ytb-tools/episodes/test-gau-kairo-3d/sfx_cues_v2_meme.txt
  ```
  File cue: mỗi dòng `file|giây_bắt_đầu|gain_dB|độ_dài_tối_đa` (đường dẫn tương đối `public/kairo-stickman/sfx`). Đổi âm thanh chỉ cần sửa cue rồi encode lại, không cần render lại hình.
- **SFX meme:** 18 file Mixkit trong `sfx/mixkit/` (giấy phép Mixkit: dùng thương mại, không cần ghi nguồn, không phân phối lẻ) — trạng thái `MACHINE_CHECKED_PENDING_EAR_AUDITION`, phải nghe duyệt trước khi dùng cho tập thật. `56_vine_boom.mp3`, `yeah-boy.mp3` chưa rõ nguồn bản quyền → thay bằng Mixkit nếu kiếm tiền.
- **Trạng thái (01/12/2026):** bản mới nhất là v6 `episodes/test-gau-kairo-3d/v6/gau_kairo_story_v6_16x9.mp4` (52.5 giây, trang render `story_v6.html`; kịch bản 152 từ kết bằng "…including Tony.", Tony có giọng riêng, đạo cụ gắn vào khớp tay, nhạc 3 tâm trạng có cú tắt nhạc, foley tự tổng hợp, làm theo quy ước v2.0). Người dùng chưa duyệt. Chi tiết trong file handoff.

---

## 9. Nhánh Mới: Hoạt Ảnh 3D Kinh Dị Dài `3–5 Phút` — Phong Cách `RicksClips3000` (02/12/2026)

> **Agent trên máy Mac tiếp tục render tập kinh dị đầu tiên: đọc [docs/KAIRO_3D_HORROR_HANDOFF.md](docs/KAIRO_3D_HORROR_HANDOFF.md) trước tiên**, sau đó đọc `episodes/horror-01-house-sitting-rules/PRODUCTION_SPEC.md`, `episodes/horror-01-house-sitting-rules/script_en_final.txt` và `.agents/rules/horror-storytelling-editor.md`.

- **Định hướng:** Dùng lõi `three.js` sẵn có (`public/kairo-stickman/3d/kairo3d.js`, `characters.js`, `acting.js` — nhân vật người đầu tròn trắng phong cách `@RicksClips3000`, **bỏ giấy nhớ vàng**) làm truyện kinh dị dài **`3–5 phút`** (US English, *Rules Horror / True Scary Stories*, 0% gore, an toàn kiếm tiền).
- **Tập 1 đã khóa kịch bản 100% (`episodes/horror-01-house-sitting-rules/`):** *"I Was Paid $2,500 to House-Sit for 3 Nights — With 4 Rules"* — đã qua đầy đủ 10 chuẩn biên tập (`horror-storytelling-editor.md`), Continuity Audit 6 chiều và tối ưu giọng kể American English tự nhiên.
- **Tài liệu đi kèm:**
  - Handoff chi tiết & lệnh/prompt chạy trên Mac: [docs/KAIRO_3D_HORROR_HANDOFF.md](docs/KAIRO_3D_HORROR_HANDOFF.md)
  - Luật biên tập kinh dị 10 mục: [.agents/rules/horror-storytelling-editor.md](.agents/rules/horror-storytelling-editor.md)
  - Nghiên cứu thị trường kênh 3D dài & kinh dị hoạt hình (`01/12/2026`): [docs/LONGFORM_3D_YOUTUBE_RESEARCH.md](docs/LONGFORM_3D_YOUTUBE_RESEARCH.md)
  - Kịch bản & spec Tập 1: `episodes/horror-01-house-sitting-rules/{script_en_final.txt, script_vi_parallel.md, PRODUCTION_SPEC.md}`.
