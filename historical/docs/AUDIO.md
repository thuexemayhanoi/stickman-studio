# Âm thanh

Tất cả chạy offline bằng CPU. Chưa có người nghe duyệt mã nào; mọi con số ở đây là đo bằng máy.

## Vai và giọng

| Mã | Vai | Phim | Tính cách | Giọng gốc VieNeu v3 | Không gian mặc định |
|---|---|---|---|---|---|
| HC-VOX-001 | Người kể nam trầm | mọi phim | Chậm, trầm, gần micro, không lên gân | Thiện Minh | narrator |
| HC-VOX-002 | Lành | WW1 | Nam 22, giọng Bắc, ấm, dè dặt, hay dừng trước chữ khó nói | Quốc Tuấn | hut |
| HC-VOX-003 | Tư Kèn | WW1 | Nam già, giọng Bắc, tỉnh bơ, hài khô, từng thổi kèn đám ma ở quê | Thiền Tâm Đức | hut |
| HC-VOX-004 | Jeanne | WW1 | Nữ Pháp 22, nói tiếng Việt lơ lớ vừa phải, thanh hỏi ngã nhẹ đi | Đoan Trang | office |
| HC-VOX-005 | Mặc | Chiến Quốc | Nam 22, thư lại, đọc gọn, nhấn rõ từng chữ, hơi khô | Hải Đăng | store |
| HC-VOX-006 | Bà Lựu | Chiến Quốc | Nữ ngoài 60, chậm, ấm, giọng run nhẹ cuối câu | Kim Thanh | store |
| HC-VOX-007 | Bé Tảo | Chiến Quốc | Bé gái chừng 8 tuổi, trong, tò mò, nói nhanh lúc hỏi | Trúc Ly | store |
| HC-VOX-008 | Quan kho Hứa | Chiến Quốc | Nam trung niên, bụng to tiếng nặng, bằng phẳng khi giấu chuyện | Xuân Vĩnh | store |
| HC-VOX-009 | An | WW3 giả tưởng | Nữ 24, trực tổng đài, tỉnh táo, mệt nhưng rõ lời | Quỳnh Anh | station |
| HC-VOX-010 | Ông Bách | WW3 giả tưởng | Nam ngoài 70, giọng Nam, rất chậm, trầm, nói ít | Đức Trí | station |
| HC-VOX-011 | Bé Nhím | WW3 giả tưởng | Bé gái 7 tuổi, thẳng thừng, hơi ngái ngủ | Mai Anh | station |
| HC-VOX-012 | Khôi | WW3 giả tưởng | Nam 30, đầu dây bên kia, cố giữ giọng bình thường | Thanh Bình | phone |
| HC-VOX-013 | Người kiểm duyệt | WW1 | Nam 45, đọc thư người khác quen giọng, lạnh nhưng không ác | Minh Đức | office |
| HC-VOX-014 | Phát thanh viên | WW3 giả tưởng | Nữ, giọng Nam, đọc thông báo đều và sạch qua loa hoặc radio | Thùy Dung | radio |
| HC-VOX-015 | Cả Thìn | WW1 | Nam 27, vang, vui, nói nhanh, hay cướp lời | Adam bựa | hut |
| HC-VOX-016 | Bà cụ mẹ Thìn | WW1 | Nữ ngoài 60, nhẹ, như đang mỉm cười khi nói | Ngọc Linh | narrator |
| HC-VOX-017 | Cô Gấm | WW1 | Nữ 21, rõ, bình tĩnh, không giục ai | Mỹ Duyên | room |
| HC-VOX-018 | Khuyển | Chiến Quốc | Nam 35, to, khàn, nóng, nói như quát dù không giận | Thái Sơn | store |
| HC-VOX-019 | Cô Tuyến | WW3 giả tưởng | Nữ 45, trưởng ga, dứt khoát, câu ngắn | Thục Đoan | station |
| HC-VOX-020 | Lính Đỗ | Chiến Quốc | Nam 19, thật thà, nói hơi vấp, ít khi nhìn thẳng | Minh Triết | store |
| HC-VOX-021 | Đám đông nam | Chiến Quốc | Một người đàn ông bất kỳ trong hàng, đứng xa, không nổi hơn vai chính | Quang Sơn | yard |
| HC-VOX-022 | Đám đông nữ | Chiến Quốc | Một người đàn bà bất kỳ trong hàng, đứng xa, không nổi hơn vai chính | Ngọc Trân | yard |

Giọng gốc là giọng mẫu đi kèm model VieNeu-TTS v3 Turbo (Apache-2.0). Không nhân bản giọng ai, không dùng
giọng v2 (CC BY-NC). Giọng mẫu "Phạm Tuyên" bị bỏ vì trùng tên người có thật. Khi phát hành phải ghi rõ lời thoại do AI đọc.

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
Danh mục tiếng động và nhạc: `historical/audio/CATALOG.md`.

Bộ đệm ở `out/hc_cache` (đổi bằng `HC_CACHE`). `asr=False` nhanh gấp đôi nhưng mất CER và mốc căn chữ.
Wav là tiếng khô. Không gian do bản trộn áp, nên khẩu hình căn trên wav khô.

## Khẩu hình

`v`: X nghỉ · M môi khép · F răng chạm môi · L đầu lưỡi · K hở hẹp · A E O U nguyên âm. `open` 0..1.
"ông, học, không" khép môi ở cuối vần như cách đọc thật (âm cuối môi–ngạc mềm).

## Tiếng động

```python
from historical.audio import sfx
x = sfx.render('HC-SFX-007', 48000, seed=3)             # mono hoặc hai kênh, đỉnh <= 0,9
b = sfx.render('HC-SFX-002', 48000, seed=1, dur=25.)    # nền lặp dài đúng 25 giây, nối không nghe mối
```

Lõi là 001 đến 054, mở rộng là 055 đến 063. Bộ dựng tiếng ở `foley.py`; đổi `seed` thì ra lượt khác của cùng một tiếng.
Tiếng xa của biến cố chỉ là khối trầm và rung cửa, không mô phỏng vũ khí nào.

## Nhạc

```python
from historical.audio import music
x = music.render('HC-MUS-001', 48000, dur=42.)          # (n, 2) float32
```

Nốt nằm trong `historical/assets/mus/batch_01.py`, tự viết, không trích bản có sẵn. Có `dur` thì bộ dựng chọn số câu và
co giãn nhịp để câu kết rơi đúng cuối cue; ngắn quá thì chơi từ đầu rồi tắt dần. Lời thoại đè lên thì chọn bản có nhãn
"nền thoại". Đàn cầm, đàn một dây, đàn gỗ, kèn, tiêu, trống, chuông, khánh và hai lớp nền là nhạc cụ tổng hợp trong
`music.py`, dựng theo lối cách điệu chứ không phục dựng nhạc cổ. Dương cầm, dây, kèn gỗ, ghi-ta, phím chuông lấy từ
FluidR3_GM (MIT) và nắn lại hơi, luyến, lực.

## Bản trộn và phụ đề

```python
from historical.audio import mix, srt
r = mix.build('out/historical/WW1-01/cues.json', 'out/historical/WW1-01/stems')
r['mix'], r['dialogue'], r['music'], r['effects']       # đường dẫn wav
r['ok'], r['warnings']                                  # số đo cũng ghi ở stems/report.json
srt.write('out/historical/WW1-01/cues.json', 'out/ww1.srt')   # [] là đạt
```

| Mốc | Giá trị |
|---|---|
| Cả bản | −15 LUFS ±0,7, đỉnh thật ≤ −1,5 dBTP |
| Lời | −20 LUFS trước khi nâng cả bản, không vượt −13 LUFS |
| Lời cao hơn nhạc | 14 dB theo cụm thoại, tối thiểu 12 |
| Khoảng lặng `quiet` | nhạc tắt hẳn, nền lùi 12 dB, tiếng rời giữ nguyên |
| Ba stem | cộng lại rồi qua bộ chặn đỉnh thì trùng bản trộn dưới −60 dB |
| Phụ đề | tối đa 2 dòng, dưới 42 ký tự mỗi dòng, quanh 20 ký tự mỗi giây, không ghi tên người nói |

Cảnh ít lời có thể không lên nổi −15 LUFS vì lời bị giữ ở −13. Khi đó `ok` là false và `warnings` nói rõ;
cách sửa là nâng `gain` của nhạc hoặc tiếng nền, không phải ép lời.

## Kiểm lại

```sh
python -m historical.audio.qa sfx 1        # hoặc mus, vox; số là batch
python -m unittest historical.tests.test_audio
```

Biên nhận ở `historical/qa/evidence/{SFX,MUS,VOX}-batch_NN.json`. Đó là số đo máy: đỉnh, độ to, mép, khoảng cách tới mã
gần nhất. Nghe hay không thì phải có người nghe.
