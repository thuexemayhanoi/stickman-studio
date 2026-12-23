# Stickman Historical Cinema

Pipeline phim người que 2D lịch sử, khung ngang 1920×1080, 24 fps, chạy CPU bằng Python và FFmpeg. Tách hẳn khỏi Shorts: không sửa `pipeline/`, clip cũ hay khóa render cũ.

Không GPU, không API trả phí, không tải hình hay tiếng ngoài. Giọng đọc là TTS offline, không giả giọng người thật.

## Cài

```bash
apt-get install -y ffmpeg fluidsynth fluid-soundfont-gm
pip install -r historical/requirements.txt
```

Giọng tiếng Việt cần VieNeu-TTS v3 Turbo cài ở `~/.vieneu-tts` (xem `historical/docs/AUDIO.md`). Thoại đã đọc nằm trong cache nên dựng lại hình không cần đọc lại.

## Làm phim

```bash
python -m historical.pipeline.rehearse WW1-01        # storyboard một ảnh mỗi shot, vài giây
python -m historical.pipeline.build WW1-01 --draft   # bản nháp 960×540
python -m historical.pipeline.build WW1-01 --jobs 4  # bản đầy đủ, chạy lại chỉ dựng cảnh đã đổi
python -m historical.qa.technical WW1-01             # QA kỹ thuật trên đúng file MP4
```

Kết quả ở `out/historical/<ID>/`: MP4, SRT, `stems/` (thoại, nhạc, hiệu ứng, bản trộn), `checkpoint.json`, `benchmark.json`. Thư mục `out/` không vào git.

## Tài sản

```bash
python -m historical.qa.batch chr 01 --sheet out/chr.jpg   # kiểm một lô, ghi biên nhận và preview
python -m historical.matrix.registry_csv                   # ASSET_REGISTRY.csv, 1.320 mã
python -m historical.matrix.build_matrix                   # HISTORICAL_40_MASTER_MATRIX.xlsx
python -m historical.matrix.filmfmt                        # kiểm khuôn 40 kịch bản
python -m historical.matrix.storyboard                     # storyboard phác cho mọi phim
python -m unittest discover -s historical/tests -t .
```

| Nơi | Nội dung |
|---|---|
| `core/` | rig, vẽ, ánh sáng, dàn cảnh, sổ mã |
| `assets/` | mã `HC-<NHÓM>-<số>` theo lô 20–30 |
| `audio/` | giọng, khớp miệng, tiếng động, nhạc, trộn, phụ đề |
| `films/` | 40 kịch bản `.film.txt`, storyboard phác |
| `trials/` | phân cảnh của ba đoạn thử |
| `qa/evidence/` | biên nhận từng lô, biên nhận từng MP4 theo SHA-256 |
| `docs/` | hợp đồng mã, định dạng kịch bản, âm thanh, trạng thái |

## Giới hạn đang áp dụng

- Chỉ ba đoạn thử được render. Phim dài chờ duyệt.
- Thế chiến III là giả tưởng và phải ghi rõ trên hình.
- Đạo cụ vũ khí là đồ sân khấu cách điệu: không vận hành, không cơ cấu thật, không tái dựng một vụ tấn công có thật.
- Điểm máy và điểm người xem ghi riêng. Chưa có người duyệt thì không ghi Đạt.
