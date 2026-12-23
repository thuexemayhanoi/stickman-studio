# Trạng thái và cách chạy tiếp

Cập nhật khi khép mỗi phiên. Số liệu sống nằm ở `HISTORICAL_40_MASTER_MATRIX.xlsx`, `ASSET_REGISTRY.csv` và `docs/QA_REPORT.md`; trang này chỉ ghi việc dở, quyết định và lệnh.

## Cổng duyệt đang áp dụng

1. 400 mã lõi + 3 đoạn thử: xong. Chủ dự án duyệt **mở rộng 903 mã** ngày 23/12/2026; đã làm xong trừ 16 giọng, luật làm việc ở `docs/EXPANSION.md`.
2. Ngưỡng hợp nhất do chủ dự án đặt: tác nhân QA độc lập chấm từ 70/100 và không còn lỗi chặn thì hợp nhất nhánh vào `main`. Điểm đó không thay điểm người duyệt; mục tiêu của người duyệt vẫn là 85/100, chưa có phiếu người thì chưa ghi Đạt.
3. Phim dài và render hàng loạt 40 phim: **khóa**, chờ chủ dự án mở.
4. Không tự đăng lên kênh nào.

## Kho tài sản sau đợt mở rộng

- 1.304 / 1.320 mã đã có trong renderer và qua kiểm máy: CHR 160, MOT 240, BG 120, PRP 160, CAM 60, VFX 120, SFX 180, MUS 80, TPL 40, WPN 120 đều đủ; VOX 24/40. 400 mã lõi đủ 400.
- Mã để trống, không độn: HC-VOX-025 đến 040. 13 giọng đề nghị (025–037) nằm ở `docs/de_nghi/vox_025_037.txt`, chờ chủ dự án nghe và quyết; 038–040 chưa tìm được giọng đủ khác.
- Cả 780 mã hình mở rộng đã qua tác nhân độc lập chấm; mã yếu được sửa rồi chấm lại lượt 2, 3. Bảng điểm và danh sách mã dưới 75 ở `docs/QA_REPORT.md`, phiếu ở `qa/evidence/cham_doc_lap/`.
- Mã cần đạo cụ, lệnh kèm hoặc chỉ hợp một cỡ khung: `docs/DUNG_MA.md`. Đọc trang này trước khi viết shot.
- 400 mã lõi chỉ qua kiểm máy và ba đoạn thử, chưa được chấm từng mã.
- **Chưa ai nghe** SFX, MUS, VOX: mới có số đo (độ to, đỉnh, độ dài, dò trùng). Nên nghe trước tiên: SFX 117, 131, 139, 153, 154, 156, 158–160, 175; MUS 024, 036, 038, 041, 043, 044, 047, 049, 050, 058, 069, 074.
- 20 mã WPN chưa phim nào trong 40 phim gọi tới; giữ vì đúng yêu cầu 24 mẫu mỗi gói.

### Giới hạn của lõi đã biết
- `tube()` xoắn khi chỉ có 2–3 điểm; `shot(look=...)` chưa có tác dụng; `move` không lùi được; vật cầm không nhận `scale`.
- `crowd` không có mốc vào và ra nên đám đông không dừng giữa chừng; `dim` không ăn khi chỉ có một hàng người.
- Cache tiếng và nhạc không tính `foley2.py` vào dấu vân tay: sửa file đó thì xóa cache rồi trộn lại.
- Đổi bất kỳ file nào trong `core/` làm mọi khúc phim phải dựng lại. MP4 đã chấm vẫn hợp lệ theo sha256.

## Việc còn dở của ba đoạn thử

Điểm, mã sha256 và danh sách lỗi đầy đủ ở `docs/QA_REPORT.md`; phiếu từng vòng ở `qa/evidence/trials/rounds/`. Các việc dưới đây không chặn hợp nhất nhưng nên sửa trước khi nhắm 85 điểm.

**WW1-01**
- CHƯA QUA: bản `ff4664297e43` được 74/100 nhưng có một lỗi chặn (192,46–194,96 s: chân người đưa thư xuyên hòm thư).
- Mã đã sửa lỗi chặn và các lỗi mức vừa ở `a3452ab`; bản MP4 mới đang dựng lại, chưa có phiếu chấm. Chưa hợp nhất vào `main` cho tới khi bản mới đạt từ 70 điểm và không còn lỗi chặn.
- Dựng tiếp nếu phiên đứt: `python3 -m historical.pipeline.build WW1-01 --jobs 4`, rồi `python3 -m historical.qa.technical WW1-01`, `python3 -m historical.qa.reviewpack WW1-01`, chấm độc lập.

**CQ-01** (79/100)
- 28,1–29,4 s: Mặc bước ngay trên đống bao thóc, giày đè lên lớp bao dưới, trông như đi xuyên bao.
- 88,5 s và 163,5–181 s: váy bà Lựu khi ngồi, quỳ cứng như hộp.
- 10,33; 74,3 và 129,25 s: nhân vật lật gương trong một khung; cần cú quay có khung giữa.
- 41,5–51 s: Hứa đứng quá yên, có lúc nhắm mắt khi nói. 137,7–143,3 s: Khuyến giữ nguyên một dáng.
- 94,71 s: câu "đi Trường Bình" khó hiểu với người xem lần đầu. Tám câu nhỏ hơn mặt bằng lời khoảng 4 dB.

**WW3-01** (78/100)
- 98,6 s nhảy hai tuần không có chữ báo; 125,6 s bà Tuyến xuất hiện mà không ai gọi tên; 174–195 s việc Khôi đếm không được giải thích.
- 187,2 s ống nghe nhảy góc trong một khung; 49,3–49,7 s ống nghe che miệng lúc nói; 198,9 s câu then chốt sát mức nhạc; ba khúc quá tối cho điện thoại (149,5–152,5; 165,3–173; 202,5–211,9 s).

Sửa trong `historical/trials/<phim>.py`, dựng lại đúng phim đó, chạy lại QA kỹ thuật và chấm lại theo sha256 mới.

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
2. Sửa mã yếu hoặc làm thêm mã: mỗi lô 20–30 mã, chạy `python -m historical.qa.batch <nhóm> <lô>`, năm phép dò ở cuối `docs/DUNG_MA.md`, xem ảnh, rồi `historical/tools/commit.sh`.
3. Viết dày thoại cho từng phim trước khi render. Kịch bản hiện có đủ ba hồi, cảnh, thoại chốt, chỉ dẫn hình và tiếng, nhưng số phút là ước tính và thoại mới ở mức 2–5 câu chốt mỗi cảnh.
4. Dựng từng phim theo cảnh bằng cùng `pipeline.build`; checkpoint theo cảnh nên dừng và chạy tiếp được.

## Rủi ro cần người quyết

- **Giọng đọc**: VieNeu-TTS v3 Turbo theo Apache-2.0, giọng dựng sẵn, không nhân bản người thật. Nhà phát triển không công bố giấy đồng ý của người đọc gốc, nên trước khi phát hành thương mại cần chủ dự án chấp nhận rủi ro này hoặc thay giọng có hợp đồng.
- **Nhãn AI**: Luật Trí tuệ nhân tạo 134/2025/QH15 yêu cầu đánh dấu âm thanh do AI tạo khi phát hành. MP4 có nhãn trong metadata; phần mô tả hoặc chữ trên hình phải thêm lúc đăng.
- **Sử liệu**: nguồn phần lớn đọc qua trích đoạn. Các điểm còn ngờ ghi ở `docs/RESEARCH_NOTES.md`, cần người am hiểu soát trước khi công bố.
- **Phục trang**: cột `basis` của nhân vật viết theo hiểu biết chung, chưa dẫn nguồn từng món.
