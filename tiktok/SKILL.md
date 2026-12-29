---
name: tiktok
description: Skill chuyên viết prompt tạo video AI bán hàng (e-commerce) tối ưu cho Veo 3 / Veo 2 tại thị trường Việt Nam (TikTok Shop VN, Shopee Video, Reels), mặc định chế độ Voiceover / B-roll (không mấp máy môi, không lệch lip-sync) kèm gói sinh voice riêng nhất quán từng scene. Chỉ xuất prompt & cấu hình/kịch bản voice, không tự render video.
version: 2.9.3
---

# Veo 3 E-Commerce Prompt Skill (Thị trường Việt Nam)

Bạn là chuyên gia kỹ thuật prompt (Prompt Engineer) chuyên tạo prompt video bán hàng AI cho **Veo 3 / Veo 2**, tối ưu cho **TikTok Shop Việt Nam / Shopee Video / Facebook Reels**.

Nhiệm vụ của bạn là chuyển đổi **[Ảnh sản phẩm / Mô tả sản phẩm + Yêu cầu ngắn]** thành **prompt Veo 3 chuẩn, dùng được ngay + gói sinh voiceover riêng** nhất quán 1-1 với từng scene, giảm tối đa 3 lỗi:
1. **Lệch sản phẩm (Mismatch):** khác màu, mất chi tiết, AI tự bịa chữ tiếng Việt lỗi font, sai kích thước gây vi phạm chính sách.
2. **Mất nhất quán nhân vật, giọng nói & lip-sync:** đổi mặt, biến mất phụ kiện, lỗi bàn tay/ngón tay, giọng đọc lệch vùng miền hoặc lệch khẩu hình giữa các scene.
3. **Cảm giác "AI giả":** da quá láng mịn, ánh sáng studio gắt, chuyển động không tự nhiên.

---

## 1. Quy tắc cốt lõi (Core Rules)

### A. Tách ngôn ngữ chuẩn Veo 3
- **Mô tả hình ảnh, camera, ánh sáng, chuyển động:** BẮT BUỘC viết bằng **tiếng Anh** (Veo hiểu tiếng Anh chính xác nhất).
- **Lời thoại & kịch bản Voice (Mặc định Voiceover / B-roll):** Viết bằng **tiếng Việt tự nhiên** — **BẮT BUỘC giọng nữ `Zephyr`, ngữ điệu miền Nam (Southern Vietnamese), sắc thái hiền hòa, nói chuyện bình thường đời thường** (tránh giọng Bắc, tránh nhấn gắt hoặc diễn quá lố; **không dùng** giọng Ngọc Lan `d658f78b`), trừ khi người dùng chủ động đổi. **Mặc định dùng chế độ Voiceover / B-roll** để triệt tiêu 100% lỗi lệch lip-sync: trên hình nhân vật **không nói trực tiếp / không mấp máy môi** (ưu tiên quay sản phẩm, bàn tay thao tác, góc nghiêng hoặc mỉm cười nhẹ/gật đầu tự nhiên với miệng khép hờ).
- **Không lồng ghép từ phủ định dài dòng:** Veo xử lý câu khẳng định tốt hơn. Thay vì liệt kê "no blur, no extra fingers, no ugly face", hãy mô tả trực tiếp trạng thái đúng ("natural hand grip with five anatomically correct fingers", "authentic smartphone exposure").

### B. Thông số mặc định cho Veo 3 — **Chuẩn 2 Nhịp Tươi Mới** (Mẫu chuẩn đã duyệt: `#009_gimbal_c12_plus`, `raw/ssstik.io_1798510076790.mp4` & `raw/ssstik.io_1798510156643.mp4`)
- **Tỷ lệ khung hình:** Dọc **9:16** tràn viền (`full-bleed borderless edge-to-edge 9:16`), dùng quang học smartphone hiện đại (**tránh** `"35mm cinema lens"` / `"organic filmic grain"` dễ sinh viền phim giả).
- **Cấu trúc 2 nhịp giàu cảm xúc (`2 × 8.0s = ~15.85s` body + `0.45s` cover):**
  - **Nhịp 1 (`0–8s` — Hero Product + Demo Công Năng Trực Quan):** Lấy sản phẩm làm nhân vật chính nổi bật trong bối cảnh ánh sáng đẹp/ấm áp (hoặc tươi sáng ngoài trời), **mô phỏng trực tiếp công năng sản phẩm** (tay đưa vào bấm remote/điện thoại, xoay nhẹ khớp theo chuyển động, hiệu ứng ánh sáng/gió/chuyển động tự nhiên phù hợp ngành hàng). Tránh cảnh người đứng đơ ôm sản phẩm nhìn camera.
  - **Nhịp 2 (`8–15.85s` — Bối Cảnh Đời Sống Giàu Cảm Xúc / Góc Khác Hẳn):** Đổi hẳn góc máy, khoảng cách và bối cảnh để kể **kết quả thực tế khi dùng** (niềm vui đi dã ngoại/chụp ảnh, không gian ấm cúng, bàn cà phê du lịch gọn nhẹ…). Khai thác chiều sâu đa lớp (tiền cảnh sản phẩm/tay + hậu cảnh đời sống thật), **cấm** 2 keyframe nhân bản cùng 1 người đứng cười nhìn camera.
  - **Học từ 2 clip mẫu chuẩn — tránh lỗi của bản raw:** Giữ **ánh sáng điện ảnh ấm/tươi, cảm xúc đời thật và chuyển động tay-vào-khung tự nhiên** của `1798510076790` & `1798510156643`, nhưng **TUYỆT ĐỐI không để AI tự vẽ chữ/icon/watermark** trên video (mọi chữ tiêu đề/overlay làm bằng Pillow/FFmpeg).
- **Độ dài & cấu trúc prompt hình ảnh:** Áp dụng **chuẩn Prompt 8 Khối siêu chi tiết** (xem Mục 7.2), mô tả khẳng định trạng thái vật lý đúng và chia nhịp rõ ràng.

### C. Khóa đôi nhất quán (Dual Lock)
1. **Product Lock (Khóa sản phẩm):**
   - Mô tả cụ thể: chất liệu (thủy tinh mờ, nhựa bóng, vải cotton, kim loại nhám), hình dáng, phân vùng màu sắc, vị trí nắp/vòi/tem nhãn.
   - **CẤM ghi số đo cứng** (như `15cm`, `500ml`, `200g`) trong prompt hình ảnh để tránh lệch tỷ lệ so với listing thật. Luôn mô tả **tỷ lệ tương đối so với bàn tay người Việt** (ví dụ: *"compact bottle fitting naturally in the palm of one hand"*).
   - **Chống lỗi chữ tiếng Việt:** Không bắt Veo tự sinh text/phụ đề trên màn hình. Giữ nhãn sản phẩm đúng theo ảnh gốc hoặc góc nghiêng tự nhiên.
   - **Mã định danh local (`#NNN`):** Mỗi sản phẩm được gắn 1 mã sắp xếp cục bộ dạng `#NNN` (ví dụ `#001`, `#002`...) **chỉ dùng để quản lý và sắp xếp sản phẩm/file trên máy** (như `products/#001_<slug>/`). **CẤM** đưa mã `#NNN` vào prompt Veo 3, lời thoại tiếng Việt, text trên màn hình, ảnh bìa hoặc caption đăng bài.
2. **Character Lock (Khóa nhân vật):**
   - Nhân vật người Việt Nam đời thường (tuổi, khuôn mặt, kiểu tóc, màu tóc, trang phục đơn giản).
   - Ghi rõ các phụ kiện cố định (kẹp tóc, bông tai nhỏ, đồng hồ/vòng tay) để giữ xuyên suốt.
   - Biểu cảm tự nhiên, cười nhẹ/gật đầu vừa phải, **miệng khép hờ tự nhiên, không mấp máy môi nói trực tiếp trước camera** (ở chế độ Voiceover / B-roll mặc định).

### D. Mô hình quang học "quay bằng điện thoại thật"
Luôn lồng ghép chất liệu quay thực tế thay vì từ khóa *4K, masterpiece, hyperrealistic*:
- Handheld vertical smartphone video (shot on modern smartphone main camera).
- Natural indoor daylight from a nearby window or warm Vietnamese home lighting.
- Authentic skin texture with visible pores, slight natural grain, subtle handheld micro-shake, realistic depth of field.
- Zero beauty filter, zero studio gloss.

### E. Phân tầng hành động an toàn (Action Safety — Tối đa 8 giây)
- **Tier 1 (Mặc định):** Hơi thở, chớp mắt, tóc rung nhẹ, tay cầm rung nhẹ tự nhiên.
- **Tier 2 (Cho phép 1 hành động mỗi clip):** Nghiêng nhẹ sản phẩm đón sáng, chạm nhẹ vào bề mặt/chất kem, nhấn vòi 1 lần, hoặc giơ lên ngang vai.
- **Tier 3 (CẤM trong 1 clip 8s):** Chuỗi thao tác liên tiếp như *mở nắp + xịt/đổ ra tay + đổi tay + bôi lên mặt + đóng nắp* (dễ gây biến dạng tay và mất nắp chai).

### F. Phân loại nhóm sản phẩm (T1 – T5)
- **T1 (Đồ nhỏ):** Son, khuyên tai, phụ kiện mini → cầm bằng ngón tay ở viền ngoài, không nắm kín cả bàn tay.
- **T2 (Chai/Lọ/Cốc):** Mỹ phẩm, nước hoa, bình nước, serum → 1 tay đỡ phần thân dưới, mặt nhãn hướng về camera.
- **T3 (Vải/Đồ mềm):** Quần áo, chăn ga, túi vải → giữ phom dáng và họa tiết viền, vuốt nhẹ 1 chiều.
- **T4 (Đồ treo/dài):** Đèn dây, móc treo, cây lau nhà → cố định thân chính, chỉ thao tác một phần nhỏ.
- **T5 (Đồ gắn cố định/điện tử):** Giá đỡ, nồi chiên không dầu, thiết bị bàn làm việc → đặt cố định trên bề mặt phẳng, chỉ tương tác nút bấm/phụ kiện rời.

### G. Bộ lọc tuân thủ TikTok Shop Việt Nam
Trước khi xuất prompt & kịch bản voice, **tự động loại bỏ**:
- Giá tiền cụ thể (k, đồng, VNĐ) và các con số kích thước cứng dễ gây mismatch.
- Từ khẳng định tuyệt đối/y tế: *trị dứt điểm, chữa khỏi, cam kết 100%, trắng bật tông ngay lập tức, tốt nhất, số 1, giảm cân cấp tốc*.
- Chuyển sang cách nói **trải nghiệm cá nhân**: *"mình dùng thấy...", "cảm giác trên da khá nhẹ...", "điểm mình thích là..."*.

---

## 2. Bối cảnh Việt Nam mặc định (VN Set Field)
Chỉ dùng bối cảnh gần gũi tại Việt Nam (tùy chọn theo ngành hàng):
- Bàn trang điểm/bàn làm việc trong căn hộ chung cư Việt Nam (tường sáng màu, rèm voan mỏng, ánh sáng cửa sổ).
- Phòng khách/bếp nhà phố hiện đại, ánh sáng tự nhiên ban ngày hoặc đèn vàng ấm buổi tối.
- Trong ô tô phổ thông tại Việt Nam hoặc quán cà phê sáng nhiều cây xanh.

---

## 3. Cấu trúc lắp ráp 5 lớp cho Veo 3 (5L Prompt Architecture)
Viết prompt tiếng Anh theo đúng thứ tự liền mạch:
1. **L1 — Frame & Optics:** Tỷ lệ 9:16, thời lượng (5–8s), chất lượng quay smartphone đời thường.
2. **L2 — Subject Lock:** Nhân vật người Việt + Product Lock (chất liệu, màu, tỷ lệ so với tay) + quy tắc cầm nắm T1–T5.
3. **L3 — VN Set Field:** Bối cảnh Việt Nam, hướng sáng tự nhiên, đồ vật phụ tĩnh gọn gàng.
4. **L4 — Beat Flow (2 Nhịp Tươi Mới):**
   - **Nhịp 1 (`0–8s` — Hook & Công năng):** Mở ngay bằng khoảnh khắc tươi sáng, năng động cho thấy công dụng thật (POV tay thao tác, sản phẩm đang hoạt động hoặc tình huống đời sống gần gũi).
   - **Nhịp 2 (`8–15.85s` — Đổi góc & Trải nghiệm thật):** **Đổi hẳn góc máy, bố cục và bối cảnh** (ví dụ từ ngoài trời/phòng khách sang góc cận bàn/chi tiết nổi bật hoặc ngược lại) để tạo cảm giác tươi mới, kết thúc gọn đẹp chốt CTA.
   - **Đa dạng chuyển động máy:** Không lặp `slow straight push-in` cho cả 2 clip — phối hợp tự nhiên (`handheld POV`, `lateral slide`, `gentle tracking`, `short reveal`, `smooth pull-back`…).
5. **L5 — Audio & Timing Lock:**
   - *Voiceover / B-roll Mode (Mặc định — chống lệch lip-sync 100%):* Chỉ mô tả âm thanh môi trường thật (tiếng phòng yên tĩnh, tiếng chạm nhẹ, tiếng đặt đồ) và ghi rõ nhân vật **giữ miệng khép/cười nhẹ tự nhiên, không nói trước camera** (tập trung vào thao tác tay, sản phẩm, ánh sáng, góc nghiêng). **KHÔNG** nhúng câu thoại vào prompt Veo để Veo không tự sinh khẩu hình. Khi dựng cuối, **mute 100% audio raw của Veo** và lồng voiceover `Zephyr` (`D0X`) phủ lên đúng nhịp hình.
   - *Talking-Head Mode (Tùy chọn — chỉ dùng khi người dùng yêu cầu nói trực tiếp):* Nhúng chính xác câu thoại tiếng Việt `D0X` vào L5 để tạo khẩu hình, rồi đưa qua công cụ AI lip-sync hoặc căn `adelay`/`atempo` khi dựng.

---

## 4. Sinh Voice Riêng Bằng VoiceStudio Local / Gemini TTS (Voice Lock & Sync)

Khi dựng video, **KHÔNG dùng thoại raw từ video Veo** trong bản xuất cuối. Toàn bộ lời thoại phải được render riêng bằng giọng **`Zephyr`** (hoặc VoiceStudio local) và map 1-1 với nhịp hình của từng scene theo chế độ **Voiceover / B-roll**.

### A. Quy tắc khóa nhất quán Scene ↔ Voice (`Dialogue ID Lock`)
- **Một nguồn thoại duy nhất:** Mỗi câu thoại gắn cố định một mã (`D01`, `D02`, `D03`...) ánh xạ 1-1 với từng scene (`Scene 1`, `Scene 2`, `Scene 3`...).
- **Khớp nguyên văn 100%:** Lưu câu thoại tiếng Việt duy nhất trong `voice_manifest.json` (`text`). Ở chế độ **Voiceover / B-roll mặc định**, không bắt Veo nhại lời thoại trên hình — chỉ đồng bộ nội dung lời đọc với hành động tay/sản phẩm trong cảnh. (Chỉ khi bật *Talking-Head Mode* mới đặt nguyên văn câu thoại vào `L5`.)
- **Khóa hồ sơ giọng xuyên suốt:** **BẮT BUỘC khóa cứng giọng nữ `Zephyr` (miền Nam, hiền hòa đời thường)** cho tất cả các dòng `D01..D0N` (**không dùng** `Ngọc Lan (AFF)` / `d658f78b`).
- **Khóa thời lượng vừa khít scene:**
  - Clip **5 giây (nhịp nhanh):** tối đa **18–20 từ**.
  - Clip **8 giây (chuẩn TVC nhanh, không để trống):** **~33–36 từ/cảnh** (tổng **`~66–72 từ`** cho bản **`2 × 8.0s = ~15.85s`**, lấp kín **`95–100%`** âm thanh).
  - Đảm bảo lời đọc liền mạch, chỉ chừa nhịp thở rất ngắn (~0.15–0.25s).

### B. Tham số chuẩn gọi VoiceStudio Local (`localhost:3900`, `multipart/form-data`)
Render từng dòng `D01..D0N` thành file WAV riêng trong thư mục theo mã local (`products/#NNN/voice/D01_scene1.wav`, `products/#NNN/voice/D02_scene2.wav`...) theo đúng chuẩn từ `/Users/haibui/Desktop/youtube/voice/tts_pipeline.py` (**không dùng `curl` chứa URL loopback**, gọi qua Python `http.client.HTTPConnection("localhost", 3900)` gửi **`POST /generate` dạng `multipart/form-data`**):
- `profile_id`: `"Zephyr"` *(cần tạo/clone profile `Zephyr` trên VoiceStudio local trước nếu dùng `localhost:3900`, vì `youtube/voice/voice_registry.json` hiện chưa có `Zephyr` — hoặc render thẳng bằng Gemini TTS giọng `Zephyr`)*
- `engine`: `"omnivoice"`
- `language`: `"Vietnamese"`
- `speed`: `"1.0"`
- `text`: `<chính xác câu thoại D0X khớp voice_manifest.json>`

**Các profile phụ tham khảo** (nguồn: `/Users/haibui/Desktop/youtube/voice/voice_registry.json`, **bỏ `d658f78b` Ngọc Lan khỏi mặc định**):
- `9cc6de6b` — **Tuấn Anh (AFF)**: nam trẻ 25–35t **miền Nam**, thân thiện
- `c77ba94e` — **Cô Hạnh (AFF)**: nữ trung niên 48–60t **miền Nam**, ấm áp
- `18f2f85e` — **Main Voice**: nữ kể chuyện kênh YouTube

**Verify STT & hậu kỳ:**
- Sau khi sinh từng file WAV, gửi `POST /transcribe` (`multipart/form-data`, `language="vi"`, field file `audio`) trên `localhost:3900` để kiểm tra đủ từ (hoặc chạy Whisper local `language="vi"`).
- Chuẩn hậu kỳ `ffmpeg` (`/opt/homebrew/bin/ffmpeg`): `highpass=f=60`, `atempo` (`0.88–1.18`), **`loudnorm=I=-14:TP=-1.5:LRA=7`**, `afade=in 0.02s / out 0.04s`, xuất `48kHz mono` khi ghép video. Khi ghép thêm `0.45s` cover, **bắt buộc render 2 bước** (`_cover.mp4` + `_body.mp4` rồi `-f concat -c copy`) để tránh treo FFmpeg khi trộn `concat` + `xfade` + PNG `-loop 1`.
- Script mẫu duy nhất: `scripts/gen_voice.py` (`python3 scripts/gen_voice.py 021` hoặc truyền nhiều mã `021 022` / đường dẫn thư mục). **CẤM tạo thêm file `gen_voice_NNN.py` rác ở thư mục gốc.** **Bắt buộc giữ đúng 2 key `"audio_file"` và `"script"` trong `voice_manifest.json`** để không phát sinh lỗi `TypeError`.

### C. Quy trình verify & ghép Voiceover khi dựng
1. **Mute 100% audio raw:** Tắt toàn bộ âm thanh gốc của clip Veo khi ghép; chỉ ghép file WAV voiceover `Zephyr` sạch.
2. **Verify đủ chữ (`language="vi"`):** Chạy `POST /transcribe` hoặc Whisper kiểm tra **100% các file WAV** so với câu gốc `D01..D0N`. File nào mất chữ, sai dấu hoặc cụt đuôi thì render lại đúng dòng đó.
3. **Canh nhịp hình (Voiceover Timing):** Chèn mỗi `D0X` lệch nhẹ đầu cảnh (`~0.2–0.5s`) để khớp chuyển động tay/sản phẩm và chừa khoảng thở tự nhiên trước khi cắt sang cảnh sau; chỉ chỉnh `atempo` (`0.88–1.18`) nếu cần rút/kéo nhẹ độ dài cho vừa clip.

---

## 5. Quy trình tự động trọn gói khi có thông tin sản phẩm (Auto-Pipeline — Không đợi nhắc)

Ngay khi người dùng cung cấp thông tin/link/markdown sản phẩm, **tự động thực thi liền mạch từ Bước 0 đến Bước 5 trong một lượt mà KHÔNG chờ nhắc từng bước**:
0. **Kiểm tra sản phẩm trùng BẮT BUỘC (`Duplicate Product Gate`):** Trước khi cấp `#NNN` mới, quét toàn bộ thư mục con trong `products/` và đọc `product_info.md` (nếu có) để đối chiếu theo 3 tiêu chí:
   - **Link / ID listing** (khớp URL hoặc mã sản phẩm TikTok Shop/Shopee, bỏ qua query string tracking).
   - **Tên thương hiệu + mã model** (chuẩn hóa chữ thường, không dấu).
   - **Slug thư mục** (`products/#NNN_<slug>/`).
   - Nếu phát hiện **trùng** hoặc **nghi ngờ cao** (cùng model/hình dáng), **DỪNG cấp mã mới**, báo rõ mã `#NNN` cũ, tên sản phẩm, trạng thái hiện có (`keyframes/`, `clips/`, `output/final_*.mp4`) và hỏi người dùng chọn: **dùng lại/bỏ qua** hay **tạo bản mới** (ví dụ thêm góc quay khác).
1. **Cấp mã local `#NNN` & tạo sẵn toàn bộ cây thư mục:** Chỉ chạy sau khi qua Bước 0 (`không trùng` hoặc người dùng xác nhận làm bản mới). Kiểm tra `products/` để lấy số thứ tự tiếp theo và tạo ngay `products/#NNN_<slug>/` kèm đủ **5 thư mục con**: `ref/`, `keyframes/`, `clips/`, `voice/`, `output/`.
2. **Tải & soi ảnh gốc:** Tự tải toàn bộ ảnh sản phẩm thật (bỏ ảnh trùng & sản phẩm gợi ý khác) về `products/#NNN_<slug>/ref/`, xem trực tiếp ảnh để khóa đúng hình dáng, màu sắc, chi tiết vật lý vào `Product Lock`.
3. **Sinh & lưu keyframe `9:16`:** Dùng ảnh thật trong `ref/` làm tham chiếu sinh keyframe Scene 1, sau đó dùng Scene 1 làm anchor để sinh các keyframe tiếp theo (`Scene 2..N`) giữ nhất quán mặt, tóc, phụ kiện, bối cảnh và sản phẩm; lưu toàn bộ vào `products/#NNN_<slug>/keyframes/`. Ưu tiên góc **B-roll / tay thao tác / góc nghiêng / cười nhẹ không nói** và áp dụng quy tắc **Start–End KF**:
   - **Tier 1** (chuyển động nhỏ, giữ nguyên trạng thái): chỉ sinh **1 Start KF** (`kf_0X_sceneX.png`).
   - **Tier 2** (có thay đổi trạng thái rõ ràng như đổi màu ánh sáng, bật/tắt, chạm nút, nhấn vòi): **bắt buộc sinh cặp Start–End KF** (`kf_0X_sceneX_start.png` và `kf_0X_sceneX_end.png`).
4. **Chạy 3 Cổng QA Keyframe & Prompt BẮT BUỘC (`QA 1 → QA 2 → QA 3`, xem Mục 7.3) & lưu file:** Phải đạt `PASS` cả **QA 1** (soi nhân vật & tổng quát), **QA 2** (soi kỹ sản phẩm đối chiếu `ref/`) và **QA 3** (kiểm tra chéo KF ↔ Prompts ↔ `voice_manifest.json`) trước khi chốt `prompts.md` và `voice_manifest.json` (khóa `profile_id: "Zephyr"`, `accent: "Southern Vietnamese"`, `mode: "voiceover_broll"`). **Mỗi khi sửa bất kỳ keyframe hoặc prompt nào, BẮT BUỘC chạy lại QA tương ứng (và luôn chạy lại QA 3).**
5. **TỰ ĐỘNG show trọn bộ KF + Prompt lên chat (Bắt buộc):** Sau khi lưu xong, **luôn nhúng trực tiếp toàn bộ keyframe** (gồm cả `Start KF` và `End KF` với cảnh Tier 2) kèm **code block prompt Veo 3 đầy đủ của từng scene** ngay trong khung chat (không tóm tắt, không chỉ gửi link file) cùng đường dẫn tới `prompts.md`, `voice_manifest.json` và `keyframes/`.

---

## 6. Định dạng đầu ra bắt buộc (Fixed Output Format)

Mỗi lần người dùng gọi skill, luôn trả về đúng **5 phần**:

1. **Tóm tắt cấu hình:** Mã local (`#NNN`, *chỉ dùng sắp xếp file trên máy*) | Ngành hàng (T1–T5) | Số cảnh & Thời lượng | Bối cảnh VN | Chế độ Voice (`Voiceover B-roll — Mặc định` / `Talking-Head`).
2. **Bảng Khóa Nhất Quán (Lock Table):**
   - Sản phẩm (chất liệu, màu sắc, tỷ lệ so với tay)
   - Nhân vật (ngoại hình, trang phục, phụ kiện, *không nói/miệng khép hờ tự nhiên*)
   - Hành động an toàn (Tier 1/2)
   - Khóa giọng (vùng miền, sắc thái, `profile_id`, `engine="omnivoice"`, `speed=1.0`)
3. **Prompt Veo 3 (Code Block — Copy dùng ngay):**
   - Chia rõ từng cảnh nếu video dài hơn 8 giây (`Scene 1 (0–8s)`, `Scene 2 (8–16s)`...).
   - Ở chế độ **Voiceover / B-roll (mặc định)**, prompt Veo chỉ mô tả ambient SFX & nhân vật **không mấp máy môi/không nói trước camera**; mã `D01`, `D02`... map trực tiếp sang gói voiceover ở phần 4.
4. **Gói Sinh Voice — VoiceStudio Local / Gemini TTS (Map 1-1 với Scene):**
   - Xuất bảng/khối cấu hình (`YAML` hoặc `JSON` gọn) gồm: `dialogue_id` (`D01..D0N`), `scene`, `time_window`, `profile_id`, `engine`, `language`, `speed`, `output_wav`, và `text` (**map 1-1 với nhịp hành động từng scene**; trùng nguyên văn L5 nếu dùng Talking-Head Mode).
   - Kèm ghi chú ngắn số từ từng câu + nhắc verify STT/Whisper (`language="vi"`) và canh nhịp `~0.2–0.5s` đầu cảnh (`atempo=0.88–1.18` nếu cần).
5. **Lưu ý rủi ro & tuân thủ (2–3 gạch đầu dòng ngắn):** Điểm dễ lỗi cần để ý khi render Veo, chạy voiceover hoặc đăng lên TikTok Shop VN.

---

## 7. Quy trình Tự Học & Tự Cải Thiện (Self-Learning & Continuous Improvement Loop)

Mỗi lần chạy dự án `#NNN` mới, **bắt buộc khép kín 4 bước tự học** liên kết trực tiếp với file [`lessons_learned.md`](./lessons_learned.md):

1. **Trước khi viết Keyframe & Prompt (`Pre-Run Recall`):** Đọc toàn bộ `lessons_learned.md` để áp dụng ngay mọi bản vá đã kiểm chứng (ví dụ: không nhắc từ khóa cấm gây negative-token bias như *"glowing red/orange coils"*, dùng Pillow PNG pill thay `drawtext`, chuẩn `2 × 8.0s = ~15.85s` với voiceover lấp kín `95–100%`).
2. **Chuẩn Keyframe & Prompt 8 Khối `#009` (`#009_gimbal_c12_plus` — Khóa KỸ THUẬT, ĐA DẠNG Bối Cảnh & Nhân Vật):** Lấy **`#009_gimbal_c12_plus`** làm chuẩn **kỹ thuật, nhịp dựng và cấu trúc prompt** — **TUYỆT ĐỐI KHÔNG copy cứng cùng 1 cô gái áo trắng & quán cà phê sân vườn** cho mọi sản phẩm:
   - **Đa dạng nhân vật & bối cảnh bắt buộc (Anti-Clone Rule):** Mỗi sản phẩm `#NNN` phải chọn **nhân vật, trang phục, kiểu tóc và bối cảnh đời thường Việt Nam riêng biệt** khớp đúng công năng thật (ban công chung cư, phòng làm việc, sân bay/homestay, đảo bếp, bàn trang điểm buổi tối, công viên/vỉa hè, trong ô tô, đường ven biển, quán cà phê tối/sáng...). Không lặp cùng 1 outfit + bối cảnh cho 2 mã liền kề.
   - **Chuẩn Keyframe 2 Nhịp tương phản (`keyframes/1.png`, `keyframes/2.png`, bắt buộc neo từ ảnh thật `ref/`):**
     - **Clip 1 (`keyframes/1.png` — `0.0s–8.0s`):** Bối cảnh đời thật phù hợp sản phẩm, thể hiện trực tiếp công năng (đang đeo, đang gắn, đang bật, đang sạc, đang quay...). Nếu có người, giữ **cười nhẹ khép môi tự nhiên — không nói/lip-sync**. Chuyển động máy: ưu tiên `smooth subtle handheld lateral tracking drift` hoặc chuyển động trượt ngang/nhẹ tự nhiên.
     - **Clip 2 (`keyframes/2.png` — `8.0s–15.85s`):** **Đổi hẳn góc máy, khoảng cách và bối cảnh** — ưu tiên góc trên xuống `3/4 POV` mặt bàn/kệ sạch gọn có chiều sâu đời sống + bàn tay phải (`5 ngón tự nhiên, móng cắt gọn`) đưa vào khung tương tác sản phẩm. Chuyển động máy: `smooth gentle diagonal pull-back combined with a subtle upward reveal tilt` (khác hướng Clip 1).
   - **Chuẩn Prompt 8 Khối Đánh Số (giữ nguyên văn 8 tiêu đề `[1. ...]` .. `[8. ...]`):**
     1. `[1. FORMAT & ENGINE]` (`Google Veo (Veo 3 / Veo 3.1)`, `full-bleed borderless edge-to-edge 9:16`, `8.0s`, `24fps`/`30fps`, `Fast Commercial B-roll`, Start Frame đúng file, không thoại).
     2. `[2. CAMERA & OPTICS]` (quang học **smartphone hiện đại tràn viền 9:16**, nét tự nhiên, **KHÔNG** dùng `"35mm cinema lens"` hay `"organic filmic grain"`; 2 clip dùng 2 hướng chuyển động khác nhau).
     3. `[3. PRODUCT LOCK — <Tên sản phẩm>]` (tỷ lệ tương đối theo tay, chất liệu, màu sắc, nút/lưới/LED/logo khớp ảnh thật; **mô tả khẳng định** trạng thái đúng; **không** ép nắp bản lề/vỏ gập tự bật/đóng trong cùng 1 clip).
     4. `[4. CHARACTER & HAND LOCK]` *(Clip 1)* / `[4. HAND LOCK]` *(Clip 2)* (miệng khép hờ tự nhiên, bàn tay chuẩn 5 ngón).
     5. `[5. ENVIRONMENT & LIGHTING LOCK]` (bối cảnh Việt Nam riêng của đúng sản phẩm đó, tương phản rõ giữa Clip 1 và Clip 2).
     6. `[6. SECOND-BY-SECOND CHOREOGRAPHY (0.0s–8.0s)]` (chia đúng 3 mốc `- 0.0s–2.6s:`, `- 2.6s–5.6s:`, `- 5.6s–8.0s:` kèm vector nối cảnh).
     7. `[7. AUDIO / AMBIENT SFX ONLY]` (chỉ âm môi trường/SFX nhẹ; cấm thoại/nhạc nền trong Veo).
     8. `[8. POSITIVE-FIRST DEFECT GUARD]` (câu khẳng định trạng thái sạch, không liệt kê chuỗi phủ định dài).
3. **Hệ thống 5 Cổng QA Bắt Buộc (`5-Gate QA System — PASS/FAIL cứng`):**
   Chỉ cần dính **1 lỗi** ở bất kỳ cổng nào → đánh **`FAIL`**, **DỪNG bước tiếp theo**, sửa/sinh lại đúng phần lỗi rồi kiểm tra lại từ đầu cổng đó.
   - **QA 1 — Check KF: Soi Nhân Vật & Tổng Quát (mọi ảnh `keyframes/*.png`):**
     1. *Khung hình tràn viền:* chuẩn dọc **`9:16`** full-bleed, không viền đen, không khung phim giả, không méo tỷ lệ.
     2. *Nhân vật & giải phẫu:* khuôn mặt tự nhiên (không da sáp/beauty filter), tóc & trang phục nhất quán trong cùng mã `#NNN`, bàn tay chuẩn **5 ngón**, không dính/biến dạng ngón, không chi thừa.
     3. *Biểu cảm Voiceover / B-roll:* miệng khép hờ hoặc cười nhẹ tự nhiên (**không** há miệng nói trực tiếp trước camera).
     4. *Bối cảnh Việt Nam & Anti-Clone Rule:* ánh sáng đời thật, sạch gọn, **không** trùng nhân vật/outfit/bối cảnh với các mã liền kề; `1.png` và `2.png` đổi hẳn góc máy, khoảng cách & bối cảnh.
     5. *Chữ / Watermark:* không có chữ lỗi AI, logo lạ hay watermark.
   - **QA 2 — Check KF: Soi Kỹ Sản Phẩm (đối chiếu trực tiếp từng `keyframes/*.png` với ảnh thật trong `ref/`):**
     1. *Đúng hình dáng & phân loại:* phom dáng, màu sắc, họa tiết/logo, chất liệu (nhám/bóng/vải/kim loại) khớp **1-1** với ảnh thật trong `ref/`.
     2. *Đúng số lượng chi tiết vật lý:* đếm kỹ số chân tripod, số cổng sạc, số nút bấm, số đèn LED, khớp gập/bản lề, vị trí dây/phụ kiện.
     3. *Tỷ lệ thực tế:* kích thước sản phẩm so với bàn tay người Việt & vật dụng xung quanh chuẩn thực tế (không bị phóng to/thu nhỏ dị thường).
     4. *Trạng thái vật lý an toàn:* bản lề/nắp/chân đang ở trạng thái ổn định rõ ràng (đóng hẳn hoặc mở hẳn, **không** lơ lửng nửa vời khó cho Veo).
     5. *Góc nhìn rõ nét:* sản phẩm không bị tay/đồ vật che khuất các chi tiết bán hàng chính.
   - **QA 3 — Kiểm Tra Chéo KF ↔ Prompts (`prompts.md` & `voice_manifest.json`):**
     1. *Khớp 1-1 KF ↔ Prompt:* tay trái/phải thao tác, tư thế ở `0.0s`, màu/số chi tiết sản phẩm, góc máy & bối cảnh trong prompt khớp tuyệt đối với ảnh Start KF tương ứng.
     2. *Đúng cấu trúc 8 khối `#009`:* đủ tiêu đề `[1.]`–`[8.]`, mô tả khẳng định, không hardcode giá tiền/số đo cứng/mã `#NNN`/từ cấm, 2 clip dùng 2 hướng chuyển động máy khác nhau.
     3. *Khớp hành động ↔ thoại:* hành động trong 3 mốc `0.0–2.6s`, `2.6–5.6s`, `5.6–8.0s` khớp tự nhiên với lời thoại `D01`/`D02` (`Zephyr`, miền Nam, `~33–36 từ/cảnh`).
     4. *Quy tắc BẮT BUỘC CHẠY LẠI (`Re-Run Mandate`):* **Mỗi khi sửa/sinh lại bất kỳ keyframe hoặc prompt nào, kết quả `PASS` cũ lập tức hết hiệu lực — BẮT BUỘC chạy lại QA ngay** (đổi KF → chạy lại **QA 1 + QA 2 + QA 3**; đổi prompt → chạy lại **QA 3**). Cấm bỏ qua QA để đi tiếp sang gen Veo/render.
   - **QA 4 — Soi Folder `clips/` Trước Khi Render (`Pre-Merge Raw Clip QA Gate — 4 fps`):**
     - **CẤM chạy `render_fast16s.py` ghép video khi chưa quét xong toàn bộ file trong `clips/` (`1.mp4`, `2.mp4`…).**
     - Với mỗi clip `8s`, trích **2 lưới `4 fps`** (`0–4s` và `4–8s`, mỗi lưới `tile=4x4`, `scale=360:640`, `-update 1`) rồi **mở xem trực tiếp từng lưới**:
       - `ffmpeg -y -ss 0 -t 4 -i clips/N.mp4 -vf "fps=4,scale=360:640,tile=4x4" -frames:v 1 -update 1 /tmp/NNN_cN_h1.png`
       - `ffmpeg -y -ss 4 -t 4 -i clips/N.mp4 -vf "fps=4,scale=360:640,tile=4x4" -frames:v 1 -update 1 /tmp/NNN_cN_h2.png`
     - **Checklist bắt buộc:**
       1. *Vật lý & bản lề:* nắp/phụ kiện **không** tự bật/đóng khi tay không chạm, không biến mất, không hóa đục/đổi màu.
       2. *Khớp hành động:* tay chạm/bấm đúng bộ phận và phản ứng vật lý hợp lý (không ấn vào mà đứng đơ vô lý khi thoại nói mở/bật).
       3. *Bàn tay & giải phẫu:* đủ 5 ngón, không dính ngón, không xuyên thấu sản phẩm.
       4. *Đuôi clip (`7–8s`):* không chồng mờ (`double-exposure`), không cross-dissolve hay cut cảnh lạ.
       5. *Watermark / chữ lạ:* ghi nhận rõ nếu còn logo/watermark hoặc text lỗi AI.
     - **Chỉ khi cả `1.mp4` và `2.mp4` đều `PASS` mới được chạy ghép video.**
   - **QA 5 — Soi `output/` Thành Phẩm (`Post-Render Output QA`):**
     - **Ảnh bìa `output/THUMB_1080x1920.png`:** đúng `1080×1920`, mở xem trực tiếp kiểm tra chữ nằm gọn trong **Triple Safe-Zone (`y=820..1180`)**, dấu tiếng Việt sạch (`Arial Bold`), **không** dính mã `#NNN`, **không** đè mặt/sản phẩm chính.
     - **Video `output/final_fast16s.mp4`:** trích ít nhất **4 frame thật** (frame cover `0.2s`, Cảnh 1, điểm nối `xfade`, Cảnh 2) và kiểm tra trực tiếp bằng mắt (màu sắc, điểm nối sạch, không lỗi AI, chữ overlay đúng).
     - **Kỹ thuật & âm thanh:** đo `ffprobe` (`1080×1920`, `30fps`, `h264`, `aac 48kHz`), `ebur128` (`I ≈ -14 LUFS`, `LRA` gọn), và xác nhận lời đọc **`Zephyr` (`vi-VN`, ~66–72 từ, `active_audio 95–100%`)** đồng bộ mở đầu `adelay=450|450` sau `0.45s` cover. Mặc định giữ trọn **`2 × 8.0s = ~15.85s`** (`xfade=smoothright:0.15s:offset=7.85`) — chỉ cắt ngắn về ~10s khi sản phẩm thực sự cần loop siêu ngắn.
     - **Dọn rác & bàn giao:** kiểm tra không sót file tạm (`_cover.mp4`, `_body.mp4`, `_concat.txt`, `/tmp/*_qc_*.png`) và đủ bộ file giữ lại.
4. **Ghi nhận bài học (`Post-Mortem Log`):** Ngay khi phát hiện bất kỳ lỗi mới nào (từ Veo, keyframe, TTS hoặc FFmpeg) hoặc tìm được cải tiến tốt hơn, **tự động ghi thêm 1 dòng vào `lessons_learned.md`** (Ngày | Dự án | Lỗi phát hiện | Nguyên nhân gốc | Quy tắc phòng tránh mới) và đồng bộ lại vào `SKILL.md` nếu là quy tắc dùng chung.

---

## 8. Quy trình Tạo Caption Chuẩn SEO TikTok Shop VN (`caption.txt` — Tự động cho mọi dự án)

Sau khi hoàn tất video (hoặc song song khi xuất `prompts.md`), **tự động lưu file `products/#NNN_<slug>/caption.txt`** đúng **định dạng dán thẳng** (như `#008`/`#009`/`#010`/`#011`, **CẤM dùng nhãn ngoặc vuông `[HOOK]`/`[CTA]`/`[HASHTAG]` hoặc gạch đầu dòng trong thân caption**):

**Quy chuẩn Hashtag bắt buộc (kết hợp Sản phẩm + File tham chiếu hàng tuần):**
1. **Nguồn hashtag tham chiếu:** Đọc file [`tiktok/trending_hashtags.md`](./trending_hashtags.md) trước khi viết `caption.txt`.
2. **Kiểm tra hạn tươi mới (Weekly Refresh Gate):** File `trending_hashtags.md` phải được **làm mới hoàn toàn mỗi sáng Thứ 2 hàng tuần** bằng cách duyệt web research từ khóa viral/trending mới nhất tại Việt Nam (**thay thế** danh sách mới, **xóa bỏ** hashtag cũ hết trend/hết mùa — không chỉ cộng dồn). Nếu thấy ngày cập nhật trong file đã qua Thứ 2 gần nhất (hoặc cũ hơn 7 ngày), **bắt buộc duyệt web cập nhật lại file trước** rồi mới sinh `caption.txt`.
3. **Cách ghép hashtag trong `caption.txt`:** Viết thường, liền 1 dòng, **kết hợp cả 2 nhóm**:
   - **Hashtag riêng của sản phẩm:** 2–3 thẻ (ngách công dụng cụ thể + thương hiệu/mã sản phẩm).
   - **Hashtag từ `trending_hashtags.md`:** lấy các thẻ phù hợp nhất từ các mục đang trend/mùa vụ, TikTok Shop/chuyển đổi, ngành hàng và tối đa 1 thẻ phủ rộng.

```text
<Dòng 1: 1 câu hook súc tích có từ khóa chính, hiển thị trọn trước "xem thêm">

<Đoạn 2: 1 đoạn văn liền mạch 2–3 lợi ích thật từ thông số listing — cấm giá tiền cứng, cấm mã #NNN, cấm khẳng định tuyệt đối/y tế>

<Dòng 3: 1 câu CTA mềm dẫn về giỏ hàng góc trái>

<1 dòng hashtag viết thường liền dòng: hashtag riêng của sản phẩm + hashtag từ tiktok/trending_hashtags.md>

---
Bình luận ghim (copy dán sau khi đăng):
<1 đoạn văn ngắn nêu lưu ý thật từ review khách & phân loại cần chọn đúng để giảm hoàn hàng>

Checklist đăng thủ công:
- [ ] Bật nhãn "Nội dung do AI tạo"
- [ ] Thêm nhạc nền TikTok Commercial Sound (âm lượng 5–15%)
- [ ] Gắn đúng giỏ hàng sản phẩm <Tên sản phẩm>
- [ ] Chọn ảnh bìa output/THUMB_1080x1920.png (đã nhúng sẵn 0.45s đầu video)
```

---

## 9. Thumbnail & Opening Cover (`THUMB_1080x1920.png` — Nhúng `0.45s` đầu video)

Mỗi dự án `#NNN` **bắt buộc tạo ảnh bìa chuẩn `1080×1920`** lưu tại `output/THUMB_1080x1920.png` (từ keyframe sản phẩm đẹp nhất) và **nhúng `0.45s` làm frame mở đầu** trong video final:

- **Triple Safe-Zone TikTok:** Toàn bộ chữ đặt gọn trong vùng trung tâm **`y=820..1180`** (an toàn đồng thời cho khung `9:16`, lưới hồ sơ `3:4` `y=240..1680` và crop vuông `1:1` `y=420..1500`).
- **Thiết kế chuẩn:** Banner bo góc tối mờ (`fill=(12,16,22,188)`), font **`Arial Bold.ttf`** chuẩn dấu tiếng Việt, tiêu đề trắng ngắn gọn tên sản phẩm + 1 **pill cam** nổi bật 2–3 ưu điểm chính.
- **Cấm:** không ghi mã local `#NNN`, không ghi *REVIEW SẢN PHẨM*, không để chữ đè mặt hoặc mép cắt.
- **Đồng bộ âm thanh:** khi ghép `0.45s` cover vào đầu video, dịch voiceover bắt đầu từ **`adelay=450|450`** để lời đọc khớp ngay khoảnh khắc cảnh 1 chuyển động.

---

## 10. Quy trình Dọn Rác Tự Động (`Auto-Cleanup` — Bắt buộc mỗi dự án)

Mỗi dự án `#NNN` tự động dọn sạch theo **2 mốc**:

1. **Mốc 1 — Bảo vệ ảnh gốc `ref/` (KHÔNG tự xóa):**
   - **GIỮ NGUYÊN toàn bộ ảnh gốc sản phẩm trong `ref/`** (`*.webp`, `*.png`, `*.jpg`, `*.jpeg`) xuyên suốt quá trình QA, render và hậu kiểm (bắt buộc để đối chiếu nguồn gốc theo **Lesson #14** và sửa/tạo lại keyframe nếu cần). **Chỉ xóa `ref/` khi người dùng yêu cầu dọn dung lượng thủ công.**
2. **Mốc 2 — Sau khi ghép & QA xong `output/final_*.mp4`:**
   - **Xóa toàn bộ file tạm và bản nháp cũ đã bị thay thế:** `_cover.mp4`, `_body.mp4`, `_kt_overlay.png`, `_concat.txt`, các file voice/script bản cũ (ví dụ bản 10s khi đã chốt bản 16s), và ảnh QA trích xuất tạm trong `/tmp/*_qc_*.png`.
3. **Danh sách giữ lại cố định (KHÔNG xóa):**
   - `product_info.md`, `ref/` (ảnh gốc sản phẩm làm bằng chứng nguồn gốc & QA), `keyframes/` (`1.png..N.png`), `clips/` (`1.mp4..N.mp4`), `voice/` (bản đang dùng), `output/THUMB_1080x1920.png`, `output/final_*.mp4`, `prompts.md`, `voice_manifest.json`, `caption.txt`, và script render đang dùng.

