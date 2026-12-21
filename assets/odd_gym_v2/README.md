# Odd Gym v2

113 asset procedural gốc, dùng license `LicenseRef-StudioOriginal`. Catalog v2 chỉ trả ID mới. Ghép `assets.odd_gym_250.catalog() + assets.odd_gym_v2.catalog()` khi cần tra cả hai bộ.

Từ thư mục repo, chạy `python -m assets.odd_gym_v2.qa --write-catalog` để tạo hồ sơ QA/catalog và preview CPU. `out/odd-gym-assets-v2/contact-sheet.png` gồm 113 ô, dùng waveform cho SFX. Các file rời gồm bốn lớp PNG mỗi nền, các sample chuyển động/VFX và WAV mono PCM 16-bit ở 48 kHz.

- `render(asset,t,size)` nhận phase 0–1 và trả ảnh Pillow. `layers(asset,size)` trả bốn ảnh RGBA cùng canvas dọc theo thứ tự `back`, `mid`, `floor`, `foreground`. Hệ số parallax đi kèm catalog.
- `pose(asset,t)` trả 11 kênh trùng thứ tự v1. Ghép root travel theo `motion.stride_distance(asset, t)` cho walk/run/chase để chân tiếp đất giữ nguyên tọa độ trên sàn. `t` cho root travel chạy xuyên các vòng, còn pose lặp ở mỗi vòng. `motion.foot_contact(asset,t)` trả cờ tiếp đất trái/phải. `motion.view_at(asset,t)` chỉ góc của pose quay người.
- `character(asset,channels,size,view=...,expression=...)` dùng cùng điểm neo cho front/side/back. Bộ asset mặt có tám biểu cảm mặt trước và hai góc neutral cho mỗi rig.
- `write_wav(asset,path)` tạo cue transient + body/tail hoặc loop PCM ổn định tại đường nối. Loop beds kết hợp các oscillator có số chu kỳ nguyên trong một buffer. Loop nhịp đặt cửa sổ transient/tail theo pha tròn.
- Chấm mắt/tai người giữ `UNSCORED`. Báo cáo SHA dùng để so sánh trong cùng phiên bản Python/Pillow/zlib. Tham khảo [ENGINE_GAPS.md](ENGINE_GAPS.md) trước khi tích hợp vào trình dựng.
