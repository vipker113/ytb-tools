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
