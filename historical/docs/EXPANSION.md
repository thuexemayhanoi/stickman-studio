# Mở rộng 903 mã: luật làm việc

Chủ dự án duyệt mở rộng ngày 23/12/2026. Đích: 1.320 mã, mỗi mã dùng được trong renderer và có mặt vì một phim cần nó. Vẫn khóa: render phim dài, đăng kênh, dịch vụ trả phí, GPU, tài sản ngoài không có giấy phép.

## Đọc trước khi làm
`docs/CONTRACT.md`, docstring của `core/draw.py`, `core/rig.py`, `core/stage.py`, `core/registry.py`, rồi lô lõi cùng nhóm trong `assets/<nhóm>/`: mã mới phải cùng nét vẽ, cùng độ kỹ, cùng cách đặt tham số. Việc cần làm: `python -m historical.matrix.todo <NHÓM> <từ> <đến>`.

## Một mã được tính khi
1. Khác hẳn mọi mã khác về hình khối, tỉ lệ, cấu trúc, nhịp chuyển động hoặc âm sắc. Đổi màu, đổi tên, lật hình, đổi biên độ, một khung hình của mã khác: không tính.
2. Nhận ra được ở cỡ điện thoại (rộng 640 px) trong một giây, không cần đọc tên.
3. Có mã ổn định, đúng thời kỳ, `basis` nói rõ căn cứ (hiện vật, vùng, thời gian) hoặc "hư cấu", nguồn, giấy phép, `deps`.
4. Qua kiểm máy, có ảnh hoặc tiếng mẫu, và người làm đã tự xem ảnh ghép, sửa chỗ xấu.

Không làm nổi đúng nhu cầu thì để trống mã đó và ghi vào báo cáo. Thiếu mã trung thực tốt hơn đủ số bằng mã độn.

## Mã chưa có tên
Lấy nhu cầu thật từ kịch bản: `grep -h "^Hình:\|^Shot:" historical/films/*.film.txt` (hình) hoặc `"^Âm:"` (tiếng). Chọn thứ nhiều phim cùng cần mà kho chưa có, cân giữa năm thời kỳ. Ghi mỗi nhu cầu vào `matrix/extra/<NHÓM>.csv` (utf-8-sig) với cột `kind,need,film,code`, mỗi phim cần mã đó một dòng. `need` trùng tên mã.

## Giới hạn nội dung
Đạo cụ sân khấu cách điệu, không vận hành: không cơ cấu thật, không hướng dẫn dùng, không tái dựng một vụ tấn công có thật. Không máu me, không biểu tượng thù ghét, không cờ hiệu hay phù hiệu thật, không chân dung người thật. Thế chiến III là giả tưởng. Hành động là dàn cảnh trừu tượng, không tiếp xúc.

## Làm chung một cây mã
- Mỗi lô 20–30 mã một file `assets/<nhóm>/batch_NN.py` theo số lô được giao. Chỉ sửa file của mình.
- **Không sửa** `core/`, `pipeline/`, `trials/`, `films/`, `qa/`, `audio/` hiện có, các lô cũ và mọi file `_kit.py`: đổi là làm hết hạn biên nhận và bản phim đã chấm. Cần hàm vẽ dùng chung cho nhiều lô thì viết `assets/<nhóm>/kit_<tên>.py`; sổ tài sản tự tính nó vào dấu vân tay của lô có nhập. Thấy lỗi lõi thì ghi vào báo cáo.
- File đang viết phải luôn nạp được (`python -m py_compile`), vì người khác nạp cả nhóm.
- Máy có 4 vCPU chia cho nhiều người: mỗi lúc một lệnh nặng, `--jobs 1`, không chạy ngầm nhiều việc.
- Không chạy `registry_csv`, `build_matrix`, `needmap`; người điều phối làm.

## Khép một lô
```bash
python -m historical.qa.batch <nhóm> <NN> --jobs 1 --sheet <ảnh tạm>.jpg     # hình; tiếng: python -m historical.audio.qa <vox|sfx|mus> <số lô>
python -m historical.qa.twins <MOT|CAM|BG|VFX> <từ> <đến>                    # dò mã trùng
historical/tools/commit.sh "historical: ..." <đúng các đường dẫn của lô>
```
Mở ảnh ghép xem từng mã trước khi commit. Lỗi hay gặp ở ba đoạn thử, tránh lặp lại:
- chi tiết không gắn vào thân nên trôi ra khi nhân vật cúi, ngồi hay quay đầu; váy vỡ ở dáng ngồi;
- mũ hoặc đồ cầm che mắt, miệng; tay không chạm vật đang cầm; vật lơ lửng, không có bóng tiếp đất;
- dân thợ nam mặc áo thắt eo xòe như váy; đám đông lặp một mẫu người;
- cảnh đêm quá tối trên điện thoại; mảng lớn trống trơn; chữ giả trông như chữ thật viết sai.
