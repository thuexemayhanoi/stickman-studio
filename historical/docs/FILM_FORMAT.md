# Khuôn kịch bản `.film.txt`

Mỗi phim một file `historical/films/<ID>.film.txt`. Kiểm: `python -m historical.matrix.filmfmt <ID>`.

```
# WW1-01 | Tên phim tiếng Việt
@logline: một câu
@period: 1916–1918
@place: ...
@premise: tiền đề
@conflict: xung đột
@twist: cú chuyển
@theme: chủ đề
@fiction: phần nào có thật, phần nào hư cấu
@char: Lành | vai trò | dáng, tuổi, nét nhận ra từ xa | gợi ý giọng
@source: S1 | tên tài liệu | nhà xuất bản/tổ chức | https://... | nguồn này chống đỡ cho điều gì
@fact: dữ kiện lịch sử đã đối chiếu | S1
@need: BG | tên tài sản cụ thể phim này cần
## HỒI 1 | tên hồi | tóm tắt hồi
### 1 | Tên cảnh | nơi chốn | thời điểm | 85s | chuyển sang cảnh sau (cắt, tan, mực loang...)
Ý: điều thay đổi trong cảnh
Hình: chỉ dẫn hình
Âm: chỉ dẫn âm, khoảng lặng
Shot: WS ...; MCU ...; ECU ...
Lành: lời thoại
KỂ: lời người kể
```

TTS chỉ đọc phần sau dấu hai chấm. Không viết tên MC, tên người kể hay tên giọng TTS vào lời đọc, không có câu tự giới thiệu.
Người nói phải khai báo bằng `@char`, hoặc là `KỂ`, `ĐÁM ĐÔNG`, `KHÔNG THOẠI`.
Dòng `//` là ghi chú. Dấu `|` chỉ dùng để ngăn trường.
