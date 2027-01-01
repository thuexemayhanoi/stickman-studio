# Flexville Studio (v2)

Bộ dựng mới cho 50 Shorts "gym hài viễn tưởng" trong Matrix. Khung xương 3D, nét vẽ 2D theo `inputs/references/`, chạy bằng CPU, không dịch vụ trả phí. Bản cũ ở `flexville/engine/` giữ nguyên, không dùng nữa.

## Chạy

```
pip install -r flexville/studio/requirements.txt      # cần thêm ffmpeg
# giọng Kokoro: đặt kokoro-v1.0.onnx và voices-v1.0.bin vào ~/.cache/kokoro
export FLEX_WORK=out/flexville
python flexville/studio/director.py zg01              # ra MP4 và SRT
python flexville/studio/pack.py zg01                  # ảnh bìa, SEO JSON, QA kỹ thuật
python -m unittest tests.test_flexville_studio
```

Một tập 71 giây dựng hết khoảng 2 phút 20 giây trên máy 2 nhân. MP4 không đưa vào git.

## Tài sản tính lại theo 300 cảnh thật

| Nhóm | Có | File |
|---|---|---|
| Nhân vật có tên và người dân tự sinh | 16 vai, người dân không giới hạn | `cast.py` |
| Con vật, khách viễn tưởng | 18 hình của 15 con, có Bean và Boo | `beasts.py` |
| Đạo cụ truyện, 4 món mỗi tập | 200/200 | `props.py` |
| Thiết bị, đồ nền cho 8 phim trường | 132 | `sets.py` |
| Động tác lấy từ wuxia, thêm động tác gym và hài | 350 và 31 | `data/*.txt`, `rig.py` |
| Nét mặt | 26 | `cast.py` |
| Kỹ xảo lấy từ wuxia (10 mục vệt binh khí chưa hỗ trợ), thêm kỹ xảo hài | 161 | `data/vfx-*.txt`, `vfx.py` |
| Tiếng động: 228 tên trong Matrix đều có tiếng | xong | `sound.py` |

Danh sách 2.500 mã cũ đếm cả đổi màu, đổi cỡ và hình trùng. Ở đây chỉ đếm hình vẽ riêng: test so từng điểm ảnh, không in nhãn lên hình.

**Chống lặp:** `sets.schedule()` chia thiết bị như chia bài, mỗi món ra tối đa 3 tập. Tường, cửa sổ, sàn, tiền cảnh cũng đổi theo tập. Chỉ nhân vật chính lặp lại.

**Bổ sung theo lời thoại của cả 50 tập:** `checklist.py` liệt kê 386 thứ được nhắc trong kịch bản và hình tương ứng, hiện không thiếu món nào (`python checklist.py`, test cũng kiểm tra).

| Nhóm thêm | Có | File |
|---|---|---|
| Vai đặc biệt: Zippy già, Dad già, Steel Mask, Multi Man, trọng tài, nhà điêu khắc... | 21 | `special.py` |
| Thân hình lạ: cổ dài, tay dài, bốn người chung đôi chân, Zippy tí hon, thứ Hai biết chạy... | 11 | `special.py` |
| Kỹ xảo phim: hố đen, đường hầm thời gian, đóng băng, tua ngược, tượng đất, hologram, cái bóng, đèn pin | 9 mẫu trong `TRICKS`, thêm `freeze`, `rewind`, `clones` | `special.py` |
| Đồ to, xe cộ, nhà cửa, màn hình, biển hiệu | 83 | `extras.py` |

## Thêm một tập

Tạo `ep/zgNN.py`, mỗi câu thoại là một `Shot(lời, hàm vẽ, tiếng)`. Độ dài lấy theo lời đã thu. `w.at('từ')` cho biết giây từ đó được đọc để canh trò đùa. Mẫu đầy đủ: `ep/zg01.py`. Dàn cảnh dùng chung ở `gags.py`.

Luật: không đưa tên giọng vào lời đọc. Lời của vai khác do Zippy nhại, viết trong `<d:...>` (trầm), `<h:...>` (cao), `<r:...>` (robot).

**Viết nhanh bằng `ez.py`** (ZG02–ZG50 đều viết kiểu này): `C` máy quay, `A` diễn viên, `P` đạo cụ, `BE` con vật, `HD` đồ cầm tay, `FX` chữ và kỹ xảo, `Q` một câu thoại kèm tiếng. Giờ viết bằng giây (`'1.2'`), bằng lời đọc (`'@từ'`, `'@từ#2'`, `'@từ+.3'`) hoặc tính từ cuối cảnh (`'e-.5'`). Mẫu ngắn: `ep/zg44.py`.

## Đăng

```
python publish.py zg12 zg13        # tải lên riêng tư, hẹn giờ theo seo.calendar() (New York)
python publish.py --cover zg36     # chỉ thay ảnh bìa của video đã lên
python publish.py --status         # hỏi YouTube cả loạt, so với lịch (chỉ đọc)
```

Không đăng lại một tập đã có mục `youtube` trong JSON, vì sẽ thành hai video. Quyền hiện có không tải được phụ đề, nên SRT nằm ở `delivered/`.

## Nguồn và giấy phép

- Khung xương, bảng thế, thư viện động tác và kỹ xảo: `thuexemayhanoi/hoathinh`, `modules/wuxia`, commit `da9bdd0`, cùng chủ. Viết lại bằng Python, vẽ lại 2D. Kho gốc không bị sửa.
- Chữ: Luckiest Guy (Apache 2.0), Fredoka và Baloo 2 (OFL 1.1), giấy phép trong `fonts/`.
- Giọng: Kokoro (Apache 2.0). Đăng lên phải ghi giọng làm bằng AI.
- Hình, nhạc, tiếng động còn lại tự vẽ và tổng hợp bằng công thức.

## Trạng thái

- `ep/teaser.py`: video mẫu 15 giây, gồm câu mở đầu của 8 tập. Đã dựng, qua kiểm tra máy.
- Đủ 50 tập đã lên YouTube ngày 2027-01-01, riêng tư, hẹn giờ New York theo `data/schedule.json` (ZG01 ngày 1/1 đến ZG50 ngày 4/2). `publish.py --status` cùng ngày: 50/50 đúng giờ, đủ thẻ. 36 nhánh tạm `zg-*` chứa MP4 đã xóa cùng ngày, chủ kênh duyệt; MP4 không còn trên GitHub, cần thì dựng lại bằng `director.py`. Mỗi tập có `delivered/ZGnn/ZGnn.json` có mục `youtube` (mã video, giờ công khai).
- Dàn cảnh viết bằng `ez.py` (lối viết tắt), tiêu đề, mô tả và lịch ở `seo.py`, đăng bằng `publish.py`. SRT, JPG, JSON của từng tập nằm ở `delivered/`.
- Chủ kênh đã duyệt **âm lượng** ngày 2027-01-01 (`delivered/owner-review.json`). Hình, truyện, giọng chưa có điểm duyệt.

Màu: bộ xuất từng ghi nhãn bt709 trong khi dữ liệu là bt601 nên màu lệch nhẹ. Đã sửa trong `director._seg` và dựng lại ZG01.
