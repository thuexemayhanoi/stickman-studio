# Đăng video lên YouTube từ GitHub

Phiên AI nào ghi được vào repo này cũng dùng được. Không cần cấp quyền kênh lại.

**Chỉ đăng khi chủ kênh đã duyệt video đó trong phiên chat.** Lệnh luôn đăng ở chế độ riêng tư.

Kênh đã nối: xem `channels.json` và `keys/`. Tài khoản Google giữ API (project `auto-video`) khác tài khoản của các kênh.

## Cách đăng

1. Làm trên nhánh `yt-test`, `git pull` trước. Không merge vào `main`, không force push.
2. Chép file MP4 vào `yt_test/` (GitHub chặn file trên 100 MB).
3. Sửa `yt_test/request.json`:

```json
{"action": "upload", "channel": "@oddstickgym", "clip": "clip.mp4", "title": "Tiêu đề", "description": "Mô tả", "category": "1"}
```

4. Commit rồi push. Workflow **YouTube channels** chỉ chạy khi `request.json` thay đổi. Kết quả và link nằm trong log.

Đừng bấm chạy lại một lần đăng đã thành công, vì sẽ đăng trùng.

## Lệnh khác

- Kiểm tra quyền: `{"action": "check", "channel": "@u09lab"}`
- Nối kênh mới: thêm kênh vào `channels.json`, rồi `{"action": "connect", "channels": ["@tenkenh"]}`. Lấy link trong log cho chủ kênh bấm. Chủ kênh dán cả địa chỉ `http://127.0.0.1:8765/...` vào secret `YT_CODE`, sau đó đổi `request.json` (ví dụ thêm `"lan": 2`) và push lại.

## Không được

- In, chép hoặc đưa `YT_CLIENT_JSON`, `YT_CODE` hay token vào chat, log hoặc file.
- Xóa secret `YT_CLIENT_JSON`: mất nó thì mọi kênh phải nối lại.
- Đăng lên Mây Ngũ Sắc khi chưa đối chiếu lịch đăng đang có.
