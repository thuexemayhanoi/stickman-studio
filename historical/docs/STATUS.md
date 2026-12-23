# Trạng thái và cách chạy tiếp

Cập nhật khi khép mỗi phiên. Số liệu sống nằm ở `HISTORICAL_40_MASTER_MATRIX.xlsx`, `ASSET_REGISTRY.csv` và `docs/QA_REPORT.md`; trang này chỉ ghi việc dở, quyết định và lệnh.

## Cổng duyệt đang áp dụng

1. **400 mã lõi + 3 đoạn thử** trước, rồi mới mở rộng lên 1.320 mã.
2. Ba đoạn thử chờ người duyệt. Điểm của tác nhân QA không thay điểm người duyệt.
3. Phim dài và render hàng loạt 40 phim: **khóa**, chờ chủ dự án mở.
4. Không tự đăng lên kênh nào.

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
