# #001 — Đèn học để bàn k8081 (TikTok Shop VN)

> **Lưu ý mã local:** `#001` chỉ dùng để sắp xếp thư mục/file trên máy. Không đưa `#001` vào prompt Veo 3, lời thoại voiceover, text trên màn hình, ảnh bìa hoặc caption đăng bài.

## 1. Tóm tắt cấu hình
- **Mã local:** `#001`
- **Nguồn listing:** `https://shop.tiktok.com/vn/pdp/1737957930143351966` (RTT-TECH)
- **Ngành hàng:** **T5** (Đèn học/đèn bàn điện tử đặt cố định trên mặt bàn phẳng)
- **Số cảnh & Thời lượng:** **3 cảnh × 8 giây = 24 giây** (tỷ lệ dọc `9:16`)
- **Bối cảnh VN:** Bàn học/bàn làm việc căn hộ chung cư Việt Nam (tường sáng màu, rèm voan mỏng, ánh sáng dịu buổi chiều tối)
- **Chế độ Voice:** **`Voiceover B-roll — Mặc định`** (nhân vật **không nói / miệng khép hờ tự nhiên**, triệt tiêu 100% lỗi lệch lip-sync; lồng giọng nữ miền Nam **`Zephyr`** phủ lên sau khi mute 100% audio raw của Veo)

## 2. Bảng Khóa Nhất Quán (Lock Table)
| Hạng mục | Thông số khóa xuyên suốt 3 cảnh |
| --- | --- |
| **Sản phẩm (T5)** | Đèn học để bàn **màu trắng** bằng nhựa ABS mờ thiết kế gập gọn hiện đại (đã đối chiếu ảnh gốc trong `ref/` và 4 KF): đế chữ nhật bo góc phẳng, mặt trên đế có **các gờ nhỏ nhô lên làm khe gác điện thoại** (4 gờ nhỏ đồng nhất xuyên suốt 4 keyframe) và **1 nút cảm ứng phẳng tròn ở phía trước**. Thân đèn dạng thanh dọc phẳng màu trắng **có khớp gập ở chân đế và khớp gập ở cổ đèn**, nối với thanh đèn LED chữ nhật mảnh dài tản sáng đều. Tỷ lệ đế đèn tương đối khoảng bằng một bàn tay người Việt đặt phẳng. |
| **Nhân vật** | Nữ Việt Nam khoảng 24 tuổi, khuôn mặt đời thường, tóc đen dài buộc nửa đầu bằng kẹp càng cua màu nâu nhạt, mặc áo thun cotton màu kem trơn, đeo bông tai bạc nhỏ tròn và đồng hồ dây da mảnh ở cổ tay trái. Biểu cảm nhẹ nhàng, **mỉm cười tự nhiên với miệng khép hờ xuyên suốt — không mấp máy môi, không nói trước camera**. |
| **Hành động an toàn** | **Scene 1:** Tier 1 (Start KF only — ngồi bên bàn, gật nhẹ tự nhiên). **Scene 2:** Tier 2 (Start–End KF pair — **1 thao tác đơn**: đầu ngón trỏ tay trái chạm nhẹ phím cảm ứng trên đế đèn 1 lần để đổi sắc độ ánh sáng, sau đó rút tay về đặt cạnh sổ). **Scene 3:** Tier 1 (Start KF only — mở nhẹ bàn tay phải gần dây sạc, nhìn camera cười nhẹ). |
| **Khóa giọng** | `Zephyr` (nữ miền Nam, hiền hòa đời thường) · `mode="voiceover_broll"` · `engine="omnivoice"` · `language="Vietnamese"` · `accent="Southern Vietnamese"` · `speed=1.0` |

## 3. Prompt Veo 3 (Copy dùng ngay — Voiceover / B-roll, không nói trước camera)

### Scene 1 (0–8s) — Hook & giới thiệu đèn gọn trên bàn (`D01`, Start KF: `kf_01_scene1.png`)
```text
Vertical 9:16 handheld smartphone video, 8 seconds long, recorded on a modern smartphone main camera with authentic indoor exposure, slight natural grain, subtle handheld micro-shake, realistic depth of field, and authentic skin texture with visible pores, completely free of beauty filters or studio gloss.

A Vietnamese woman around 24 years old with a friendly everyday face, long black hair half-tied with a light brown claw clip, small silver hoop earrings, a thin leather-strap wristwatch on her left wrist, and a plain cream cotton t-shirt sits casually at a compact study desk. Positioned stably on the flat light-wood tabletop beside an open paper notebook and a pen sits a minimalist white matte ABS plastic folding desk lamp: its rounded rectangular palm-sized base has small raised phone-stand tabs near the center and a single flat circular touch icon near the front edge, supporting a slim flat vertical folding arm with top and bottom hinges and a long slim rectangular LED light bar angled downward and switched on.

The setting is a tidy Vietnamese apartment bedroom desk against a pale off-white wall with a sheer white curtain nearby, softly lit by late afternoon natural daylight fading into cozy evening indoor ambiance.

From 0 to 3 seconds, the camera holds a steady waist-up medium vertical frame showing both the woman and the desk lamp clearly, and she looks gently toward the lens with a relaxed closed-mouth smile. From 3 to 6 seconds, she makes a small natural nod toward the lamp while keeping her left hand resting comfortably on the notebook edge and her right hand resting behind the lamp base. From 6 to 8 seconds, the camera drifts microscopically closer as she maintains calm eye contact and a serene subtle closed-mouth smile.

Natural quiet Vietnamese apartment room ambiance with faint everyday background tone and soft breathing stillness. The woman keeps her mouth gently closed in a natural relaxed smile throughout the entire clip, with zero speaking or lip movement.
```

### Scene 2 (8–16s) — Tier 2: Chạm phím cảm ứng đổi ánh sáng (`D02`, Start KF: `kf_02_scene2_start.png` → End KF: `kf_02_scene2_end.png`)
```text
Vertical 9:16 handheld smartphone video, 8 seconds long, recorded on a modern smartphone main camera with authentic indoor exposure, slight natural grain, subtle handheld micro-shake, realistic depth of field, and authentic skin texture with visible pores, completely free of beauty filters or studio gloss.

The exact same Vietnamese woman around 24 years old keeps her long black hair half-tied with the light brown claw clip, small silver hoop earrings, thin leather-strap wristwatch on her left wrist, and plain cream cotton t-shirt. The exact same minimalist white matte ABS plastic folding desk lamp rests stably in the same spot on the flat light-wood tabletop beside the open paper notebook and pen, featuring the rounded rectangular palm-sized base with small raised phone-stand tabs, single flat circular touch icon near the front edge, slim flat folding arm with top and bottom hinges, and long slim rectangular LED light bar.

The setting remains the exact same tidy Vietnamese apartment bedroom desk with pale off-white wall and sheer curtain in soft dim evening indoor lighting so the lamp glow reads clearly across the notebook paper.

From 0 to 2 seconds, starting in a stable medium framing showing the woman, her left hand, and the desk lamp clearly, her left index finger (on the wrist wearing the leather watch) gently taps the flat circular touch-control icon on the lamp base once as the diffused LED glow on the notebook begins shifting from cool white to soft warm neutral light. From 2 to 5 seconds, she smoothly pulls her left hand back to rest beside the open notebook and looks up gently toward the lens with a relaxed closed-mouth smile. From 5 to 8 seconds, the warm neutral light stays steady and flicker-free across the notebook while she holds calm eye contact.

Quiet indoor room ambiance accompanied by a faint soft finger tap sound against smooth matte plastic. The woman keeps her mouth gently closed in a natural relaxed smile throughout the entire clip, with zero speaking or lip movement.
```

### Scene 3 (16–24s) — Hai phiên bản & kết tự nhiên (`D03`, Start KF: `kf_03_scene3.png`)
```text
Vertical 9:16 handheld smartphone video, 8 seconds long, natural indoor early evening light with subtle handheld micro-shake and realistic depth of field.

Keeping the exact same woman, white folding desk lamp, open notebook, coiled cable, and bedroom desk from the starting frame, the camera holds a steady medium shot. Her hands stay relaxed and nearly still in their resting positions beside the lamp and notebook. From 0 to 4 seconds, she looks calmly toward the camera with a warm closed-mouth smile and gentle breathing. From 4 to 8 seconds, she gives a slow, slight nod while the soft neutral lamp light glows steadily across the pages.

Quiet apartment room ambiance. Her lips remain softly closed in a relaxed smile throughout.
```

## 4. Gói Sinh Voiceover — Zephyr (`voice_manifest.json`, Map 1-1 với Scene)
| ID | Scene | Thời lượng WAV | Offset gợi ý | Số từ | Câu thoại (`text`) |
| --- | --- | --- | --- | --- | --- |
| `D01` | Scene 1 (`0–8s`) | `5.01s` (đã có) | `+0.3s` | 18 | `"Góc học nhỏ mà thiếu sáng là dễ mỏi mắt, mình mới thử chiếc đèn bàn gọn này."` |
| `D02` | Scene 2 (`8–16s`) | `5.04s` (đã có) | `+0.3s` | 17 | `"Chạm nhẹ cảm ứng là đổi ba màu sáng, mình hay chọn màu trung tính cho dịu."` |
| `D03` | Scene 3 (`16–24s`) | `4.65s` (đã có) | `+0.3s` | 18 | `"Có bản cắm điện và bản pin sạc, bạn nhớ dùng củ sạc thường cho bền hơn nha."` |

> *Khi ghép trên máy:* Tắt **100% audio raw của Veo**, chèn 3 file WAV đã có sẵn trong `voice/` ở mốc `+0.3s` mỗi cảnh (không cần canh lip-sync). Nếu muốn render lại bằng VoiceStudio local (`localhost:3900`, `POST /generate` dạng `multipart/form-data`), dùng `engine="omnivoice"`, `language="Vietnamese"`, `speed="1.0"`, và verify bằng `POST /transcribe` (`language="vi"`).

## 5. Lưu ý rủi ro & tuân thủ
- **Chống lệch lip-sync 100%:** Khi render lại 3 clip mới trên Veo bằng prompt trên, tắt tùy chọn audio giọng nói hoặc cứ để mặc định nhưng khi ghép **mute 100% track gốc**.
- **Tuân thủ TikTok Shop VN:** Đã loại giá tiền, số đo cứng (`cm`, `W`, `V`) và các cụm khẳng định tuyệt đối (*chống cận thị tốt nhất*, *bảo vệ mắt*).
- **Lưu ý người mua:** Khi đăng bài nên ghi rõ trong caption/ghim bình luận: *chỉ kèm dây sạc, không kèm củ sạc; chỉ dùng củ sạc thường 5V-1A/5V-2A, không dùng sạc nhanh 20W*.
