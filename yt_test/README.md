# Đăng video lên YouTube từ GitHub

Phiên AI nào ghi được vào repo này cũng dùng được. Không cần cấp quyền kênh lại.

**Chỉ đăng khi chủ kênh đã duyệt video đó trong phiên chat.** Lệnh luôn đăng ở chế độ riêng tư; chỉ khi có `publishAt` thì YouTube tự công khai đúng giờ đó.

Kênh đã nối: xem `channels.json` và `keys/`. Tài khoản Google giữ API (project `auto-video`) khác tài khoản của các kênh.

## Cách đăng

1. Làm trên nhánh `yt-test`, `git pull` trước. Không merge vào `main`, không force push.
2. Chép file MP4 vào `yt_test/` (GitHub chặn file trên 100 MB).
3. Sửa `yt_test/request.json`:

```json
{"action": "upload", "channel": "@oddstickgym", "clip": "clip.mp4", "title": "Tiêu đề", "description": "Mô tả", "category": "1"}
```

   Thêm được: `"publishAt": "2026-12-27T22:00:00+07:00"` (hẹn giờ công khai), `"tags": [...]`, `"language": "vi"`, `"thumbnail": "bia.jpg"` (JPG trong `yt_test/`). Đăng nhiều video một lượt: để `action`, `channel` ở ngoài, còn từng video nằm trong `"items": [{...}, {...}]`. Nhiều file nặng thì để ở một nhánh tạm không có lịch sử (file nằm ngay gốc nhánh), ghi `"files_branch": "ten-nhanh"` trong `request.json`, đăng xong thì xóa nhánh đó. Nhánh tạm của loạt Kiếm Hiệp Kỳ Đài (`kh-kh…-…`) thì workflow tự xóa sau khi đăng thành công (chủ kênh duyệt ngày 31/12/2026); nhánh cũ đã đăng ghi thêm ở `"uploaded_branches": [...]`. Đăng lỗi thì nhánh còn nguyên. Trùng tiêu đề với video đã có trên kênh thì lệnh dừng, không đăng. Quyền hiện có chưa đủ để tải phụ đề SRT hay thêm vào danh sách phát.

4. Commit rồi push. Workflow **YouTube channels** chỉ chạy khi `request.json` thay đổi. Kết quả và link nằm trong log.

Đừng bấm chạy lại một lần đăng đã thành công, vì sẽ đăng trùng.

## Lệnh khác

- Kiểm tra quyền: `{"action": "check", "channel": "@u09lab"}`
- Xem lại video đã đăng (chỉ đọc): `{"action": "status", "channel": "@kydaiphongvan", "ids": ["..."]}`
- Đặt lại ảnh bìa cho video đã đăng (khi lúc đăng bị giới hạn 429): `{"action": "thumbnail", "channel": "@u09lab", "items": [{"id": "...", "thumbnail": "mns/x.jpg"}]}`. Không đổi gì khác.
- Nối kênh mới: thêm kênh vào `channels.json`, rồi `{"action": "connect", "channels": ["@tenkenh"]}`. Lấy link trong log cho chủ kênh bấm. Chủ kênh dán cả địa chỉ `http://127.0.0.1:8765/...` vào secret `YT_CODE` (riêng Stickman Goals: `YT_CODE_BONGDA`), sau đó đổi `request.json` (ví dụ thêm `"lan": 2`) và push lại.

## Không được

- In, chép hoặc đưa `YT_CLIENT_JSON`, `YT_CODE` hay token vào chat, log hoặc file.
- Xóa secret `YT_CLIENT_JSON`: mất nó thì mọi kênh phải nối lại.
- Đăng lên Mây Ngũ Sắc khi chưa đối chiếu lịch đăng đang có.

## Phim dài không nằm trong repo này

Phim dài đi thẳng từ gói mã hoá ở mục Releases của `video-youtube` (`c3-<phim>`, máy render) hoặc `cotuong-clip` (`hd-goi`, phim cờ tướng). Mỗi mục dùng `package` thay cho `clip`:
`url`, `file` (tên MP4 trong gói), `sha256` của gói đã duyệt, `sealed` (khoá riêng của đúng gói đó, chỉ máy có `YT_CLIENT_JSON` mở được),
`limit` (tuỳ chọn, hạ đỉnh âm thanh). Phiên không tạo được Releases thì cắt gói thành các mảnh dưới 100 MB ở nhánh tạm (`files_branch`) và ghi `"parts": ["HD007.p0", "HD007.p1"]` thay cho `url`. Lệnh `seal` in khoá công khai để niêm phong; không đăng gì.

## Phim của Đế Chế Cờ (kythu)

Phim dựng ở luồng `san-xuat` của repo công khai `kythu`, nằm ở Artifacts. Ghi `"artifacts": [{"run": 123, "name": "HD028_dai-12-40_ngang", "folder": "dcc/HD028"}]`, rồi dùng `"clip": "dcc/HD028/ban-dang.mp4"` và `"thumbnail": "dcc/HD028/thumbnail.jpg"`. Không phải chép phim vào repo này, không cần nhánh tạm.

## Kiểm kê kênh (chỉ đọc)

`{"action": "inventory", "channel": "@...", "to": "<khóa công khai X25519, base64>"}` đọc mọi video, danh sách phát và trang kênh, mã hóa bằng khóa trong `to`, để ở artifact `inventory` 1 ngày. Không đổi gì trên kênh.
