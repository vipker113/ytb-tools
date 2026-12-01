# Nghiên Cứu Cách Thức Các Kênh Top View YouTube Sản Xuất Video 3D Dài (`8 – 45 Phút`) & Kinh Dị Hoạt Hình (`3 – 5 Phút`)

> **Dữ liệu đo trực tiếp:** Truy xuất qua **YouTube Data API v3** vào ngày `01/12/2026`.

---

## 1. Bảng Số Liệu 4 Mô Hình Kênh 3D Dài Top View (`01/12/2026`)

| Mô hình | Kênh đại diện | Subs | Số video | Thời lượng phổ biến | Trung vị Views (gần đây) | Tần suất ra video | Quy mô vận hành |
| :--- | :--- | ---: | ---: | :---: | ---: | :--- | :--- |
| **1. Stylized 3D Mini-Doc** | **fern** (`@Fern-tv`) | 5,740,000 | 150 | `17–51 phút` | **5,217,318** | ~1 tập / tuần | Studio 15–20 người (*Simplicissimus* + Art Director từ *IMPERIAL*) |
| | **neo** (`@neoexplains`) | 3,050,000 | 80 | `~22 phút` | **3,165,673** | ~1–2 tháng / tập | Nhóm nhỏ (3–6 người) |
| | **Brew** (`@Brew`) | 2,900,000 | 341 | `32–90 phút` | **1,537,329** | ~1 tập / tuần | Nhóm sản xuất + compilation |
| | **IMPERIAL** (`@imperialyt`) | 535,000 | 31 | `14–24 phút` | ~950K–5.5M | ~1–2 tháng / tập | Nhóm nhỏ / Art Director 3D |
| **2. 3D Cutaway Khoa Học / Kỹ Thuật** | **Jared Owen** (`@JaredOwen`) | 4,450,000 | 122 | `12–19 phút` | **1,570,031** | ~2–3 tháng / tập | **Solo creator** (Blender + Cycles + Python) |
| | **Branch Education** (`@BranchEducation`) | 2,780,000 | 71 | `6–27 phút` | **782,363** | ~1–2 tháng / tập | Nhóm kỹ thuật nhỏ (Blender) |
| | **AiTelly** (`@AiTelly`) | 2,030,000 | 382 | `9–18 phút` | **318,960** | **~5–7 ngày / tập** | Nhóm Blender theo khuôn CAD |
| | **Animagraffs** (`@Animagraffs`) | 1,940,000 | 48 | `40–49 phút` | **1,654,413** | ~3–6 tháng / tập | Solo / Micro-team |
| | **Primal Space** (`@PrimalSpace`) | 1,950,000 | 170 | `9–11 phút` | **1,336,418** | ~1 tháng / tập | Nhóm nhỏ |
| **3. Code-Driven 3D Simulation** | **Primer** (`@PrimerBlobs`) | 1,940,000 | **24** | `15–33 phút` | **1,889,951** | 2–4 tập / năm | **Solo creator** (`primerpython` + Blender) |
| | **3Blue1Brown** (`@3blue1brown`) | 8,800,000 | 251 | `13–40 phút` | **~1.6M–3.7M** | ~1–2 tập / tháng | Solo + cộng tác (`Manim`) |
| **4. Animated Horror (`3–15p` + Compilations)** | **Llama Arts** (`@LlamaArts`) | 2,570,000 | 107 | `~9–10 phút` | **593,729** | ~1–2 tháng / tập | Stylized 3D horror |
| | **Wansee Entertainment** (`@WanseeEntertainment`) | 1,840,000 | 1,112 | `4–15 phút` | **247,688** | Hàng tuần (tập lẻ `4m35s` đạt `658K`) | Stylized 3D/2.5D horror |
| | **Horror Shorts Party** (`@HorrorShortsParty`) | 1,710,000 | 579 | `15–20 phút` | **471,545** | Hàng tuần | Animated true horror |
| | **IMR Scary Tales** (`@IMRScaryTales`) | 1,250,000 | 866 | `15–22 phút` | 90,083 | Hàng tuần | Animated horror |
| | **MJV Animations** (`@MJVAnimations`) | 608,000 | 573 | `30–40 phút` | 103,777 | Hàng tuần (ghép 3 truyện) | Stylized horror |
| | **Broccoli Animations** (`@BroccoliAnimations`) | 257,000 | 445 | `30–42 phút` | **141,811** | Hàng tuần | Stylized horror |

---

## 2. 4 Nguyên Tắc Sống Còn Khi Làm 3D Dài (`3–12 Phút`) Cho Solo / Code-Driven `three.js`

1. **Khóa Voiceover & Word Timing Trước 100% (Audio-First):** Thu âm xong toàn bộ kịch bản + căn mốc `faster-whisper` trước khi dựng bất kỳ shot 3D nào.
2. **Tái Sử Dụng Bối Cảnh & Ánh Sáng Gánh Không Khí:** Với kinh dị `3–5 phút`, bóng tối + `FogExp2` + `SpotLight` + 1 căn nhà 3 khu (Bếp / Hành lang / Phòng ngủ) giúp giảm 70% khối lượng dựng prop so với cảnh phố ban ngày mà lại tăng mạnh cảm giác điện ảnh.
3. **Nhịp Dựng Long-Form Khác Hẳn Shorts:** Tốc độ giọng `150–165 WPM`, trung bình `3.2–4.5s/shot` (dùng *slow dolly*, *static dread shot*, *POV peephole*, *CCTV*), chỉ cắt nhanh `1.4–2.2s` ở cao trào, và dùng **`Dead Silence 1.2s`** trước cú cao trào thay vì jumpscare la hét.
4. **Đòn Bẩy Compilation:** Cứ xong 3–4 tập lẻ `4–5 phút` là ghép thành 1 tập tổng hợp `15–20 phút` tăng doanh thu mid-roll với 0 chi phí dựng thêm.
