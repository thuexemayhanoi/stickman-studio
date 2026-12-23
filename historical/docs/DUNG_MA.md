# Dùng mã cho đúng

Những điều người dựng cảnh cần biết mà tên mã không nói hết. Gom từ ghi chú của người làm và phiếu chấm độc lập; điểm từng mã ở `docs/QA_REPORT.md`.

## Mã phải đi kèm lệnh hoặc vật khác

| Mã | Phải làm |
| --- | --- |
| HC-MOT-107, 130, 132, 156, 181, 191 | kèm lệnh `move` theo meta `kem` của mã: đúng giây và `dur`, quãng nhân chiều cao nhân vật, đổi dấu khi mặt quay trái. Thiếu thì chân trượt; `pipeline.build` in cảnh báo khi thiếu. 191 lúc bắt đầu kéo và lúc dừng chân còn trượt nhẹ |
| HC-MOT-147, 157 | kèm lệnh `set` theo meta `kem`; 157 bật kênh giày rộng `giay` cho cả cảnh |
| HC-MOT-148 | đặt đòn khiêng trên vai và người khiêng thứ hai; đứng một mình đọc ra người ôm đầu |
| HC-MOT-157 | cỡ trung trở vào, giày khác màu quần thì mới thấy gót tuột |
| HC-MOT-078 | bày mâm bát theo meta `canh` (HC-PRP-056) |
| HC-CAM-042 | kèm HC-VFX-101 theo meta `noi`, đổi người và đồ trên bàn bằng `hide`/`show` đúng các mốc `nam`; mẫu ở meta `luot` |
| HC-MOT-114 | kèm lệnh `face` −1 ở giây 0,62 |
| HC-MOT-187 | đặt HC-VFX-006 ở miệng từ giây 0,95 |
| HC-VFX-042 | chỉ thấy rõ từ cỡ MCU trở vào |
| HC-VFX-096 | sát ngưỡng chớp, đừng chồng thêm hiệu ứng nháy |
| HC-MOT-208 | hết clip đổi `base` sang HC-MOT-009, nếu không người bật dậy trong 0,3 giây |
| HC-MOT-067, 097, 098, 100, 109, 111, 121, 124, 151, 159, 161, 164, 165, 166, 218, 220 | diễn tay không; cần đặt hoặc cầm đúng vật (chỉ, mái chèo, mộng gỗ, tờ giấy, máy khâu, tấm ga, ghế, nạng, quạt, muôi, chổi, vồ, dây, diêm, bánh) thì mới rõ việc |
| HC-CAM-027 | `s.prop('HC-PRP-074', …, xoay='cam')`, cỡ MCU trở vào |
| HC-WPN-097 | mặc định là cả bó kích dựng tường. Một cây cầm tay quấn vải (CQ-05): `hold={'f': ('HC-WPN-097', {'mot': True})}` trên nền HC-MOT-075 |
| HC-PRP-147 | phim cổ dùng `mai='moc'` |
| HC-PRP-134 | trong nhà dùng `tuong=False` |
| HC-PRP-117 | cảnh thật dùng `vach=False`, để khỏi giống đồng hồ cây |
| HC-PRP-105, 111, 112 | che mặt người cầm: chỉ dùng khi muốn che |
| HC-TPL-030 | đổi bối cảnh phải truyền `vach`; tránh HC-BG-043 vì vách đọc ra cột sáng |
| HC-TPL-038 | đổi bối cảnh phải chỉnh `cua`; tiếng gõ HC-SFX-162 đã có sẵn ba nhịp, chỉ gọi một lần mỗi lượt gõ |
| HC-TPL-025 | chuỗi hai bối cảnh khác nhau phải dùng `kit_canh.noi_tiep` |
| HC-BG-107 | `ban_='gan'` chỉ dùng cho cảnh ngồi |
| HC-BG-118 | chọn đoạn bằng `doan=1..4` |
| CQ-05 cảnh 14 | gọi `bong=2` |

## Chớp sáng

- HC-VFX-026 (khung gấp như lá thư) không ngắn hơn 2,2 giây.
- HC-VFX-073 giữ `nhip` mặc định 1,15; cao hơn thì đo lại bằng `python -m historical.qa.chop`.
- `qa.technical` đo mọi MP4 và báo hỏng khi vượt ngưỡng. Đây là đo sàng, không phải chứng nhận nhạy sáng.

## Mã gần nhau, đừng xếp cạnh nhau trong một cảnh

- Nhân vật: 082 và 099 gần 086; 099, 100, 113 (khăn choàng).
- Đạo cụ: 022 và 087; 037, 042, 059. Vũ khí sân khấu: 005 và 118; 020 và 069; 018 và 042; 076 và 113.
- Chuyển động: 094, 107, 146; 018, 082, 157; 020, 151; 074, 145; 023, 077; 025, 115; 036, 202, 218, 220; 085, 093, 128.
- Bối cảnh cùng nơi, khác góc: 061 và 062; 052 và 076; 068 và 069; 079 và 091; 095, 103, 108.
- Mẫu cảnh: 017 và 027; 018 và 029; 033 và 040.

## Nhân vật có dáng hạn chế

- HC-CHR-146 khóa tay gần, không diễn được HC-MOT-164. HC-CHR-117 luôn đút tay túi.
- HC-CHR-157: quỳ hoặc ngồi xổm thì ô nằm ngang trước mặt. HC-CHR-087: ngồi ghế thì ô dính ngực. Dùng hai người này ở cảnh đứng, đi.
- HC-CHR-100: ngồi thì chăn và váy chồng nhau. HC-CHR-139: nhìn thẳng mặt thì mảng tóc xa hơi phình.
- HC-CHR-100 và HC-CHR-160 thấp hoặc còng: gánh bằng HC-MOT-068 thì đòn che miệng, đè râu cằm. Giao việc gánh cho người khác.

## Năm phép quét nên chạy khi thêm hoặc sửa mã

```bash
python -m historical.qa.che 33 76      # tiền cảnh che người ở từng mark
python -m historical.qa.ho 1 120       # nền hở khi máy lùi, nhìn cao, nhìn thấp
python -m historical.qa.khuyu 65 240   # khuỷu tay lật chiều
python -m historical.qa.chop VFX 31 120 # chớp sáng quá nhanh; với phim: qa.chop WW1-01
python -m historical.qa.twins MOT 65 240 # mã trùng nhau; cũng chạy với CAM, BG, VFX
```
