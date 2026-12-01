# Kairo Spark 3D — Bộ Quy Ước Sản Xuất Chuẩn (v2.0 — Zero-Defect)

> **Áp dụng cho:** Toàn bộ video hoạt hình 3D dựng bằng `three.js` của kênh **Kairo Spark** (cả Shorts `9:16` và video ngang `16:9`).
> **Luật cứng bắt buộc tải tự động ở mọi phiên AI:** [.agents/rules/kairo-3d-production.md](../../.agents/rules/kairo-3d-production.md).
> **Cơ sở xây dựng:** Phân tích lỗi thực tế từ `v4` + phân tích cận từng pixel 4 khung hình lỗi ở `v5` (đạo cụ bay lơ lửng, vòng nước xuyên vỏ xô, xô đâm nhiệt kế, `--20`, bánh xe & kem chảy che biển chữ, xô súp vẫn còn đá cứng) + khảo sát trực tiếp 4 kênh 3D triệu view (**@RicksClips3000**, **@Timeless_Momentz**, **@zackdfilms**, **@comicronn**).
> **Nguyên tắc tối thượng:** Không render bản cuối khi chưa vượt qua đủ **7 Cổng Kiểm Duyệt Tự Động & Soi 1:1** ở Mục 8.

---

## 1. Quy Ước Kịch Bản & Nhịp Kể (Story & Retention)

### 1.1 Cấu trúc 5 nhịp chuẩn (35–65 giây cho Shorts; hoặc chia chương cho bản dài)
1. **0–3s — Mid-Verb Jeopardy Hook (Bắt đầu giữa động từ lạ/nguy hiểm):**
   - **CẤM:** mở bài giáo khoa (*"Have you ever wondered..."*, *"Today we'll learn..."*).
   - **BẮT BUỘC:** 1 hành động vật lý cụ thể đang xảy ra ngay khung hình đầu tiên, **tắt tiếng vẫn hiểu chuyện gì đang xảy ra** (ví dụ: rắc muối hạt lớn tương phản cao vào xô đá, cưa khe đường ray trước tàu đang lao tới, nhổ bánh thép tàu hỏa).
2. **Setup & Stakes (`"You see..."`, 4–12s):** Đặt bối cảnh cạnh tranh / cá cược / vấn đề cụ thể bằng hình ảnh trực quan (nắng cháy, bảng chỉ tiêu, hai đối thủ đối đầu).
3. **Mockery & Escalation (12–28s):** Đám đông/đối thủ chế giễu bằng **hành động + đạo cụ nghĩa đen**, sau đó có bước ngoặt tưởng như nhân vật chính sai thật (`"And they were right..."`).
4. **The Turn + 3-Step Mechanism Cutaway (28–50s):** Chuyển đột ngột sang dấu hiệu bất thường (`"But then..."`) → cắt vào **1 cảnh mặt cắt 3D X-Ray sạch tuyệt đối** giải thích cơ chế vật lý/khoa học trong tối đa 3 nhịp trực quan (`lớp ngoài → cơ chế tương tác → kết quả vật lý`).
5. **Cliff-Drop Climax Ending (50–60s):**
   - Kết thúc **NGAY TẠI CÚ ĐẤM THỊ GIÁC / CAO TRÀO** (đối thủ thất bại ê chề, khách kéo kín sang nhân vật chính).
   - **ĐUÔI CHẾT TỐI ĐA: `0.25s – 0.40s`** sau âm tiết cuối cùng (tuyệt đối cấm treo đuôi `1.5–2.0s` với tiếng vỗ tay giả).
   - **KHÔNG** chèn lời kêu gọi *"Subscribe / Follow for more"* ở Shorts; ưu tiên câu kết có thể nối vòng (loop) mượt về câu đầu.

### 1.2 Tốc độ lời kể & Câu thoại nhân vật
- **Nhịp nói chuẩn:** `190 – 220 từ/phút` (câu ngắn 6–14 từ, không khoảng lặng chết vô nghĩa).
- **Thoại nhân vật trong truyện:** Bắt buộc **khác chất giọng** hoặc đổi cao độ/nhịp sắc bén hơn hẳn giọng người kể, kèm **khoảng lặng hài `0.15s–0.22s`** trước từ đắt giá (ví dụ: *"Salt melts ice... **genius!**"*).

---

## 2. Quy Ước Tạo Hình & Đồng Nhất Nghệ Thuật (Character & Art Direction)

### 2.1 Nguyên tắc đồng nhất phong cách (Style Cohesion)
- **KHÔNG trộn 2 hệ thẩm mỹ trái ngược** trong cùng 1 khung hình:
  - Hoặc dùng **Mặt Meme nét mực gọn, độ tương phản cao, KHÔNG blur xám loang lổ/má hồng `///` vô cớ** (tắt `blush` ở biểu cảm `smug`, giảm soft-blur patch xám để đồng bộ nét vector 2D với dàn nhân vật phụ).
  - Hoặc tạo **2 chế độ mặt rõ ràng** cho Gấu Kairo: `cartoon-crisp` (mặc định khi đứng chung cảnh toàn với NPC) và chuyển nhanh sang `meme-punch` (chỉ bật ở **cú cận reaction hài 0.6–1.5s** để tạo hiệu ứng "cắt mặt meme" cực đắt — giống anime/SpongeBob gross-up!).
- **Dấu nhận diện khóa của Gấu Kairo:** Cà vạt đỏ `#E4442E` + giấy nhớ vàng `#FFE600` (`?`, `!`, `?!`, `X`, `zzz`). Giấy nhớ chỉ đổi ký hiệu đúng nhịp cảm xúc, không để cố định suốt cảnh.
- **Tỉ lệ tay & đầu Gấu Kairo:**
  - Khi diễn hành động cầm đạo cụ (`pour`, `point`, `holdProp`), giữ khoảng cách **clearance tối thiểu `0.15m`** giữa bàn tay/đạo cụ với má & bụng gấu để đọc rõ hình bóng (silhouette).
  - **CẤM** dùng dáng gập thân sâu (`slumpDeep`, `spine.x > 20°`) cho Gấu ở shot cận/trung — dùng `head.z` nghiêng + `shake` nhẹ hoặc hạ camera thấp hơn mặt để đầu to không nuốt mất biểu cảm.

### 2.2 Ánh sáng & Tách nền (Value Separation)
- **Nguyên tắc 3 lớp độ sáng (Foreground / Subject / Background):**
  - Nhân vật đầu trắng `#FFFFFF` **không được đứng trên nền sáng trắng đồng màu**; tường phố, biển hiệu và vật thể sau lưng phải có độ bão hòa/sắc độ thấp hơn hoặc đậm hơn ít nhất `25%` độ sáng.
  - Bật **Rim Light** (đèn viền ngược) + **Contact Shadow** đậm rõ dưới chân nhân vật và đáy đạo cụ để vật thể dính chặt xuống mặt đất.
  - **Hạt/vật thể nhỏ (muối, băng, tia nước, hơi lạnh):** Cấm vẽ hạt trắng nhỏ (`size < 0.05`) trên nền đá trắng. Phải dùng **tinh thể khối 3D có viền tối hoặc ánh xanh băng (`#9be7ff`) / tương phản nền đậm** và đặt góc sáng ngược để nhìn rõ ngay ở màn hình điện thoại.

---

## 3. Quy Ước Góc Quay, Bố Cục & Chống Xuyên Vật Thể (Camera & Staging)

### 3.1 Cấm tuyệt đối 5 lỗi kỹ thuật camera (Hard Kill-Switches)
1. **ZERO Camera Clipping:** Camera không bao giờ được đặt trong bán kính `R_head + 0.55m` tính từ tâm đầu bất kỳ nhân vật nào (với Gấu Kairo `R_head ≈ 0.67m`, khoảng cách tối thiểu từ camera đến tâm đầu là **`>= 1.25m`** ở mọi frame, kể cả sau khi nhân vật cúi/nhảy!).
2. **ZERO Prop Occlusion:** Không vật thể nào (tán ô, cột đèn, nhiệt kế, thành xô, tay nhân vật) được cắt ngang vùng mắt/miệng của nhân vật chính đang diễn.
3. **ZERO Rim/Wall Blocking:** Khi quay bên trong vật chứa (xô đá, nồi, cốc), cao độ camera `cam.y` bắt buộc cao hơn mép vật chứa ít nhất `+0.45m` (góc nhìn chúc xuống tối thiểu `25°–40°`).
4. **ZERO Cropped Payoff:** Mọi đạo cụ mang thông điệp của câu thoại (`puddle` kem tan, nhiệt kế `-20°C`, nhãn `SALT`, biển `"YOU'RE FIRED"`) phải nằm **100% trong vùng an toàn `10%–85%` chiều ngang và `12%–72%` chiều cao** (tuyệt đối không bị cắt mép và không bị phụ đề che).
5. **ZERO Photobombing Walkers (Cấm người đi đường đè nét ở shot cận/trung):**
   - Trong mọi shot cận mặt (`CU`), cận đạo cụ (`INSERT`), hoặc hai người đối đầu (`2-SHOT`), **tắt hoặc khóa vùng cấm (`z < -4.5` hoặc ngoài góc nhìn)** đối với `WALKERS`. Người đi đường chỉ được xuất hiện ở **cảnh toàn (`WIDE`)** và đi ở lớp nền sâu đủ tách biệt.

### 3.2 Quy tắc đa dạng cỡ cảnh & Chuyển động camera
- **Độ dài shot chuẩn:** `0.9s – 2.2s` (cấm giữ 1 góc tĩnh quá `2.8s` trừ khi đang đổi hành động/đạo cụ liên tục bên trong shot).
- **Luật chuyển cỡ cảnh (Shot Contrast Rule):** Không ghép 2 shot cùng cỡ cảnh + cùng hướng nhìn liên tiếp. Luôn luân phiên giữa:
  - `WIDE` (toàn cảnh thiết lập không gian / đám đông),
  - `MED / 2-SHOT` (đối đầu 2 nhân vật, thấy rõ tay & đạo cụ),
  - `CU` (cận mặt bắt cú đổi biểu cảm / mặt tím phụt khói),
  - `INSERT / MACRO` (cận vật thể: hạt muối rơi, nhiệt kế tụt số, vũng kem tan, đồng hồ),
  - `POV / LOW / HIGH / DUTCH (6°–12°)` (tăng kịch tính đối đầu hoặc góc nhìn thứ nhất),
  - `CUTAWAY` (mặt cắt cơ chế 3D trên nền sạch riêng biệt).
- **Camera luôn có chủ đích:** Mỗi shot có chuyển động mượt nhỏ (`dolly-in 3–8%`, `orbit nhẹ`, hoặc `punch-in 0.18s` cho cú sốc). Cắt cứng (`HARD CUT`) cho 90% chuyển cảnh; chỉ dùng `dissolve 0.20–0.25s` khi nhảy thời gian (`"By noon..."`) hoặc đổi không gian.
- **Định hướng đám đông / Hàng xếp hàng:** Không bao giờ quay hàng người chỉ thấy toàn lưng. Đặt camera góc **3/4 phía trước hoặc góc cao chéo** để thấy đồng thời: (a) khuôn mặt hào hứng của khách đang mua, (b) Gấu Kairo đang múc kem/thu tiền, và (c) đối thủ cô đơn bên vũng kem tan ở hậu cảnh/cùng khung đối lập.

---

## 4. Quy Ước Diễn Xuất & Chuyển Động (Acting & Animation Craft)

### 4.1 Chuyển từ "Lắc rong biển" sang "Chốt dáng - Giữ nhịp - Đập dáng" (Snappy Pose-to-Pose)
- **Giảm lắc idle sine-wave:** Giới hạn `life` sway xuống `<= 35%` biên độ hiện tại (hông `<= 0.8°`, đầu `<= 1.2°`) để nhân vật đứng có trọng lượng thay vì trôi lờ đờ dưới nước.
- **Anticipation + Overshoot + Settle:**
  - Mọi pha đổi dáng lớn (`shockJump`, `recoil`, `gestPointR`, `cheerBig`) cần **2–3 frame lấy đà ngược hướng** (`anticipation`), chuyển chính nhanh trong **`4–6 frame` (`0.13–0.20s`)**, vượt nhẹ (`overshoot 8–12%`), rồi **giữ chắc dáng (`HOLD`) ít nhất `0.35s`** để mắt người xem kịp đọc rõ hình bóng.
- **Overlapping Action (Độ trễ thứ cấp):** Đầu & thân tới đích trước `0 frame`, tay tới sau `2 frame` (`+0.06s`), cà vạt/giấy nhớ/mũ nảy theo sau `3 frame` (`+0.10s`).
- **Tối thiểu 1 beat hành động hoặc đổi mặt mỗi `0.6–1.0s`** trong các shot đối thoại/phản ứng (kết hợp `ACTS` bám đúng từ nhấn).

### 4.2 Luật Đạo Cụ Bắt Buộc (No Empty-Hand Acting)
- Nhân vật trong cảnh kể chuyện **không đứng vung tay không** nếu câu chuyện nhắc đến vật thể:
  - Nói *"hottest day"* → nhân vật cầm quạt/khăn lau mồ hôi, giọt mồ hôi 3D rơi xuống đất bốc xèo, hoặc que kem chảy nhỏ giọt.
  - Nói *"selling soup"* → đối thủ cầm **muôi múc canh** múc nước kem hồng lỏng từ xô, hoặc khách cầm **ống hút** hút cốc kem tan rồi nhăn mặt bỏ đi.
  - Nói *"whole line"* → khách đầu hàng đưa tờ tiền xanh / cầm ốc quế kem cứng đẹp, Gấu Kairo múc kem đưa tay.

### 4.3 Mặt cắt giải thích cơ chế (Zack D. / RicksClips Cutaway Rule)
- **Tối đa 3 yếu tố trực quan trong 1 shot cutaway:** Vật chủ (xô cắt đôi) + Tác nhân (muối/nhiệt) + Kết quả (mũi tên nhiệt rõ ràng + số nhiệt độ nhảy trực tiếp `0°C → -20°C` + tinh thể băng bám cứng quanh hộp kem).
- Đặt tất cả nhãn chữ (`HEAT`, `SALT`, `-20°C`) ở **cùng 1 mặt phẳng an toàn** hướng thẳng vào camera (`billboard` hoặc góc cố định đã kiểm tra biên), không bao giờ vượt ra ngoài vùng `12%–88%` chiều ngang.

---

## 4B. Quy Ước Cứng Về Khớp Cầm Đạo Cụ, Chống Xuyên Hình & Logic Vật Lý (Bổ Sung v2.0)

> Bổ sung sau khi soi cận 1:1 các lỗi thực tế trên v5 — mọi lỗi dưới đây đều là **LỖI CẤM (HARD BLOCKER)**.

### 1. Cấm tuyệt đối đạo cụ bay lơ lửng (Bắt buộc Rig Hand-Socket)
- **CẤM** đặt đạo cụ cầm tay (`shaker`, `fan`, `ladle`, `strawCup`, `cone`, `cash`) bằng tọa độ world-space tự cộng tay (`localToWorld + offset`).
- Mọi nhân vật (`createKairo`, `createBear`, `createPerson`) phải có node **`sockets.handR` / `sockets.handL`** gắn trực tiếp tại tâm bàn tay đen (`y = -foreArm - 0.02`). Mọi đạo cụ cầm tay phải đặt gốc `(0,0,0)` đúng vị trí nắm cán và `add()` làm con trực tiếp của `handR`/`handL`.
- **Cấm lỗi dựng hình tách mảnh `THREE.Shape`:** Không viết `moveTo(0,0)` rồi `absarc(...)` (Three.js bỏ qua `(0,0)` tạo hình lưỡi liềm bay rời khỏi cán!). Phải nối rõ `lineTo` ra điểm đầu cung tròn và nối kín về `(0,0)`, bảo đảm các bộ phận đạo cụ găm chặt vào nhau `>= 0.01m`.
- **Giọt mồ hôi / hiệu ứng khuôn mặt:** Phải xuất phát từ bề mặt trán/thái dương (`R_head + 0.01m`) **nằm DƯỚI vành mũ**, không bao giờ bay lơ lửng thành hình bầu dục ngoài vành mũ.

### 2. Toán học khoảng hở & Chống xuyên hình (Zero Interpenetration)
- **Đĩa nước / vật thể bên trong xô/cốc hình nón cụt (`rBot → rTop`, cao `h`):** Cấm gán bán kính cố định! Phải tính theo công thức hình nón cụt:
  `r_max(y) = lerp(rBot, rTop, y / h) - 0.025` (diệt vĩnh viễn lỗi vòng nước xanh thò ra ngoài vỏ xô).
- **Khoảng hở giữa các đạo cụ cứng (`Box3` clearance `>= 0.03m`):**
  - Nhiệt kế đặt ngoài xô phải cách mép xô + nhũ băng tối thiểu `+0.06m` (không để vành xô/nhũ băng đâm xuyên mặt bảng nhiệt kế).
  - **Phân vùng xe bán hàng (Cart Z-Layer Contract):** Bánh xe đặt sát đáy (`y <= 0.24`) hoặc đẩy ra 2 mép ngoài (`|x| > nửa_rộng_biển + R_bánh + 0.04`), **tuyệt đối không đè lên góc biển chữ**; vệt kem chảy dừng **phía trên** mép trên biển hiệu hoặc ôm 2 góc hông (không thõng trụ xúc xích che chữ).
  - Khách hàng đứng trước quầy phải giữ khoảng cách thân/tay an toàn, không đâm tay xuyên vào góc xe.

### 3. Logic vật lý & tính nhất quán câu chuyện (Story Continuity)
- **Trạng thái bên trong vật chứa phải đổi khớp lời kể:** Khi nói *"selling soup"*, xô của Tony (`bucketR`) phải **ẩn/thu nhỏ đá viên cứng, bỏ khối kem tròn nguyên, đổ đầy mặt súp hồng lỏng sóng sánh** — cấm để đá viên cứng nguyên vẹn trong xô súp!
- **Rắc muối đúng vật lý:** Hộp kem ở giữa phải có **nắp đậy kim loại kín**, dòng muối đổ lệch vào **vòng đá lạnh xung quanh** (tuyệt đối không đổ muối lên viên kem dâu để ăn!).
- **Tỷ lệ hạt vật lý thật:** Muối/cát/tuyết dùng hạt mịn `0.008–0.014m` sắc nét tương phản nền tối bên trong xô — cấm dựng khối vuông `3.6cm` trông như cục đậu phụ/đường phèn.
- **Số đo trên nhiệt kế / đồng hồ sạch tuyệt đối:** Tách vạch chia độ khỏi chữ số tối thiểu `18px`, dùng ký hiệu rõ (`+40`, `+20`, `0`, `-20`) để không bao giờ bị nhìn nhầm thành `-40` hay `--20`.

### 4. Viền Toon sạch & Hơi lạnh thật
- **Cấm `withOutline()` kiểu inverted-hull lên hình nón đỉnh nhọn (`ConeGeometry` nhũ băng) hoặc 2 mảnh đồng tâm chạm nhau** (gây nứt góc đen lởm chởm). Dùng hình khối bo đỉnh / `LatheGeometry` có pháp tuyến mượt hoặc đổ bóng toon viền tối.
- **Cấm dùng hình cầu tròn trong suốt làm khói/hơi lạnh** (nhìn như bong bóng xà phòng). Dùng sprite/billboard texture gradient mềm mờ dần ra viền (`depthWrite: false`).
- **Khớp cổ nhân vật:** Cổ đen cắm sâu vào đáy đầu (`+0.08m`) và thân (`-0.04m`) để không bao giờ lộ khe hở cổ áo khi phình thân (`width > 1`).

---

## 5. Bộ Công Thức 6 Đòn Gây Hài Chuẩn Kairo 3D (Comedy Playbook)

**Nguyên tắc cốt lõi:** Hài của 3D toon triệu view đến từ **Tương phản (Contrast) + Vật lý hóa câu nói (Literalization) + Đúng nhịp dừng (Timing)** — **KHÔNG** đến từ tiếng cười giả hay kèn `wah-wah`.

| # | Đòn gây hài | Cách hoạt động | Ví dụ áp dụng thực tế |
| :--- | :--- | :--- | :--- |
| **1** | **Đạo cụ nghĩa đen cực đoan** *(Hyper-Literal Prop)* | Biến lời nói bóng gió thành vật thể cụ thể vô lý ngay trên tay nhân vật | Đối thủ cà khịa bằng **thìa cà phê**; khách nhét **bánh mì** vào tai; Tony phải gắn biển **`TONY'S HOT SOUP`** hoặc khách dùng **ống hút** uống kem tan của Tony. |
| **2** | **Tỉnh bơ đối lập Hỗn loạn** *(Deadpan vs. Chaos)* | Nhân vật chính mặt lạnh tanh / nửa mí / ung dung giữa lúc xung quanh nổ tung hoặc cười sặc | Cả phố cười lăn lộn mà Gấu Kairo chỉ nhấp 1 ngụm nước mắt liếc lạnh tanh (`sideEye`), giấy nhớ đổi sang `...` hoặc `?`; đến cuối Tony mặt tím bốc khói thì Gấu đeo kính râm đếm tiền. |
| **3** | **Phóng đại vật lý bất ngờ** *(Absurd Physics Gag)* | Cho hiệu ứng khoa học đi quá lên 1 nấc hài hước | Khi xô tụt `-20°C`, muôi múc kem gõ vào kem kêu *keng* như đá tảng, hoặc ly nước gần đó đóng băng cứng ngay tích tắc. |
| **4** | **Cắt nhạc tạo khoảng lặng hài** *(0.20s–0.30s Hard Music Drop)* | Cắt cụp nhạc nền + âm nền đúng `0.2s` ngay trước cú lật mặt hoặc cú đấm hình ảnh | Trước chữ *"genius!"* hoặc ngay khi cắt sang cảnh *"selling soup"* (nhìn cận muôi múc vũng súp hồng bốc khói) → cắt nhạc sạch sẽ rồi chỉ thả **1 tiếng `drip` nhỏ giọt** duy nhất! |
| **5** | **Đám đông vs. 1 nhân vật phá nhịp** *(Crowd + Solo Beat)* | Sau cảnh cả đám đông phản ứng chung, cắt cận `0.8s` vào **1 nhân vật đơn lẻ** làm hành động cực nhỏ nhưng sắc | Em bé mở đúng 1 mắt rồi nhắm lại; 1 đứa trẻ thử kem Tony bị nhỏ giọt vào giày rồi lẳng lặng bước sang hàng của Gấu. |
| **6** | **Biển hiệu tự nói chuyện** *(Diegetic Sign / Headline Gag)* | Chữ hài nằm ngay trên biển hiệu, báo giấy, bảng giá, nhiệt kế bên trong thế giới 3D | Biển `TONY'S` bị dán đè tờ giấy vẽ tay `SOUP $1`, hoặc mặt đồng hồ / nhiệt kế phóng to có vùng đỏ → vùng xanh có chữ `FREEZE`. |

---

## 6. Quy Ước Âm Thanh (Voice, Music & SFX — Chuẩn Điện Ảnh Ngắn)

### 6.1 Giọng kể & Thoại nhân vật (Voice Direction)
- **Tách rõ phong cách giọng giữa 2D dài (6 phút) và 3D truyện ngắn (30–65s):**
  - 3D truyện ngắn cần giọng kể **gọn, lanh, có nhịp kể chuyện (storyteller / dry deadpan wit)** — không lấy giọng giảng bài nhẹ nhàng rồi ép tua `atempo`.
  - Khi có câu thoại trực tiếp của nhân vật (`"Salt melts ice, genius!"`), **render riêng chunk thoại** bằng giọng/sắc thái riêng (hoặc đổi tốc độ + pitch nhẹ + EQ giọng thoại gần hơn) và đặt đúng nhịp dừng `0.15s` trước từ mỉa mai.
- **Chuẩn độ lớn đầu ra (YouTube Broadcast):**
  - `Integrated Loudness = -14.0 ± 0.5 LUFS`
  - `True Peak <= -1.5 dBFS`
  - `LRA = 2.0 – 5.0 LU`

### 6.2 Nhạc nền (Music Bed)
- **CẤM** dùng 1 vòng synth pluck lặp đơn điệu suốt cả bài (`gen_music_bed.py` kiểu cũ).
- Nhạc nền phải có **ít nhất 3 trạng thái cảm xúc khớp kịch bản** (hoặc chuyển track/stem):
  1. *Playful / Quirky Pizzicato* (nhịp mở & bối cảnh),
  2. *Curious / Tense Pulse* (đoạn `"something weird happened"` + cutaway khoa học),
  3. *Hard Drop (0.25s silence)* trước cú twist → *Triumphant Punch* (cao trào kết).
- **Mức trộn nhạc:** `-22 dB` đến `-25 dB` dưới giọng kể (sidechain ducking mềm `ratio 4:1`, attack `15ms`, release `250ms`).

### 6.3 Quy tắc SFX sạch & Hiện đại (Chống "Bảng Nút 2005")
- **Tầng nền (Ambience Bed — chạy liên tục dưới cảnh ngoại cảnh, tắt ở cảnh Cutaway):**
  - Chỉ dùng file đã `VERIFIED_CLEAN` (`139_city_traffic_bed`, `96_crowd_murmur_cafe`), mức **`-28 dB` đến `-32 dB`** (đủ sống động, không ù đục).
- **Tầng Foley (Âm thanh vật lý thật — ưu tiên số 1!):**
  - **Phải khớp 100% vật liệu thật:** Rắc muối = tiếng hạt khô lắc/rơi sắc mảnh (CẤM dùng `24_coffee_pour` nước lỏng!), đóng băng = tiếng băng nứt/lách cách sắc, súp tan = 1 giọt `drip` tinh tế, bước chân = tiếng đế giày gọn.
- **Tầng Điểm nhấn (Punctuation SFX):**
  - **CẤM TUYỆT ĐỐI** các SFX sáo rỗng phá mood: tiếng cười sitcom thu sẵn (`mk_crowd_laugh`, `mk_crowd_laugh_applause`), kèn buồn (`mk_trombone_disappoint`), còi bom rơi (`mk_falling_whistle`), tiếng vịt/còi đồ chơi (`mk_toy_whistle`), lò xo vô cớ (`mk_boing_hit`), `56_vine_boom` / `yeah-boy` (chưa rõ bản quyền).
  - Mọi SFX mới (kể cả 18 file Mixkit) **BẮT BUỘC được nghe duyệt trực tiếp bằng tai** và đánh dấu `VERIFIED_CLEAN` trong `sfx_catalog.json` trước khi đưa vào tập thật.
  - Khoảng cách giữa 2 SFX điểm nhấn `>= 1.2s`, mức trần `-12 dB` đến `-18 dB` (không để `record_scratch` nổ `-6 dB` giật mình).

---

## 7. Quy Ước Phụ Đề & Khung Hình (Captions & Aspect Ratio)

- **Vùng đệm cấm vật thể cho Phụ đề (Subtitle Dead-Zone — Luật cứng v2.0):**
  - `16:9` (Video ngang): Toàn bộ dải **`y = 80%..100%`** (`ndc.y < -0.60`) là vùng dành riêng cho phụ đề (`y = 86%`). **CẤM** để mặt/miệng, biển chữ (`HOT SOUP $1`), bánh xe cắt chữ, hay đáy xô/nhiệt kế tụt vào vùng `ndc.y < -0.60`.
  - `9:16` (Shorts): Dải **`y = 66%..78%`** dành riêng cho phụ đề (`y = 71%`), cách ly hoàn toàn nút UI YouTube Shorts bên dưới và mặt/đạo cụ phía trên.
- **Hiển thị & Điểm nhấn:**
  - `1–2 từ` mỗi nhịp (hoặc cụm ngắn `<= 12 ký tự`), font `BeVietnamPro-Bold`, viền đen dày `#111`, bóng đổ sạch.
  - **Highlight từ khóa cảm xúc/số liệu** bằng màu vàng `#FFE05C`, đỏ nhấn `#FF5A3C` hoặc xanh băng `#7EE8FF` — không để trắng 100% đơn điệu.
  - Giữ hiệu ứng xuất hiện gọn `60–80ms` (scale `0.93 -> 1.0`, không giật/flicker).

---

## 8. 7 Cổng Kiểm Duyệt Bắt Buộc Trước Khi Xuất Bản (Pre-Render & Post-Render Gates)

Mọi tập 3D phải vượt qua **100%** các cổng sau trước khi gửi người dùng duyệt:

1. **Cổng 1A — Kiểm tra va chạm camera & walker tự động (`audit_3d_scene.mjs`):**
   - Khoảng cách camera tới tâm đầu mọi nhân vật `>= R_head + 0.55m` (`>= 1.25m` cho Gấu); `0` walker trong mọi shot `CU`/`INSERT`/`2-SHOT`.
2. **Cổng 1B — Kiểm tra Socket tay, Xuyên hình `Box3` & Vùng đệm phụ đề (Bắt buộc v2.0!):**
   - Khoảng cách giữa gốc nắm mọi đạo cụ cầm tay với `handSocket` `<= 0.015m` (diệt vĩnh viễn đạo cụ bay).
   - `Box3.intersectsBox() === false` cho mọi cặp vật thể rắn không phải cha-con (`bucket` vs `thermo`, `wheels` vs `sign`, `kid` vs `cart`).
   - Đáy khung bao của mọi `focus` prop nằm trên vùng phụ đề (`minY_ndc >= -0.62` ở `16:9`).
3. **Cổng 2 — Soi 1:1 Full-Res Từng Khung Hình Đạo Cụ Chính (Bắt buộc v2.0!):**
   - **KHÔNG CHỈ** xem contact sheet nhỏ `640×360` (rất dễ bỏ sót vòng nước xuyên xô, cán quạt rời, `--20`!).
   - Bắt buộc xuất ảnh **Full-Res 1:1 (`1920×1080` hoặc crop cận đạo cụ `960×540`)** cho **100% các shot có đạo cụ cầm tay, xô/chất lỏng, biển hiệu, nhiệt kế, cutaway** và tự soi bằng 6 câu hỏi: *(1) Tay có nắm chặt cán không? (2) Có xuyên hình/chồng lớp nào không? (3) Logic bên trong vật chứa & cỡ hạt có đúng thực tế không? (4) Chữ số/biển có sạch & không bị `--20`/che không? (5) Viền outline & hiệu ứng hơi lạnh/mồ hôi có nát không? (6) Phụ đề có đè lên vật thể/chữ không?*
4. **Cổng 3 — Kiểm tra "Tắt tiếng 3 giây đầu" (Mute Hook Test):**
   - Tắt tiếng, xem 3 giây đầu: người xem có lập tức thấy rõ **hành động lạ + đạo cụ trung tâm đúng vật lý** không?
5. **Cổng 4 — Kiểm tra "Hài không cần SFX" (Dry Comedy Test):**
   - Tắt sạch SFX hài, chỉ để giọng kể + hình ảnh: cú twist & tương phản biểu cảm/đạo cụ có tự gây cười không?
6. **Cổng 5 — Kiểm tra Luật SFX & Độ lớn âm thanh (Audio Audit):**
   - `100%` SFX thuộc danh sách `VERIFIED_CLEAN` hoặc foley gốc đúng vật liệu, `0` file cấm, có ít nhất 1 cú `Hard Music Drop`, đo `ebur128` đạt `-14.0 ± 0.5 LUFS`, `TP <= -1.0 dBFS`, và nghe duyệt master bằng tai.
7. **Cổng 6 — Kiểm tra Cú Cắt Kết (Cliff-Drop Ending Check):**
   - Thời lượng đuôi sau âm tiết cuối cùng `<= 0.40s`, không treo cảnh đứng im, không tiếng vỗ tay giả.
