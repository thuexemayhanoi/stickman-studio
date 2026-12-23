# QA ba đoạn thử

Sinh tự động bằng `python -m historical.qa.report` từ `qa/evidence/trials/`. Mỗi bảng chỉ nói về đúng file MP4 có SHA-256 ghi dưới đây.

## Tình trạng

| Đoạn | SHA-256 | Dài | QA kỹ thuật (máy đo) | Tác nhân QA độc lập | Người duyệt |
| --- | --- | --- | --- | --- | --- |
| WW1-01 | `6540fae7516736e0…` | 183,7 giây | 16/16 | chưa chấm | **CHỜ NGƯỜI DUYỆT** |
| CQ-01 | `60508c723db4d418…` | 194,2 giây | 16/16 | chưa chấm | **CHỜ NGƯỜI DUYỆT** |
| WW3-01 | `90b877ab4c612ea9…` | 190,8 giây | 16/16 | chưa chấm | **CHỜ NGƯỜI DUYỆT** |

Điểm của tác nhân là máy chấm: xem khung hình và số đo âm thanh, không nghe được như người. Điểm này chỉ quyết định việc đẩy và hợp nhất mã. Chưa có người duyệt thì chưa đoạn nào được ghi "Đạt".

## Benchmark thật trên máy này

| Đoạn | Máy | Tiến trình | Khung | Thời gian dựng | So với thời lượng phim | ms/khung/tiến trình | RAM đỉnh | MP4 | Tải máy trước khi chạy |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| WW1-01 | 4 vCPU 2.30GHz, 15,7 GB, không GPU | 4 | 4408 | 8,2 phút | 2,7 lần | 415 | 2,60 GB | 120,5 MB | 5,8 |
| CQ-01 | 4 vCPU 2.30GHz, 15,7 GB, không GPU | 4 | 4660 | 9,4 phút | 2,9 lần | 460 | 2,57 GB | 137,1 MB | 5,9 |
| WW3-01 | 4 vCPU 2.30GHz, 15,7 GB, không GPU | 4 | 4579 | 10,0 phút | 3,1 lần | 492 | 2,55 GB | 139,4 MB | 5,9 |

Số đo dựng đủ từ đầu, không dùng lại khúc cũ. Không suy từ benchmark Shorts. Lời thoại lấy từ kho đệm nên thời gian đọc giọng không nằm trong số này. Tải máy là trung bình một phút ngay trước khi chạy, còn dư từ việc vừa xong; trong lúc dựng không chạy việc nặng nào khác.

## QA kỹ thuật từng đoạn

### WW1-01

- h264 1920x1080 24/1 yuv420p bt709, aac 48000 2ch, 4408 khung, 5,25 Mbps, 120,5 MB
- Độ lớn -15,0 LUFS, đỉnh thật -1,7 dBTP; lời cao hơn nhạc ít nhất 14,0 dB (đo trên 11 đoạn có nhạc nền)
- Khẩu hình: 27/27 câu khớp trong ±2 khung; 48 phụ đề
- Máy nghe lại lời: CER trung bình 7,7% trên 36 câu
- Mọi mục đều đạt
- Câu cần tai người nghe lại: S3.04.0 “Áo đâu?” (máy nghe: “ẢO ĐÔU”)

### CQ-01

- h264 1920x1080 24/1 yuv420p bt709, aac 48000 2ch, 4660 khung, 5,65 Mbps, 137,1 MB
- Độ lớn -15,0 LUFS, đỉnh thật -1,4 dBTP; lời cao hơn nhạc ít nhất 14,0 dB (đo trên 9 đoạn có nhạc nền)
- Khẩu hình: 34/34 câu khớp trong ±2 khung; 48 phụ đề
- Máy nghe lại lời: CER trung bình 9,7% trên 38 câu
- Mọi mục đều đạt
- Câu cần tai người nghe lại: S1.01.0 “Sao hôm nay mở muộn? Hết rồi phải không?” (máy nghe: “Sáu hôm nay mựa muôn, hề trôi phải không?”); S6.00.1 “Còn số thật?” (máy nghe: “Con sổ thật”)

### WW3-01

- h264 1920x1080 24/1 yuv420p bt709, aac 48000 2ch, 4579 khung, 5,85 Mbps, 139,4 MB
- Độ lớn -15,1 LUFS, đỉnh thật -1,6 dBTP; lời cao hơn nhạc ít nhất 14,0 dB (đo trên 8 đoạn có nhạc nền)
- Khẩu hình: 29/29 câu khớp trong ±2 khung; 53 phụ đề
- Máy nghe lại lời: CER trung bình 8,0% trên 43 câu
- Mọi mục đều đạt
- Câu cần tai người nghe lại: S12.01.0 “A lô? Cô An à?” (máy nghe: “À lô! Cô Anna.”)
