# Trạng thái và cách chạy tiếp

Cập nhật khi khép mỗi phiên. Số liệu sống nằm ở `HISTORICAL_40_MASTER_MATRIX.xlsx`, `ASSET_REGISTRY.csv` và `docs/QA_REPORT.md`; trang này chỉ ghi việc dở, quyết định và lệnh.

## Cổng duyệt đang áp dụng

1. 400 mã lõi + 3 đoạn thử: xong. Chủ dự án duyệt **mở rộng 903 mã** ngày 23/12/2026; đã làm xong trừ 3 giọng, luật làm việc ở `docs/EXPANSION.md`.
2. Ngưỡng hợp nhất do chủ dự án đặt: tác nhân QA độc lập chấm từ 70/100 và không còn lỗi chặn thì hợp nhất nhánh vào `main`. Điểm đó không thay điểm người duyệt; mục tiêu của người duyệt vẫn là 85/100, chưa có phiếu người thì chưa ghi Đạt.
3. Phim dài: chủ dự án **mở khóa ngày 23/12/2026 cho 40 phim tiếng Anh, 12–15 phút mỗi phim**. MP4 gửi trong phiên làm việc, SRT + JPG + JSON lưu Google Drive. Bản tiếng Việt 30–60 phút vẫn khóa.
4. Không tự đăng lên kênh nào.
5. Chủ dự án dặn ngày 23/12/2026: **không cần tạo video mẫu**. Không dựng lại hay dựng thêm đoạn thử nếu chưa có yêu cầu mới; các lỗi ghi dưới đây để dành cho lúc làm phim thật.

## 40 phim tiếng Anh (đã giao đủ 40/40 ngày 24/12/2026)

- Kịch bản: đủ 40/40 ở `english/films/`, tất cả qua `english.check`. Cách viết, cách dựng: `docs/ENGLISH.md`.
- Phim đã giao, mã sha256 và ngày: `docs/ENGLISH_DELIVERY.md`. Bằng chứng kiểm máy: `qa/evidence/english/`. **Chưa phim nào có phiếu người duyệt.**
- MP4 không nằm trong git và máy phiên này là tạm: bản giữ lâu là bản chủ dự án tải từ phiên làm việc. Muốn dựng lại một phim: cài Kokoro như trong `docs/ENGLISH.md`, rồi `python3 -m historical.english.make <ID> --jobs 4` và `python3 -m historical.qa.technical EN-<ID>`.
- Dựng cả loạt: tạo tệp rỗng `out/english/ready/<ID>` rồi chạy `HC_AUDIO_THREADS=1 python3 -m historical.english.queue --jobs 4 --voices 1`; phim xong nằm ở `done`, phim lỗi ở `failed`.
- Tác nhân độc lập đã chấm trên đúng MP4 hiện hành, không còn lỗi chặn: CQ-01 78, WW2-09 74, WW3-03 74, WW1-08 74, MED-05 78 (bản fad4c321). Các phim còn lại chỉ qua kiểm máy. Phiếu ở `qa/evidence/english/review/`, phiếu của bản cũ ở `superseded/`.
- Tác nhân chấm không nghe được tiếng: giọng, nhạc và tiếng động cần người nghe.
- `pipeline/build.py` đo lại đỉnh thật sau khi nén AAC và hạ âm lượng nếu vượt -1,05 dBTP.
- Chủ dự án báo ngày 24/12/2026 đã tự tải cả 40 phim lên YouTube. Chưa có phiếu người duyệt nào được ghi.
- Đã dọn repo cùng ngày: bỏ 88 bảng ảnh kiểm phim (`qa/evidence/**/*.jpg`), giữ biên nhận JSON. Cần xem lại thì chạy `python3 -m historical.qa.technical EN-<ID>`.
- Khi hàng đợi đang chạy thì đừng sửa `core/`: phim đang dựng phải dựng lại từ đầu.

## Kho tài sản sau đợt mở rộng

- 1.317 / 1.320 mã đã có trong renderer và qua kiểm máy: CHR 160, MOT 240, BG 120, PRP 160, CAM 60, VFX 120, SFX 180, MUS 80, TPL 40, WPN 120 đều đủ; VOX 37/40. 400 mã lõi đủ 400.
- Mã để trống, không độn: HC-VOX-038 đến 040, chưa tìm được giọng đủ khác. 025–037 dùng lại giọng gốc của mã khác, chủ dự án duyệt ngày 23/12/2026; đừng cho hai mã chung giọng gốc vào cùng một phim, xem `docs/AUDIO.md`.
- Cả 780 mã hình mở rộng đã qua tác nhân độc lập chấm; mã yếu được sửa rồi chấm lại lượt 2, 3. Bảng điểm và danh sách mã dưới 75 ở `docs/QA_REPORT.md`, phiếu ở `qa/evidence/cham_doc_lap/`.
- Mã cần đạo cụ, lệnh kèm hoặc chỉ hợp một cỡ khung: `docs/DUNG_MA.md`. Đọc trang này trước khi viết shot.
- 400 mã lõi chỉ qua kiểm máy và ba đoạn thử, chưa được chấm từng mã.
- **Chưa ai nghe** SFX, MUS, VOX: mới có số đo (độ to, đỉnh, độ dài, dò trùng). Nên nghe trước tiên: SFX 117, 131, 139, 153, 154, 156, 158–160, 175; MUS 024, 036, 038, 041, 043, 044, 047, 049, 050, 058, 069, 074.
- 20 mã WPN chưa phim nào trong 40 phim gọi tới; giữ vì đúng yêu cầu 24 mẫu mỗi gói.

### Giới hạn của lõi đã biết
- `tube()` xoắn khi chỉ có 2–3 điểm; `shot(look=...)` chưa có tác dụng; `move` không lùi được; vật cầm không nhận `scale`.
- `crowd` không có mốc vào và ra nên đám đông không dừng giữa chừng; `dim` không ăn khi chỉ có một hàng người.
- Cache tiếng và nhạc không tính `foley2.py` vào dấu vân tay: sửa file đó thì xóa cache rồi trộn lại.
- CQ-01 và WW3-01 khai `luat=1` trong `Film(...)`: giữ cách nhìn và cách đặt miệng của bản lõi lúc chúng được chấm, để mã vẫn dựng lại đúng MP4 ấy. Khi sửa và dựng lại hai phim này thì bỏ `luat=1`. Phim mới không khai gì.
- Đổi bất kỳ file nào trong `core/` làm mọi khúc phim phải dựng lại. MP4 đã chấm vẫn hợp lệ theo sha256.

## Việc còn dở của ba đoạn thử

Điểm, mã sha256 và danh sách lỗi đầy đủ ở `docs/QA_REPORT.md`; phiếu từng vòng ở `qa/evidence/trials/rounds/`. Các việc dưới đây không chặn hợp nhất nhưng nên sửa trước khi nhắm 85 điểm.

**WW1-01** (80/100)
- 159,25–161,9 s: tay cầm con dấu che đuôi số 9 nên ngày khoanh đọc thành "20 tháng Ba", đúng con số then chốt của cú lật. Hạ con dấu 40–60 điểm ảnh. Nên sửa trước tiên.
- 210 s trở đi: lá thư vừa cất không còn trong hòm ở hai cảnh cuối.
- 65,17–67,54 s: mặt Thìn sẫm hẳn giữa hai nhát cắt dù đèn không đổi (đã nới tầm đèn nhưng chưa hết).
- 58,83 s: Thìn lật hướng trong một khung. 191 s: câu "Trước cả lá thư đầu tiên" máy nhận dạng kém nhất phim, cần người nghe.
- 68,5–164 s không có nhạc nền (chủ ý); cần người nghe quyết. Giấy báo tử chưa có dòng tiếng Pháp.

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
