# Yêu cầu engine cho Odd Gym v2

| Mã | Yêu cầu dựng | Tài sản có thể dùng |
|---|---|---|
| PARALLAX | Ghép bốn lớp nền với tốc độ camera riêng và overscan để che mép khi pan | OG-BG-011…020, ảnh/lớp cùng tọa độ |
| FOOT_LOCK | Dùng stride và phase tiếp đất để dịch root theo mặt sàn khi phát gait. Khóa tay/chân khi tương tác với đạo cụ, giữ ổn định kích thước chiếu | OG-MOT-026, 027, 038 và các pose còn lại |
| SQUASH_STRETCH | Deform sprite/rig ở điểm chạm, neo điểm tì và bảo toàn diện tích biểu kiến | Pose và sprite nguồn |
| ROPE_SPLINE | Dây bám vào đầu neo/tay, đổi chiều dài/võng, tránh cắt xuyên | OG-VFX-023 là spline trang trí hai đầu cố định |
| LIQUID_MASK | Cắt chất lỏng theo biên vật chứa và điều khiển đường dẫn/lưu lượng | OG-VFX-022 là vũng nước hình học độc lập |
| REFLECTION | Phản chiếu nguồn đang chuyển động theo pháp tuyến/mặt gương và clip vào vùng phản chiếu | Sprite nguồn và đạo cụ gương |
| OCCLUSION_HIDE | Mask tiền cảnh, thứ tự chiều sâu và mặt nạ bóng đổ theo từng lớp | Alpha bốn lớp BG, sprite nguồn |
| PROP_RIG | Đổi hướng, pivot, target và scale của đạo cụ theo các beat, xử lý điểm va/cắt | Đạo cụ v1/v2 |
| SPAWN_SNAP | Spawn/clone, snap vào ổ, căn hình khuyết hay thay bộ phận mà giữ continuity | Đạo cụ v1/v2 |
| MESH_MORPH | Mesh cuộn/dãn và biến hình liên tục, gồm gấp giấy, mọc lá và biến dạng mềm | Đạo cụ v1/v2 |

OG-VFX-021 là burst hạt xác định sẵn. Các mã trên là yêu cầu tích hợp vào trình dựng phim.
