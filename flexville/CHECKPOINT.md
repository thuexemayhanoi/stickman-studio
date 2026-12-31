# ZIPPY FLEXVILLE — CHECKPOINT (phiên tài sản, 2026-12-31)

## Phạm vi khóa phiên này (Tu 04:44 + 04:47)
CHỈ 2.500 tài sản. Không render tập, không pilot clip, không upload/hẹn giờ.
Sau khi tài sản xong: dừng chờ lệnh làm clip.

## Kết quả tài sản
- File thật: 2.500/2.500 ID, 18 nhóm, 0 trùng SHA256, 0 file rỗng.
- QA máy: 2.500/2.500 MACHINE_OK (auto ≥7/10, reopen từng file: PNG verify+độ biến thiên,
  WAV duration+RMS, JSON parse). Human: trống toàn bộ = WAITING_REVIEW, chưa PASS cuối.
- Phân loại: visual độc lập 1.390 / visual-preset 750 (Motion/Cameras/Lighting/Expressions/Wearables)
  / audio-synth nguyên bản 350 (SFX 250 + MUS 60 + STG 40) / voice-preset 10.
- Tái dùng legacy Odd Gym: 0 (chưa kiểm file repo; audit: CANDIDATE 46 / CHECK 177 / NO_REUSE 27,
  xem legacy-mapping.csv — không trừ thẳng 250).
- HOLD: 0. Thiếu file: 0. Gaps kịch bản: 119 dòng (gaps.csv) — xử lý khi làm clip.
- Dung lượng local: ~165 MB (PNG 540x540 + WAV 48kHz). Binary không push qua connector
  (snapshot chỉ UTF-8 ≤16MiB); manifest.csv chứa path+SHA256+QA từng ID để đối chiếu.
- Excel: Zippy-Assets-2500.xlsx đã cập nhật Status/Source/File/Auto/Evidence/SHA256,
  Human trống, QA gate=WAITING_REVIEW, công thức Totals giữ nguyên (local, binary không push được;
  bản CSV đồng bộ là assets/manifest.csv).

## Nhân vật / phim trường
- 140 CH: 11 gốc + 6 nữ trưởng thành mới Luna/Ruby/Mia/Bella/Nova/Zara (palette/tính cách riêng)
  + 123 mở rộng. Model sheet: qa/cast17-model-sheet.png (local).
- Zippy khóa theo references/02-mirror.png; Mirror Zip lực lưỡng; tạ hồng, vết nứt ZG48-50
  đã ghi trong engine render (dùng khi làm clip).
- 8 set chính + SET 150 biến thể địa điểm/ánh sáng.

## Engine (chỉ mức tài sản dùng lại)
flexville/engine/: draw.py (rig/biểu cảm/set/props), cast.py (17 vai + generic),
audio.py (SFX/nhạc/sting synth nguyên bản), assets_gen.py (sinh + QA 2.500 ID, resume được),
update_excel.py, render_episode.py (chưa chạy render tập trong phiên này).
TTS: Piper cục bộ en_US-bryce-medium (public domain), dự phòng en_US-joe-medium (CC0);
chi tiết work/tts/README.md (local). Human nghe duyệt: WAITING_REVIEW.

## Repo / nhánh
- thuexemayhanoi/stickman-studio, nhánh production/zippy-flexville-50 (head trước push: 5ebf94f,
  inputs/ do Tu đẩy). Chỉ thêm flexville/engine, flexville/assets/manifest.csv, flexville/CHECKPOINT.md,
  flexville/gaps.csv, flexville/legacy-mapping.csv, flexville/audit-report.md.
  Không ghi đè Odd Gym/inputs, không force push, không merge main, không dispatch Actions.
- Đường đăng tương lai (chưa dùng): YouTube API qua GitHub secrets (giữ YT_CLIENT_JSON,
  YT_CODE xóa được) hoặc trình duyệt đã xác minh @OddstickGym. Lịch khi có lệnh clip:
  ZG01 đạt QA máy ≥7 -> publish 20:00 America/New_York hôm sau, 1/ngày x 50 ngày, SEO+CTA đầy đủ.
  Repo hiện không có workflow/script YouTube API (chỉ .github/workflows/pilot.yml, search youtube=0).

## Resume
cd ~/workspace/zippy-flexville && python3 flexville/engine/assets_gen.py  # bỏ qua file đã đạt, QA lại theo SHA
python3 flexville/engine/update_excel.py
