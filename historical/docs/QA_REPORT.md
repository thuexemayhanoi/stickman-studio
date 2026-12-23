# QA ba đoạn thử

Sinh tự động bằng `python -m historical.qa.report` từ `qa/evidence/trials/`. Mỗi bảng chỉ nói về đúng file MP4 có SHA-256 ghi dưới đây.

## Tình trạng

| Đoạn | SHA-256 | Dài | QA kỹ thuật (máy đo) | Tác nhân QA độc lập | Người duyệt |
| --- | --- | --- | --- | --- | --- |
| WW1-01 | `7724eca413d93793…` | 183,7 giây | 15/15 | chưa chấm | **CHỜ NGƯỜI DUYỆT** |
| CQ-01 | chưa dựng | – | – | chưa chấm | **CHỜ NGƯỜI DUYỆT** |
| WW3-01 | chưa dựng | – | – | chưa chấm | **CHỜ NGƯỜI DUYỆT** |

Điểm của tác nhân là máy chấm: xem khung hình và số đo âm thanh, không nghe được như người. Điểm này chỉ quyết định việc đẩy và hợp nhất mã. Chưa có người duyệt thì chưa đoạn nào được ghi "Đạt".

## Benchmark thật trên máy này

| Đoạn | Máy | Tiến trình | Khung | Thời gian dựng | So với thời lượng phim | ms/khung/tiến trình | RAM đỉnh | MP4 | Tải máy trước khi chạy |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| WW1-01 | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo |
| CQ-01 | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo |
| WW3-01 | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo | chưa đo |

Số đo dựng đủ từ đầu, không dùng lại khúc cũ. Không suy từ benchmark Shorts.

## QA kỹ thuật từng đoạn

### WW1-01

- h264 1920x1080 24/1 yuv420p bt709, aac 48000 2ch, 4408 khung, 5,28 Mbps, 121,2 MB
- Độ lớn -15,0 LUFS, đỉnh thật -1,6 dBTP; lời cao hơn nhạc tối thiểu {'median': 14.0, 'min': 14.0, 'phrases': 11} dB
- Khẩu hình: 27/27 câu khớp trong ±2 khung; 48 phụ đề
- Máy nghe lại lời: CER trung bình 7,7% trên 36 câu
- Mọi mục đều đạt
- Câu cần tai người nghe lại: S3.04.0 “Áo đâu?” (máy nghe: “ẢO ĐÔU”)
