# Lessons Learned — Kho Bài Học Tự Học (`tiktok-v2`)

> **Quy tắc bắt buộc:** Trước khi tạo bất kỳ dự án `#NNN` mới nào, đọc file này để tránh lặp lỗi cũ. Sau khi kiểm tra frame QA và xuất video `output/*.mp4` xong, ghi thêm 1 mục bài học mới (nếu có lỗi phát hiện hoặc mẹo cải tiến đã kiểm chứng).

## 1. Các lỗi đã gặp & cách khắc phục triệt để (Verified Fixes)

| Ngày | Dự án | Lỗi phát hiện | Nguyên nhân gốc | Quy tắc phòng tránh mới |
|---|---|---|---|---|
| 2026-12-29 | `raw/` (V1–V7) | Chữ/icon do AI sinh bị lỗi font (`Idevelict`, `Size tr sizchin`), chồng chữ `KT:`, đổi mặt mẫu từ Á sang Âu | Để AI tự vẽ text/icon trên màn hình và không khóa nhân vật xuyên suốt | **CẤM AI tự vẽ text/icon/mũi tên.** Mọi nhãn `KT:` phải chèn hậu kỳ bằng Pillow/FFmpeg. Khóa nhân vật + trang phục xuyên suốt trong mọi prompt. |
| 2026-12-29 | `#002_may_suoi_forseti_fhk688` | `ffmpeg` báo lỗi `No such filter: 'drawtext'` | Homebrew `ffmpeg 9.1` trên Mac không được build kèm `libfreetype` | **Luôn tạo PNG pill bo góc bằng Pillow** (`Arial Bold.ttf`) rồi overlay bằng `-loop 1 -t <dur> -i _kt_overlay.png` + `overlay=44:108:eof_action=pass`. |
| 2026-12-29 | `#002_may_suoi_forseti_fhk688` | Veo tự thêm **ánh cam nhẹ bên trong lưới sưởi** ở cảnh 2 (`12.5s`) dù đã cấm | Viết câu phủ định có chứa từ khóa `"glowing red/orange coils"` kích hoạt negative-token bias của Veo | **Chỉ dùng mô tả khẳng định trạng thái đúng:** `"completely dark matte unlit interior behind the black grille slats"` — KHÔNG nhắc tới cụm từ *"glowing red/orange coils"*. |
| 2026-12-29 | `#002_may_suoi_forseti_fhk688` | Prompt ban đầu ngắn làm AI chuyển động thiếu chủ đích | Chưa chia rõ từng nhịp giây, ống kính, vật liệu và vector nối cảnh | **Bắt buộc chuẩn Prompt 8 Khối siêu chi tiết:** `FLOW/VEO CONFIG`, `CAMERA & LENS`, `PRODUCT LOCK`, `CHARACTER & HAND LOCK`, `ENVIRONMENT & LIGHTING`, `SECOND-BY-SECOND CHOREOGRAPHY (0.0s–8.0s)`, `AUDIO/AMBIENT SFX ONLY`, `POSITIVE-FIRST DEFECT GUARD`. |
| 2026-12-29 | `#002_may_suoi_forseti_fhk688` | Cắt clip 8s của Veo xuống 5s gây lãng phí khung hình | Mặc định ép thời lượng cứng 10s | **Linh hoạt theo clip gốc Veo `8.0s`:** mặc định **`2 × 8.0s = ~15.85s`** (`xfade=smoothright:0.15s:offset=7.85`), kéo dài lời thoại **`~66–72` từ (`~4.3–4.6 wps`)** để lấp kín **`95–100%`** âm thanh (không để trống). |
| 2026-12-29 | `#002_may_suoi_forseti_fhk688` | `ffmpeg` bị treo ở `frame=0` khi ghép `0.45s` cover + `xfade` + PNG `-loop 1` | Nhồi `concat` cùng filtergraph với `xfade` và `-loop 1` gây deadlock trên `ffmpeg 9.1` | **Bắt buộc render 2 bước:** tạo `_cover.mp4` (`0.45s`, `48kHz` mono im lặng) và `_body.mp4` (`15.85s`, `xfade` + Pillow PNG pill + voice `-14 LUFS`) riêng, rồi nối bằng `-f concat -safe 0 -c copy -movflags +faststart`. |

## 2. Mẫu ghi bài học mới (sau mỗi dự án `#NNN`)

```markdown
| YYYY-MM-DD | #NNN_<slug> | <Lỗi hoặc điểm cần cải tiến> | <Nguyên nhân thật> | <Quy tắc phòng tránh / lệnh sửa đã kiểm chứng> |
```

## 7. `#003_tai_nghe_goojodoq` — Lỗi tách đôi nắp hộp sạc bản lề trong Veo (2026-12-29)
- **Triệu chứng QA thật (khung `2.0s`):** Khi keyframe `1.png` có hộp sạc tai nghe **đã mở nắp** và prompt bảo nhân vật *"close the rounded flip-top lid"*, Veo sinh ra **thêm một chiếc nắp rời thứ hai** trên tay phải phía trên nắp cũ đang mở.
- **Nguyên nhân:** Biến đổi trạng thái bản lề (mở → đóng) trong một cảnh Veo dễ gây nhân bản bộ phận cứng (double-lid hallucination).
- **Cách khắc phục cố định:** Giữ **nguyên trạng thái nắp hộp sạc** (hoặc luôn mở, hoặc luôn đóng) xuyên suốt 1 clip `8s`; chỉ cho tay nâng/nghiêng nhẹ hộp sạc để bắt sáng hoặc chạm nhẹ thân tai nghe. Với clip `clips/2.mp4` (touch-control cận tai) không đổi trạng thái cơ học → đạt sạch 100% ở `8.5s` và `13.5s`.

## 8. `#006_coudash_b37` — Lỗi viền phim 35mm giả & tự mở nắp hộp sạc ở Clip 1 (2026-12-29)
- **Triệu chứng QA thật (`clips/1.mp4`):** Nửa đầu clip hộp sạc tự mở nắp dù prompt yêu cầu đóng kín; từ `5s–8s` Veo tự cắt góc và vẽ thêm **viền phim 35mm giả** (`35:16`, `MAI`, `BR`, `95:16`, lỗ phim) trên/dưới màn hình. Clip `2.mp4` sạch 100%.
- **Nguyên nhân gốc:** Cụm `"35mm cinema lens"` + `"organic filmic grain"` kích hoạt thiên hướng vẽ khung phim nhựa của Veo; đồng thời thao tác nghiêng hộp + xoay đầu + pan tạo đà làm Veo tự bật nắp và hard-cut cuối clip.
- **Quy tắc phòng tránh cố định:**
  1. Thay `"35mm cinema lens"` / `"filmic grain"` bằng `"modern smartphone vertical video, full-bleed borderless edge-to-edge 9:16 frame, natural digital sharpness"`.
  2. Với hộp sạc đóng kín (`CLOSED`), giữ hai tay **đứng yên ôm kín nắp** và dùng **một chuyển động `slow straight push-in` duy nhất** suốt `8.0s` (không tilt/pan/tạo đà).

## 9. `#005_tai_nghe_day_halfsun` — Khóa ổn định dây mảnh cho tai nghe có dây (2026-12-29)
- **Quy tắc phòng tránh cố định:** Với tai nghe có dây mảnh chữ Y (`T1 wired`), giữ tay cầm cụm remote đứng yên ổn định, không xoay/kéo dây và không phối hợp xoay đầu + pan máy trong cùng 1 clip `8s`.

## 10. `#007` & `#008` so với mẫu chuẩn `raw/` (`1798510076790` & `1798510156643`) — Chốt 2 nhịp tươi mới, giàu cảm xúc (2026-12-29)
- **Triệu chứng:** Video `#007` và `#008` sạch lỗi kỹ thuật nhưng **nhạt, đơ, giống ảnh tĩnh zoom nhẹ**.
- **2 clip mẫu chuẩn được người dùng chốt (`raw/`):**
  - `ssstik.io_1798510076790.mp4`: `Nhịp 1` hero sản phẩm + tay bấm remote minh họa công năng (ánh sáng ấm, luồng gió trực quan) → `Nhịp 2` bối cảnh đời sống giàu cảm xúc (mẹ ôm bé cười tươi trên sofa cạnh sản phẩm đang chạy).
  - `ssstik.io_1798510156643.mp4`: `Nhịp 1` cận màn hình/chi tiết sản phẩm + tay đưa remote kích hoạt hiệu ứng lan tỏa → `Nhịp 2` góc rộng đa lớp cảm xúc gia đình ấm áp, kết thúc về hero sản phẩm tiền cảnh.
- **Quy tắc bắt buộc từ v2.6.1+ (`#009+`):**
  1. **Giữ đúng 2 nhịp (`2 × 8.0s = ~15.85s` body + `0.45s` cover)** nhưng **2 keyframe phải khác hẳn góc máy, bối cảnh và câu chuyện**:
     - **Nhịp 1 (`0–8s`):** Hero sản phẩm nổi bật + demo công năng trực quan / tay-vào-khung thao tác thật (ánh sáng tươi/ấm, có sức sống).
     - **Nhịp 2 (`8–15.85s`):** Bối cảnh đời sống giàu cảm xúc hoặc góc cận du lịch/sử dụng thật tạo chiều sâu đa lớp. **CẤM** 2 keyframe nhân bản cùng 1 người đứng 1 chỗ nhìn camera.
  2. **Đa dạng chuyển động máy:** Phối hợp `handheld lateral drift`, `diagonal pull-back + tilt`, `gentle arc`, `POV reveal` — không lặp template *"cười mím môi + slow straight push-in"*.
  3. **Học điểm mạnh, lọc bỏ lỗi của bản raw:** Giữ nguyên full-bleed `9:16` smartphone (không `35mm cinema lens`/`filmic grain`), tách trạng thái đóng/mở nắp theo cảnh riêng, **không để AI tự vẽ text/icon/watermark** (mọi chữ/pill làm bằng Pillow/FFmpeg), render FFmpeg 2 bước.

## 11. `#009_gimbal_c12_plus` — **MẪU CHUẨN ĐÃ ĐƯỢC DUYỆT (`#010+` BẮT BUỘC THEO)** (2026-12-29)
- **Đánh giá của người dùng:** *"chuẩn tôi muốn video tạo ra phải như thế này, đảm bảo các sản phẩm sau cũng phải tương tự"*.
- **Công thức thành công đã kiểm chứng (`1080×1920`, `30 fps`, `16.32s`, `-14.1 LUFS`):**
  - `Clip 1` (Ngoài trời/bối cảnh thật tươi sáng, `handheld lateral drift`): sản phẩm đứng vững đúng chi tiết thật (4 chân xòe chữ X), nhân vật tương tác tự nhiên và năng động (vẫy tay, bước nhẹ, tạo dáng), đầu gimbal xoay nhẹ minh họa AI 360°.
  - `Clip 2` (Đổi hẳn góc máy 3/4 từ trên xuống, bàn gỗ cà phê đầy nắng, `diagonal pull-back + tilt`): sản phẩm gấp gọn cạnh đạo cụ đời sống thật (cà phê sữa đá, kính mát, túi vải), bàn tay 5 ngón cầm bấm remote Bluetooth rời tự nhiên.
  - **Luôn show trực tiếp cả 2 keyframe + 2 code block prompt Veo đầy đủ ngay trên chat** (không chỉ gửi link file).
  - **Lưu ý script voice (`gen_voice_NNN.py`):** Luôn gọi `vs.process_project(PROJ)` (import `gen_voice_005_006 as vs`) và giữ đúng 2 key `"audio_file"` + `"script"` trong `voice_manifest.json` để tránh lỗi `TypeError`.
