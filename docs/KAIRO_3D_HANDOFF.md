# Kairo Spark 3D — Handoff Context (đọc file này trước khi làm tiếp)

> File bàn giao cho agent khác. Cập nhật lần cuối: **01/12/2026**.
> Đọc theo thứ tự: file này → `docs/KAIRO_3D_CHARACTER_SPEC.md` (phân tích chi tiết, mục 1–8) → `KAIRO_SPARK_PROJECT_CONTEXT.md` (bối cảnh kênh). Repo: submodule `ytb-tools` (`git@github.com:vipker113/ytb-tools.git`, nhánh `main`) nằm trong repo cha `science-knowledge`.

---

## 1. Mục tiêu

Chuyển kênh **Kairo Spark** (YouTube, tiếng Anh Mỹ, giải thích khoa học đời thường) từ dạng người que 2D sang **phim hoạt hình 3D dựng bằng three.js**, render ra video theo cách tất định (cùng đầu vào luôn ra cùng khung hình).

- **Linh vật:** **Gấu Kairo**, một chú gấu trúc toon có **mặt kiểu meme "gấu trúc cười Trung Quốc"**. Mặt được vẽ gốc bằng canvas, **không dùng ảnh người thật**. Gấu luôn đeo cà vạt đỏ `#E4442E` và dán giấy nhớ vàng `#FFE600` trên đầu.
- **Hai kênh mẫu:**
  - **@RicksClips3000:** 3D đầu bóng trắng, truyện kể khoảng 200 từ/phút, mỗi shot 1–2 giây, camera luôn chuyển động.
  - **@Timeless_Momentz:** cùng công thức, nhưng cử chỉ đổi liên tục, dáng toàn thân rất mạnh, nhân vật phụ có trang phục riêng, âm nền chạy liên tục. Giọng kể khoảng 229 từ/phút.
- **Công thức kịch bản** (rút ra từ cả hai kênh):
  1. Mở bằng một hành động lạ của "He…".
  2. "You see…" để đặt bối cảnh.
  3. Người khác chế giễu.
  4. Thời gian trôi, xuất hiện dấu hiệu lạ.
  5. Twist có giải thích ngắn, rồi **kết ngay tại cao trào**.

## 2. Trạng thái hiện tại

- **Bản mới nhất:** `episodes/test-gau-kairo-3d/v3/gau_kairo_story_v4_16x9.mp4`, 16:9, 32.7 giây, truyện "Salt on ice". File mp4 bị gitignore nên không có trên GitHub, phải render lại.
- **Lịch sử các bản:**

  | Bản | Nội dung |
  | :--- | :--- |
  | v1 | Một bối cảnh, không có giọng kể |
  | v2 | Như v1, thay SFX meme |
  | v3 | Dạng truyện: giọng kể, 19 shot, phụ đề, nhạc nền |
  | **v4** | Thêm diễn xuất theo từng từ, nhân vật phụ có trang phục, người đi đường, âm nền |

- **Người dùng góp ý gần nhất (trước v4):** biểu cảm và hành động còn "đơ". Bản v4 đã sửa theo góp ý này nhưng **người dùng chưa duyệt v4**.
- **Chưa commit:** toàn bộ công việc 3D từ bản v3 trở đi (xem mục 7). Chỉ commit hoặc push khi người dùng yêu cầu.

## 3. Bản đồ file (trong `ytb-tools/`)

| File | Vai trò |
| :--- | :--- |
| `public/kairo-stickman/3d/kairo3d.js` | Lõi dùng chung: chất liệu toon, viền đen (inverted hull), mặt vẽ trên canvas, người que, **bộ điều khiển dùng chung `attachController`**, thư viện dáng `POSES`, ghế. |
| `public/kairo-stickman/3d/mascot-bear.js` | Thân Gấu Kairo, `createBear({ face: 'meme' \| 'cartoon' })`. |
| `public/kairo-stickman/3d/face-meme.js` | Mặt meme: 16 biểu cảm, `drawMemeFace`. |
| `public/kairo-stickman/3d/acting.js` | 21 dáng diễn, đăng ký vào `POSES`: cử chỉ khi nói và phản ứng toàn thân. |
| `public/kairo-stickman/3d/characters.js` | `createPerson(opts)` và `CAST`: 10 nhân vật phụ có tóc, mũ, ria, kính, tạp dề, váy, vóc dáng. |
| `public/kairo-stickman/3d/story.html` | **Trang render truyện hiện tại**: bối cảnh phố, hai xe kem, mặt cắt xô, danh sách `SHOTS`, dòng thời gian cử chỉ `ACTS`, phụ đề. |
| `public/kairo-stickman/3d/story-data/icecream.json` | Mốc thời gian từng từ (whisper) và đường âm lượng giọng theo từng khung hình (nhép môi, gật đầu). |
| `public/kairo-stickman/3d/index.html` | Trình xem tương tác: chọn nhân vật, dáng, biểu cảm; xuất PNG/GLB; bảng dáng/mặt. |
| `public/kairo-stickman/3d/cast.html` | Xếp hàng toàn bộ `CAST` để kiểm tra tạo hình (`?pose=laughDoubled`). |
| `public/kairo-stickman/3d/render.html` | Cảnh test cũ v1/v2 (15 giây, không giọng). Giữ để tham khảo. |
| `scripts/render_bear_3d.mjs` | Chromium headless (Playwright) gọi `window.renderFrame(i)` và ghi ra `f_0000.jpg…`. |
| `scripts/encode_story_3d.sh` | Ghép khung hình, giọng kể, nhạc nền (tự hạ khi có giọng, làm đục trong đoạn "lạ") và các SFX trong file cue. |
| `scripts/encode_bear_3d.sh` | Encoder cũ cho v1/v2. |
| `scripts/gen_music_bed.py` | Tổng hợp nhạc nền gốc bằng code (không dùng sample nên không vướng bản quyền). |
| `episodes/test-gau-kairo-3d/v3/gen_voice.py` | Kịch bản (8 câu) và tạo giọng bằng Chatterbox với giọng mẫu Kairo. |
| `episodes/test-gau-kairo-3d/v3/prep_story_data.py` | Tăng tốc giọng (`atempo`), lấy mốc thời gian từng từ bằng faster-whisper, tính đường âm lượng, ghi ra `story-data/icecream.json`. |
| `episodes/test-gau-kairo-3d/v3/sfx_cues_v4.txt` | Danh sách SFX và âm nền. Mỗi dòng: `file\|giây\|gain_dB\|độ_dài[\|loop]`, đường dẫn tương đối `public/kairo-stickman/sfx`. |
| `public/kairo-stickman/sfx/mixkit/` | 18 SFX hài từ Mixkit: dùng thương mại được, không cần ghi nguồn, không được phân phối lẻ. |
| `docs/KAIRO_3D_CHARACTER_SPEC.md` | Phân tích kênh mẫu và thông số nhân vật; mục 7 là quy trình v3, mục 8 là kênh mẫu thứ hai và v4. |

## 4. Chạy lại từ đầu đến cuối

```bash
cd /Applications/code/science-knowledge
# 1) server: phải chạy từ public/kairo-stickman, vì story.html nạp ../fonts
#    (đã có cấu hình "kairo-story" trong .claude/launch.json)
python3 -m http.server 8766 --directory ytb-tools/public/kairo-stickman
cd ytb-tools
# 2) giọng kể (Chatterbox, Apple MPS; khoảng 5 phút, có lúc chậm)
.venv-chatterbox/bin/python episodes/test-gau-kairo-3d/v3/gen_voice.py
# 3) tăng tốc 1.12 lần, lấy mốc thời gian từng từ và đường âm lượng
.venv-chatterbox/bin/python episodes/test-gau-kairo-3d/v3/prep_story_data.py 1.12
# 4) nhạc nền (đã có music_bed.wav, chỉ chạy lại nếu muốn đổi)
.venv-chatterbox/bin/python scripts/gen_music_bed.py episodes/test-gau-kairo-3d/v3/music_bed.wav 34 112
# 5) render khung hình (980 khung, 1920x1080, khoảng vài phút)
node scripts/render_bear_3d.mjs /tmp/story_frames "http://localhost:8766/3d/story.html?render=1"
# 6) encode (đối số cuối: nhạc −12 dB, làm đục nhạc từ 15.0 đến 21.2 giây)
V=episodes/test-gau-kairo-3d/v3
scripts/encode_story_3d.sh /tmp/story_frames $V/gau_kairo_story_v4_16x9.mp4 $V/voice.wav $V/music_bed.wav $V/sfx_cues_v4.txt -12 15.0-21.2
```

**Xem nhanh mà không cần render:**
- `story.html?preview=1`: phát theo thời gian thực.
- `?at=12.3`: xem một thời điểm.
- `?sheet=0.9,2.6,7.0&cols=4`: bảng khung hình để rà soát.
- `?aspect=9x16`: bản dọc cho Shorts.

Ở mỗi trang có `window.__dbg` để soi đối tượng trong console.

**Đổi SFX hoặc độ to:** chỉ cần sửa file cue rồi chạy lại bước 6, không phải render lại hình.

## 5. Cách hoạt động (để sửa đúng chỗ)

- **Dòng thời gian bám theo lời kể:**
  - Mỗi phần tử trong `SHOTS` bắt đầu tại `at('cụm từ')`, nghĩa là thời điểm của từ đó trong `story-data`. Hàm `at` tìm tuần tự, nên **thứ tự các shot phải khớp thứ tự câu**.
  - Mỗi shot gồm: `cam`/`cam2` (vị trí camera và điểm nhìn, nội suy có làm mượt), `roll`, `fov`, `mood` (hot, weird, cold, diagram, golden), `dissolve`, `punch`, `enter()` (đặt dáng và mặt lúc vào shot), cùng các cờ hiệu ứng `melt`, `frost`, `thermo`, `diagram`, `steam`.
- **`ACTS`:** danh sách `[thời điểm, nhân vật, dáng, biểu cảm, nhấn nhá, giấy nhớ]`, kích hoạt đúng lúc từ được đọc. Thời điểm lấy từ `wordT('từ', sau_giây)`. Đây là chỗ thêm "diễn xuất".
- **Bộ điều khiển** (`attachController` trong `kairo3d.js`):
  - `setPose(name, { snap, dur, overshoot })`: chuyển dáng kiểu easeOutBack.
  - `setExpression`, `setNote` (nhân vật phụ có `userData.noNote` nên không bao giờ hiện giấy nhớ).
  - `setMouth(0..1 | null)`: nhép môi từ bên ngoài.
  - `setTalkLevel(0..1)`: gật đầu theo giọng.
  - `accent('nod' | 'shake' | 'recoil' | 'slump' | 'bounce' | 'pop' | 'lean' | 'giggle', gain)`.
  - `setScale(s)`: **phải dùng hàm này thay cho `root.scale`**, vì lò xo co giãn ghi đè `scale` mỗi khung hình.
  - Dáng động nhận `frame(t, lt)`: `t` có lệch pha riêng cho từng nhân vật, `lt` là thời gian tính từ lúc vào dáng (dùng cho động tác chạy một lần).
- **Tham số dáng:**
  - Tay: `{ raise, fwd, bend, out, twist }` (độ). Chân: `{ fwd, out, knee, ankle }`.
  - Thân và đầu: `spine { x, y, z }`, `head { x, y, z }`, `hips { y (hạ hông), z }`, `root { y (bật nhảy) }`.
  - Gấu có `armRaiseMin = 24` (tay ngắn, tránh xuyên vào bụng).
- **Quy ước nhép môi:** chỉ nhân vật đang nói thoại của chính mình mới mấp máy môi (Tony ở câu "Salt melts ice, genius!"). Người kể là giọng ngoài khung nên **không làm nhân vật nào nhép môi**.
- **Phụ đề:** 1–2 chữ, đổi theo từng từ, có hiệu ứng nảy nhẹ, font Be Vietnam Pro Bold. Vị trí ở 80% chiều cao (16:9) hoặc 68% (9:16).
- **Tọa độ bối cảnh phố:**
  - Gấu ở (−1.7, 0, −0.78), xe kem của gấu ở x = −1.7, xô của gấu ở (−2.24, 0.81, −0.36).
  - Tony ở (1.9, 0, −0.8).
  - Mặt cắt xô dùng cho hình giải thích nằm ở x = +60.
  - Cao độ: đầu gấu khoảng 1.68; người que (tỉ lệ 0.72) cao khoảng 2.2.

## 6. Quy tắc bắt buộc

- **Bản quyền:**
  - Không dùng ảnh mặt người thật, kể cả ảnh gốc của meme.
  - Không chèn clip meme.
  - `56_vine_boom.mp3` và `yeah-boy.mp3` chưa rõ nguồn, **không dùng khi kiếm tiền**.
- **SFX:**
  - Luật catalog `sfx/sfx_catalog.json`: SFX phải được nghe duyệt trước khi dùng cho tập thật. 18 file Mixkit đang ở trạng thái `MACHINE_CHECKED_PENDING_EAR_AUDITION`.
  - Các SFX điểm nhấn cách nhau ít nhất 1.2 giây.
  - Âm nền (loop) dùng file đã `VERIFIED_CLEAN`: `139_city_traffic_bed`, `96_crowd_murmur_cafe`.
- **Hỏi trước khi làm:** tải file mới (SFX, nhạc, audio của kênh mẫu), commit, push.
- **Ngôn ngữ:** người dùng trao đổi bằng **tiếng Việt**; nội dung video bằng **tiếng Anh Mỹ**.
- **Định dạng:** người dùng đã chọn **video ngang 16:9** cho bản test. Kênh mẫu dùng 9:16, và story.html đã hỗ trợ cả hai.

## 7. Vấn đề còn tồn tại và việc nên làm tiếp

1. **Chờ người dùng nhận xét v4** (độ "sống" của chuyển động, âm thanh).
2. Gấu có đầu to và tay ngắn, nên khi cúi người dễ che mất mặt. Phải đặt camera thấp hơn mặt, hoặc dùng `shake` thay cho `slump` ở gấu.
3. Phụ đề đôi khi đè lên miệng trong shot cận. Có thể đẩy phụ đề xuống thấp hơn hoặc dời theo từng shot.
4. Hạt muối trắng khó thấy trên nền đá trắng.
5. Chưa liệt kê được chính xác SFX của kênh mẫu. Cách làm: tải audio (cần người dùng đồng ý) rồi chạy YAMNet hoặc PANNs.
6. Nhạc nền đang là nhạc gảy tổng hợp đơn giản. Có thể thay bằng nhạc Mixkit (cần người dùng đồng ý tải).
7. Chưa có: đạo cụ cầm tay cho nhân vật phụ (ngoài lọ muối), mặt đổi màu ở nhiều nhân vật hơn, cảnh nội thất (kênh mẫu dùng nhiều), bản render 9:16.
8. Để làm tập mới: chép `episodes/test-gau-kairo-3d/v3/` sang thư mục mới, viết lại `CHUNKS` trong `gen_voice.py`, tạo file `story-data/<tên>.json` (trong `story.html` đang ghi cứng `icecream.json`, nên đổi sang tham số `?data=`), rồi viết `SHOTS` và `ACTS` mới. Bối cảnh và đạo cụ nên tách khỏi `story.html` thành các module riêng khi số tập tăng lên.
9. Commit khi người dùng đồng ý. Các file chưa commit hiện tại: `docs/KAIRO_3D_CHARACTER_SPEC.md`, `docs/KAIRO_3D_HANDOFF.md`, `public/kairo-stickman/3d/{kairo3d.js, acting.js, characters.js, cast.html, story.html, story-data/}`, `scripts/{encode_story_3d.sh, gen_music_bed.py}`, `episodes/test-gau-kairo-3d/v3/`. Riêng `music_bed.wav`, `voice*.wav`, `voice_raw.mp3` là file lớn, cân nhắc có đưa vào repo hay không.

## 8. Prompt khởi động cho agent mới

> "Đọc `ytb-tools/docs/KAIRO_3D_HANDOFF.md` rồi `ytb-tools/docs/KAIRO_3D_CHARACTER_SPEC.md`. Đây là dự án chuyển kênh Kairo Spark sang hoạt hình 3D bằng three.js với linh vật Gấu Kairo. Bản mới nhất là v4 (`story.html`). Hãy tiếp tục từ mục 7 của file handoff. Trả lời tôi bằng tiếng Việt."
