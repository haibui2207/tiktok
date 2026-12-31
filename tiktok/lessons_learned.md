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
  - **Lưu ý script voice (`scripts/gen_voice.py`):** Chạy `python3 scripts/gen_voice.py <NNN>` (không tạo thêm file `gen_voice_NNN.py` ở thư mục gốc) và giữ đúng 2 key `"audio_file"` + `"script"` trong `voice_manifest.json` để tránh lỗi `TypeError`.

## 12. `#010_mic_gaeru_k9` & `#011_bluewow_r300_promax` — Ưu tiên keyframe faceless qua bộ lọc Veo 3 & Khóa mẫu `caption.txt` dán thẳng (2026-12-29)
- **Triệu chứng:** `#010` Clip 1 bị Veo 3 từ chối liên tục khi dùng ảnh cận mặt người thật mở miệng (`keyframes/1.png`), kể cả sau khi đã lọc từ khóa trong prompt.
- **Giải pháp đã kiểm chứng:** Chuyển sang **keyframe faceless hands-on** (không lộ mặt — vd: tay kẹp mic cổ áo ngoài nắng, tay cầm lưng điện thoại gắn quạt RGB, bàn gỗ sáng 3/4). Cả `#010` và `#011` đều gen Veo 3 mượt ngay lần đầu, đồng thời vẫn giữ **đủ 8 khối chi tiết** trong `prompts.md`.
- **Chuẩn `caption.txt` cố định:** Giữ đúng dạng dán thẳng như `#008`/`#009` (3 đoạn văn sạch + 1 dòng hashtag thường + `Bình luận ghim (copy dán sau khi đăng):` + `Checklist đăng thủ công:` 4 mục) — **cấm** thêm nhãn ngoặc vuông `[HOOK]`/`[CTA]`/`[HASHTAG]` hoặc gạch đầu dòng trong phần thân caption.

## 13. `#012_may_xay_luhan_500ml` & `#013_may_say_toc_dmp_tech` — QA lưới 16 khung bắt buộc, đồng bộ `image_references` & khóa tồn tại phụ kiện (2026-12-29)
- **Lỗi thật đã gặp:**
  1. **Chỉ soi 3 khung tĩnh làm lọt lỗi:** `#012` `clips/1.mp4` bản đầu bị **sinh tố lơ lửng hở đáy**, lưỡi dao đứng im cứng đơ và icon nút nguồn méo sau khi tay rút; `#013` `clips/2.mp4` bản đầu bị **đầu hít nam châm biến mất hoàn toàn** sau khi tay gắn xong rồi rút ra (`~4.0s–5.5s`).
  2. **Keyframe 1 lệch dáng với Keyframe 2:** `#013` `keyframes/1.png` bản đầu tự vẽ **họng rỗng kiểu Dyson** và đặt 2 nút bấm sai mặt sườn tay cầm, không khớp dáng trụ phẳng kín viền bạc của `keyframes/2.png`.
  3. **Chữ thumbnail tràn mép phải:** Chữ `C` cuối dòng `MÁY SẤY TÓC SIÊU TỐC` trong `013_THUMB_1080x1920.png` chạm mép khung tối khi chưa đo `textbbox`.
- **Quy tắc phòng tránh bắt buộc (`#014+`):**
  1. **QA mọi clip bắt buộc bằng lưới 16 khung (`fps=2,scale=360:640,tile=4x4`):** dùng `-update 1` (không dùng `drawtext` vì Homebrew `ffmpeg 9.1` thiếu `libfreetype`). **CẤM** chỉ kiểm tra 3 khung tĩnh khi chốt PASS.
  2. **Soi vật lý & vị trí nút ngay trên Keyframe gốc trước khi đưa vào Veo 3:** chất lỏng (sinh tố/nước) phải **ngập sát đáy cối**, nút bấm tối giản trơn (tránh icon nhỏ dễ méo) và đặt đúng mặt công thái học phía ngón cái.
  3. **Đồng bộ kiểu dáng giữa 2 keyframe bằng `image_references`:** khi tạo `keyframes/1.png` và `keyframes/2.png`, bắt buộc truyền keyframe chuẩn làm `image_references` (`file://...` nếu file nằm trên VM) để giữ nguyên hình dáng, viền kim loại, quai đeo và dây nguồn đồng màu xuyên suốt 2 nhịp.
  4. **Khóa tồn tại vật thể (Object Permanence Lock) cho phụ kiện tháo lắp:** với thao tác gắn đầu hít nam châm/nắp/phụ kiện, phải ghi rõ trong cả `[ACTION & TIMING]`, `[SPATIAL LOCK]` và `[NEGATIVE CONSTRAINTS]` rằng sau khi gắn xong và rút tay, phụ kiện **dính liền thành 1 khối cứng, nhô rõ và có bóng đổ riêng đến hết giây `8.0s`**.
  5. **Auto-fit khung chữ Thumbnail:** luôn tính `draw.textbbox` cho cả tiêu đề & phụ đề để căn `card_x1` có lề phải cân đối, và soi lại ảnh thumbnail trước khi bàn giao.
  6. **Cân bằng chống lỗi nhưng KHÔNG làm đơ khung hình (giữ độ sống động như `#009`):** tuyệt đối không vì khóa chặt vật lý/chống lỗi mà biến clip thành ảnh tĩnh zoom nhẹ. Mỗi clip `8s` vẫn phải có **chuyển động máy mềm mại** (`handheld lateral drift`, `diagonal pull-back + tilt`, `gentle dolly-in`), **tương tác tay/sản phẩm rõ nhịp** (bấm, xoáy, gắn, xoay, đặt xuống) và **chuyển động môi trường tự nhiên** (nắng lay bóng lá, gió lay cây, bọt sinh tố cuộn) — faceless nhưng vẫn tươi sáng, có nhịp sống và năng lượng như `#009_gimbal_c12_plus`.

## 14. `#014`–`#020` — **CẤM tuyệt đối tạo ảnh keyframe không nguồn gốc (2026-12-29)**
- **Quy tắc tối cao do người dùng đặt:** **CẤM sử dụng hình không nguồn gốc — hình sản phẩm bắt buộc phải được tải từ thông tin sản phẩm được cung cấp.**
- **Nguyên nhân lỗi trước đó:** Tự dựng `keyframes/1.png`, `keyframes/2.png` chỉ từ mô tả chữ khi thư mục `ref/` còn trống do link CDN TikTok Shop (`ibyteimg.com`) bị chặn trên môi trường Cloud VM.
- **Quy trình bắt buộc từ nay:**
  1. **Không có ảnh gốc thật trong `ref/` → KHÔNG tạo keyframe/thumbnail.**
  2. Tải ảnh gốc từ đúng các link `ibyteimg.com` của listing vào `products/#NNN_<slug>/ref/` (hoặc yêu cầu người dùng kéo thả ảnh gốc vào chat/thư mục `ref/`).
  3. Mọi lần gọi `image_gen:generate_image` cho `keyframes/1.png` và `keyframes/2.png` phải truyền ảnh thật từ `ref/` vào `image_references` để giữ đúng form dáng, màu sắc, chi tiết và phụ kiện thực tế của shop.

## 15. `#016_op_lung_magsafe_gia_do` — Quét 4fps phát hiện nắp camera tự bật mở & đuôi ghost Veo (2026-12-29)
- **Lỗi thật đã gặp (bỏ sót ở lượt quét 2fps đầu tiên):**
  1. `render_fast16s.py` sao chép từ `#015` vẫn trỏ nhầm `VOICE = ROOT / "voice" / "dmp_powerbank_fast16s_zephyr.wav"`.
  2. **Quét kỹ 4fps `clips/1.mp4` (`0–4s` & `4–8s`) phát hiện 3 lỗi nặng:**
     - `3.0s–4.5s`: **nắp che camera kính trong tự bật mở/đóng (telekinetic flapping)** và **hóa đục trắng xanh (`3.25s`)** trong khi **không có ngón tay nào chạm vào nắp** (đúng lỗi biến đổi bản lề ở Lesson #7).
     - `2.0s–5.25s`: ngón tay trái ấn vào chân gập nhưng chân gập đứng im (lệch lời thoại/hành động).
     - `7.25s–8.0s`: Veo tự tạo **hiệu ứng chồng mờ (double-exposure ghosting)**.
- **Quy tắc phòng tránh bắt buộc mới:**
  1. **Quét QA clip có chi tiết bản lề/tay thao tác phải dùng `fps=4` (tách 2 lưới `0–4s` và `4–8s`)**, không chỉ soi 1 lưới `fps=2` thu nhỏ.
  2. **Khóa cứng 100% nắp che camera bản lề ở trạng thái tĩnh từ Start KF** trong prompt Veo (cấm yêu cầu *nudge open/closed*), tránh lặp lỗi tự lật nắp.
  3. Luôn kiểm tra tên file `VOICE` trong `render_fast16s.py` khớp `voice_manifest.json` trước khi render.

## 16. `#028`/`#030`/`#031`/`#032` — **CẤM lách luật search Google/web ngoài để tải ảnh `ref/` thay thế (2026-12-29)**
- **Lỗi đã mắc:** Khi link listing `shop.tiktok.com` bị chặn bởi JS challenge (`ssr-challenge-config`) và `google:browse` không truy cập được, AI đã tự gọi `image_agent:fetch_images` tìm ảnh từ Shopee/website bên thứ 3 rồi tải `ref_01.jpg` về 4 thư mục `ref/`.
- **Nguyên nhân gốc:** `SKILL.md` Bước 2 chỉ ghi *"Tự tải toàn bộ ảnh sản phẩm thật"* mà chưa cấm rõ hành vi **fallback sang Google Images / Shopee / nguồn bên ngoài** khi listing gốc bị chặn.
- **Quy tắc khóa cứng (`Strict Source-Only Ref Gate` — đồng bộ `SKILL.md v2.9.4`):**
  1. Ảnh trong `products/#NNN_<slug>/ref/` **CHỈ ĐƯỢC** lấy từ **đúng listing gốc do người dùng cung cấp** hoặc ảnh do chính người dùng gửi/thả trực tiếp vào máy.
  2. **CẤM TUYỆT ĐỐI** gọi `google:search`, `image_agent:fetch_images`, hay tải ảnh từ Shopee/Lazada/web ngoài để "chữa cháy" ảnh `ref/` khi link gốc bị chặn hoặc lỗi tải.
  3. Khi bị chặn (`ssr-challenge-config`, 403, chặn CDN `ibyteimg.com`), **DỪNG NGAY**, báo rõ từng mã bị thiếu và chờ người dùng cung cấp ảnh gốc; **KHÔNG** tải ảnh thay thế và **KHÔNG** sinh keyframe.

## 17. `#012_may_xay_luhan_500ml` — **VI PHẠM THẬT TikTok Shop: "Quảng bá sản phẩm không nhất quán" (30/12/2026)**
- **Bằng chứng thực tế (`IMG_9771.PNG`, 30/12/2026 06:01:29):**
  - Video `#012` bị đánh vi phạm **Quảng bá sản phẩm không nhất quán** (*"Sản phẩm trong nội dung của bạn không khớp với sản phẩm được đăng bán... Khi sử dụng AI để tạo nội dung, hãy đảm bảo sản phẩm khớp hoàn toàn trước khi đăng"*).
  - **Sai lệch cụ thể giữa video vs listing:** Thumbnail & video ghi **`"MÁY XAY LUHAN LIFE"`**, thân máy tím trơn đế vuông không có logo; trong khi sản phẩm đăng bán thực tế là **`Dr.flash`** có logo `Dr.flash` mặt trước, chữ nổi **`FRESH • VITAL`**, nắp trắng viền màu xanh lá/tím và quai xách khác hoàn toàn.
- **Nguyên nhân gốc:** `#012` được tạo **trước khi áp dụng Lesson #14 (`Strict Source-Only Ref Gate`)** — không có `ref/` thật nên AI tự bịa thiết kế, sai logo, sai tên hãng ngay cả trên thumbnail.
- **Hành động & quy tắc bắt buộc:**
  1. **Không khiếu nại `#012`** (bằng chứng sai lệch rõ ràng) — nên **ẩn/xóa video hoặc gỡ giỏ hàng** để tránh cộng nặng điểm vi phạm.
  2. **Rà soát trước khi đăng mọi mã cũ có `ref/` trống (`#002`–`#013`, `#016`):** đối chiếu trực tiếp thumbnail + video với **đúng ảnh listing thật** (tên hãng, logo, chữ trên thân máy, kiểu nắp/quai, màu sắc). Nếu lệch dù chỉ 1 chi tiết nhận diện → **KHÔNG đăng**, phải làm lại từ ảnh `ref/` gốc.
  3. **Kiểm tra chữ/logo trên sản phẩm trong QA 2 & QA 5:** tuyệt đối không tự đặt tên hãng khác với listing trên thumbnail (`THUMB_1080x1920.png`) hoặc để AI xóa/sai logo thật.

## 18. `#028` & `#012` — Vá khe hở bối cảnh/faceless & bổ sung 2 lớp QA sản phẩm (`SKILL.md v2.9.6` → `v2.9.7`, 30/12/2026)
- **Lỗi đã mắc:**
  1. Do Mục 1.A ghi *"ưu tiên quay sản phẩm, bàn tay thao tác"* và Mục 7.2 ghi *"Nếu có người..."*, `#028` và `#012` bản làm lại lách sang *faceless chỉ thấy tay* và giữ **cả 2 cảnh trong cùng 1 phòng/bàn** (lệch hẳn chuẩn `#009`/`#014`/`#015`: Clip 1 có nhân vật người Việt mỉm cười khép môi trong bối cảnh sống riêng ↔ Clip 2 đổi hẳn địa điểm sang `3/4 POV` mặt bàn trưng bày đủ biến thể/phụ kiện).
  2. `#012` `clips/2.mp4` (`3.25s–4.75s`) phát sinh lỗi xé khung hình chéo (mảng bàn gỗ cắt ngang thân cốc `DR.flash`).
- **Quy tắc đã khóa cứng trong `SKILL.md v2.9.7`:**
  1. **Nâng lên 7 cổng QA cứng:** thêm **`QA 4B`** (quét đối chiếu sản phẩm `clips/` ↔ `ref/` trước khi render) và **`QA 5B`** (quét đối chiếu sản phẩm `output/` ↔ `ref/` & `product_info.md` trước khi đăng).
  2. **Khóa cứng bối cảnh trong Mục 1.A, Mục 7.2 & `QA 1`:** Clip 1 **bắt buộc** có nhân vật người Việt (cười khép môi) trong bối cảnh sống riêng biệt; Clip 2 **cấm** ở cùng phòng/bàn/ánh sáng với Clip 1 và phải đổi hẳn sang `3/4 POV` mặt bàn kèm tay phải từ góc dưới phải. Đánh **`FAIL` cứng** ở `QA 1` nếu vi phạm.

## 19. `#012` — Bỏ sót lỗi "sinh tố tự xoay cuối clip" (`QA 4`) & thiếu cụm lưỡi dao dưới nắp (`QA 2`) (30/12/2026)
- **2 lỗi do người dùng phát hiện mà QA trước đã bỏ sót:**
  1. **`clips/1.mp4` (`7.25s–8.0s`, `012_c1_h2.png` hàng cuối):** bề mặt sinh tố **tự lõm xuống thành phễu xoáy** dù tay đã buông khỏi máy và không hề bấm nút nguồn. Nguyên nhân: lúc soi lưới `4 fps` thu nhỏ chỉ tập trung kiểm tra logo ngoài, bàn tay & đuôi khung hình, bỏ sót chuyển động bên trong cốc trong suốt.
  2. **`keyframes/1.png` (đối chiếu `ref_02.webp`, `ref_05.webp`, `ref_06.webp`):** thiếu hoàn toàn **cụm đế trắng mặt dưới nắp + trục inox & lưỡi dao 4 cánh răng cưa** thò xuống phía trên mực nước bên trong thành cốc trong suốt.
- **Quy tắc bổ sung bắt buộc:**
  1. **`QA 2`:** Với mọi sản phẩm có vỏ/cốc trong suốt, phải kiểm tra cả **cấu tạo cơ khí nhìn xuyên qua thành cốc** (đế động cơ trong nắp, trục inox, lưỡi dao, ống hút nối liền) đối chiếu trực tiếp với ảnh mặt cắt/tháo rời trong `ref/`.
  2. **`QA 4`:** Bắt buộc soi kỹ **trạng thái chất lỏng/bề mặt bên trong vật chứa ở 2 giây cuối (`6s–8s`)** — nếu nước tự xoay/sủi bọt bất thường khi không có thao tác bật nguồn thì đánh **`FAIL` cứng**.

## 20. `#032_lot_chuot_len_ni_danycase` — Lệch kích thước & độ dày sản phẩm giữa `KF1` và `KF2` (`SKILL.md v2.9.9`, 30/12/2026)
- **Lỗi do người dùng phát hiện mà `QA 2` trước đã bỏ sót:**
  1. **Lệch size giữa 2 keyframe:** `keyframes/1.png` thể hiện tấm lót chuột len nỉ khổ lớn (`~80×40` / `90×45 cm` khớp `ref_01.webp`, chứa gọn bàn phím, chuột và kính), nhưng `keyframes/2.png` lại vẽ tấm xám nhỏ hẳn (`~60×30` / `70×35 cm` khi so với bàn tay nam và ly sứ).
  2. **Sai độ dày & chiều dài cuộn biến thể:** ống cuộn màu đen ở góc trên trái `KF2` dày cộp như thảm tập yoga (lệch thông số thực `3mm`) và hơi dài hơn cạnh ngắn của tấm xám trải phẳng ngay bên cạnh.
- **Quy tắc bổ sung bắt buộc (`QA 2` mục 6 — `Cross-KF Product Consistency`):**
  1. Khi soi `QA 2`, **bắt buộc đặt tất cả `keyframes/*.png` cạnh nhau** để kiểm tra chéo kích thước/tỷ lệ so với bàn tay & vật dụng xung quanh, độ dày vật liệu, đường viền và chi tiết nhận diện.
  2. Với biến thể cuộn tròn/gập gọn đặt cạnh bản trải phẳng: **chiều dài ống cuộn phải khớp cạnh tương ứng của tấm phẳng** và **mặt cắt/đường kính cuộn phải phản ánh đúng độ dày thật của chất liệu**.

## 21. Sửa keyframe lẻ nhưng quên tự động cập nhật `prompts.md` (`SKILL.md v2.9.10`, 30/12/2026)
- **Triệu chứng:** Khi người dùng yêu cầu chỉnh sửa keyframe, trợ lý chỉ tạo/sửa ảnh rồi dừng mà chưa cập nhật `prompts.md`, đến khi người dùng hỏi *"đã update prompt chưa?"* mới báo chưa và bắt đầu sửa.
- **Nguyên nhân gốc:** Trong `SKILL.md v2.9.9`, `QA 3 mục 4` chỉ ghi *"đổi KF → chạy lại QA 1 + QA 2 + QA 3"* (thiếu mệnh lệnh bắt buộc **sửa `prompts.md` trước khi chạy QA 3**), và Mục 5 (`Auto-Pipeline`) chưa có luồng riêng cho thao tác **chỉnh sửa keyframe lẻ**.
- **Quy tắc khóa cứng mới (`Auto-Sync KF ↔ Prompt` — `SKILL.md v2.9.10`):**
  1. Thêm **Mục 5.6**: bất kỳ yêu cầu sửa/vẽ lại keyframe nào đều bắt buộc tự chạy trọn 4 bước trong **cùng 1 lượt**: **(a) lưu KF mới → (b) tự cập nhật `prompts.md` (và `voice_manifest.json` nếu hành động đổi) → (c) chạy lại `QA 1 + QA 2 + QA 3` → (d) show lại KF mới + code block prompt mới lên chat**.
  2. Cập nhật **`QA 3 mục 4` (`Auto-Sync & Re-Run Mandate`)** ghi rõ bước đồng bộ `prompts.md` đứng trước bước kiểm tra QA 3.

## 22. `#014` & `#032` — Nhân vật ngày càng đơ/đứng yên so với mẫu `#009` (`SKILL.md v2.9.11`, 30/12/2026)
- **Triệu chứng:** Khi so với `#009_gimbal_c12_plus` (vẫy tay, bước 2 bước sang phải, xoay dáng vui tươi, lá cây và tóc lay gió), các mã `#014` (bản sửa Clip 1) và `#032` bị khóa cứng tay vào thân gậy/chuột nên nhân vật gần như đứng yên chụp ảnh.
- **Nguyên nhân gốc:** (1) Bố trí tay chạm trực tiếp vào sản phẩm cứng/đứng sàn ngay trên `keyframes/1.png` khiến Veo dễ kéo méo hoặc nhấc sản phẩm; (2) khi sửa lỗi QA 4 lại chọn cách "đóng băng toàn cảnh" (`micro-sway / subtle head tilt`) thay vì tách nhân vật khỏi sản phẩm hoặc dùng cử chỉ phụ tự nhiên.
- **Quy tắc khóa cứng mới (`Anti-Freeze / Minimum Motion Standard` — `SKILL.md v2.9.11`):**
  1. Với sản phẩm có chân đứng sàn: ưu tiên cho nhân vật **đứng tách 1 bước (*hands-free*)** ngay trên `keyframes/1.png`.
  2. Mỗi `Clip 1` bắt buộc đủ **1 cử chỉ nhân vật rõ ràng + 1 chuyển động máy + 1 chuyển động môi trường** — **CẤM** đóng băng thành *micro-sway / subtle head tilt* chỉ để dễ qua QA 4.

## 23. `#015` — Chuyển động Clip 2 thô và cứng khi tay chỉ đưa lại gần rồi rút ra (`SKILL.md v2.9.12`, 30/12/2026)
- **Triệu chứng:** Ở `Clip 2` (`#015`), bàn tay chỉ đi vào chạm nhẹ gần sản phẩm rồi rút ra khỏi khung, nhìn khá thô và cứng.
- **Nguyên nhân gốc:** `SKILL.md v2.9.11` đã vá **Anti-Freeze cho `Clip 1`** nhưng chưa chuẩn hóa mức độ tương tác tay–sản phẩm an toàn cho **`Clip 2`**.
- **Quy tắc khóa cứng mới (`Anti-Stiff Clip 2 Standard` — `SKILL.md v2.9.12`):**
  1. Cấm để tay chỉ đưa lại gần rồi rút ra ở `Clip 2`; bắt buộc dùng **1 trong 3 tương tác an toàn**: **(a) Nhấc – nghiêng – đặt** (cầm 2 cạnh hông, không che logo/màn hình, nhấc `~6–8 cm`, nghiêng chậm bắt sáng, đặt lại đúng chỗ cũ), **(b) Xoay/trượt nhẹ `15–20°` giữ đáy tiếp xúc mặt bàn**, hoặc **(c) Chạm/kéo nhẹ chi tiết mềm** (dây treo/quai vải).
  2. **CẤM** dùng từ *shake / fast shake* vì dễ làm Veo nhòe chữ, méo cổng sạc/màn LED và rối dây.

## 24. `#019_pin_du_phong_gutek_gt229` — Veo 3 báo lỗi `"Không tạo được âm thanh"` ở Clip 2 (30/12/2026)
- **Triệu chứng thực tế:** Flow/Veo trả lỗi *"Không thành công — Không tạo được âm thanh... Bạn có thể cập nhật chế độ cài đặt để tạo video không có âm thanh"* khi sinh `Clip 2` (dù `keyframes/2.png` bình thường và prompt đúng chuẩn 8 khối).
- **Nguyên nhân gốc:** Mục `[7. AUDIO / AMBIENT SFX ONLY]` mô tả âm thanh siêu nhỏ/tĩnh (*"faint muted exterior stillness and a subtle tactile palm shift against matte plastic"*) làm bộ sinh audio của Veo 3 thất bại.
- **Cách khắc phục cố định (an toàn 100% cho chế độ Voiceover / B-roll):**
  1. Vì hậu kỳ luôn **mute 100% audio raw của Veo** để ghép voiceover `Zephyr`, **tắt tùy chọn tạo âm thanh (Silent / Audio OFF)** trong cài đặt Flow/Veo để chạy qua ngay mà không mất chất lượng video.
  2. Trong `[7. AUDIO / AMBIENT SFX ONLY]` của các prompt B-roll câm, ghi thẳng `Generate video without audio (silent B-roll track; voiceover is mixed separately during post-production).`

## 25. `#020_gia_do_deo_co_shisuo` — Veo 3 tự hard-cut cuối Clip 1 (`7.0s–8.0s`) sang cảnh sản phẩm bịa đặt (30/12/2026)
- **Triệu chứng thực tế:** `clips/1.mp4` rất sạch từ `0.0s–6.75s`, nhưng đúng `7.0s` bị cắt phắt sang một chiếc giá đỡ tripod bịa đặt có chữ `SHISUO` đứng trên thành đá ven sông (sai hoàn toàn cấu tạo thật).
- **Nguyên nhân gốc:** Mục `[6.]` mốc `5.6s–8.0s` viết `"before transitioning cleanly to the stone bench close-up"`, làm Veo hiểu nhầm phải tự chuyển cảnh sang shot cận sản phẩm ở giây cuối.
- **Quy tắc phòng tránh cố định:** **CẤM** viết câu mô tả chuyển cảnh (`"before transitioning/cutting to..."`) trong prompt của Clip 1. Mốc `5.6s–8.0s` chỉ giữ nguyên khung hình đang có và khóa `One single continuous unbroken shot ... for the entire duration` ở mục `[8.]`.

## 26. `#021_gay_selfie_4chan_a14_1m8` — Thân gậy nhôm cong dẻo & xé hình chéo giữa Clip 1 (`1.25s–2.25s`) (30/12/2026)
- **Triệu chứng thực tế:** Trong `clips/1.mp4`, lúc `1.25s–1.75s` thân gậy selfie dài mảnh bị cong dẻo như cao su, sau đó `1.75s–2.25s` xuất hiện vệt xé hình chéo lớn quét ngang điện thoại, thân gậy và mặt nhân vật.
- **Nguyên nhân gốc:** Chuyển động máy `lateral arc glide` quanh một **vật thể thẳng đứng mảnh cao** (thân gậy nhôm) dễ làm Veo 3 mất khóa hình học trục đứng và tạo lỗi kéo dãn/xé chéo khi nhân vật đưa tay lên gần đầu.
- **Quy tắc phòng tránh cố định (với mọi gậy/tripod/cột đứng mảnh cao):**
  1. Đổi chuyển động máy `Clip 1` từ `lateral arc glide` sang **`very gentle, steady slow push-in`** để giữ nguyên phối cảnh thẳng đứng.
  2. Khóa cứng trong `[3. PRODUCT LOCK]`: `"completely RIGID, straight, vertical, and motionless ... keeping every vertical line crisp and stable"`.
  3. Giữ `One single continuous unbroken shot ... clean image with zero smear or warping` trong `[8. POSITIVE-FIRST DEFECT GUARD]`.

## 27. `#021_gay_selfie_4chan_a14_1m8` — AI chế lai `keyframes/2.png` do đưa nguyên poster collage & QA 2 bỏ sót (30/12/2026)
- **Triệu chứng thực tế (người dùng cắt đối chiếu trực tiếp từ `ref_01_main.webp`):**
  1. **Nhân đôi khe gắn remote:** ảnh gốc gấp gọn chỉ có **1 khe remote duy nhất** trên tay cầm, nhưng `keyframes/2.png` bị AI vẽ thành **2 khe** (1 hốc trên thân gậy chính + 1 hốc rỗng thứ 2 trên thanh tay cầm phụ bung ra).
  2. **Sai cấu tạo đầu gậy:** ảnh gốc là đầu trụ tròn/ngàm gập gọn, nhưng `keyframes/2.png` bung thành cụm kẹp điện thoại chữ T nằm ngang to bè.
  3. **Sai vân bề mặt:** ảnh gốc có vân nhám xương cá trên tay cầm & chân, nhưng `keyframes/2.png` bị vẽ thành rãnh dọc trơn.
- **Nguyên nhân gốc:**
  1. Truyền **nguyên tấm poster quảng cáo tổng hợp (`ref_01_main.webp`)** chứa cả góc mở 4 chân + đèn LED + góc gấp gọn + remote phóng to rời vào `image_references` mà **không crop sát đúng 1 góc/trạng thái** cần vẽ.
  2. `QA 2` trước đó thiếu cổng chặn cứng cho lỗi **nhân đôi bộ phận cơ khí**, **sai vân bề mặt**, **trộn trạng thái mở/gấp (`Single-State Purity`)**, và thiếu quy tắc **`Zero-Rationalization`** (cấm du di lỗi cấu tạo để đánh `PASS`).
- **Quy tắc khóa cứng đã vá vào `SKILL.md v2.9.13`:**
  1. **Mục 5.3 (`Clean Single-State Ref Lock`):** chỉ chọn 1–2 ảnh `ref/` sạch đúng trạng thái cần vẽ; nếu `ref/` là poster collage nhiều góc thì **BẮT BUỘC crop sát đúng sản phẩm cần vẽ** trước khi đưa vào `image_references`. Cấm trộn chéo góc mở/gấp/biến thể khác nhau.
  2. **`QA 2` mục 1, 2, 4, 7:** đánh **`FAIL` cứng** ngay lập tức nếu sai đầu/ngàm, sai vân bề mặt, nhân đôi khe/hốc/nút/bộ phận cơ khí, lai trạng thái mở+gấp, hoặc tự du di lỗi cấu tạo để qua QA.



## 28. `#062_ghe_ngoi_o_to_honibe_r129` — Xe ô tô bị AI cắt mất hàng ghế trước (như xe 1 hàng ghế), 2 watermark chồng nhau & méo chữ `ISOFIX 360°` (`SKILL.md v2.9.16`, 30/12/2026)
- **Triệu chứng thực tế (người dùng phát hiện & đối chiếu toàn bộ chuỗi KF → Clips → Output):**
  1. **Bối cảnh phi vật lý (`keyframes/1.png` → `clips/1.mp4` → `output/final_fast16s.mp4`):** chiếc SUV trong `1.png` nhìn như **chỉ có đúng 1 hàng ghế** (mất hoàn toàn hàng ghế trước; phía sau đã là kính tam giác/trụ sau, còn ngay trước chân chống lật là cửa mở trống hoác để nhét người đàn ông đứng ngoài mặt đường lọt vào khung `9:16`).
  2. **2 watermark chồng nhau ở góc dưới phải:** ngôi sao 4 cánh Gemini chìm trên thảm cao su đen trong `keyframes/1.png`, `2.png` và `output/THUMB_1080x1920.png`, cộng thêm chữ **`Veo`** khi xuất `clips/1.mp4` → `output/final_fast16s.mp4`.
  3. **Méo chữ/logo nhỏ trên sản phẩm khi chuyển động:** `ISOFIX 360°` ở mép trước ghế bị Veo bóp méo thành `ISOMR ...` ở `output/final_fast16s.mp4` (`2.0s`); tem `Side Impact Protection - SPS` dọc màu đen trên `ref_01.webp` bị vẽ lệch thành tem trắng.
- **Nguyên nhân gốc:**
  1. `QA 1` chỉ bám checklist vi mô (9:16, 5 ngón, miệng khép, khớp prompt) mà thiếu cổng **Sanity Check kiến trúc/bối cảnh đời thật**; lại rơi vào thiên kiến xác nhận sau khi sinh lại `1.png` để sửa chân chống lật.
  2. Prompt Cảnh 1 mô tả người đứng bên trụ cửa đối diện trong khung dọc `9:16` hẹp, vô tình ép AI cắt luôn hàng ghế trước để nhét trọn thân người.
  3. `QA 4`/`QA 4B` chỉ xem lưới `tile=4x4` thu nhỏ (`360×640` mỗi ô) làm chữ nhỏ bị méo và watermark mờ quá khó thấy, còn `QA 5`/`QA 5B` không soi zoom 4 góc và logo nhỏ ở full-size `1080×1920`.
- **Quy tắc khóa cứng đã vá vào `SKILL.md v2.9.16`:**
  1. **`QA 1` mục 5 & 6 (`Spatial & Common-Sense Sanity Gate`):** bắt buộc lùi lại nhìn tổng thể 2 giây — bối cảnh thiếu bộ phận cơ bản (như **ô tô 1 hàng ghế / mất hàng ghế trước**) đánh **`FAIL` cứng**; mỗi lần sửa KF phải quét lại từ đầu toàn khung hình và zoom 4 góc check watermark mờ.
  2. **`QA 4B` & `QA 5/5B` (`Full-Res Micro-Text & Watermark Gate`):** cấm chỉ dựa vào lưới `360×640`; bắt buộc trích ít nhất 1–2 frame gốc `1080×1920` mỗi clip/output để soi zoom **4 góc ảnh (check watermark Gemini/Veo)** và **vùng logo/chữ nhỏ trên sản phẩm**, đồng thời phản biện lại bối cảnh gốc của Start KF.

## 29. `#051_kinh_thoi_trang_alpst_97000` & `#057_xe_day_em_be_yuumi_y3` — Ảnh ref overlay 2 chiều, tay che tem gốc & thiếu ảnh chính diện khóa phom (30/12/2026)
- **3 lỗi thực tế do người dùng & QA phát hiện:**
  1. **`#057` KF1 & KF2 (lần 1):** Ảnh gốc `ref_08.webp` là **đồ họa minh họa tay đẩy đảo 2 chiều** (in đè 2 tay đẩy trước + sau) → AI vẽ thẳng **2 tay đẩy nâu cùng lúc** trên chiếc xe đẩy.
  2. **`#057` KF2 (lần 2 → `clips/2.mp4`):** Bàn tay phải đặt đè ngay chính giữa mũi đệm gác chân → **che mất miếng tem da chữ nhật nâu** vốn có ở `ref_08.webp` và `keyframes/1.png` (lệch Cross-KF). Hậu quả khi Veo 3 tạo chuyển động bàn tay nhấc lên: do mất dữ liệu gốc chỗ đó nên Veo 3 **tự nhân bản chữ `YUUMI` trắng mờ từ giỏ lưới lên mặt đệm gác chân** (`~6.5s–8.0s`).
  3. **`#051` KF1 & KF2 (lần 1):** Chỉ truyền 3 ảnh **góc nghiêng 3/4** (`ref_10/11/12`) mà **bỏ sót ảnh chính diện** (`ref_05.webp`, `ref_08.webp`) → dáng tròng kính oval dẹt ngang thật (`55mm × 42mm`, tỉ lệ ~`1.31:1`, cầu mũi `18mm`) bị AI vẽ lệch thành **tròn và cao hơn thực tế**.
- **Quy tắc khóa cứng bổ sung cho mọi mã sau:**
  1. **Ref Overlay Guard:** Trước khi gọi tạo ảnh, kiểm tra `ref/` có chứa **ảnh chồng mờ/minh họa 2 trạng thái** (như tay đẩy đảo chiều, nắp mở+đóng ghép chung) hay không. Nếu có, bắt buộc mô tả cứng số lượng duy nhất (`"ONLY ONE..."`) và vùng đối diện hoàn toàn trống.
  2. **No-Occlusion on Product Patches/Logos:** Không bao giờ đặt bàn tay nhân vật đè lên **tem da, logo, patch nhỏ hay đường may nhận diện** trên KF; đặt tay ở cạnh/viền ngoài để `Cross-KF QA` giữ nguyên 100% chi tiết nhận diện và không cho Veo 3 tự bịa chữ khi tay dịch chuyển.
  3. **Front + 3/4 Dual-Anchor Rule (với sản phẩm nhạy tỉ lệ hình học như kính, giày, túi, đồng hồ):** Bắt buộc kẹp **cả ảnh chính diện (khóa tỉ lệ ngang:dọc) lẫn ảnh 3/4 (khóa màu sắc, khớp nối, vật liệu)** vào `image_references` (nhớ crop bỏ sạch chữ/icon trên ảnh chính diện trước khi truyền vào).

## 30. `#036`/`#037` — Chống biến chất do vá lỗi quá đà (`Active In-Use Standard` + `Anti-Over-Lock Guard`, `SKILL.md v2.9.17`, 31/12/2026)
- **Vấn đề người dùng chỉ ra:** Sau nhiều vòng vá lỗi QA, prompt và `keyframes/1.png` có xu hướng lùi về kiểu an toàn nhưng nhàm chán — *nhân vật đứng đơ cầm sản phẩm ngang ngực đưa qua đưa lại nhẹ* (như `#036`, `#037`) — thay vì **tương tác sử dụng thật đúng công năng** như **`#009`** (đứng tạo dáng trước tripod) hay **`#057`** (đẩy xe nôi em bé thật).
- **Nguyên nhân gốc:** Cơ chế tự học chỉ thêm dần các quy tắc phòng thủ/khóa cứng mà thiếu chốt chặn **`Anti-Over-Lock`**, vô tình làm giảm độ sống động và hành động công năng ở cả `KF1/Clip 1` lẫn `KF2/Clip 2`.
- **Quy tắc khóa cứng đã nâng cấp vào `SKILL.md v2.9.17`:**
  1. **`KF1 / Clip 1 — Active In-Use Standard`:** Bắt buộc thể hiện **hành động dùng thật đúng công năng sản phẩm** (đứng tạo dáng/bước đi/đẩy với đồ sàn; dùng trước gương/bồn rửa/bàn làm việc với đồ cầm tay), **cấm** biến thành mẫu đứng giơ sản phẩm ngang ngực.
  2. **`KF2 / Clip 2 — Active Result & Anti-Stiff Standard`:** Giữ đổi bối cảnh/góc máy `3/4 POV` tương phản, nhưng ưu tiên **thao tác kiểm chứng kết quả/công năng thật** (xối nước rửa, gập/mở cất gọn, lấy phụ kiện kèm theo, xoay thân bắt sáng...) thay vì đưa tay chạm hời hợt vào món đồ tĩnh.
  3. **`Anti-Over-Lock Guard` trong vòng lặp tự học:** Khi sửa lỗi AI, **chỉ khóa đúng chi tiết/từ khóa gây lỗi** hoặc đổi góc/tư thế sử dụng an toàn hơn — **CẤM** siết toàn bộ cảnh thành đứng yên. Trước khi chốt bất kỳ bản sửa nào, tự kiểm tra: *“Còn sống động ngang `#009` / `#057` không?”*

## 31. `#036` & `#037` — Lỗi phụ kiện mềm làm méo đầu bàn chải, nhầm tay trái/phải, từ khóa gây LED giả/tia sáng & thiếu bảng QA khi giao KF (`SKILL.md v2.9.18`, 31/12/2026)
- **Các lỗi thật vừa gặp trong lượt chạy `#036` & `#037`:**
  1. **`#037` KF1 (lần đầu `Active In-Use`):** Thêm mô tả *"dab of white toothpaste"* lên đầu bàn chải làm AI vẽ cục trắng vuông dị dạng, bóp méo cổ/đầu bàn chải so với `ref_01.webp`.
  2. **`#037` Clip 1 (`clips/1.mp4`):** Các cụm từ *"LED dot illuminates softly"* và *"vibration shimmer"* kích hoạt Veo **tự bịa thêm 1 đèn tròn trắng phát sáng** phía trên logo `usmile` + **2 tia sáng lóe kiểu hoạt hình** hai bên đầu bàn chải.
  3. **`#037` `prompts.md` Clip 1:** Ảnh thật cầm bằng **tay trái (`left hand`)** (nằm bên phải khung hình người xem), nhưng prompt ghi nhầm **`right hand`**.
  4. **`#036` KF1 (bản cũ) & Clip 1–2:** Bản cũ bị ngược chiều logo `camy`/LCD `260°C`; khi chạy Veo, mở bản lề nhẹ trong Clip 1 bị bung chữ V che logo, và chuyển động quanh mặt LCD nhỏ trong Clip 2 làm số **`260°C` nhảy méo sang `060°`**.
  5. **Quy trình bàn giao KF:** Có lượt báo `QA 1–3 PASS` mà không đính kèm bảng đối chiếu chi tiết từng cổng QA vs `ref/`, khiến lỗi đầu bàn chải lọt tới tay người dùng.
- **Quy tắc khóa cứng đã vá vào `SKILL.md v2.9.18` (giữ nguyên tinh thần `Anti-Over-Lock Guard` — KHÔNG siết đơ chuyển động):**
  1. **Không tự thêm chất/phụ kiện mềm biến dạng lên chi tiết nhỏ (`QA 2`):** Với đầu bàn chải, ngàm kẹp, vòi xịt nhỏ… giữ **sạch khô nguyên bản đúng `ref/`** (cấm tự chế thêm cục kem, bọt, giọt sánh nếu không có sẵn trong ảnh gốc) để tránh AI làm méo phom đầu sản phẩm.
  2. **Soi chiều chữ/logo/LCD (`QA 2`):** Kiểm tra trực tiếp chữ hãng & số màn hình đọc **xuôi chiều đúng `ref/`** (không xoay ngược/lật gương).
  3. **Chặn từ khóa kích hoạt đèn/hiệu ứng giả (`QA 3`):** Với thân máy nhám hoặc đèn LED rất nhỏ, **cấm** dùng *“illuminates softly”*, *“vibration shimmer”*, *“glow”*, *“sparkle”* trong prompt Veo; dùng chuyển động người/bối cảnh đời thường để tạo sức sống thay thế.
  4. **Đối chiếu tay trái/phải theo chủ thể (`QA 3`):** Luôn ghi chú kèm vị trí khung hình (`left hand on viewer's right side`) khi tả tay cầm sản phẩm.
  5. **Bắt buộc kèm bảng `QA 1 + QA 2 + QA 3` mỗi khi giao KF mới/sửa:** Không chỉ ghi `"PASS"` suông — luôn nêu rõ từng chi tiết đã đối chiếu trực tiếp với `ref/`.

## 32. `#037_ban_chai_dien_usmile_p10s` — Tay còn lại tự mọc bàn chải thứ 3 & vòi gạt cơ tự bật/tắt như cảm ứng (`SKILL.md v2.9.19`, 31/12/2026)
- **2 lỗi thật phát hiện trên `clips/1.mp4` (v2) và `clips/2.mp4`:**
  1. **`clips/1.mp4` (v2, `~1.0s–4.75s`):** Trong khi cây `Misty White` vẫn đứng yên trong cốc gốm trên bồn rửa, Veo tự cho **tay phải của nhân vật nam đưa lên cầm thêm 1 cây bàn chải trắng thứ 3** xuất hiện từ hư không cạnh cây `Midnight Blue` (rồi tự biến mất từ `~5.0s–8.0s`).
  2. **`clips/2.mp4` (`~1.5s–8.0s`):** Vòi inox là **vòi gạt cơ** (có cần gạt ngang trên đỉnh, không có mắt cảm biến), nhưng nước lại **tự chảy mạnh lên khi đưa bàn chải vào** và **tự nhỏ dần rồi tắt hẳn khi rút bàn chải ra (`~6.0s–8.0s`)**, trong khi **cần gạt đứng yên hoàn toàn suốt 8 giây** (lỗi logic vật lý do câu *"pulls ... slightly away from the water stream"* làm Veo hiểu nhầm là đóng vòi).
- **Quy tắc khóa cứng đã vá vào `SKILL.md v2.9.19` (giữ nguyên `Anti-Over-Lock Guard` — KHÔNG siết đơ):**
  1. **Single-Hand / Empty-Idle-Hand Lock (`QA 3`):** Khi nhân vật chỉ cầm sản phẩm bằng 1 tay ở Start KF, bắt buộc **ghi rõ tay còn lại để buông tự nhiên, trống hoàn toàn, không đưa lên khung hình hay cầm thêm vật gì** (chống Veo nhân bản sản phẩm thứ 2/3 ở tay rảnh).
  2. **Continuous Utility Flow Lock (`QA 3` & `QA 4B`):** Với cảnh có **vòi nước gạt cơ / đèn công tắc / quạt**, bắt buộc ghi rõ **cần gạt/công tắc đứng yên ở trạng thái đang mở và dòng nước/luồng khí giữ đúng 1 lưu lượng đều liên tục suốt `0.0s–8.0s`** (cấm tự tăng/giảm/tắt giữa chừng). Khi xoay/nghiêng sản phẩm cuối clip để bắt sáng, vẫn giữ **dòng nước chảy đều phía sau** xuống lỗ thoát.
  3. **Kiểm tra nhân quả vật lý trong `QA 4B`:** Luôn rà soát chéo trạng thái nguồn (cần gạt vòi ↔ dòng nước, công tắc ↔ đèn) và sự xuất hiện của tay/đạo cụ thừa giữa clip (`1.0s–8.0s`).

## 33. `#037_ban_chai_dien_usmile_p10s` — Lỗ hổng "đã khóa tay nhưng tay rảnh vẫn tự giơ lên cầm đồ thứ 3" (`SKILL.md v2.9.20`, 31/12/2026)
- **Hiện tượng thực tế (`clips/1.mp4` v3, `~1.25s–3.75s`):** Dù `prompts.md` đã ghi rõ *"ONLY his left hand holds... His right arm and empty right hand remain relaxed straight down... NEVER rises into the chest, chin, or sink area"*, Veo 3 vẫn cho **tay phải (phía trái khung hình) đưa lên cầm thêm 1 bàn chải tay sọc trắng–xanh** sát miệng/mũi trong 2.5 giây rồi mới hạ xuống.
- **4 nguyên nhân gốc:**
  1. **Negative-token bias:** Cụm *"NEVER rises into the chest, chin, or sink area"* lại nhồi đúng chuỗi từ khóa hành động (`rises`, `chest`, `chin`, `sink area`) vào attention của Veo.
  2. **Động từ kích hoạt thói quen dữ liệu (`semantic prior`):** Cụm *"as he gets ready to brush"* trong `[6.]` kích hoạt mạnh phản xạ mặc định của mô hình là **đưa bàn chải lên miệng**.
  3. **Tay rảnh bị cắt khỏi khung hình (`cropped/off-screen limb`):** Trên `keyframes/1.png`, bàn tay phải nằm ngoài mép dưới khung hình → Veo không có điểm ảnh neo để khóa tay đó đứng yên nên tự do sinh cánh tay + đạo cụ mới chui từ dưới lên.
  4. **Không gán nhiệm vụ tĩnh hữu hình cho tay rảnh:** Chỉ viết *"empty right hand hangs straight down"* là trạng thái rỗng mơ hồ, yếu hơn rất nhiều so với việc **gán tay rảnh tỳ vào 1 bề mặt cố định có sẵn trong khung**.
- **Cách vá triệt để (`SKILL.md v2.9.20` — giữ `Anti-Over-Lock Guard`, không siết đơ):**
  1. **Cấm `NEVER rises...` / `zero extra prop` có kèm tên bộ phận/hành động cấm.** Chỉ viết câu khẳng định mô tả trạng thái vật lý tĩnh của tay rảnh.
  2. **Tránh cụm động từ kích hoạt hành động cầm đồ khác** (vd không viết *"gets ready to brush"* khi nhân vật chỉ cầm sản phẩm giới thiệu cạnh bồn rửa — đổi sang *"admires the handle finish / leans toward the mirror with a morning smile"*).
  3. **Visible Anchored Idle Hand (ưu tiên ở bước tạo `keyframes/1.png`):** Nếu khung dọc `9:16` để tay rảnh lộ rõ trong khung và **đặt tỳ cố định lên vật tĩnh** (mép đá lavabo, thành bàn, túi quần, lan can) hoặc **khung ngang vai/bán thân thấy rõ cả hai tay**, Veo sẽ có pixel anchor để giữ tay đó đứng yên — hiệu quả hơn gấp nhiều lần so với giấu tay ngoài mép ảnh.
  4. **Dùng hành động tương tác vật lý 1 tay rõ ràng cho tay chính** (để tay chính "gánh" toàn bộ động lượng chuyển động của cảnh, giảm xác suất Veo tự chia chuyển động sang tay rảnh).

## 34. `#028_dkhouse_noi_ham_3l_da_nang` — Lỗi `Negative Noun Priming` tự đẻ nắp giả trong cảnh mở nắp (`SKILL.md v2.9.21`, 31/12/2026)
- **Hiện tượng thực tế (`clips/2.mp4`, `0.25s–1.75s`):** Dù `keyframes/2.png` là nồi lẩu đang mở hoàn toàn, `prompts.md` Clip 2 lại viết *"(completely lid-free throughout all 8.0 seconds)"* và *"without any lid in frame"*. Ngay từ `0.25s`, Veo 3 tự sinh **1 chiếc nắp nhựa gợn sóng màu be sai mẫu** trượt chéo qua bàn, kéo theo vệt xé hình chéo và nhân đôi tay/đũa đến `1.75s` rồi mới biến mất.
- **Nguyên nhân gốc:** `Negative Noun Priming` — nhắc đích danh danh từ phụ kiện không có mặt (`lid`, `cover`) ngay cả ở dạng phủ định (`lid-free`, `without any lid`) vẫn kích hoạt token của phụ kiện đó trong attention của Veo.
- **Cách vá triệt để (`SKILL.md v2.9.21` — giữ nguyên sự linh hoạt chuyển động):**
  1. **Chỉ mô tả khẳng định trạng thái đang hiện diện trong khung:** thay vì `lid-free` / `without any lid`, viết *"wide open dark grey non-stick inner rim revealing steaming golden-orange broth right to the top"* và *"stable solid open pot rim and steaming broth surface matching the start frame"*.
  2. **Giữ tự do sáng tạo cho chuyển động:** chỉ loại bỏ danh từ phụ kiện vắng mặt ở dạng phủ định — **KHÔNG** siết hay đóng băng chuyển động tay/đũa/hơi nước/góc máy.

## 35. `#028_dkhouse_noi_ham_3l_da_nang` — Thiếu đèn báo đỏ cạnh núm xoay ở Clip 1 (`No Occluded Hardware Details`, `SKILL.md v2.9.22`, 31/12/2026)
- **Hiện tượng thực tế (`keyframes/1.png` → `clips/1.mp4`):** Trên `ref_02.webp` và Clip 2, bên trái dưới núm xoay nhiệt có **1 đèn báo tròn nhỏ màu đỏ**. Nhưng ở Clip 1 (`clips/1.mp4`), sau khi tay phải nhân vật rời núm (`~3.0s`), vùng nhựa kem bên trái núm trống trơn, mất hẳn đèn đỏ.
- **2 nguyên nhân gốc:**
  1. **Tay che mất chi tiết ở Start KF:** Trong `keyframes/1.png`, bàn tay phải (bên trái khung hình) đặt **đè đúng lên vị trí đèn đỏ**, khiến ảnh neo không có pixel của đèn đỏ → khi tay rút ra ở giây 3, Veo tự lấp bằng nhựa kem trơn.
  2. **Lệch danh mục chi tiết giữa Clip 1 và Clip 2 trong `prompts.md`:** Clip 2 ghi rõ *"tiny red indicator light glowing steadily on the lower left"*, còn Clip 1 **bỏ sót hoàn toàn** đèn đỏ khỏi `[3. PRODUCT LOCK]`.
- **Cách vá triệt để (`SKILL.md v2.9.22` — giữ nguyên sự linh hoạt chuyển động):**
  1. **QA 2 item #5 (`No Occluded Hardware Details`):** Cấm để tay/đồ vật che khuất chi tiết phần cứng nhỏ ở mặt trước (đèn báo LED đỏ, nút bấm, cổng cắm, vạch chia nhiệt, góc logo) trong Start KF — nhất là ở vùng tay sẽ rời đi. Nếu thao tác núm xoay, ưu tiên cầm nhẹ mép phải/trên của núm để đèn báo bên trái luôn lộ rõ 100%.
  2. **QA 3 item #1 (Đồng bộ chi tiết mặt trước giữa các clip):** Liệt kê nhất quán 100% chi tiết vật lý mặt trước ở cả Clip 1 và Clip 2 (không được ghi đèn đỏ ở Clip 2 mà quên ở Clip 1).

## 36. `#025_nexsmart_sac_nhanh_20w_30w` — Đứt vòng dây cáp khỏi cuộn & mọc dây/đầu chuyển phụ trên mặt bàn (`SKILL.md v2.9.23`, 31/12/2026)
- **Hiện tượng thực tế (`clips/1.mp4` & `clips/2.mp4`):**
  1. **Clip 1 (`clips/1.mp4`):** Từ `~2.0s` tự mọc thêm **1 sợi dây cáp thứ 2** cắm ngược từ cạnh trên điện thoại chạy ra sau bàn; từ `~3.5s` tự mọc thêm **1 đầu chuyển USB xanh nhạt có đuôi hồng tím** lơ lửng cạnh trái máy (không có trong `keyframes/1.png` hay `ref/`). Nhân vật nhấc ly bằng cả 2 tay và hé miệng cười lộ răng.
  2. **Clip 2 (`clips/2.mp4`):** Do `keyframes/2.png` đặt ngón tay **nhấc riêng 1 vòng dây cáp hồng lên khỏi cuộn**, khi Veo 3 chuyển động (`~1.0s–3.5s`), sợi dây bị **xé đứt rời khỏi cuộn thành 1 khúc chữ C cụt 1 đầu**, đầu còn lại biến thành **màu xanh–trắng**; đồng thời `~0.25s–1.25s` xuất hiện **vệt sáng trắng xéo** quét ngang khung.
- **2 nguyên nhân gốc:**
  1. **Isolated-Loop Lift Hazard:** Yêu cầu Veo nâng riêng 1 vòng dây mềm tách khỏi một cuộn dây đan xen nhiều vòng khiến mô hình mất liên kết topology dây và xé đứt vòng thành đoạn rời.
  2. **Thiếu khóa số lượng dây & mặt bàn sạch phía sau điện thoại:** Prompt Clip 1 tả dây uốn vòng nhưng chưa khóa rõ chỉ có **1 sợi duy nhất** cắm cạnh dưới và **mặt gỗ phía trên/sau điện thoại hoàn toàn trống sạch**.
- **Cách vá triệt để (`SKILL.md v2.9.23` — giữ nguyên `Anti-Over-Lock Guard`):**
  1. **Coiled-Cable Safe Interaction (QA 1–3):** Với cáp sạc cuộn tròn, **CẤM** nhấc riêng 1 vòng tách khỏi cuộn trên Start KF hay trong choreography Veo. Thay bằng thao tác **đặt ngón tay chạm/ấn nhẹ lên mặt trên cuộn dây đang nằm yên để thấy độ đàn hồi mềm, hoặc nhích/xoay nhẹ cả củ sạc trên khay** (`15–20°`, giữ đáy tiếp xúc bề mặt).
  2. **Single-Cable Continuity Lock (QA 3):** Với cảnh đang cắm sạc thiết bị, ghi rõ trong `[3. PRODUCT LOCK]` và `[8.]` **chỉ có đúng 1 sợi cáp liên tục duy nhất** đi từ củ sạc vào cạnh dưới máy, và **mặt bàn phía trên/sau điện thoại sạch trống hoàn toàn**.
  3. **QA 4/4B (Topology Check cho dây & vệt xéo):** Bắt buộc soi kỹ liên tục đầu–cuối dây cáp, không mọc đầu chuyển/dây thứ 2 ở cạnh đối diện điện thoại, và quét lỗi vệt sáng trắng xéo ở giây đầu (`0–2s`).

## 37. Audit kênh TikTok thực tế (`570 followers`, `3 views/post` vs `151.6K peer`) — Quy chuẩn giữ chân đa ngành (`SKILL.md v2.9.25`, 31/12/2026)
- **Số liệu chẩn đoán từ TikTok:**
  - `Views / post`: `3` (peer cùng chủ đề: `151.6K`)
  - `Engagement rate`: `0%` (peer: `0.18%`)
  - `Save rate`: `0%` (peer: `0.03%`)
  - `Share rate`: `0%` (peer: `0.01%`)
- **2 nguyên nhân gốc:**
  1. **Nhảy chủ đề ngẫu nhiên giữa các bài liền kề:** 10 video gần đây đổi liên tục giữa sạc, kính, tripod, đồ mẹ & bé, thời trang khiến thuật toán không định vị được tệp người xem cho từng đợt.
  2. **Hook mở đầu yếu & kể thông số dài:** thiếu vấn đề thật và demo trực quan ngay `2–3s` đầu; clip hiệu quả nhất mở thẳng bằng vấn đề *"mặt tối mờ"* rồi demo công dụng ngay.
- **Bài học cốt lõi áp dụng CHO MỌI NGÀNH HÀNG (không khóa cứng riêng mảng tech — `SKILL.md v2.9.25`):**
  1. **Gom cụm theo lane (`Batch-by-Lane`):** vẫn bán đa ngành bình thường, nhưng **gom `5–7` video liên tiếp cùng 1 tệp khách/ngành hàng** (vd 1 cụm tech, xong mới chuyển sang 1 cụm mẹ & bé hoặc gia dụng) thay vì đăng xen kẽ ngẫu nhiên mỗi bài 1 ngành.
  2. **Khung kịch bản chuẩn `Problem → Demo nhanh → Kết quả → CTA`:** `0–3s` mở bằng vấn đề thật (cấm mở *"Ai mê..."* hoặc đọc thông số dài) → `3–12s` demo trực quan sự khác biệt → `12–16s/20s` chốt kết quả & CTA mềm.
  3. **4 format lặp lại được cho mọi ngành:** (A) *Trước/Sau*, (B) *Tự làm một mình / Rảnh tay*, (C) *So sánh chọn nhanh (A vs B)*, (D) *Top 3 món nhỏ giải quyết 1 việc* (tối ưu `Save rate`).
  4. **Giữ `Anti-Over-Lock Guard`:** khi vá lỗi Veo, chỉ khóa đúng chi tiết gây lỗi — cấm nhồi từ ghìm cứng (`rock-steady`, `motionless`) làm video đơ.

## 38. Blueprint giữ chân đa ngành (`15s` 5 nhịp & `22s` 6 nhịp), Text Overlay xem không tiếng & Bìa Trước/Sau (`SKILL.md v2.9.26`, 31/12/2026)
- **Nguồn học:** 3 kịch bản mẫu người dùng gửi (`22s`, `15s` ít lời, `15s` có text overlay đồng bộ) — **rút trích thành chuẩn phổ quát áp dụng cho TOÀN BỘ ngành hàng** (tech, gia dụng, mẹ & bé, làm đẹp, thời trang…), **không** lưu cứng riêng cho đèn selfie/mảng tech.
- **2 blueprint nhịp chuẩn đã tích hợp vào `SKILL.md` Mục 4.A:**
  1. **Bản `15s` (5 nhịp — ngắn gọn, ít lời thoại `~40–50 từ`, hợp mặc định `2 × 8.0s`):** `0–3s` Hook nỗi đau thật (close-up, cắt nhanh) → `3–6s` Cận tay thao tác → `6–10s` Trước/Sau trực quan (split screen hoặc cắt trước–sau) → `10–13s` Kết quả thực tế + 2 tình huống dùng tiện → `13–15s` CTA siêu nhẹ giỏ hàng góc trái.
  2. **Bản `22s` (6 nhịp — rõ Trước/Sau & 1 tính năng cốt lõi, hợp `3 × 8.0s`):** `0–3s` Hook nỗi đau → `3–7s` Split/cắt nhanh Trước–Sau → `7–11s` Cận tay thao tác → `11–16s` Demo 1 tính năng cốt lõi thấy rõ bằng mắt → `16–20s` Kết quả + gọi tên 2–3 tình huống/tệp khách hợp nhất → `20–22s` CTA siêu nhẹ giỏ hàng góc trái.
- **Text Overlay đồng bộ từng nhịp (`Silent-Watch Optimization`):**
  - Chèn **100% ở hậu kỳ bằng Pillow/FFmpeg** (tuyệt đối không để Veo tự vẽ chữ).
  - Mỗi nhịp **1 dòng chữ ngắn khớp đúng cảnh đó**, tắt ngay khi đổi cảnh (theo trình tự: *vấn đề → thao tác dùng → khác biệt thấy ngay → tình huống phù hợp → CTA*).
  - Font đậm rõ dấu (`Arial Bold.ttf`), **đặt nửa dưới màn hình** (tránh che mặt/sản phẩm chính và tránh thanh caption TikTok), **màu tương phản cao** (chữ trắng viền đen mỏng hoặc trên pill tối mờ). Tránh phụ thuộc emoji màu nếu font không hỗ trợ để không bị lỗi ô vuông.
- **Nâng cấp Thumbnail & BGM (`SKILL.md` Mục 9):**
  - Thêm tùy chọn bìa **`Before/After Split-Screen`** kèm tiêu đề nỗi đau **siêu ngắn 3–5 từ** (vd *“Selfie tối đỡ mờ”*, *“Bàn rối gọn hẳn”*).
  - Nhạc nền TikTok: ưu tiên **lo-fi / clean soft beat `5–15%`**, sạch và không che voiceover.

## 39. Khóa bất biến `v2.9.27`, tùy chọn `Split-Screen 15s`, 2 chế độ Caption & 6 công thức Thumbnail `3–5 từ` (31/12/2026)
- **Nguyên tắc tối cao (`Version & Rule Immutability Guard`):** **Phiên bản `v2.9.27` và toàn bộ quy tắc gốc hiện tại là BẤT BIẾN.** Cấm tự ý sửa/xóa/ghi đè/nâng version nếu chưa có lệnh *học cải thiện* hoặc sự đồng ý rõ của người dùng. Mọi cập nhật đã duyệt tuân thủ **`ADDITIVE-ONLY`** (chỉ bổ sung tùy chọn/mẫu mới, không phá hỏng quy tắc mặc định).
- **4 mục bổ sung tùy chọn đa ngành đã tích hợp vào `SKILL.md v2.9.27`:**
  1. **`Split-Screen Before/After 15s` (Mục 4.A):** 2 clip cùng góc, cùng ánh sáng môi trường, chỉ đổi 1 biến số (*chưa dùng* vs *đã dùng*), khung dọc `9:16` chừa chủ thể giữa để cắt đôi (`crop=540:1920:270:0` + `hstack=inputs=2`) + nhãn Pillow/FFmpeg đối lập (`Trước`/`Sau`, `Không dùng`/`Có dùng`).
  2. **2 chế độ `caption.txt` ngắn tùy chọn (Mục 8 — giữ nguyên mẫu SEO 3 đoạn mặc định):** *(a) Siêu ngắn Split-Screen* (`<A> vs <B> ✨ <lợi ích thấy ngay>!`) và *(b) Hài hước / Phóng đại đời thường* (tối ưu bình luận & `Share rate`).
  3. **6 công thức tiêu đề Thumbnail `3–5 từ` (Mục 9):** `<A> vs <B>` (**ưu tiên #1 cho video Split-Screen** vì hiểu định dạng trong 1s & giữ khoảng trống tò mò), `<Vấn đề> đỡ/hết hẳn` (ưu tiên #2), `<Đối tượng> <tốt> hơn ngay`, `<Kích thước> mà có võ`, `<Nỗi đau> không sợ nữa`, `Trước/sau quá rõ`.

## 40. `#039_may_cao_rau_rayco_mini_rq222` — Thiếu bước khóa cách sử dụng thực tế trước khi tạo keyframe & prompt (`Product Usage & Contact-Surface Gate`, 31/12/2026)
- **Lỗi thực tế do người dùng phát hiện:** Trong `clips/1.mp4` (`0.0s–2.1s`), để khoe đồng thời cả màn hình LED `99` lẫn 2 đầu lưỡi bạc, `keyframes/1.png` xoay mặt máy hướng thẳng camera làm 2 vòng lưỡi bạc chĩa ra ngoài còn **cạnh/hông máy lại tì vào cằm** (sai cách cạo thật).
- **Nguyên nhân gốc:** `SKILL.md` chưa có bước bắt buộc **tìm hiểu & khóa cách dùng thực tế** trước khi sinh keyframe & prompt (trong khi ngay trong `ref_02.webp` đã có ảnh minh họa góc áp phẳng 2 vòng lưỡi bạc vuông góc trực tiếp lên vùng hàm/cằm).
- **Quy tắc bổ sung đã thêm vào `SKILL.md` (Bước 2.5 — `ADDITIVE-ONLY`):**
  1. Trước khi sinh keyframe & viết `prompts.md`, bắt buộc đối chiếu `ref/` + `product_info.md` để khóa rõ **4 thông số vật lý**: (1) **bộ phận tiếp xúc chính**, (2) **góc cầm & hướng sản phẩm**, (3) **vị trí công tắc/điều khiển**, (4) **biên độ chuyển động đúng công năng**.
  2. Khi góc khoe logo/màn hình xung đột với góc dùng đúng công năng, **ưu tiên tuyệt đối góc dùng đúng công năng thực tế** (không xoay lệch bộ phận làm việc ra camera).

## 41. `#065_may_hut_sua_shezi_k9` — Thiên kiến xác nhận làm lọt `QA 2.6` (KF1 vẽ 1 máy quá khổ, KF2 vẽ 2 máy nhỏ) (`SKILL.md v2.9.30`, 31/12/2026)
- **Lỗi thực tế do người dùng phát hiện:** `keyframes/1.png` bản v1 vẽ **1 máy `SHEZI K9` quá khổ** (to ngang cốc sứ), trong khi `keyframes/2.png` vẽ **2 máy nhỏ gọn** cỡ lòng bàn tay đúng `ref_01.webp`, nhưng bảng QA trước lại tự chấm `PASS` cho `QA 2.6`.
- **Nguyên nhân gốc:** Chỉ soi rời từng ảnh `KF1` và `KF2` (thấy đúng logo, nút xám, đủ 5 ngón tay) rồi suy diễn `PASS` mà **không ghép side-by-side (`ref/` | `KF1` | `KF2`)** để đếm số lượng và đo chéo tỷ lệ với vật chuẩn xung quanh.
- **Quy tắc khóa cứng đã cập nhật vào `SKILL.md v2.9.30` (`QA 2.6`):**
  1. **CẤM thiên kiến xác nhận — mọi thứ phải chính xác 100%:** bắt buộc ghép **1 ảnh so sánh ngang duy nhất (`ref/` sạch | `KF1` | `KF2`...)** bằng Python và mở xem trực tiếp trước khi kết luận `QA 2.6`.
  2. **Checklist bắt buộc ghi ra bảng QA trước khi chấm `PASS`:** (i) đếm số lượng sản phẩm/phụ kiện ở từng KF (`KF1 = N`, `KF2 = N`), (ii) nêu rõ vật chuẩn đo tỷ lệ (bàn tay, cốc sứ, bình sữa, hộp đựng...). Lệch dù chỉ 1 chi tiết → **`AUTO FAIL` ngay**, dựng lại ảnh và ghép lại ảnh side-by-side mới để soi lại từ đầu.
