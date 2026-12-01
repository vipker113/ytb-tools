# Kairo Spark 3D — Handoff Context (đọc file này trước khi làm tiếp)

> File bàn giao cho agent khác. Cập nhật lần cuối: **01/12/2026 — trạng thái v6**.
> Đọc theo thứ tự:
> 1. File này.
> 2. `docs/KAIRO_3D_PRODUCTION_STANDARD.md` (bộ quy ước sản xuất v2.0 và 7 cổng kiểm duyệt) cùng luật cứng `.agents/rules/kairo-3d-production.md` trong repo cha.
> 3. `docs/KAIRO_3D_CHARACTER_SPEC.md` (phân tích kênh mẫu, lịch sử v1–v6, mục 9 cho v5/v6).
> 4. `KAIRO_SPARK_PROJECT_CONTEXT.md` (bối cảnh kênh).
>
> Repo: submodule `ytb-tools` (`git@github.com:vipker113/ytb-tools.git`, nhánh `main`) nằm trong repo cha `science-knowledge`. Repo cha push lên remote `github-ytb`, nhánh `science-knowledge`.

---

## 1. Mục tiêu

Chuyển kênh **Kairo Spark** (YouTube, tiếng Anh Mỹ, giải thích khoa học đời thường) từ dạng người que 2D sang **phim hoạt hình 3D dựng bằng three.js**, render tất định (cùng đầu vào luôn ra cùng khung hình).

- **Linh vật:** **Gấu Kairo**, gấu trúc toon có **mặt kiểu meme "gấu trúc cười"**. Mặt vẽ gốc bằng canvas, **không dùng ảnh người thật**. Gấu luôn đeo cà vạt đỏ `#E4442E` và dán giấy nhớ vàng `#FFE600` trên đầu.
- **Kênh mẫu:**
  - **@RicksClips3000:** đầu bóng trắng, truyện kể khoảng 200 từ/phút, mỗi shot 1–2 giây, camera luôn chuyển động.
  - **@Timeless_Momentz:** cử chỉ đổi liên tục, dáng toàn thân mạnh, nhân vật phụ có trang phục riêng, âm nền chạy liên tục.
  - Từ v5 có tham khảo thêm @zackdfilms và @comicronn (xem `KAIRO_3D_PRODUCTION_STANDARD.md`).
- **Công thức kịch bản 5 nhịp:**
  1. Hook là một hành động lạ, tắt tiếng vẫn hiểu.
  2. Đặt bối cảnh và cái giá phải trả.
  3. Bị chế giễu, tưởng như sai thật.
  4. Dấu hiệu lạ, rồi cắt sang hình giải thích 3 bước.
  5. **Kết ngay tại cao trào**, đuôi sau âm tiết cuối không quá 0.4 giây.

## 2. Trạng thái hiện tại

- **Bản mới nhất: v6**
  - File: `episodes/test-gau-kairo-3d/v6/gau_kairo_story_v6_16x9.mp4`, 16:9, **52.5 giây**, truyện "Salt on ice", bản "Zero-Defect Viral Cut".
  - Trang render: `public/kairo-stickman/3d/story_v6.html`.
  - mp4 và wav bị gitignore nên không có trên GitHub, phải tạo lại theo mục 4.
- **Lịch sử các bản:**

  | Bản | Trang render | Nội dung |
  | :--- | :--- | :--- |
  | v1–v2 | `render.html` | Một bối cảnh, không giọng kể; v2 thay SFX meme |
  | v3 | `story.html` | Dạng truyện: giọng kể 95 từ, 19 shot, phụ đề, nhạc nền |
  | v4 | `story.html` | Diễn xuất theo từng từ (`ACTS`), nhân vật phụ có trang phục, người đi đường, âm nền |
  | v5 | `story_v5.html` | Nhạc và foley tự tổng hợp theo từng cảnh, dữ liệu `icecream_v5.json`. Soi cận từng pixel v5 phát hiện lỗi: đạo cụ bay, nước xuyên xô, xô đâm nhiệt kế, chữ `--20`, bánh xe che biển, xô súp vẫn còn đá. Từ đó viết ra bộ quy ước v2.0 |
  | **v6** | `story_v6.html` | Viết lại theo quy ước v2.0 (chi tiết bên dưới) |

- **Thay đổi chính ở v6:**
  - **Kịch bản mới** 152 từ, 14 đoạn, kết bằng "…including Tony." (Tony tím tái đứng xếp hàng ở xe Kairo, tay cầm 1 đô).
  - **Tony có giọng riêng** (trầm, đắc ý) cho câu "Salt melts ice, [nghỉ 0.19 giây] genius!".
  - Các khoảng nghỉ hài: 0.24 giây trước "By noon…", 0.32 giây sau "with a straw", 0.26 giây trước "including Tony".
  - **Đạo cụ cầm tay gắn vào khớp tay** `sockets.handR` / `sockets.handL` (sai số tối đa 0.015 m).
  - **Không xuyên hình:** bánh xe không che biển, nhiệt kế không chạm xô, đứa trẻ không đâm vào xe.
  - **Vật lý đúng:** nước trong xô dùng bán kính hình nón cụt; xô của Tony tan thành súp hồng; muối hạt 1.1 cm; nhiệt kế ghi +20 / 0 / −20 °C sạch sẽ.
  - Nhũ băng dùng LatheGeometry vát mép; hơi lạnh dạng billboard mềm.
  - **Vùng cấm phụ đề:** mặt, biển hiệu và đạo cụ chính luôn nằm trên 80% chiều cao khung.
  - **Nhạc có 3 tâm trạng** sinh từ mốc thời gian:
    - Phố vui (pizzicato và marimba), có hạ −7 dB ở câu của Tony.
    - Bí ẩn (nhịp đập và celesta).
    - **Tắt nhạc hoàn toàn** ở đoạn "pink soup — with a straw", chỉ còn một tiếng "bloop".
    - Hợp âm Cmaj9 vui khi mọi người xếp hàng.
    - Phanh nhạc 0.18 giây rồi một nốt pizzicato chốt ở "…including Tony.".
  - **Foley tự tổng hợp:** lắc muối, giọt súp. Âm nền phố chạy suốt.
  - QA sheet và ảnh cận 1:1 nằm ở `episodes/test-gau-kairo-3d/v6/qa_sheets/`.
- **Người dùng chưa duyệt v6.** Góp ý gần nhất của người dùng (trước v4) là biểu cảm và hành động còn "đơ".
- **Git:** mọi thứ đến v6 đã được commit và push. Chỉ commit hoặc push khi người dùng yêu cầu.

## 3. Bản đồ file (trong `ytb-tools/`)

| File | Vai trò |
| :--- | :--- |
| `public/kairo-stickman/3d/kairo3d.js` | Lõi dùng chung: chất liệu toon, viền đen (inverted hull), mặt vẽ canvas, người que, **khớp tay `sockets.{head, handR, handL}`**, **bộ điều khiển `attachController`**, thư viện dáng `POSES`. |
| `public/kairo-stickman/3d/mascot-bear.js` | Thân Gấu Kairo, `createBear({ face: 'meme' \| 'cartoon' })`. |
| `public/kairo-stickman/3d/face-meme.js` | Mặt meme: 16 biểu cảm, `drawMemeFace`. |
| `public/kairo-stickman/3d/acting.js` | 21 dáng diễn đăng ký vào `POSES`: cử chỉ khi nói và phản ứng toàn thân. |
| `public/kairo-stickman/3d/characters.js` | `createPerson(opts)` và `CAST`: 10 nhân vật phụ có tóc, mũ, ria, kính, tạp dề, váy, vóc dáng. |
| `public/kairo-stickman/3d/story_v6.html` | **Trang render hiện tại (v6).** Bối cảnh phố, hai xe kem, mặt cắt xô, `SHOTS`, `ACTS`, phụ đề. Mặc định nạp `story-data/icecream_v6.json`; dùng `?data=<tên>` để chọn dữ liệu khác. |
| `public/kairo-stickman/3d/story_v5.html`, `story.html` | Bản v5 và v3/v4, giữ để so sánh. `story.html` ghi cứng `icecream.json`. |
| `public/kairo-stickman/3d/story-data/icecream_v6.json` | 161 từ có mốc thời gian, đường âm lượng theo khung hình, `voiceDur` 52.1 giây, **`events`** (mốc từng nhịp: `tony_start`, `weird_start`, `diagram_start`, `soup_start`, `queue_start`, `including_tony_start`…) và **`chunks`** (khoảng thời gian của từng đoạn). |
| `public/kairo-stickman/3d/index.html` | Trình xem tương tác: chọn nhân vật, dáng, biểu cảm; xuất PNG/GLB. |
| `public/kairo-stickman/3d/cast.html` | Xếp hàng toàn bộ `CAST` để kiểm tra tạo hình (`?pose=laughDoubled`). |
| `scripts/render_bear_3d.mjs` | Chromium headless (Playwright) gọi `window.renderFrame(i)` và ghi ra `f_0000.jpg…`. |
| `scripts/audit_3d_scene.mjs` | **Cổng kiểm duyệt 1A/1B/1C và 2A/2B tự động:** khoảng cách camera, khớp tay, va chạm `Box3`, vùng phụ đề, bảng khung hình và ảnh cận 1:1 đạo cụ chính. |
| `scripts/encode_story_3d.sh` | Ghép khung hình, giọng kể, nhạc nền (tự hạ khi có giọng, tùy chọn làm đục một đoạn) và các SFX trong file cue. |
| `scripts/gen_music_bed.py` | Nhạc nền gảy tổng hợp kiểu cũ (v3/v4). |
| `episodes/test-gau-kairo-3d/v6/gen_voice_v6.py` | **Kịch bản v6** (`CHUNKS`: id, câu, vai `narr`/`tony`, độ cường điệu, khoảng nghỉ sau câu). Tạo giọng Chatterbox, lưu từng đoạn vào `chunks/seg_XX.wav`, cắt khoảng lặng, ghép thành `voice_v6.wav`, căn mốc thời gian bằng faster-whisper rồi ghi `icecream_v6.json`. |
| `episodes/test-gau-kairo-3d/v6/gen_music_and_foley_v6.py` | Đọc `events` trong JSON để sinh `music_bed_v6.wav` (3 tâm trạng, tắt nhạc, câu chốt), foley `salt_shake_v6.wav` / `soup_drip_v6.wav`, và **tự ghi `sfx_cues_v6.txt`** đúng mốc thời gian. |
| `episodes/test-gau-kairo-3d/v6/sfx_cues_v6.txt` | Cue SFX v6. Mỗi dòng: `file\|giây\|gain_dB\|độ_dài[\|loop]`. Đường dẫn tương đối tính từ `public/kairo-stickman/sfx`; đường dẫn tuyệt đối trỏ tới foley trong thư mục tập. |
| `episodes/test-gau-kairo-3d/v3/`, `v5/` | Script và cue của các bản cũ. |
| `public/kairo-stickman/sfx/mixkit/` | 18 SFX hài Mixkit: dùng thương mại được, không cần ghi nguồn, không được phân phối lẻ. |
| `docs/KAIRO_3D_PRODUCTION_STANDARD.md` | **Bộ quy ước sản xuất v2.0:** kịch bản, tạo hình, camera, diễn xuất, khớp cầm đạo cụ, 6 đòn gây hài, âm thanh, phụ đề, **7 cổng kiểm duyệt**. |
| `docs/KAIRO_3D_CHARACTER_SPEC.md` | Phân tích kênh mẫu và thông số nhân vật; lịch sử v3–v6. |

## 4. Chạy lại v6 từ đầu đến cuối

```bash
cd /Applications/code/science-knowledge
# 1) server: phải chạy từ public/kairo-stickman, vì trang render nạp ../fonts
#    (có cấu hình "kairo-story" trong .claude/launch.json)
python3 -m http.server 8766 --directory ytb-tools/public/kairo-stickman
cd ytb-tools
V=episodes/test-gau-kairo-3d/v6
# 2) giọng kể và mốc thời gian (Chatterbox trên Apple MPS; đoạn nào đã có trong chunks/ thì bỏ qua)
.venv-chatterbox/bin/python $V/gen_voice_v6.py
# 3) nhạc 3 tâm trạng, foley và file cue (sinh từ events trong icecream_v6.json)
.venv-chatterbox/bin/python $V/gen_music_and_foley_v6.py
# 4) kiểm duyệt tự động và ảnh QA, PHẢI đạt trước khi render
node scripts/audit_3d_scene.mjs $V/qa_sheets "http://localhost:8766/3d/story_v6.html"
# 5) render khung hình (khoảng 1575 khung, 1920x1080)
node scripts/render_bear_3d.mjs /tmp/story_v6_frames "http://localhost:8766/3d/story_v6.html?render=1"
# 6) encode
scripts/encode_story_3d.sh /tmp/story_v6_frames $V/gau_kairo_story_v6_16x9.mp4 $V/voice_v6.wav $V/music_bed_v6.wav $V/sfx_cues_v6.txt -12 ""
```

> ⚠️ Tham số mức nhạc (`-12`) và chuỗi làm đục rỗng (`""`) ở bước 6 là **ước lượng**, vì không có ghi chép lệnh encode gốc của v6. Nhạc v6 đã tự có các đoạn hạ và tắt nhạc, nên không cần làm đục thêm. Sau khi encode, đo bằng `ebur128` cho đạt −14 ± 0.5 LUFS, true peak ≤ −1 dBFS (Cổng 5).

**Xem nhanh mà không cần render** (dùng được trên mọi trang `story*.html`):
- `?preview=1`: phát theo thời gian thực.
- `?at=12.3`: xem một thời điểm.
- `?sheet=0.9,2.6,7.0&cols=4`: bảng khung hình.
- `?aspect=9x16`: bản dọc cho Shorts.
- `?data=<tên>`: chọn file dữ liệu (chỉ có từ v5).

Ở mỗi trang có `window.__dbg` để soi đối tượng trong console. **Đổi SFX hoặc độ to:** sửa file cue (hoặc `write_cues` trong `gen_music_and_foley_v6.py`) rồi chạy lại bước 6; không cần render lại hình.

## 5. Cách hoạt động (để sửa đúng chỗ)

- **Dòng thời gian bám lời kể:**
  - Mỗi phần tử trong `SHOTS` bắt đầu tại `at('cụm từ')`. Hàm `at` tìm tuần tự, nên **thứ tự shot phải khớp thứ tự câu**.
  - Mỗi shot gồm: `cam`/`cam2` (vị trí camera và điểm nhìn, có nội suy), `roll`, `fov`, `mood`, `dissolve`, `punch`, `enter()`, cùng các cờ hiệu ứng (`melt`, `frost`, `thermo`, `diagram`, `steam`…).
  - Từ v6 có thêm **`DATA.events`** để lấy mốc theo nhịp truyện, không phải tìm theo từ.
  - Thời lượng video là `voiceDur + 0.34` giây (kết ngay sau âm tiết cuối).
- **`ACTS`:** danh sách `[thời điểm, nhân vật, dáng, biểu cảm, nhấn nhá, giấy nhớ]`, thời điểm lấy từ `wordT('từ', sau_giây)`. Đây là chỗ thêm "diễn xuất".
- **Bộ điều khiển** (`attachController` trong `kairo3d.js`):
  - `setPose(name, { snap, dur, overshoot })`: chuyển dáng kiểu easeOutBack.
  - `setExpression`, `setNote` (nhân vật phụ có `userData.noNote` nên không hiện giấy nhớ).
  - `setMouth(0..1 | null)`, `setTalkLevel(0..1)`.
  - `accent('nod' | 'shake' | 'recoil' | 'slump' | 'bounce' | 'pop' | 'lean' | 'giggle', gain)`.
  - `setScale(s)`: **phải dùng hàm này thay cho `root.scale`**, vì lò xo co giãn ghi đè `scale` mỗi khung hình.
  - Dáng động nhận `frame(t, lt)`: `t` có lệch pha theo từng nhân vật, `lt` là thời gian tính từ lúc vào dáng.
- **Đạo cụ cầm tay (bắt buộc từ v6):**
  - Gốc tọa độ của đạo cụ = điểm nắm.
  - Gắn làm con của `char.sockets.handR` / `handL`.
  - **Cấm** tự đặt vị trí trong thế giới bằng `localToWorld(...) + offset` ở vòng lặp khung hình.
- **Tham số dáng:**
  - Tay: `{ raise, fwd, bend, out, twist }`. Chân: `{ fwd, out, knee, ankle }`.
  - Thân và đầu: `spine`, `head`, `hips { y, z }`, `root { y }`.
  - Gấu có `armRaiseMin = 24`.
- **Nhép môi:** chỉ nhân vật đang nói thoại của mình (Tony ở "Salt melts ice, genius!"). Người kể là giọng ngoài khung nên không ai nhép môi.
- **Phụ đề:**
  - 1–2 chữ, đổi theo từng từ, font Be Vietnam Pro Bold.
  - Đặt ở 80% chiều cao (16:9) hoặc 68% (9:16).
  - Mọi vật thể quan trọng phải nằm trên `ndc.y ≥ −0.60`.
- **Tọa độ bối cảnh:** Gấu ở (−1.7, 0, −0.78); Tony ở (1.9, 0, −0.8); mặt cắt xô dùng cho hình giải thích ở x = +60; đầu gấu cao khoảng 1.68.

## 6. Quy tắc bắt buộc

- **Luật sản xuất 3D v2.0** (`.agents/rules/kairo-3d-production.md`, `docs/KAIRO_3D_PRODUCTION_STANDARD.md`):
  - Không đạo cụ bay, không xuyên hình, đúng vật lý, sạch vùng phụ đề.
  - **Không render bản cuối khi chưa qua 7 cổng kiểm duyệt.**
- **Bản quyền:**
  - Không dùng ảnh mặt người thật, kể cả ảnh gốc của meme; không chèn clip meme.
  - `56_vine_boom.mp3` và `yeah-boy.mp3` chưa rõ nguồn, **không dùng khi kiếm tiền**.
- **SFX:**
  - Theo catalog `sfx/sfx_catalog.json`: SFX phải được nghe duyệt trước khi dùng cho tập thật. 18 file Mixkit đang ở trạng thái `MACHINE_CHECKED_PENDING_EAR_AUDITION`.
  - Ưu tiên dùng foley tự tổng hợp.
- **Hỏi trước khi làm:** tải file mới (SFX, nhạc, audio kênh mẫu), commit, push.
- **Ngôn ngữ:** trao đổi với người dùng bằng **tiếng Việt**; nội dung video bằng **tiếng Anh Mỹ**.
- **Định dạng:** bản test là **video ngang 16:9**, theo lựa chọn của người dùng.

## 7. Vấn đề còn tồn tại và việc nên làm tiếp

1. **Chờ người dùng nhận xét v6:** độ "sống" của chuyển động, nhịp 52 giây, giọng Tony, cú tắt nhạc.
2. **Chưa có bằng chứng v6 đã qua đủ 7 cổng.** Có QA sheet và ảnh cận, nhưng không có log kết quả audit hay số đo LUFS được lưu lại. Nên chạy lại bước 4 ở mục 4 và đo `ebur128` trên mp4.
3. v6 dài 52.5 giây, ở mức trên của khung 35–65 giây. Nếu người dùng thấy dài, cắt bớt đoạn 10–11 (giải thích).
4. Lệnh encode chính xác của v6 không được ghi lại (xem cảnh báo ở mục 4). Lần sau nên ghi lệnh encode vào thư mục tập.
5. SFX Mixkit vẫn chưa được nghe duyệt bằng tai.
6. Chưa liệt kê được chính xác SFX của kênh mẫu. Cách làm: tải audio (cần người dùng đồng ý) rồi chạy YAMNet hoặc PANNs.
7. Chưa có: cảnh nội thất, bản render 9:16, mặt đổi màu ở nhiều nhân vật hơn.
8. **Làm tập mới:**
   - Chép `episodes/test-gau-kairo-3d/v6/` sang thư mục mới, viết lại `CHUNKS` trong `gen_voice_v6.py`, đổi `OUT_JSON` và danh sách `events`.
   - Chép `story_v6.html` (hoặc mở bằng `?data=`) rồi viết `SHOTS` và `ACTS` mới.
   - Nên tách bối cảnh và đạo cụ ra thành module riêng khi số tập tăng lên.

## 8. Prompt khởi động cho agent mới

> "Đọc `ytb-tools/docs/KAIRO_3D_HANDOFF.md`, rồi `ytb-tools/docs/KAIRO_3D_PRODUCTION_STANDARD.md` và `.agents/rules/kairo-3d-production.md`. Đây là dự án chuyển kênh Kairo Spark sang hoạt hình 3D bằng three.js với linh vật Gấu Kairo. Bản mới nhất là v6 (`public/kairo-stickman/3d/story_v6.html`, thư mục `episodes/test-gau-kairo-3d/v6/`). Hãy tiếp tục từ mục 7 của file handoff, và phải qua đủ 7 cổng kiểm duyệt trước khi render bản cuối. Trả lời tôi bằng tiếng Việt."
