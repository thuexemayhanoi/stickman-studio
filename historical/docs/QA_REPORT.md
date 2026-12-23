# QA ba đoạn thử và kho tài sản

Sinh tự động bằng `python -m historical.qa.report` từ `qa/evidence/trials/`. Mỗi bảng chỉ nói về đúng file MP4 có SHA-256 ghi dưới đây.

## Tình trạng

| Đoạn | SHA-256 | Dài | QA kỹ thuật (máy đo) | Tác nhân QA độc lập | Người duyệt |
| --- | --- | --- | --- | --- | --- |
| WW1-01 | `2a25061589eb5f31…` | 220,2 giây | 17/17 | 80/100, không lỗi chặn | **CHỜ NGƯỜI DUYỆT** |
| CQ-01 | `e68fb8c59e02cd37…` | 212,4 giây | 17/17 | 79/100, không lỗi chặn | **CHỜ NGƯỜI DUYỆT** |
| WW3-01 | `b4e95e201a02cf62…` | 211,9 giây | 17/17 | 78/100, không lỗi chặn | **CHỜ NGƯỜI DUYỆT** |

Điểm của tác nhân là máy chấm: xem khung hình và số đo âm thanh, không nghe được như người. Điểm này chỉ quyết định việc đẩy và hợp nhất mã. Chưa có người duyệt thì chưa đoạn nào được ghi "Đạt".

## Điểm từng mục của tác nhân QA độc lập

| Mục | Tối đa | WW1-01 | CQ-01 | WW3-01 |
| --- | --- | --- | --- | --- |
| Kể chuyện và nhịp | 20 | 17 | 17 | 15 |
| Diễn xuất | 15 | 11 | 11 | 11 |
| Nhận ra nhân vật | 10 | 8 | 8 | 8 |
| Bối cảnh, ánh sáng, máy quay | 15 | 13 | 12 | 13 |
| Bố cục điện thoại | 10 | 9 | 8 | 7 |
| Lời và khẩu hình | 10 | 7 | 7 | 7 |
| Nhạc, tiếng động, khoảng lặng | 10 | 7 | 8 | 8 |
| Nhất quán lịch sử | 10 | 8 | 8 | 9 |

## Benchmark thật trên máy này

| Đoạn | Máy | Tiến trình | Khung | Thời gian dựng | So với thời lượng phim | ms/khung/tiến trình | RAM đỉnh | MP4 | Tải máy trước khi chạy |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| WW1-01 | 4 vCPU 2.30GHz, 15,7 GB, không GPU | 4 | 5284 | 15,6 phút | 4,2 lần | 672 | 2,72 GB | 147,0 MB | 4,9 |
| CQ-01 (máy đang bận việc khác) | 4 vCPU 2.30GHz, 15,7 GB, không GPU | 3 | 5097 | 21,0 phút | 6,0 lần | 714 | 2,07 GB | 143,4 MB | 6,8 |
| WW3-01 | 4 vCPU 2.30GHz, 15,7 GB, không GPU | 4 | 5085 | 11,9 phút | 3,4 lần | 537 | 2,51 GB | 145,6 MB | 4,0 |
| CQ-01, bản trước | 4 vCPU 2.30GHz, 15,7 GB, không GPU | 4 | 5097 | 11,6 phút | 3,3 lần | 519 | 2,68 GB | 142,9 MB | 5,1 |
| WW1-01, bản trước | 4 vCPU 2.30GHz, 15,7 GB, không GPU | 4 | 5180 | 12,0 phút | 3,3 lần | 527 | 2,66 GB | 144,9 MB | 4,2 |
| WW1-01, bản trước (máy đang bận việc khác) | 4 vCPU 2.30GHz, 15,7 GB, không GPU | 3 | 5235 | 25,1 phút | 6,9 lần | 820 | 2,13 GB | 145,6 MB | 6,9 |

Số đo dựng đủ từ đầu, không dùng lại khúc cũ. Không suy từ benchmark Shorts. Lời thoại lấy từ kho đệm nên thời gian đọc giọng không nằm trong số này. Tải máy là trung bình một phút ngay trước khi chạy. Dòng ghi "máy đang bận việc khác" được dựng ở mức ưu tiên thấp trong lúc máy còn dựng và kiểm tài sản, nên chậm hơn khả năng thật; khi đó lấy dòng "bản trước" cùng phim làm số tham chiếu (đo lúc không chạy việc nặng nào khác, trên MP4 có sha256 khác).

## QA kỹ thuật từng đoạn

### WW1-01

- h264 1920x1080 24/1 yuv420p bt709, aac 48000 2ch, 5284 khung, 5,34 Mbps, 147,0 MB
- Độ lớn -15,0 LUFS, đỉnh thật -1,5 dBTP; lời cao hơn nhạc ít nhất 14,0 dB (đo trên 17 đoạn có nhạc nền)
- Khẩu hình: 30/30 câu khớp trong ±2 khung; 49 phụ đề
- Máy nghe lại lời: CER trung bình 3,8% trên 40 câu
- Mọi mục đều đạt

### CQ-01

- h264 1920x1080 24/1 yuv420p bt709, aac 48000 2ch, 5097 khung, 5,40 Mbps, 143,4 MB
- Độ lớn -15,1 LUFS, đỉnh thật -1,4 dBTP; lời cao hơn nhạc ít nhất 14,0 dB (đo trên 9 đoạn có nhạc nền)
- Khẩu hình: 36/36 câu khớp trong ±2 khung; 49 phụ đề
- Máy nghe lại lời: CER trung bình 8,3% trên 38 câu
- Mọi mục đều đạt

### WW3-01

- h264 1920x1080 24/1 yuv420p bt709, aac 48000 2ch, 5085 khung, 5,50 Mbps, 145,6 MB
- Độ lớn -15,1 LUFS, đỉnh thật -1,6 dBTP; lời cao hơn nhạc ít nhất 14,0 dB (đo trên 10 đoạn có nhạc nền)
- Khẩu hình: 33/33 câu khớp trong ±2 khung; 54 phụ đề
- Máy nghe lại lời: CER trung bình 5,7% trên 45 câu
- Mọi mục đều đạt

## Lỗi tác nhân QA tìm thấy

### WW1-01

- 65,2 s, vừa: Mặt và người Thìn đổi độ sáng theo nhát cắt: nâu sáng ở 65,125, nâu sẫm suốt 65,167–67,54, rồi sáng lại ở 67,583. Đèn trong cảnh không đổi, Lành ngồi cạnh vẫn sáng như cũ. Lỗi cũ còn nguyên. Sửa: dùng cùng mức sáng nhân vật cho ba cỡ cảnh.
- 159,2 s, vừa: Lỗi mới, sinh ra từ chỗ vừa sửa tờ thư đóng dấu: ở 159,25–161,9 (khoảng 2,7 giây, trùng câu 'Vậy thì cho qua') bàn tay cầm con dấu che đuôi số 9, ngày đã khoanh đọc thành '20 tháng Ba 1917', cả ở cỡ đầy đủ lẫn cỡ 640. Đây là con số then chốt của cú lật. Trước đó (146–150,8) và sau khi ấn dấu (162–164,2) đọc đúng 29. Sửa: hạ tay hoặc dời con dấu xuống chừng 40–60 điểm ảnh.
- 210,0 s, vừa: Lá thư mới biến mất khỏi hòm. Ở 205–206,67 phong thư trắng tem đỏ đứng rõ ở góc trước bên trái hòm; từ 210,042, cùng góc máy gần như y hệt, và cả toàn cảnh 213 trở đi, hòm chỉ còn xấp thư cũ. Đây là nửa còn lại của lỗi cất thư trong phiếu cũ. Sửa: giữ phong thư ở đúng chỗ đó trong hai cảnh cuối.
- 13,5 s, nhẹ: Hàng thợ 0–22 giây đã đỡ: áo có thắt lưng, túi, cúc, gấu trơn, không còn ra váy. Còn lại ba mẫu người (mũ lưỡi trai, khăn quàng, nón rộng vành) lặp theo vòng cố định, và vài vạt áo ngắn vẫn hơi xòe.
- 33,0 s, nhẹ: Mặt Lành khi quay gần nghiêng (32,8–34,2, cùng kiểu ở 179–181): mày xa dựng thành vạch dọc đè lên mắt, mi mắt xa nhô qua viền mặt. Miệng há thì nay đã nằm trong mặt; chỉ còn mép trái của môi khép chạm hoặc nhô qua đường cằm vài điểm ảnh ở 179,08 và 180,1–181.
- 42,9 s, nhẹ: Hai thẻ 'Tháng Ba, thư nhà sang tới nơi' và 'Ba tháng sau' nay nằm góc trên trái, thoáng, đọc tốt ở cỡ 640. Mỗi thẻ vẫn chạy cùng khoảng 1 giây với phụ đề lời mẹ ở mép dưới.
- 43,0 s, nhẹ: Thư gửi trong tháng Giêng, thư trả lời tới nơi trong tháng Ba: khá gấp cho đường biển hai chiều Pháp – Bắc Kỳ năm 1917. Lỗi cũ còn nguyên.
- 58,9 s, nhẹ: Thìn quay người trong đúng một khung: 58,833 còn hướng phải, áo bên trái khung hình; 58,875 đã lật hướng trái, áo sang bên phải. Chỉ hai khung sau nhát cắt 58,792 nên trông như giật. Sửa: bắt đầu cảnh ở hướng mới.
- 61,8 s, nhẹ: Câu 'Mười mấy bà mẹ đang đợi, tôi thì chỉ có một' chỉ cao hơn nhạc và tiếng động 9,4 dB, thấp nhất phim; câu trước đó 'Viết đi' 11,6 dB. Hai câu này cũng nhỏ hơn mặt bằng lời khoảng 4 dB. Chỉ là số đo. Sửa: hạ nhạc thêm 3–4 dB trong 59–64,5.
- 62,0 s, nhẹ: Lành không còn há miệng khi Thìn nói (62–65,1 miệng khép), nhưng vẫn giữ mắt mở to nhìn về phía trước chứ không nhìn Thìn ở 62–67,6. Dạng tương tự ở 98,5–103; ở 102,75–104,3 miệng hé mà không có lời.
- 68,5 s, nhẹ: Không có nhạc liền từ khoảng 68,5 đến 164 giây (43% phim). Có thể là chủ ý, nhưng các quãng không lời 81–86,5, 93–95, 102–109, 135–141,5 và 150–155,5 chỉ còn khoảng -38 đến -48 dBFS, loa điện thoại dễ như câm. Cần người nghe quyết định.
- 75,5 s, nhẹ: Cửa lán sập trong 3 khung (75,375–75,458), hé lại ở 75,5–75,583 với tấm ván không có thanh ngang và nắm cửa, tới 75,625 hai thứ ấy lại hiện. Cảnh tối nên khó nhận ra. Tiếng sập khớp đúng khung 75,458.
- 82,2 s, nhẹ: Đôi giày dưới giường (82,25–85,8) nhạt màu, có dây, còn giày Thìn đi ra cửa ở 70,6–73,7 là giày sẫm trơn. Các cọng rơm hình '>' trên thành giường vẫn trông như ký hiệu. Lỗi cũ còn nguyên.
- 85,8 s, nhẹ: Cảnh đôi 85,8–93,5 dài gần 8 giây, thân và tay hai người gần như đứng yên; Lành giữ một hướng nhìn sang trái. Lỗi cũ còn.
- 100,1 s, nhẹ: Bác Kèn đặt tay lên vai Lành (100,1–102,1): nõ tẩu vẽ đè lên cẳng tay ông, bóng dáng rối. Lỗi cũ còn nguyên.
- 125,2 s, nhẹ: Bác Kèn mở to mắt nhìn thẳng ra người xem ở 125,2–128,6 trong lúc Lành nói 'Bà cụ chỉ có mỗi anh ấy' ngay bên cạnh; ánh nhìn không nối với bạn diễn.
- 136,4 s, nhẹ: Lúc Lành nói 'Hết chiến tranh' xong và nép sau tờ giấy (136,4–137,2), mí mắt xếch và hẹp, đọc ra giận hơn là đau; tờ giấy che mất miệng. Bản cũ cũng vậy.
- 144,4 s, nhẹ: Giấy báo tử và con dấu của cơ quan Pháp viết bằng tiếng Việt (144,4–164). Là quy ước cho dễ hiểu, nhưng nên có một dòng tiếng Pháp nhỏ hoặc ghi chú. Lỗi cũ còn nguyên.
- 191,1 s, nhẹ: Câu cú lật 'Trước cả lá thư đầu tiên' máy nhận dạng kém đi: CER 0,421 (bản 74 điểm là 0,263), nghe thành 'Chức cả là thư đầu kia'. Các câu yếu khác: 109,22 'Mẹ ơi, con vẫn khỏe' 0,286; 173,43 câu của mẹ 0,280; 194,35 'Cô Gấm ơi…' 0,273; 32,77 'Có thịt hôm nào?' 0,250; 207,56 0,231. Trung bình cả phim 0,098, bằng bản cũ. Là số đo máy, có phụ đề đỡ, cần người nghe xác nhận.
- 195,0 s, nhẹ: Cô Gấm mày xếch, miệng trễ suốt 195–206,7, đọc ra cau có hơn là ngậm ngùi; ở 199,5–202,6 cô nhìn ra phía trước chứ không nhìn anh đưa thư hay lá thư. Bản cũ cũng vậy. Sửa: hạ đầu mày trong, cho mắt theo lá thư.
- 204,4 s, nhẹ: Cất thư đã hết lỗi nhảy khung: thư rời tay rồi trượt xuống hòm trong khoảng 12 khung (204,4–205). Còn hơi máy vì bàn tay đứng yên trong lúc thư tự đi.

Cách chấm: Tách khung từ đúng tệp MP4 có mã băm trên, chấm lại từ đầu; phiếu ff4664297e43 (74 điểm) chỉ dùng để dò từng lỗi cũ, có mở song song bản WW1-01_v74.mp4 để so. Xem toàn phim ở 1 khung/giây; xem bốn khung quanh từng nhát cắt trong 40 nhát; xem 2–24 khung/giây ở hai lần gấp thư, thẻ chữ, Thìn đi vòng bàn, khoác áo, cửa, chuyển cảnh tuyết, đặt tay lên vai, viết thư, khoanh ngày, đóng dấu, trao thư, cất thư, hai cảnh cuối. So khung liền kề toàn phim bằng máy để tìm chỗ nhảy hình rồi xem lại bằng mắt. Xem cỡ 640 điểm ảnh có ghép phụ đề ở 24 thời điểm. Lỗi trong phiếu cũ đã hết: chân người đưa thư xuyên hòm (lỗi chặn; nay 194,4–197,0 anh đứng sau hòm, nắp và thân hòm che chân trước, thư cũng đi sau nắp); đổi áo trong một khung và mất tay; Lành há miệng suốt câu của Thìn; bút và ván của cô Gấm biến mất; khung đầu sau nhát cắt còn dáng cũ; tờ thư đóng dấu thiếu ngày và vòng khoanh; thẻ chữ đè lên người; vết dấu hiện sai lúc. Đã đỡ còn mức nhẹ: môi thò ngoài cằm, áo thợ như váy, chói tuyết (đỉnh sáng trung bình 198 thay cho 231, một lần). Hết một nửa: thư vào hòm. Còn nguyên: độ sáng mặt Thìn và các lỗi nhẹ ghi ở trên. Chớp sáng: phép tính riêng, chia khung thành ô 20x20, phần khung đổi sáng từ ba cặp trở lên trong một giây lớn nhất 5,75%, nên không ghi lỗi chặn. Đây là cách tính của tôi, không phải phép kiểm chuẩn. Âm thanh chỉ đo số, tôi không nghe được: độ to chung -15,0 LUFS, đỉnh thật -1,5 dBFS, LRA 13,4 LU; lời cao hơn nhạc và tiếng động trung vị 15,9 dB, thấp nhất 9,4 dB (câu 61,79), đo từ các stem, stem mix khớp tiếng trong MP4 với hệ số tương quan 0,9998; đọc review/heard.json và audio.png. Tiếng đóng dấu (161,958) và tiếng cửa (75,458) trùng đúng khung chạm. Điểm lời và âm vì vậy là tạm, giữ bằng phiếu cũ: dấu giọng, độ hay của giọng và nhạc, quãng lặng cần người nghe. Khớp miệng chỉ kiểm bằng hình ở một số câu. Không thấy máu me, vũ khí hay chiến thuật, không thấy chữ sai chính tả trên hình; dòng 'Nhân vật và thư từ hư cấu trên nền lịch sử có thật' đọc được. Chi tiết lịch sử chấm theo hiểu biết chung, chưa đối chiếu nguồn. QA kỹ thuật của máy ghi riêng, không cộng vào điểm. Không có lỗi chặn và điểm trên ngưỡng 70 của tác nhân, dưới mốc 85 của người. Chờ người duyệt.

### CQ-01

- 28,1 s, vừa: Mặc bước qua kho ngay trên đống bao thóc (28.1-29.4, khung 28.5): giày vẽ đè lên lớp bao dưới cùng và cao hơn đáy đống bao, trông như giẫm lên bao hoặc đi xuyên qua bao; ở bề ngang 640 vẫn thấy. Không xếp lỗi chặn vì nhân vật nhỏ, chân không bị bao che hay cắt. Gợi ý: hạ đường đi xuống thấp hơn đáy đống bao hoặc dời đống bao ra sau.
- 129,2 s, vừa: Vẫn còn quay người bằng lật gương trong đúng một khung: Khuyến 129.20-129.25, người mẹ địu con 10.28-10.32, chú vác thừng 74.29-74.33 (cuộn thừng nhảy sang vai kia), đầu Mặc 35.91-35.95. Gợi ý: thêm 2-4 khung quay, đầu quay trước, giữ cuộn thừng đúng vai.
- 47,0 s, vừa: Hứa đứng gần như yên và nhắm mắt lâu ngay khi đang nói (41.6-42.7, 47.3-48.8, 50.0-51.1), đúng những câu nặng nhất của ông. Gợi ý: mở mắt nhìn Mặc ở chữ chốt, thêm một cử động tay hoặc đầu.
- 95,5 s, vừa: Váy bà Lựu khi ngồi giờ là khối liền nhưng cứng như hộp: cảnh ăn 88.5-109 mép trên và gấu cắt thẳng, có khe nhọn giữa hông và gối, hông cao hơn chiếu nên đọc ra ngồi xổm; cảnh quỳ 163.5-181 cạnh trước váy cắt thẳng đứng, sau cạnh ấy lòi ra hai mẩu tròn tối (khung 176.0), váy che một đầu thẻ và gối Mặc. Gợi ý: bo cong phần gối, cho váy phủ xuống sàn.
- 138,0 s, nhẹ: Khuyến giữ nguyên một dáng và nhìn về phía Mặc suốt lúc bà Lựu nói với anh (137.7-143.3); tới sau cắt cảnh 143.4 mới quay lại.
- 13,2 s, nhẹ: Người mẹ địu con đang quay trái (13.0), sau cắt cảnh lại quay phải (13.2), rồi gần như yên tới khoảng 22 giây.
- 34,0 s, nhẹ: Đầu nghiêng quá mức so với cổ: Hứa 34.05 và 123.0 (đầu gần nằm ngang), bà Lựu 105.3-105.9 (khăn xô, lộ mảng tóc xám).
- 3,0 s, nhẹ: Trong hàng người mở đầu có hai ông cụ cùng một mẫu, chỉ khác màu áo và gậy, đứng cách nhau hai người (khung 3.0); dễ nhận ra là bản sao.
- 53,1 s, nhẹ: Vòng chuôi dao chạm cằm Mặc khi khắc (khung 53.15); chỉ là nét chồng 2D.
- 64,7 s, nhẹ: Cận khắc: vết khía sáng đã có sẵn trên thẻ từ khung đầu 64.66, lưỡi dao tới khoảng 65.0 mới chạm. Thẻ nằm phẳng trên mặt gỗ ở cận này trong khi các cảnh rộng trước và sau đều đặt trên đùi.
- 73,7 s, nhẹ: Bàn tay người mẹ với tới chọc sát cổ, hàm bà Lựu (73.25-74.3), chưa ra cái vỗ vai. Ở 75.3-76.9 cẳng tay cô dựng thẳng trước mặt khi quệt mắt, bắp tay rất ngắn.
- 92,0 s, nhẹ: Suốt bữa ăn 88-109 không ai chạm vào bát hay đũa, dù có câu "Cháu ăn đi".
- 163,1 s, nhẹ: Bà Lựu quỳ xuống giờ đủ chậm (162.7-163.7), nhưng giữa chừng 163.0-163.3 bà chỉ còn chạm đất bằng hai mũi giày, gối và hông treo lưng chừng.
- 186,9 s, nhẹ: Vệt cong tối mờ ở góc phải dưới (183.5-187.1) to dần khi máy lia, không rõ là quai giỏ hay cành cây; dễ tưởng lỗi hình.
- 195,3 s, nhẹ: Gậy của Tảo vung ngang ra sau khi em dang tay (195.0-196.4), hút mắt khỏi câu hỏi; ở cảnh cuối 202-212 em không còn gậy.
- 205,4 s, nhẹ: Hạt thóc giờ rơi đúng từ bàn tay, nhưng tay Tảo tối gần như chìm vào nền và em nhìn thẳng ra người xem thay vì nhìn giỏ hay Mặc; cỡ cảnh rộng nên hành động chốt phim nhỏ trên điện thoại. Gợi ý: sáng viền bàn tay, cho em nhìn xuống giỏ.
- 110,0 s, nhẹ: Phụ đề ngắt dòng giữa cụm từ: "Ba trăm với ba nghìn chỉ / hơn nhau" (57.11), "Hôm / nay" (110.03), "dậy / sớm" (138.05), "thằng bé / coi kho" (177.13); câu "Số thật mới lạ." (117.06) chỉ hiện 0,92 giây.
- 94,7 s, nhẹ: Người xem lần đầu có thể không hiểu "Nó đi Trường Bình" là đi trận và không về; ngoài Thạch, không nhân vật nào được gọi tên trong lời.
- 72,8 s, nhẹ: Máy nghe lại sai nhiều ở 72.80 (CER 0,36), 89.89 (0,30), 146.68 (0,29), 131.81 (0,28), 127.12 (0,24), 61.04 (0,22). Phần lớn là thanh điệu và phụ âm đầu, chưa kết luận là lỗi giọng; cần người nghe lại, nhất là "Ba nghìn!" vì là cú chuyển của truyện.
- 98,9 s, nhẹ: Một số câu nhỏ hơn mặt bằng lời khoảng 4 dB (RMS -20 đến -21 so với -16 đến -17): 57.11, 94.71, 98.86, 117.06, 144.21, 169.75, 193.77, 199.29. Không bị che, có thể chủ ý nói khẽ, nhưng loa điện thoại dễ hụt; cần người nghe.

Cách chấm: Kiểm sha256 khớp trước khi chấm. Chấm lại từ đầu; phiếu bản b8a12f128e07 chỉ dùng để đối chiếu từng lỗi cũ. Xem gói ảnh rút sẵn (shots, motion, phone), rồi tự rút dải khung từ chính MP4 bằng ffmpeg phủ cả phim (2-24 khung/giây, dày hơn ở chỗ chạm, cầm, khắc, quay người, quỳ, đổ thóc, chuyển cảnh) và khung đơn phóng to. Xem ở bề ngang 640 qua ảnh phone và năm khung tự rút; đọc phụ đề như người xem lần đầu. Phụ đề là luồng rời, không ghi cứng lên hình. Khớp miệng: đối chiếu mức âm với khung ở 8 khung/giây tại bốn đoạn thấy rõ miệng (73.0, 156.2, 174.0, 194.2), lệch thấy được không quá khoảng 0,1 giây. Âm thanh đo bằng máy: ebur128 -15,1 LUFS, LRA 9,7 LU, đỉnh thật -1,4 dBFS; silencedetect -45 dB (lặng 135.5-137.3, 159.3-160.2 và đuôi 211.8-212.4); lời cao hơn tổng nhạc và tiếng động ít nhất 10 dB ở mọi câu (tính từ stems); tiếng đổ thóc 187.3-193.3 RMS -23,0 dB so với câu Tảo ngay sau -20,6 dB; cao độ F0 trung vị từng giọng; heard.json (CER trung bình 0,128, đủ 38 câu). Tôi KHÔNG nghe bằng tai người và không xem phim chạy liên tục, chỉ xem khung và dải khung; điểm lời và âm dựa trên số đo, còn thanh điệu, cảm xúc giọng và nhịp thật cần người nghe, người xem. Khi tra cách viết tên nhân vật có lướt thấy vài dòng mã dựng cảnh, không dùng để chấm. Đây là điểm của tác nhân, không thay điểm của người.

### WW3-01

- 125,6 s, vừa: Bà Tuyến xuất hiện bằng cắt cứng, đứng đúng chỗ ông Bạch vừa đứng, không có lối vào và không ai gọi tên; ông Bạch biến khỏi khung rồi tới 144,2 s lại ở phía phải đám đông. Người xem lần đầu phải tự đoán đây là ai. Gợi ý: thêm khoảng nửa giây bà bước ra từ đám đông, hoặc để ông Bạch/An gọi tên bà.
- 98,6 s, vừa: Nhảy thời gian hai tuần chỉ có hiệu ứng nhiễu sóng, không có chữ; tới 114,1 s mới biết qua lời An. Lần nhảy sau lại có chữ 'Hai đêm sau'. Gợi ý: thêm chữ 'Hai tuần sau' cùng kiểu.
- 174,1 s, vừa: Khôi đếm 'Ba nghìn bốn trăm hai… ba' không ai giải thích; rồi 'Giữ ca tám giờ… tay mỏi rồi' trong khi cần đang ở vị trí trên và đèn bên anh đang sáng, tới 195,5 s mới gạt xuống. Đoạn trả ơn quan trọng nhất phải tự suy luận. Gợi ý: cho thấy đồng hồ gần tám giờ, hoặc thêm một câu ngắn kiểu 'tôi đếm giây chờ tám giờ'.
- 187,2 s, vừa: Ống nghe của Khôi nhảy góc trong đúng một khung hình: đầu nói từ sát vai (khung 187,17) sang sát cằm (187,21), rồi nhảy ngược lại giữa 187,63 và 187,67. Tay vẫn nắm ống nên không phải vật lơ lửng, nhưng thấy giật. Gợi ý: nội suy góc ống nghe qua 3–5 khung khi đầu quay.
- 49,3 s, vừa: Khôi nghiêng đầu mạnh, bàn tay và đầu dưới ống nghe che một phần tới gần hết miệng đúng lúc nói 'Ga tôi... biển rơi mất rồi' (49,3–49,7 s); lặp lại quanh 60,8 và 66,4–67 s. Trên điện thoại gần như mất khẩu hình. Gợi ý: hạ ống nghe hoặc giảm góc nghiêng khi đang nói.
- 198,9 s, vừa: Câu then chốt 'Tám giờ rồi ông ơi. Đèn về.' đi sát nhạc: mức nhạc ngay trước câu khoảng -17 đến -25 dBFS, câu nói -16,3 dBFS; máy nhận dạng sai 47% ký tự. Chưa kết luận là lỗi giọng, cần tai người xác nhận. Gợi ý: hạ nhạc 4–6 dB trước câu này.
- 149,5 s, vừa: Nhiều cảnh rất tối: YAVG chỉ 53–65 trên thang 16–235 ở 149,5–152,5, 165,3–173 và 202,5–211,9 s. Có chủ ý theo chuyện, nhưng màn điện thoại ngoài sáng sẽ khó thấy mặt và tay. Gợi ý: nâng sáng mặt và viền sáng nhân vật, giữ nền tối.
- 0,0 s, nhẹ: Cảnh rộng (0–11, 22–26, 144–148, 151,6–155 s): nhân vật nhỏ, một phần ba dưới là sàn trống; ở 640 px mặt rất nhỏ. Tiêu đề 1–10,5 s đè lên chân nhân vật, dòng nhãn giả tưởng chữ mảnh.
- 118,5 s, nhẹ: Ông Bạch ngửa/nghiêng đầu khoảng 35 độ, mũ hất theo (118,5–120,3 s; cũng thấy ở 20,4–20,8 s), quá tay so với giọng tỉnh khô của câu.
- 42,0 s, nhẹ: Khôi đứng gần như một thế suốt 42–60 và 77–82 s, bàn tay còn lại khuất sau thân; mặt diễn tốt nhưng thân ít đổi.
- 131,0 s, nhẹ: Sổ đỏ của bà Tuyến đổi bên giữa hai góc máy (bên phải màn hình ở 125,6 s, bên trái ở góc ngược), tạo cảm giác đổi tay.
- 113,7 s, nhẹ: Hộp đàn che gần hết mặt người mẹ ôm con ở mép phải khung, 113,7–117 s.
- 160,7 s, nhẹ: Các câu nhỏ 'Cô ơi, chú Khôi giận mình à?', 'Vì sao?' và hai câu đếm số ở -20 đến -23 dBFS, thấp hơn mặt bằng lời (-15 đến -18) khoảng 4–6 dB; loa điện thoại có thể hụt.
- 103,9 s, nhẹ: Âm xì của ông Bạch mạnh ở 4–9 kHz tại 'xưa', 'suốt', 'sang' (104,3–105,6 s). Gợi ý: khử xì nhẹ.
- 49,9 s, nhẹ: Phụ đề ngắt dòng giữa con số 'một trăm / ba người với một con vẹt'.

Cách chấm: Kiểm sha256 trước khi chấm. Xem gói review (shots, motion, phone, audio.png, heard.json) và phụ đề. Tự rút 2.543 khung ở 12 khung/giây từ MP4, xem vài trăm khung qua các bảng ghép ở những chỗ nghi ngờ, và rút khung liền 24 khung/giây phóng to ở 49,0; 184,2; 187,0 và 187,55 s. Đo độ sáng bằng signalstats. Khẩu hình chỉ đối chiếu với mức âm ở 3 đoạn (16,6–21,9; 134,4–138,4; 183,5–188,3 s), khớp trong khoảng 1 khung 12 fps. Mục lời và âm chấm bằng ebur128 (-15,1 LUFS, LRA 8,0 LU, đỉnh thật -1,6 dBFS), astats, silencedetect, phổ và lời nhận dạng lại (CER trung bình 0,121); tôi KHÔNG nghe bằng tai người, nên giọng, thanh điệu, cảm xúc giọng và độ hay của nhạc cần người nghe xác nhận. Đây là điểm của tác nhân, không thay điểm duyệt của người.

## Chấm độc lập kho tài sản mở rộng

Tác nhân không tham gia làm tài sản chấm từng mã trên khung dựng lại; mã đã sửa được chấm lại, lấy điểm lượt sau cùng. 400 mã lõi không nằm trong bảng vì đã dùng và chấm qua ba đoạn thử. Tiếng động, nhạc và giọng chưa ai nghe, chỉ có số đo máy.

| Nhóm | Số mã | Trung bình | Thấp nhất | Dưới 70 | Lỗi chặn | Chấm lại |
| --- | --- | --- | --- | --- | --- | --- |
| BG | 89 | 88,2 | 81 | 0 | 0 | 30 |
| CAM | 42 | 80,4 | 70 | 0 | 0 | 4 |
| CHR | 116 | 80,3 | 70 | 0 | 0 | 11 |
| MOT | 176 | 78,8 | 70 | 0 | 0 | 63 |
| PRP | 120 | 80,2 | 70 | 0 | 0 | 5 |
| TPL | 28 | 85,1 | 80 | 0 | 0 | 11 |
| VFX | 90 | 82,1 | 70 | 0 | 0 | 17 |
| WPN | 120 | 80,6 | 71 | 0 | 0 | 18 |

### Mã dưới 75 điểm: dùng được nhưng nên chọn khung hoặc kèm đạo cụ

- HC-CAM-025 (70): Nay cố định thật, đúng tên; chỉ còn ba cú cộp dọc cỡ 5 tới 8 px. Gần như không phải một cú máy, sống nhờ người và thước trong cảnh.
- HC-CAM-038 (70): Chỉ đẩy ngang 32 px, lắc 1,4 độ: ở điện thoại gần như không thấy. Nên tăng gấp rưỡi.
- HC-CAM-045 (70): Nhìn ra đẩy vào chậm có hai nấc nhỏ, gần 001; nên tăng nấc ray để ra tàu.
- HC-CAM-052 (70): Trễ rồi bắt kịp chỉ thấy khi có người đang đi trong khung; đứng yên thì mơ hồ.
- HC-CAM-023 (72): Một lần xem chỉ là trượt rồi cúi, gần 019 và 059; ý "ba lần kể" chỉ có khi dùng đủ ba cỡ máy.
- HC-CAM-032 (72): Đứng yên hai phần ba thời gian rồi khẽ ngoái: đúng ý nhưng dễ tưởng lỗi nếu cỡ máy dưới 5 giây.
- HC-CAM-036 (74): Trái, giữa, phải, giữa đều nhau: đọc được khi có rèm ở giữa.
- HC-CHR-059 (70): Đọc được người gác; vạt mũ hai bên như tai nghe, bó phù như bó củi: nên cho phù khía răng rõ hơn.
- HC-CHR-077 (71): Xách thùng vữa rõ; bay giắt lưng gần như không thấy và nét nữ mờ, nên kéo bay ra khỏi tạp dề.
- HC-CHR-109 (71): Áo người lớn quá gối rõ; tóc răng cưa đều như bánh răng, nên cho lọn không đều.
- HC-CHR-125 (71): Áo rộng, sổ kẹp nách rõ; chìa khóa đeo cổ trong tên bị sổ che hẳn, chỉ còn dây.
- HC-CHR-066 (72): Tóc cắt sát và áo lính rõ; khăn chàm ở cổ tay giống chiếc găng rủ, nên cho hai đuôi khăn bay ra.
- HC-CHR-057 (73): Cặp cao/thấp phân biệt tốt; dáng 0 không giáp, không khăn nên khó nhận là lính Tần.
- HC-CHR-073 (73): Khăn chàm rất đẹp; mắt đục là đĩa xanh viền đậm nên giống kính một mắt, nên bỏ viền.
- HC-CHR-075 (73): Áo choàng sang trọng rõ; túi giấy tờ có nắp tam giác y hệt phong bì hiện đại, nên đổi thành ống/túi da buộc dây.
- HC-CHR-100 (73): Chăn thành áo choàng mở, vòng vỏ ốc rõ. Còn nhược: ngồi đất (009) mông váy thò thấp hơn bàn chân vài px, ngồi xổm (007) viền chăn gập thành vệt đỏ giữa lưng.
- HC-CHR-101 (73): Khăn quấn trán, dây lưng thợ rõ; ở cận bút mực chọc ngang trán thay vì giắt tai.
- HC-CHR-053 (74): Bàn gỗ đeo ngực rất hay; ở cận mặt bút cài tai nằm ngang trán, nên lùi về sau tai.
- HC-CHR-097 (74): Ống tay ghim lên trình bày tôn trọng; ở cỡ nhỏ như cánh tay cụt phồng, nên để ống tay dẹt gấp có ghim rõ.
- HC-CHR-102 (74): Cao lêu nghêu, tạp dề mộc rõ; bút ở trán và chỏm tóc như móc câu.
- HC-CHR-105 (74): Cổ áo trắng tốt; tóc tết vòng nhìn như mũ len/bờ đê, nên thêm múi bện.
- HC-MOT-129 (70): Năm cử chỉ đều nhỏ, ở 640 px chỉ thấy vặn vẹo tay.
- HC-MOT-220 (70): Cần bánh; gần 202.
- HC-MOT-076 (71): Hết lật khuỷu nhưng đọc ra đẩy hơn là kéo; chỉ rõ khi có dây.
- HC-MOT-065 (72): Khuỷu hết lật, vung lùi rộng hơn. Tay không vẫn đọc ra "đẩy"; chỉ rõ khi có vồ và chuông.
- HC-MOT-067 (72): Nhịp kéo chỉ và cúi cắn đọc được; cỡ điện thoại hơi nhỏ, cần mảnh vải.
- HC-MOT-093 (72): Động tác sạch, hết lật; chỉ rõ khi có đạo cụ.
- HC-MOT-094 (72): Đi vòng, ngoái xuống; gần 107 và 146 vì tay bất động phía trước.
- HC-MOT-100 (72): Gõ và vuốt mộng nhỏ, cần vật.
- HC-MOT-102 (72): Dừng tay giữa không trung đọc được; gần nghĩa với 112, 212.
- HC-MOT-109 (72): Hết lật; chỉ rõ khi có tường mang dấu tay.
- HC-MOT-128 (72): Tô chì nhỏ, gần 085 và 093.
- HC-MOT-151 (72): Cần nạng; gần 020.
- HC-MOT-159 (72): Quạt bếp nhỏ, cần quạt.
- HC-MOT-161 (72): Múc, chìa bát, cần muôi và bát.
- HC-MOT-163 (72): Lau rất lâu: đúng, ít biến hóa.
- HC-MOT-190 (72): Cần đứa trẻ mới ra che chở.
- HC-MOT-213 (72): Tay duỗi thẳng, chưa ra gõ; nên gập cổ tay và gõ hai nhịp.
- HC-MOT-218 (72): Cần diêm và lửa.
- HC-MOT-231 (72): Đứng hình quá nhẹ, nên giật nhỏ rồi khóa.
- HC-MOT-071 (73): Dò từng thẻ đọc ra "đọc", nhưng tay áo che mất đầu ngón đang lướt.
- HC-MOT-116 (73): Vụng về đọc được, "ngón tay ra hiệu" thì khung xương không có ngón.
- HC-MOT-118 (73): Ra người chạy lom khom, sạch; không thấy cú lách qua khe nên phải có khe trong cảnh.
- HC-MOT-069 (74): Cẳng tay hết giật, ba nhịp xúc, hất, chuyền tách được. Cần xẻng và sọt.
- HC-MOT-097 (74): Chèo rồi dừng nghe, cần mái chèo.
- HC-MOT-098 (74): Đẩy sào, ngả người đọc được, cần mái chèo.
- HC-MOT-101 (74): Kể bằng tay, chân đứng yên: đúng, hơi chung chung.
- HC-MOT-111 (74): Tay không thì đoán gõ máy chữ; chân đạp nhỏ, cần máy khâu.
- HC-MOT-117 (74): Nhấc nhẹ hai tay, cần que và giấy.
- HC-MOT-121 (74): Vắt xoắn đọc được, cần tấm ga.
- HC-MOT-123 (74): Hết giật, động tác đọc được.
- HC-MOT-124 (74): Lật ghế đọc được, cần ghế.
- HC-MOT-165 (74): Hết lật (8 xuống 0), chỗ nối vòng hết khựng.
- HC-MOT-166 (74): Thắt nút nhỏ, đọc được khi có dây.
- HC-MOT-173 (74): Xắt rau được, nếm trộm nhỏ.
- HC-MOT-183 (74): Khoác áo cần người nhận mới rõ.
- HC-PRP-116 (70): Chuỗi nút đếm ngày rối như lưới, cùng tông nền; nên ít vòng hơn, nút to hơn.
- HC-PRP-060 (71): Sách gáy da có nắp gập đứng thành hàng nên nhìn như dãy phong bì; nên mở một cuốn ra ở mặc định.
- HC-PRP-066 (71): Đai dệt soi ngược xuống chậu nước thông minh nhưng khung, chậu, quả nặng chồng nhau khó hiểu; nên bỏ bớt quả nặng.
- HC-PRP-051 (72): Dép rơm và lược đúng thời nhưng nhỏ, bẹt trên nền; cần cận cảnh.
- HC-PRP-082 (72): Túi bùa đỏ dây trắng đúng dáng nhưng nhỏ và sẫm, dễ nhầm lồng đèn hoặc thẻ gỗ khi xem điện thoại.
- HC-PRP-067 (73): Mõ ba thanh đúng tư liệu; ở cỡ nhỏ giống bàn chải hoặc mái chèo, nên hé góc xòe lớn hơn.
- HC-PRP-133 (73): Quạ tốt; bồ câu bay chỉ có một cánh bầu dục dựng đứng như lá, nên thêm cánh sau và lông sơ cấp.
- HC-PRP-052 (74): Then cổng bọc sắt chắc; chùm phù treo giữa then hơi lẫn hai ý trong một hình.
- HC-PRP-057 (74): Khăn chàm ba cá đẹp; kỹ thuật in sáp ong thế kỷ 13 vẫn chưa có nguồn, nên ghi rõ là phỏng đoán.
- HC-PRP-095 (74): Rèm xanh sạch; bản mặc định chỉ là tấm rèm trơn, ý sáu độ dài phải nhờ tham số.
- HC-PRP-097 (74): Khúc bạch dương có nút gỗ; khi ôm ngang dễ nhầm cuộn giấy hoặc ống phóng, nên ngắn lại và thêm vân vỏ.
- HC-PRP-117 (74): Mặt đồng hồ rất rõ; miếng tường đỡ làm nó giống đồng hồ cây đứng, cảnh thật nên vach=False.
- HC-PRP-118 (74): Ổ cắm số ba có phích vàng thấy được; bát cháo, xô, cây lau dồn sát nhau.
- HC-VFX-042 (70): Nay đúng ý: phấn trắng trôi từng vệt, lộ màu da, vũng nước đục dưới chân. Chỉ thấy được từ cỡ MCU trở vào, ở cỡ rộng mất hẳn; lớp phấn đè lên lọn tóc bên má thành mảng xám.
- HC-VFX-056 (72): Hai dòng hai màu đọc được; chữ nhỏ và nghiêng, nên to thêm khoảng 20%.
- HC-VFX-044 (74): Hơi thở thừa đã hết, tuyết gom vào quầng đèn. Cận cảnh hạt tuyết vẫn là thanh ngắn đầu tròn, đè lên mặt người.
- HC-WPN-072 (71): Ba lô và đèn pin rõ; băng tay giống cái vòng, cột đổ giống tấm ván; nên bớt chồng.
- HC-WPN-031 (73): Đẹp, dấu tay rõ; nhìn trơ dễ tưởng lều vải, cần thoại hoặc thêm miệng vỏ khí cầu.
- HC-WPN-098 (73): Hình đẹp, đúng tên, nhưng NEED_MAP gán cho câu CQ-05 cần kích nghi lễ cán quấn vải. Sửa bảng nối: CQ-05 dùng 097 hoặc làm mã kích quấn vải.
- HC-WPN-099 (73): Xe đẹp, đúng tên, nhưng NEED_MAP gán cho câu CQ-07 cần mộc xếp chân tường và giáo dựng hàng. Sửa bảng nối: CQ-07 dùng 098, thêm 097.
- HC-WPN-106 (73): Vách nỏ và vệt trống rất hay, không cơ cấu, nhưng NEED_MAP gán cho câu CQ-06 cần giá giáo trước huyện đình. Sửa bảng nối: CQ-06 dùng 105.
- HC-WPN-067 (74): Bóng lớn ấn tượng; cổ và chân trước dính nhau nên thế quỳ khó đọc, dễ tưởng con bọ.
