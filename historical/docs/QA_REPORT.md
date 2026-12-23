# QA ba đoạn thử

Sinh tự động bằng `python -m historical.qa.report` từ `qa/evidence/trials/`. Mỗi bảng chỉ nói về đúng file MP4 có SHA-256 ghi dưới đây.

## Tình trạng

| Đoạn | SHA-256 | Dài | QA kỹ thuật (máy đo) | Tác nhân QA độc lập | Người duyệt |
| --- | --- | --- | --- | --- | --- |
| WW1-01 | `78cadf125a7bda63…` | 213,1 giây | 16/16 | chưa chấm | **CHỜ NGƯỜI DUYỆT** |
| CQ-01 | `5dff995a3fe26442…` | 211,7 giây | 16/16 | chưa chấm | **CHỜ NGƯỜI DUYỆT** |
| WW3-01 | `7d48a5d5141691c0…` | 207,4 giây | 16/16 | chưa chấm | **CHỜ NGƯỜI DUYỆT** |

Điểm của tác nhân là máy chấm: xem khung hình và số đo âm thanh, không nghe được như người. Điểm này chỉ quyết định việc đẩy và hợp nhất mã. Chưa có người duyệt thì chưa đoạn nào được ghi "Đạt".

## Benchmark thật trên máy này

| Đoạn | Máy | Tiến trình | Khung | Thời gian dựng | So với thời lượng phim | ms/khung/tiến trình | RAM đỉnh | MP4 | Tải máy trước khi chạy |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| WW1-01 | 4 vCPU 2.30GHz, 15,7 GB, không GPU | 4 | 5115 | 9,4 phút | 2,6 lần | 410 | 2,63 GB | 141,1 MB | 5,6 |
| CQ-01 | 4 vCPU 2.30GHz, 15,7 GB, không GPU | 4 | 5080 | 11,6 phút | 3,3 lần | 526 | 2,58 GB | 143,0 MB | 5,5 |
| WW3-01 | 4 vCPU 2.30GHz, 15,7 GB, không GPU | 4 | 4978 | 13,3 phút | 3,8 lần | 610 | 2,50 GB | 142,8 MB | 4,9 |

Số đo dựng đủ từ đầu, không dùng lại khúc cũ. Không suy từ benchmark Shorts. Lời thoại lấy từ kho đệm nên thời gian đọc giọng không nằm trong số này. Tải máy là trung bình một phút ngay trước khi chạy, còn dư từ việc vừa xong; trong lúc dựng không chạy việc nặng nào khác.

## QA kỹ thuật từng đoạn

### WW1-01

- h264 1920x1080 24/1 yuv420p bt709, aac 48000 2ch, 5115 khung, 5,30 Mbps, 141,1 MB
- Độ lớn -15,1 LUFS, đỉnh thật -1,5 dBTP; lời cao hơn nhạc ít nhất 14,0 dB (đo trên 16 đoạn có nhạc nền)
- Khẩu hình: 29/29 câu khớp trong ±2 khung; 48 phụ đề
- Máy nghe lại lời: CER trung bình 3,9% trên 39 câu
- Mọi mục đều đạt

### CQ-01

- h264 1920x1080 24/1 yuv420p bt709, aac 48000 2ch, 5080 khung, 5,40 Mbps, 143,0 MB
- Độ lớn -15,1 LUFS, đỉnh thật -1,3 dBTP; lời cao hơn nhạc ít nhất 14,0 dB (đo trên 10 đoạn có nhạc nền)
- Khẩu hình: 36/36 câu khớp trong ±2 khung; 49 phụ đề
- Máy nghe lại lời: CER trung bình 8,6% trên 38 câu
- Mọi mục đều đạt
- Câu cần tai người nghe lại: S1.01.0 “Sao hôm nay mở muộn? Hết rồi phải không?” (máy nghe: “Sáu hôm nay mựa muôn, hề trôi phải không?”)

### WW3-01

- h264 1920x1080 24/1 yuv420p bt709, aac 48000 2ch, 4978 khung, 5,51 Mbps, 142,8 MB
- Độ lớn -15,1 LUFS, đỉnh thật -1,5 dBTP; lời cao hơn nhạc ít nhất 13,9 dB (đo trên 9 đoạn có nhạc nền)
- Khẩu hình: 32/32 câu khớp trong ±2 khung; 53 phụ đề
- Máy nghe lại lời: CER trung bình 6,7% trên 44 câu
- Mọi mục đều đạt
- Câu cần tai người nghe lại: S12.03.0 “A lô? Cô An à?” (máy nghe: “À lô! Cô Anna.”); S13.01.0 “Anh giữ hai đêm liền rồi mà.” (máy nghe: “Anh giữ hai đêm liền xuống mà.”)
