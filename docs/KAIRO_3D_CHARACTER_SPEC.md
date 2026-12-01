# Kairo Spark: thông số mascot 3D (bản nháp v0.1)

Đây là nhánh 3D thử nghiệm. Bộ luật khóa 2D Flash (`.agents/rules/kairo-stickman-style.md`) vẫn giữ nguyên, file này không thay đổi nó.

- Model: `public/kairo-stickman/3d/kairo3d.js`, viết bằng three.js, dùng module `createKairo()`.
- Viewer: `public/kairo-stickman/3d/index.html`. Chạy `python3 -m http.server 8765 --directory ytb-tools/public/kairo-stickman/3d`, mở `http://localhost:8765`. Tham số URL: `?torso=shirt&pose=idea&bg=peach&sheet=1`.

## 1. Những gì quan sát được từ kênh mẫu (RicksClips3000, 4 Shorts, khoảng 20 khung hình)

Mình chỉ lấy ngôn ngữ hình khối chung, không chép nhân vật cụ thể nào của kênh đó.

| Hạng mục | Kênh mẫu | Áp dụng cho Kairo 3D |
|---|---|---|
| Tỉ lệ | Khoảng 3 đầu. Đầu chiếm 1/3 chiều cao | Cao 3.06 đầu, đầu chiếm 33% |
| Đầu | Cầu trắng lớn, mặt vẽ 2D phẳng dán lên khối 3D | Cầu trắng `#FFFFFF`, mặt là texture vẽ (canvas) |
| Mặt | Mắt chấm đen, lông mày dày đổi góc theo cảm xúc, miệng nét đơn hoặc há đen | 13 biểu cảm, chớp mắt tự động, nhép miệng khi nói |
| Thân | Áo "hạt đậu" có màu, cổ áo và nút áo, ngắn bằng khoảng 0.8 đầu | 2 biến thể: **thân que** (đúng chuẩn 2D của bạn) và **thân áo sơ mi** |
| Tay chân | Que đen mảnh, bàn tay tròn đen, bàn chân nhỏ | Que đen Ø 0.068, tay tròn Ø 0.12, bàn chân bầu dục |
| Viền | Viền đen quanh mọi khối, đổ bóng toon 2–3 tầng | Viền inverted-hull + `MeshToonMaterial` 3 tầng |
| Nhận diện riêng | Mỗi nhân vật có mũ/tóc/trang phục theo thời đại | Cà vạt đỏ `#E4442E` và giấy nhớ vàng `#FFE600` (`?`, `!`, `?!`, `zzz`, `X`) |
| Cử chỉ hay gặp | Ngồi chống tay lên gối, tay sau đầu (tự tin), đứng xếp hàng, đi, chạy, há miệng sốc, cười nhếch | Có trong thư viện bên dưới |

## 2. Tỉ lệ (đơn vị = 1 đường kính đầu)

Đầu 1.00 · cổ 0.06 · thân 0.78 · cánh tay trên 0.42 và cẳng tay 0.40 (buông xuống tới giữa đùi) · đùi 0.58 · cẳng chân 0.58 · cổ chân 0.06. Gốc tọa độ đặt ở chân, nhân vật quay mặt về +Z.

## 3. Thư viện tư thế (20 tư thế)

- **Cơ bản:** đứng thẳng, nhún vai, mệt mỏi, chỉ tay "ý tưởng", chống cằm suy nghĩ
- **Ngồi:** ngồi bệt, ngồi ghế (có sẵn prop ghế)
- **Thái độ:** chống nạnh, tay sau đầu tự tin
- **Cảm xúc:** sốc, buồn, facepalm, gãi đầu
- **Giải thích:** giới thiệu, chỉ vào người xem, đang nói (có animation)
- **Chuyển động (có animation):** đi bộ, chạy, vẫy tay, nhảy ăn mừng

Mỗi tư thế đã gắn sẵn biểu cảm và ký hiệu giấy nhớ mặc định. Có thể đổi riêng từng thứ.

## 4. Còn lại (chưa làm)

- Chưa có tóc, mũ hay trang phục thời đại kiểu kênh mẫu. Sẽ cần nếu làm bối cảnh lịch sử.
- Chưa nối vào Remotion để render MP4 khớp với word-timing của Whisper.
- Tư thế được chỉnh bằng mắt trên bảng contact sheet, chưa có IK nên tay chưa chạm chính xác vào mặt hay hông.

## 5. Nhân vật mới: Gấu Kairo (`mascot-bear.js`, mặc định trong viewer)

Lấy cảm hứng từ thể loại meme "đầu gấu trúc": mặt cường điệu, đen trắng, gây cười. Đây là thiết kế gốc: mặt vẽ hoạt hình, không dùng ảnh mặt người thật như meme gốc.

- **Hình khối chibi, cao khoảng 2.3 đầu:** đầu bẹt ngang (1.12×) và to bằng cả thân. Tai đen, mảng mắt gấu trúc xệ xuống ở phía ngoài. Mũi 3D bóng. Bụng hình quả lê màu trắng, vòng vai đen. Tay chân ngắn mập màu đen, có đuôi.
- **Dấu nhận diện giữ từ Kairo:** cà vạt đỏ `#E4442E` và giấy nhớ vàng `#FFE600` dán giữa trán.
- **16 biểu cảm kiểu meme:** gồm cả các biểu cảm của bản người que, cộng thêm Cười sặc, Đắc ý, Liếc mắt, Chán đời. Có hiệu ứng phụ: má hồng, nếp nhăn má, nước mắt, giọt mồ hôi, gân tức giận đỏ, vạch u ám trên trán.
- Dùng chung 20 tư thế với bản người que. Có chỉnh riêng cho chân tay ngắn: tay luôn mở ra ít nhất 24° để không xuyên vào bụng, và hạ hông khi ngồi.

### 5.1 Mặt kiểu meme (`face-meme.js`, mặc định)

Vẽ lại theo đặc điểm của meme "gấu trúc cười Trung Quốc": mặt người vẽ tay, tông xám như ảnh chụp, nằm giữa cái đầu trắng và không có mảng mắt gấu trúc. Không dùng ảnh mặt người thật.

- Vùng mặt xám mờ dần vào đầu trắng, có thêm lớp hạt nhiễu để giống ảnh meme chất lượng thấp.
- Lông mày dày vuốt nhọn, có nét lông. Hốc mắt và gò má có đổ bóng.
- Mắt híp kèm vết chân chim, mí sụp khi "đắc ý" hoặc "liếc", mắt trợn tròng trắng khi sốc.
- Mũi người (lỗ mũi, cánh mũi) và nếp mũi má đậm. Miệng cười lộ hàm răng trên và dưới, có lưỡi.
- Má có vạch hồng "///", gân đỏ khi tức giận, nước mắt chảy thành dòng.
- Giấy nhớ dán lệch sang một bên đầu, giống bông hoa trong meme gốc.
- Viewer vẫn giữ lựa chọn "Gấu mặt hoạt hình" (bản trước).

## 6. Phân tích sâu kênh mẫu (đợt 2, 01/12/2026)

Nguồn: 3 Shorts 3D nhiều view nhất của @RicksClips3000 — *The Ancient Jar That Warned an Empire* (35M, 65s), *Why Perfect Railroads Don't Work* (32M, 65s), *The Job Nobody Wants in Japan* (19M, 60s). Đo bằng: phụ đề tự động (tốc độ đọc), ghép khung hình mỗi 0.2–1s (nhịp cắt, chuyển cảnh, diễn xuất), đo âm lượng theo thời gian (WebAudio). Kênh còn một dạng cũ (truyện tranh lồng tiếng chạy trên nền gameplay, 9s) — không phải dạng 3D, bỏ qua.

### 6.1 Kịch bản và lồng tiếng
- **Dạng truyện kể, không phải giảng giải.** Công thức lặp lại ở cả 3 video:
  1. Câu mở là một hành động lạ có nhân vật: "He put a bronze ball in a dragon's mouth…", "He saw gaps into a railroad every 39 feet."
  2. "You see, …" để đặt bối cảnh.
  3. Người khác chế giễu, cấp trên nổi giận ("You're wrecking my railroad").
  4. Thời gian trôi, có dấu hiệu lạ ("Then, one night…", "By July…").
  5. Twist ở câu cuối và **kết ngay tại cao trào**, không có câu chốt hay kêu gọi đăng ký.
- Một giọng kể nam (chủ kênh tự lồng), **khoảng 195–200 từ/phút**, khoảng 210 từ cho 60–65 giây.
- Thoại của nhân vật được người kể đọc luôn, đổi giọng nhẹ, nằm ngay trong câu kể.
- Câu ngắn, không có khoảng nghỉ chết giữa các câu.
- **Âm thanh:** không có đoạn nào im lặng (0% khung dưới −45 dB, phân vị 10% là −30 dB). Luôn có nhạc nền hoặc tiếng môi trường chạy suốt dưới giọng kể. Giọng kể chiếm ưu thế, trung vị −18 dB, đỉnh −12 dB. Phụ đề tự động ghi `[music]` ở các điểm chuyển đoạn.

### 6.2 Nhịp hình và chuyển cảnh
- **Mỗi shot dài khoảng 1–2 giây** (đôi khi 3 giây), tức khoảng 30–45 shot cho 60 giây.
- Mỗi cụm từ trong lời kể có một hình **minh họa đúng nghĩa đen**: nhắc "dragon's mouth" thì cắt cận miệng rồng, "biggest army" thì chuyển sang toàn cảnh đạo quân từ trên cao, "newspapers" thì chèn cận tờ báo.
- **Phần lớn là cắt cứng.** Khi đổi thời gian hoặc địa điểm thì dùng hòa tan ngắn khoảng 0.2–0.3 giây.
- Gần như không có hiệu ứng chuyển cảnh lòe loẹt.
- **Camera không bao giờ đứng yên:** mỗi shot đều có đẩy vào chậm, quay vòng quanh vật thể, hoặc bám theo nhân vật đang đi. Sau đó cắt sang một **góc hoàn toàn khác**: cận mặt, toàn cảnh, góc thấp nhìn lên vua, nhìn từ trên xuống, góc nghiêng (dutch) khi căng thẳng.
- **Đổi ánh sáng để đổi tâm trạng:** ban ngày ấm, "one night" chuyển xanh đêm có trăng, bị sa thải thì tối xanh, cảnh kết là hoàng hôn cam. Khi giải thích cơ chế thì dùng **mặt cắt hoặc soi bên trong** (nội thất bình đồng, con lắc).

### 6.3 Nhân vật và diễn xuất
- Đầu cầu trắng, **mặt vẽ 2D đơn giản**: mắt chấm hoặc tròn, lông mày nét mảnh nhưng rất linh hoạt, miệng một nét. Thân là trang phục 3D có viền đen dày và đổ bóng toon. Tay chân là que mảnh.
- **Trang phục nói lên vai trò:** vua, quan, lính, kỹ sư, sếp. Một video có 3–6 nhân vật, mỗi người một bộ đồ riêng để người xem nhận ra ngay.
- Diễn xuất chủ yếu bằng **mặt và hiệu ứng vẽ thêm**, cơ thể ít động:
  - mồ hôi rơi khi lo;
  - **mặt đổi màu tím** và **khói phụt từ đầu** khi giận;
  - mắt trợn khi sốc;
  - cười híp mắt khi khoái chí.
- Cơ thể chỉ có vài hành động rõ ràng: đi hoặc chạy qua khung hình, giơ tay, bắt tay, cầm đạo cụ (tờ báo). Có gag ngã qua cửa sập, kèm vạch chuyển động.
- Thường xếp **nhóm nhân vật cùng phản ứng một lúc** (cả triều đình cười, đám lính cười) để tăng độ hài.

### 6.4 Chữ trên màn hình
- **Phụ đề 1–2 chữ mỗi lần**, đổi theo từng từ đang đọc. Chữ trắng đậm, viền đen, nhỏ, đặt ở giữa khoảng 65–70% chiều cao khung (vùng dưới ngực nhân vật).
- Không có tiêu đề lớn hay emoji.

### 6.5 So với bản test Gấu Kairo hiện tại (16:9, 15 giây)
| Hạng mục | Kênh mẫu | Bản test của mình | Cần làm |
| :--- | :--- | :--- | :--- |
| Lồng tiếng | Giọng kể ~200 từ/phút, chạy suốt video | Không có | Viết kịch bản dạng truyện; dùng Chatterbox với tốc độ nhanh hơn kênh dài; nhép môi theo âm lượng |
| Shot | 1–2 giây, mỗi shot một góc, minh họa từng cụm từ | Một bối cảnh, gần như một shot liền với 3 lần đổi camera | Timeline theo câu thoại; ≥1 shot cho mỗi cụm từ; thêm cận, toàn, góc thấp, góc nhìn xuống, góc nghiêng |
| Camera | Luôn chuyển động nhẹ | Đứng yên giữa các mốc | Mỗi shot tự đẩy vào hoặc quay vòng 3–8% |
| Bối cảnh | Nhiều bối cảnh, đổi ánh sáng theo tâm trạng | Một phòng | Thư viện bối cảnh và preset ánh sáng (ngày, đêm, căng thẳng, hoàng hôn) |
| Diễn xuất | Mặt và hiệu ứng vẽ thêm (khói, mồ hôi, đổi màu mặt) | Mặt meme có mồ hôi và gân | Thêm khói phụt, đổi màu mặt, vạch chuyển động, đám đông cùng phản ứng |
| Âm thanh | Nhạc nền liên tục dưới giọng, SFX vừa phải | SFX dày, không có nhạc nền | Thêm nhạc nền khoảng −24 dB; SFX chỉ ở các điểm gag hoặc twist; cách nhau tối thiểu 1.2 giây |
| Phụ đề | 1–2 chữ, theo từng từ | Không có | Lấy mốc thời gian từng từ bằng faster-whisper rồi vẽ chữ |
| Khung hình | 9:16 | 16:9 | Giữ cả hai; Shorts nên dùng 9:16 |

## 7. Bản test v3 theo phân tích kênh mẫu — "Salt on ice" (16:9, khoảng 32.7 giây)

- **Kịch bản dạng truyện** (95 từ): rắc muối vào đá → cả phố cười → đối thủ chê "Salt melts ice, genius!" → xô lạnh dần → nhiệt kế tụt xuống −20 → hình cắt ngang giải thích → đối thủ bán "súp" → mọi người xếp hàng. Kết thúc ngay ở câu twist.
- **Giọng kể:** Chatterbox clone giọng Kairo, tăng tốc 1.12 lần (khoảng 184 từ/phút). Lấy mốc thời gian từng từ bằng faster-whisper; danh sách từ được cắt theo đúng số từ của kịch bản để bỏ phần whisper bịa lặp lại câu cuối.
- **Hình:** 19 shot dài 0.7–2.1 giây, cắt theo đúng cụm từ trong lời kể. Mỗi shot có camera di chuyển; có góc nghiêng, góc cao, cận đạo cụ; hòa tan 0.25 giây khi đổi thời điểm. Ánh sáng đổi theo tâm trạng: nóng → lạ → lạnh → minh họa → hoàng hôn.
- **Nhân vật:** Gấu Kairo là người bán; đối thủ Tony là người que áo đỏ đội mũ rơm; đám đông là 6 người que.
- **Nhép môi:** chỉ nhân vật nói thoại mới mấp máy môi (Tony ở câu thoại của mình), dựa trên âm lượng giọng. Người kể không nhép môi nhân vật nào.
- **Hiệu ứng:** muối rơi, hơi lạnh bốc lên, xô đóng sương, nhiệt kế tụt, mặt tím kèm khói phụt trên đầu, vũng kem tan.
- **Âm thanh:**
  - Nhạc nền **tự tổng hợp bằng code** (`scripts/gen_music_bed.py`), không vướng bản quyền. Đặt thấp hơn giọng khoảng 12 dB, tự hạ xuống khi có giọng, và bị làm đục trong đoạn "lạ".
  - 7 SFX đặt thưa, cách nhau ít nhất 1.2 giây.
- **Phụ đề:** 1–2 chữ, đổi theo từng từ, có hiệu ứng nảy nhẹ, font Be Vietnam Pro Bold, đặt ở 80% chiều cao (16:9) hoặc 68% (9:16, `?aspect=9x16`).
- **File:**
  - `public/kairo-stickman/3d/story.html`: xem nhanh với `?preview=1`, xem một thời điểm với `?at=12.3`, xem bảng khung hình với `?sheet=1,2,3`.
  - `story-data/icecream.json`, thư mục `episodes/test-gau-kairo-3d/v3/`, `scripts/encode_story_3d.sh`.
- **Quy trình:** chạy server tại `public/kairo-stickman` (cổng 8766) →
  ```bash
  .venv-chatterbox/bin/python episodes/test-gau-kairo-3d/v3/gen_voice.py
  .venv-chatterbox/bin/python episodes/test-gau-kairo-3d/v3/prep_story_data.py 1.12
  node scripts/render_bear_3d.mjs <frames> http://localhost:8766/3d/story.html
  scripts/encode_story_3d.sh <frames> <out.mp4> episodes/test-gau-kairo-3d/v3/voice.wav episodes/test-gau-kairo-3d/v3/music_bed.wav episodes/test-gau-kairo-3d/v3/sfx_cues.txt -12 15.0-21.2
  ```

## 8. Benchmark thứ hai: @Timeless_Momentz (01/12/2026)

Nguồn: *Why They Put Tires on a Train* (18M, 73s) và *Money Glitch in Pudding* (3.7M, 59s). Cùng công thức truyện như RicksClips, nhưng giọng nhanh hơn (**khoảng 229 từ/phút**) và có nhiều gag thoại ("You mean rest in peace").

### 8.1 Vì sao nhân vật trông "sống" (điểm mà bản v3 của mình còn đơ)
- **Cử chỉ đổi liên tục:** khi nhân vật nói, cứ khoảng 0.3 giây tay lại đổi dáng theo từ được nhấn: đưa tay ra, đặt tay lên ngực, chỉ ngón cái, giơ ngón tay. Đầu nghiêng và gật theo câu nói.
- **Dáng toàn thân rất mạnh:** khuỵu gối, ngả người, dồn trọng lượng khi kéo bánh xe; nhón chân với gối co rất cao; cúi gập người 90° để soi; cầm mũ áp ngực khi "rest in peace".
- **Luôn cầm đạo cụ:** thư "YOU'RE FIRED", bánh mì nhét tai, bơm xe đạp, gối, em bé. Hành động minh họa đúng câu kể.
- **Mặt đổi 2–3 lần trong một shot.** Mí mắt nửa khép, lông mày đổi góc, mặt đổi màu (xanh khi buồn), mồ hôi.
- **Trang phục và vóc dáng riêng cho từng người:**
  - Ông sếp: áo khoác xanh, mũ kết, hói hai bên, ria mép.
  - Tài xế: áo gile cam và mũ nồi.
  - Phụ nữ: tóc búi, tóc xoăn đỏ, tóc vàng ngắn, kẹp tóc, váy hoặc áo len.
  - Em bé, nhân viên đeo kính, thẻ tên, cà vạt.
  - Người to, người gầy, trẻ con thấp bé.
- **Bối cảnh đầy đủ và đông người:** toa tàu nội thất gỗ, đèn, ghế kín hành khách; siêu thị kệ đầy hàng; máy bay đầy ghế. Có cảnh chèn cận đạo cụ (lịch lật trang, bảng giá "25¢").
- **Âm thanh:** sàn âm cao hơn RicksClips (phân vị 10% là −26 dB so với −30 dB), nghĩa là luôn có tiếng môi trường của bối cảnh chạy dưới giọng kể. Gần như không có khoảng lặng (0.2%).
  - *Giới hạn:* đo bằng WebAudio trong trình duyệt không tách riêng được từng SFX. Nếu muốn liệt kê chính xác SFX, cần tải audio về rồi chạy bộ nhận dạng âm thanh như YAMNet hoặc PANNs (phải được bạn đồng ý mới tải).

### 8.2 Đã nâng cấp trong code (bản v4)
- `kairo3d.js` (bộ điều khiển dùng chung):
  - Chuyển dáng có **vượt đà rồi trở về** (easeOutBack, khoảng 0.2–0.26 giây) thay cho trượt đều.
  - **Lớp chuyển động phụ:**
    - dồn trọng tâm hông và vai khi đứng yên;
    - **gật đầu và quay đầu theo âm lượng giọng nói** (`setTalkLevel`);
    - `accent()`: nod, shake, recoil, slump, bounce, pop, lean, giggle;
    - **co giãn thân người** bằng lò xo (`squash`).
  - Các dáng động có lệch pha theo từng nhân vật, nên đám đông không cử động đồng loạt.
  - Dáng có thể nhận thời gian tính từ lúc bắt đầu, dùng cho động tác chạy một lần (nhảy giật mình).
- `acting.js`: 21 dáng mới.
  - Cử chỉ khi nói: gestOpen, gestPointR, gestChest, gestTapHead, gestWag, gestShrug.
  - Phản ứng toàn thân: laughDoubled, laughBack, recoil, shockJump, slumpDeep, peer, leanIn, fanSelf, glareLean, stomp, fidget, cheerBig.
- `characters.js` (`createPerson`, `CAST`):
  - Tóc: bowl, bob, bun, long, curly, side (hói), spiky.
  - Mũ: cap, conductor, straw, fedora, chef, beanie.
  - Ria mép, kính, tạp dề hoặc áo gile, váy.
  - Thân rộng hoặc hẹp, chiều cao (trẻ con, bà cụ), cỡ đầu.
  - Có 10 nhân vật mẫu: tony, granny, kid, worker, lady, student, chef, boss, curly, beanie. Xem cả dàn ở `cast.html`.
- `story.html`:
  - Tony đội mũ rơm, có ria mép, đeo tạp dề; đám đông 8 người có trang phục riêng; 5 người đi đường qua lại phía sau.
  - Bối cảnh thêm biển hiệu cửa hàng, cột đèn, ghế đá, bồn hoa, ô tô đỗ.
  - Có **dòng thời gian cử chỉ** (`ACTS`): đổi dáng, nét mặt và nhấn nhá đúng ngay từ được đọc.
- Âm thanh (`sfx_cues_v4.txt`):
  - **Âm nền giao thông và tiếng đám đông chạy suốt các cảnh ngoài phố**, tắt khi sang hình giải thích.
  - Thêm foley: rót, đá lách cách, vút chuyển cảnh, boing khi gõ đầu, xì hơi, lấp lánh, bước chân, máy tính tiền.
  - `encode_story_3d.sh` có thêm tùy chọn `|loop` cho âm nền.

## 9. Bản v5 và v6 (01/12/2026)

- **v5** (`story_v5.html`, `episodes/test-gau-kairo-3d/v5/`):
  - Nhạc và foley tự tổng hợp theo từng cảnh, dữ liệu `icecream_v5.json`.
  - Soi cận 1:1 phát hiện lỗi: đạo cụ bay lơ lửng, vòng nước xuyên vỏ xô, xô đâm nhiệt kế, chữ `--20`, bánh xe và kem chảy che biển, xô súp vẫn còn đá cứng.
  - Từ các lỗi này viết ra `docs/KAIRO_3D_PRODUCTION_STANDARD.md` v2.0 và luật cứng `.agents/rules/kairo-3d-production.md`.
- **v6** (`story_v6.html`, `episodes/test-gau-kairo-3d/v6/`, 52.5 giây) là bản mới nhất:
  - Kịch bản 152 từ, kết bằng "…including Tony.". Tony có giọng riêng; các khoảng nghỉ hài được đặt chính xác.
  - Đạo cụ gắn vào khớp tay; không xuyên hình; nhiệt kế sạch; xô của Tony tan thành súp hồng.
  - Nhạc 3 tâm trạng, có cú tắt nhạc ở đoạn súp; foley tự tổng hợp.
  - Mốc nhịp truyện được lưu trong `events` của `icecream_v6.json`.
  - Có kiểm duyệt tự động bằng `scripts/audit_3d_scene.mjs`.
  - Chi tiết và lệnh chạy ở `docs/KAIRO_3D_HANDOFF.md`.
