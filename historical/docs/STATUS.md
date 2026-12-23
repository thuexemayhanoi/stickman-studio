# Trạng thái và cách chạy tiếp

Cập nhật khi khép mỗi phiên. Số liệu sống nằm ở `HISTORICAL_40_MASTER_MATRIX.xlsx`, `ASSET_REGISTRY.csv` và `docs/QA_REPORT.md`; trang này chỉ ghi việc dở, quyết định và lệnh.

## Cổng duyệt đang áp dụng

1. 400 mã lõi + 3 đoạn thử: xong. Chủ dự án duyệt **mở rộng 903 mã** ngày 23/12/2026, luật làm việc ở `docs/EXPANSION.md`.
2. Ngưỡng hợp nhất do chủ dự án đặt: tác nhân QA độc lập chấm từ 70/100 và không còn lỗi chặn thì hợp nhất nhánh vào `main`. Điểm đó không thay điểm người duyệt; mục tiêu của người duyệt vẫn là 85/100, chưa có phiếu người thì chưa ghi Đạt.
3. Phim dài và render hàng loạt 40 phim: **khóa**, chờ chủ dự án mở.
4. Không tự đăng lên kênh nào.

## Việc còn dở của ba đoạn thử

Điểm từng vòng, mã sha256 và danh sách lỗi đầy đủ ở `docs/QA_REPORT.md`; phiếu từng vòng ở `qa/evidence/trials/rounds/`. Các việc dưới đây không chặn hợp nhất nhưng nên sửa trước khi nhắm 85 điểm.

**WW1-01**
- 58,42 s áo trên tay Thìn đổi sang hình áo khác trong một khung; 59,0–63,2 s Lành há miệng bất động lúc Thìn nói; 63,1–65,5 s mặt Thìn tối đột ngột giữa hai cỡ cảnh.
- 189,17 s bút và tấm kê của Gấm biến mất qua nhát cắt; 200,08 s lá thư nhảy vào hòm trong một khung; hàng thợ ở cảnh 1 mặc áo thắt eo trông như váy và lặp mẫu.
- Khung đầu sau nhát cắt còn dáng cũ ở 6 chỗ (18,25; 52,08; 189,17; 192,71; 202,38; 205,71 s), có vẻ cùng một nguyên nhân trong lõi: kiểm `fade` của kênh dáng tại mốc 0 của cỡ máy.
- 66,5–162 s không có nhạc liên tục: chủ ý để lặng, cần người nghe quyết.

**CQ-01**
- 205,2 s: hạt thóc hiện ra cạnh cằm Tảo trong 3 khung, trước khi thành dòng rơi. Gắn nguồn hạt vào lòng bàn tay và giữ tay với đến 205,8 s.
- 88,5–109,1 s: váy bà Lựu vỡ ở dáng ngồi. Cần thân váy riêng cho dáng ngồi và hạ hông xuống chiếu.
- 129,25 s nhảy hình trong cùng cú máy; 10,33 s và 74,29 s nhân vật lật gương trong một khung; 190,7–193,3 s ngọn thóc nằm sau vành giỏ; 74,8–77,0 s tay đặt lên râu; 41,5–51 s Hứa đứng quá yên.

**WW3-01**
- 98,6 s nhảy hai tuần không có chữ báo; 125,6 s bà Tuyến xuất hiện mà không ai gọi tên; 174–195 s việc Khôi đếm không được giải thích.
- 187,2 s ống nghe nhảy góc trong một khung; 49,3–49,7 s ống nghe che miệng lúc nói; 198,9 s câu then chốt sát mức nhạc; ba khúc quá tối cho điện thoại (149,5–152,5; 165,3–173; 202,5–211,9 s).

Sửa trong `historical/trials/cq_01.py` và `ww3_01.py`, dựng lại đúng phim đó, chạy lại QA kỹ thuật và chấm lại theo sha256 mới.

## Chạy tiếp từ máy mới

```bash
git fetch origin studio/historical-cinema-v1 && git checkout studio/historical-cinema-v1
apt-get install -y ffmpeg fluidsynth fluid-soundfont-gm
pip install -r historical/requirements.txt
# giọng: cài VieNeu-TTS v3 Turbo vào ~/.vieneu-tts, xem docs/AUDIO.md
python -m unittest discover -s historical/tests -t .
python -m historical.pipeline.build WW1-01 --jobs 4      # rồi CQ-01, WW3-01; dừng giữa chừng thì chạy lại đúng lệnh
python -m historical.qa.technical WW1-01 CQ-01 WW3-01
python -m historical.qa.reviewpack WW1-01 CQ-01 WW3-01   # gói xem cho người chấm
python -m historical.qa.report
```

MP4, stem và cache giọng nằm ở `out/`, không vào git. Máy mới phải đọc lại thoại một lần (khoảng 25 phút cho ba đoạn), hình dựng lại từ mã.

## Sau khi ba đoạn thử được duyệt

1. Ghi phiếu người duyệt vào `qa/evidence/trials/<ID>.human.json` cùng khuôn với phiếu tác nhân, đúng `mp4_sha256`. Báo cáo và Matrix tự nhận.
2. Mở rộng tài sản theo `matrix/NEED_MAP.csv`: thứ tự ưu tiên là mã được nhiều phim cần nhất. Mỗi lô 20–30 mã, chạy `python -m historical.qa.batch <nhóm> <lô>`, xem ảnh, rồi `historical/tools/commit.sh`.
3. Viết dày thoại cho từng phim trước khi render. Kịch bản hiện có đủ ba hồi, cảnh, thoại chốt, chỉ dẫn hình và tiếng, nhưng số phút là ước tính và thoại mới ở mức 2–5 câu chốt mỗi cảnh.
4. Dựng từng phim theo cảnh bằng cùng `pipeline.build`; checkpoint theo cảnh nên dừng và chạy tiếp được.

## Rủi ro cần người quyết

- **Giọng đọc**: VieNeu-TTS v3 Turbo theo Apache-2.0, giọng dựng sẵn, không nhân bản người thật. Nhà phát triển không công bố giấy đồng ý của người đọc gốc, nên trước khi phát hành thương mại cần chủ dự án chấp nhận rủi ro này hoặc thay giọng có hợp đồng.
- **Nhãn AI**: Luật Trí tuệ nhân tạo 134/2025/QH15 yêu cầu đánh dấu âm thanh do AI tạo khi phát hành. MP4 có nhãn trong metadata; phần mô tả hoặc chữ trên hình phải thêm lúc đăng.
- **Sử liệu**: nguồn phần lớn đọc qua trích đoạn. Các điểm còn ngờ ghi ở `docs/RESEARCH_NOTES.md`, cần người am hiểu soát trước khi công bố.
- **Phục trang**: cột `basis` của nhân vật viết theo hiểu biết chung, chưa dẫn nguồn từng món.
