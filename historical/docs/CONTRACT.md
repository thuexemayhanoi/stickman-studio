# Hợp đồng kỹ thuật giữa các nhóm tài sản

## Chung
- Mỗi mã nằm trong `historical/assets/<nhóm chữ thường>/batch_NN.py`, 20–30 mã một file, một commit một lô.
- Mã `HC-<LOẠI>-<3 số>` cố định. Không đổi nghĩa mã cũ, không dùng lại số.
- Một mã mới phải khác về hình dáng, tỉ lệ, cấu trúc hoặc âm sắc. Đổi màu, đổi tên, lật hình, đổi tham số nhỏ là biến thể của mã cũ, không tính.
- `basis` ghi căn cứ thật (loại hiện vật, vùng, thời gian) hoặc "hư cấu".
- Chỉ mã tự viết. Ngoại lệ đã duyệt giấy phép: FluidR3_GM (MIT) cho nhạc, VieNeu-TTS v3 Turbo (Apache-2.0) cho giọng, EB Garamond (OFL) cho chữ.
- Không máu me, không cơ cấu vũ khí, không hướng dẫn dùng, không biểu tượng thù ghét, không cờ hiệu thật.

## Âm thanh
- SFX: `fn(rng, sr) -> np.ndarray` float32, mono (n,) hoặc stereo (n, 2), đỉnh ≤ 0.9. `loop=True` trong decorator nếu là âm nền lặp liền mạch.
- MUS: `fn() -> dict` mô tả bản nhạc; `historical.audio.music.render(id, sr) -> stereo`.
- VOX: `fn() -> dict(voice=..., speed=..., pitch=..., eq=..., space=..., desc=...)`.
- Cue sheet JSON cho bản trộn:
  `{"fps":24,"duration":s,"dialogue":[{"key","t","wav","speaker","text","gain","pan","space"}],
    "music":[{"id","t0","t1","gain","fade_in","fade_out"}],
    "sfx":[{"id","t","gain","pan","dur"}], "quiet":[[t0,t1]]}`

## Hình
Xem docstring của `historical/core/draw.py` (bút vẽ), `rig.py` (xương, kênh tư thế), `stage.py` (cảnh, lớp, camera).

## Mở rộng
Luật chia việc, chuẩn nhận mã và cách khép lô: `docs/EXPANSION.md`.
