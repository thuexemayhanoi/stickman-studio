# Âm thanh

Tất cả chạy offline bằng CPU. Chưa có người nghe duyệt mã nào; mọi con số ở đây là đo bằng máy.

## Vai và giọng

| Mã | Vai | Phim | Giọng gốc VieNeu v3 | Không gian mặc định |
|---|---|---|---|---|
| HC-VOX-001 | Người kể nam trầm | mọi phim | Thiện Minh | narrator |
| HC-VOX-002 | Lành | WW1 | Quốc Tuấn | hut |
| HC-VOX-003 | Tư Kèn | WW1 | Đức Trí | hut |
| HC-VOX-004 | Jeanne | WW1 | Đoan Trang | office |
| HC-VOX-005 | Mặc | Chiến Quốc | Hải Đăng | store |
| HC-VOX-006 | Bà Lựu | Chiến Quốc | Ngọc Linh | store |
| HC-VOX-007 | Bé Tảo | Chiến Quốc | Trúc Ly | store |
| HC-VOX-008 | Quan kho Hứa | Chiến Quốc | Xuân Vĩnh | store |
| HC-VOX-009 | An | WW3 giả tưởng | Quỳnh Anh | station |
| HC-VOX-010 | Ông Bách | WW3 giả tưởng | Thiền Tâm Đức | station |
| HC-VOX-011 | Bé Nhím | WW3 giả tưởng | Mai Anh | station |
| HC-VOX-012 | Khôi | WW3 giả tưởng | Thanh Bình | phone |
| HC-VOX-013 | Người kiểm duyệt | WW1 | Minh Đức | office |
| HC-VOX-014 | Phát thanh viên | WW3 giả tưởng | Thùy Dung | radio |

Giọng gốc là giọng mẫu đi kèm model VieNeu-TTS v3 Turbo (Apache-2.0). Không nhân bản giọng ai, không dùng
giọng v2 (CC BY-NC). Khi phát hành phải ghi rõ lời thoại do AI đọc.

## Đọc thoại

```python
from historical.audio import tts, lipsync
r = tts.synth([{'key': 's01_l1', 'speaker': 'Lành', 'vox': 'HC-VOX-002',
                'text': 'Tôi viết là tôi khỏe.', 'tone': 'khẽ'}], 'out/film/voice')
r['s01_l1']   # wav, dur, vox, voice, space, sha, lufs, cer, heard, seed, issues
m = lipsync.track(r['s01_l1']['wav'], 'Tôi viết là tôi khỏe.', fps=24)
m['frames'][0]        # {'v': 'X', 'open': 0.0}
lipsync.score(m, r['s01_l1']['wav'])
```

`tone`: khẽ, thì thầm, buồn, gấp, gọi to, cười, thở dài, hắng giọng (hoặc soft, whisper, sad, urgent, loud,
laugh, sigh, cough). `say`: lời đọc thay thế khi chữ trên phụ đề khó đọc. `take`: số khác để lấy một lượt đọc khác.
Trong câu có thể chèn `[cười]`, `[thở dài]`, `[hắng giọng]`.
Bộ đệm ở `out/hc_cache` (đổi bằng `HC_CACHE`). `asr=False` nhanh gấp đôi nhưng mất CER và mốc căn chữ.
Wav là tiếng khô. Không gian do bản trộn áp, nên khẩu hình căn trên wav khô.

## Khẩu hình

`v`: X nghỉ · M môi khép · F răng chạm môi · L đầu lưỡi · K hở hẹp · A E O U nguyên âm. `open` 0..1.
"ông, học, không" khép môi ở cuối vần như cách đọc thật (âm cuối môi–ngạc mềm).
