# Thang chấm đoạn thử, 100 điểm

Chốt trước khi có bản dựng. QA kỹ thuật (`historical.qa.technical`) là máy đo, ghi riêng, không cộng vào điểm này.

Hai loại người chấm, không trộn điểm:

- **Tác nhân QA độc lập**: không viết kịch bản, không dựng cảnh, chỉ nhận MP4 và thang này. Điểm của tác nhân quyết định việc đẩy và hợp nhất mã (ngưỡng 70, theo chỉ đạo của chủ dự án).
- **Người duyệt**: xem và nghe trọn MP4. Chỉ điểm này mới cho phép ghi "Đạt" (mục tiêu 85). Chưa có thì ghi "Chờ người duyệt".

Tác nhân không nghe được như người. Mục âm thanh nó chấm bằng phổ, độ lớn, lời nhận dạng lại và mức che lời; phải ghi rõ như vậy trong phiếu.

| Mục | Điểm | Xem gì |
|---|---|---|
| Kể chuyện và nhịp | 20 | Hiểu chuyện khi chỉ xem một lần; có xung đột, cú chuyển, khoảng lặng đúng chỗ; không cảnh thừa |
| Diễn xuất | 15 | Mắt nhìn đúng người, có nhịp thở, đầu vai thân cùng diễn; cử chỉ khớp lời; không đứng như tượng |
| Nhận ra nhân vật | 10 | Bóng dáng phân biệt được ở cỡ nhỏ; giữ nguyên trang phục, tay cầm, vị trí giữa các cảnh |
| Bối cảnh, ánh sáng, máy quay | 15 | Có lớp trước sau, ánh sáng có nguồn, cận trung toàn đủ, cắt cảnh có lý do |
| Bố cục trên điện thoại | 10 | Mặt và chữ đọc được khi khung rộng 640 px; không cắt đầu, không che mặt |
| Lời và khẩu hình | 10 | Lời rõ, đúng dấu; miệng khớp; giọng phân biệt được từng người |
| Nhạc, tiếng động, khoảng lặng | 10 | Không che lời; tiếng khớp hành động; lặng có chủ ý, không phải mất tiếng |
| Nhất quán lịch sử | 10 | Đồ vật, trang phục, câu chữ hợp năm; hư cấu được ghi rõ; WW3 có nhãn giả tưởng |

Lỗi chặn, dính một là không qua dù điểm cao: vật lơ lửng hoặc xuyên người thấy rõ, mặt hoặc tay biến mất, mất tiếng lời, chữ sai chính tả trên hình, máu me, hướng dẫn dùng vũ khí, WW3 thiếu nhãn giả tưởng.

Phiếu chấm: `historical/qa/evidence/trials/<ID>.review.json`

```json
{"film": "WW1-01", "mp4_sha256": "…", "reviewer": "tác nhân QA độc lập", "reviewer_kind": "agent",
 "scores": {"ke_chuyen": 0, "dien_xuat": 0, "nhan_vat": 0, "boi_canh": 0, "dien_thoai": 0, "loi": 0, "am": 0, "lich_su": 0},
 "total": 0, "blockers": [], "findings": [{"t": 12.5, "level": "nặng|vừa|nhẹ", "what": "…"}], "method": "…"}
```

Phiếu chỉ có giá trị với đúng file có `mp4_sha256` đó. Dựng lại là phải chấm lại.
