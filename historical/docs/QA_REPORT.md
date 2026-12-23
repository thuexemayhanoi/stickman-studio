# QA ba đoạn thử và kho tài sản

Sinh tự động bằng `python -m historical.qa.report` từ `qa/evidence/trials/`. Mỗi bảng chỉ nói về đúng file MP4 có SHA-256 ghi dưới đây.

## Tình trạng

| Đoạn | SHA-256 | Dài | QA kỹ thuật (máy đo) | Tác nhân QA độc lập | Người duyệt |
| --- | --- | --- | --- | --- | --- |
| WW1-01 | `d7017e3b782bf004…` | 215,8 giây | 16/16 | 77/100, không lỗi chặn | **CHỜ NGƯỜI DUYỆT** |
| CQ-01 | `e68fb8c59e02cd37…` | 212,4 giây | 17/17 | 79/100, không lỗi chặn | **CHỜ NGƯỜI DUYỆT** |
| WW3-01 | `b4e95e201a02cf62…` | 211,9 giây | 16/16 | 78/100, không lỗi chặn | **CHỜ NGƯỜI DUYỆT** |

Điểm của tác nhân là máy chấm: xem khung hình và số đo âm thanh, không nghe được như người. Điểm này chỉ quyết định việc đẩy và hợp nhất mã. Chưa có người duyệt thì chưa đoạn nào được ghi "Đạt".

## Điểm từng mục của tác nhân QA độc lập

| Mục | Tối đa | WW1-01 | CQ-01 | WW3-01 |
| --- | --- | --- | --- | --- |
| Kể chuyện và nhịp | 20 | 17 | 17 | 15 |
| Diễn xuất | 15 | 10 | 11 | 11 |
| Nhận ra nhân vật | 10 | 8 | 8 | 8 |
| Bối cảnh, ánh sáng, máy quay | 15 | 12 | 12 | 13 |
| Bố cục điện thoại | 10 | 8 | 8 | 7 |
| Lời và khẩu hình | 10 | 7 | 7 | 7 |
| Nhạc, tiếng động, khoảng lặng | 10 | 7 | 8 | 8 |
| Nhất quán lịch sử | 10 | 8 | 8 | 9 |

## Benchmark thật trên máy này

| Đoạn | Máy | Tiến trình | Khung | Thời gian dựng | So với thời lượng phim | ms/khung/tiến trình | RAM đỉnh | MP4 | Tải máy trước khi chạy |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| WW1-01 | 4 vCPU 2.30GHz, 15,7 GB, không GPU | 4 | 5180 | 12,0 phút | 3,3 lần | 527 | 2,66 GB | 144,9 MB | 4,2 |
| CQ-01 (máy đang bận việc khác) | 4 vCPU 2.30GHz, 15,7 GB, không GPU | 3 | 5097 | 21,0 phút | 6,0 lần | 714 | 2,07 GB | 143,4 MB | 6,8 |
| WW3-01 | 4 vCPU 2.30GHz, 15,7 GB, không GPU | 4 | 5085 | 11,9 phút | 3,4 lần | 537 | 2,51 GB | 145,6 MB | 4,0 |
| CQ-01, bản trước | 4 vCPU 2.30GHz, 15,7 GB, không GPU | 4 | 5097 | 11,6 phút | 3,3 lần | 519 | 2,68 GB | 142,9 MB | 5,1 |

Số đo dựng đủ từ đầu, không dùng lại khúc cũ. Không suy từ benchmark Shorts. Lời thoại lấy từ kho đệm nên thời gian đọc giọng không nằm trong số này. Tải máy là trung bình một phút ngay trước khi chạy. Dòng ghi "máy đang bận việc khác" được dựng ở mức ưu tiên thấp trong lúc máy còn dựng và kiểm tài sản, nên chậm hơn khả năng thật; khi đó lấy dòng "bản trước" cùng phim làm số tham chiếu (đo lúc không chạy việc nặng nào khác, trên MP4 có sha256 khác).

## QA kỹ thuật từng đoạn

### WW1-01

- h264 1920x1080 24/1 yuv420p bt709, aac 48000 2ch, 5180 khung, 5,37 Mbps, 144,9 MB
- Độ lớn -15,1 LUFS, đỉnh thật -1,5 dBTP; lời cao hơn nhạc ít nhất 14,0 dB (đo trên 17 đoạn có nhạc nền)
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

- 58,4 s, vừa: Khoác áo: từ 58,375 sang 58,417 chiếc áo Thìn đang cầm bị thay trong một khung bằng hình áo khác, sáng hơn, đã nằm trên lưng Lành; hai khung 58,417 và 58,458 thấy cả hai chiếc áo cùng lúc, bàn tay Thìn khuất hẳn, rồi mới cắt ở 58,5. Sửa: ẩn áo cũ đúng khung áo mới hiện, thêm 3–4 khung áo được nhấc lên theo tay, hoặc đổi áo đúng khung cắt cảnh.
- 59,0 s, vừa: Lành há miệng giữ nguyên một hình từ khoảng 59,0 đến 63,2 (hơn 4 giây) trong khi người nói là Thìn (59,75–62,41). Trên điện thoại dễ tưởng Lành đang nói, và làm cứng đúng nhịp tình cảm. Sửa: ngạc nhiên 0,4–0,6 giây rồi khép miệng, chuyển mắt và mày.
- 63,1 s, vừa: Mặt Thìn đang sáng cam ở 62,9–63,0, sang cỡ cảnh 63,13–65,54 tối thành nâu sẫm, tới 65,54 sáng lại; nguồn đèn trong cảnh không đổi. Sửa: dùng cùng mức sáng nhân vật cho ba cỡ cảnh.
- 189,2 s, vừa: Cắt từ trung cận sang trung cảnh: bút và tấm kê giấy trên tay cô Gấm (còn ở 189,125) biến mất ở 189,167; khung đầu tay vẫn ở dáng cầm bút nhưng rỗng, khung sau 189,208 nhảy sang dáng đặt tay lên đùi. Sửa: giữ bút và tấm kê trong cảnh sau, hoặc cho cô đặt xuống trước khi cắt.
- 192,7 s, vừa: Khung đầu tiên sau cắt cảnh còn giữ dáng cũ rồi nhảy sang dáng mới ở khung kế: 18,25; 52,08; 189,17; 192,71; 202,38; 205,71. Rõ nhất ở 192,708 sang 192,75: đầu và nón cô Gấm xoay mạnh trong một khung. Sửa: tính dáng của cảnh mới ngay từ khung đầu, không nội suy từ cảnh trước.
- 200,1 s, vừa: Cất thư vào hòm: từ 200,042 sang 200,083 lá thư nhảy khoảng 100 điểm ảnh sang phải và chui vào sau mép hòm trong một khung, bàn tay đứng yên. Sửa: cho thư trượt theo tay 4–6 khung rồi mới buông.
- 13,5 s, vừa: Hàng thợ chờ viết thư (0–22 giây, rõ nhất 12–18): áo thắt eo, vạt xòe xếp nếp, nhìn ra váy nữ; ba mẫu người lặp lại chỉ đổi màu. Làm mờ ý 'lính thợ nam' ngay cảnh mở đầu. Sửa: vạt áo thẳng, bỏ nếp xếp, thêm khác biệt vóc dáng.
- 186,8 s, vừa: Câu cú lật 'Trước cả lá thư đầu tiên' bị máy nhận dạng sai nặng trên bản trộn (CER 0,474), dù lời cao hơn nền 15,2 dB nên nhiều khả năng do phát âm chứ không do nhạc che. Cũng yếu: 107,2 (0,429) và 190,0 (0,318). Đây là số đo máy, cần người nghe xác nhận. Sửa nếu đúng: thu lại ba câu, đọc chậm hơn.
- 66,5 s, nhẹ: Không có nhạc liên tục khoảng 66,5–162 giây (chừng 44% phim). Có thể là chủ ý từ lúc Thìn đi đến khi thư hồi âm về, nhưng các quãng không lời như 80–84 và 148–152 chỉ còn khoảng -34 đến -42 dBFS, loa điện thoại gần như câm. Cần người nghe quyết định.
- 80,2 s, nhẹ: Đôi giày há mõm dưới giường màu nâu nhạt có dây, còn giày Thìn đi ra cửa ở 70–71,7 là giày sẫm trơn. Nên cho cùng mẫu.
- 84,5 s, nhẹ: Lành quay nghiêng mạnh: khóe miệng và viền sáng lòi ra ngoài đường cằm, giữ khoảng 7 giây (83,8–91,5). Khóe miệng bác Kèn cũng ló ngoài ria ở khoảng 120,2–120,4.
- 83,8 s, nhẹ: Hai cảnh đôi dài ít đổi dáng: 83,8–91,5 và 123,6–135,2; chủ yếu chỉ đầu và miệng cử động.
- 142,3 s, nhẹ: Giấy báo tử và dấu của cơ quan Pháp viết bằng tiếng Việt (142–163). Là quy ước cho người xem dễ hiểu, nhưng nên có một dòng tiếng Pháp nhỏ hoặc ghi chú.
- 40,7 s, nhẹ: Thư gửi tháng Giêng, thư trả lời tới nơi trong tháng Ba: khá gấp cho đường biển hai chiều Pháp – Bắc Kỳ năm 1917.

Cách chấm: Tách khung từ đúng tệp MP4 có mã băm trên. Xem toàn phim ở 1 và 4 khung/giây; xem 6–24 khung/giây ở các chỗ khoác áo, đi vòng bàn, hạ thư, mở và đóng cửa, đặt tay lên vai, trao thư, cất thư, đóng dấu, chuyển cảnh đen; so khung liền kề toàn phim bằng máy để tìm chỗ nhảy hình rồi xem lại bằng mắt các chỗ nghi. Xem cỡ 640 điểm ảnh cho điện thoại. Âm thanh chỉ đo, không nghe được: độ to, lời so với nền theo từng câu, thời điểm va chạm, quãng không nhạc, heard.json. Vì vậy điểm lời và âm là tạm, cần người nghe. QA kỹ thuật của máy ghi riêng, không cộng vào điểm. Chờ người duyệt.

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
| BG | 88 | 87,3 | 76 | 0 | 0 | 0 |
| CAM | 42 | 79,7 | 64 | 2 | 0 | 0 |
| CHR | 116 | 79,2 | 60 | 10 | 0 | 0 |
| MOT | 176 | 76,8 | 52 | 23 | 2 | 0 |
| PRP | 120 | 79,8 | 64 | 2 | 0 | 0 |
| TPL | 28 | 82,2 | 74 | 0 | 0 | 0 |
| VFX | 90 | 81,5 | 60 | 3 | 0 | 0 |
| WPN | 120 | 79,9 | 66 | 5 | 0 | 0 |

### Mã dưới 75 điểm: dùng được nhưng nên chọn khung hoặc kèm đạo cụ

- HC-CAM-027 (64): Tên "xoay quanh" nhưng hình là lia phải rồi lia trái, cùng họ với 036 và 044. Thêm mặt bình đổi theo từng nấc và cú ép ngang, hoặc đổi tên.
- HC-CAM-025 (66): Tên nói "khung cố định" nhưng khung chạy dọc tới 300 px, ba lượt. Đổi tên thành "Mắt chạy lên vạch thước theo từng người".
- HC-CAM-038 (70): Chỉ đẩy ngang 32 px, lắc 1,4 độ: ở điện thoại gần như không thấy. Nên tăng gấp rưỡi.
- HC-CAM-042 (70): Tên nói "máy cố định" nhưng máy liếc 148 px, ba lần. Đổi tên "Mắt quay lại cái ghế ba lần".
- HC-CAM-045 (70): Nhìn ra đẩy vào chậm có hai nấc nhỏ, gần 001; nên tăng nấc ray để ra tàu.
- HC-CAM-052 (70): Trễ rồi bắt kịp chỉ thấy khi có người đang đi trong khung; đứng yên thì mơ hồ.
- HC-CAM-023 (72): Một lần xem chỉ là trượt rồi cúi, gần 019 và 059; ý "ba lần kể" chỉ có khi dùng đủ ba cỡ máy.
- HC-CAM-032 (72): Đứng yên hai phần ba thời gian rồi khẽ ngoái: đúng ý nhưng dễ tưởng lỗi nếu cỡ máy dưới 5 giây.
- HC-CAM-036 (74): Trái, giữa, phải, giữa đều nhau: đọc được khi có rèm ở giữa.
- HC-CHR-100 (60): Chăn thành bao tải tròn ở ngực, chân tay thò ra như áo gile; vòng vỏ ốc trong tên không nhìn thấy. Sửa: chăn choàng từ vai tới gối, chừa cổ cho vòng ốc.
- HC-CHR-099 (63): Khăn quấn vai là thùng vàng cứng như áo phao, che hết vai tay; khi quỳ mép váy rời thành miếng chữ nhật. Sửa: khăn vắt chéo có nếp, hở cánh tay.
- HC-CHR-092 (65): Vạt mũ vểnh ngang hai bên thành tai khỉ/tai cừu khi nhìn nhỏ. Sửa: cụp vạt xuống má hoặc buộc gọn lên chỏm.
- HC-CHR-067 (66): Đàn sau lưng đọc ra đàn hạc/lia: dây xòe tam giác tới sát mép thùng. Sửa: thùng hình quả lê đầy, cần ngắn, 4 dây song song giữa mặt đàn.
- HC-CHR-087 (66): Khăn xếp áo the đẹp nhưng ô cắt ngang ngực và chìa ra sau lưng như thanh kiếm xiên người, không tay nào giữ. Sửa: ép ô dọc dưới nách, khuỷu tay kẹp lại.
- HC-CHR-139 (66): Dáng 0: tóc đen khép kín dưới cằm nên đọc ra râu quai nón hoặc khăn trùm. Sửa: tách tóc sang sau vai, hở cằm và cổ. Dáng 1-3 ổn.
- HC-CHR-157 (66): Cùng lỗi 087: ô cắt ngang ngực, chìa ra sau, không tay giữ, như bị xiên. Sửa: kẹp dọc nách hoặc móc cán lên cẳng tay.
- HC-CHR-082 (67): Chùm chìa khóa tốt nhưng khăn phủ vai là khối vuông trắng phồng tách rời khăn đầu, như đeo gối. Sửa: hạ thành yếm khăn mềm, bám vai, nối liền khăn đầu.
- HC-CHR-148 (68): 4 dáng tốt, nhưng dáng 0 khi quay mặt chính diện/trái: chỏm mũ nghiêng ngược vành, tách thành đĩa bay, lọt khe thấy đầu. Sửa: xoay chỏm cùng góc với băng mũ.
- HC-CHR-160 (69): Dáng cụ già rất rõ, nhưng ria là nét trắng lượn đè lên miệng, cận mặt như hàm răng hở. Sửa: ria hai bên mép, không cắt qua đường môi.
- HC-CHR-059 (70): Đọc được người gác; vạt mũ hai bên như tai nghe, bó phù như bó củi: nên cho phù khía răng rõ hơn.
- HC-CHR-113 (70): Khăn len vá có tua nhưng phồng tròn như bao, cùng khuôn với 099/100; nên cho khăn rủ hai đầu.
- HC-CHR-077 (71): Xách thùng vữa rõ; bay giắt lưng gần như không thấy và nét nữ mờ, nên kéo bay ra khỏi tạp dề.
- HC-CHR-109 (71): Áo người lớn quá gối rõ; tóc răng cưa đều như bánh răng, nên cho lọn không đều.
- HC-CHR-125 (71): Áo rộng, sổ kẹp nách rõ; chìa khóa đeo cổ trong tên bị sổ che hẳn, chỉ còn dây.
- HC-CHR-066 (72): Tóc cắt sát và áo lính rõ; khăn chàm ở cổ tay giống chiếc găng rủ, nên cho hai đuôi khăn bay ra.
- HC-CHR-057 (73): Cặp cao/thấp phân biệt tốt; dáng 0 không giáp, không khăn nên khó nhận là lính Tần.
- HC-CHR-073 (73): Khăn chàm rất đẹp; mắt đục là đĩa xanh viền đậm nên giống kính một mắt, nên bỏ viền.
- HC-CHR-075 (73): Áo choàng sang trọng rõ; túi giấy tờ có nắp tam giác y hệt phong bì hiện đại, nên đổi thành ống/túi da buộc dây.
- HC-CHR-101 (73): Khăn quấn trán, dây lưng thợ rõ; ở cận bút mực chọc ngang trán thay vì giắt tai.
- HC-CHR-053 (74): Bàn gỗ đeo ngực rất hay; ở cận mặt bút cài tai nằm ngang trán, nên lùi về sau tai.
- HC-CHR-097 (74): Ống tay ghim lên trình bày tôn trọng; ở cỡ nhỏ như cánh tay cụt phồng, nên để ống tay dẹt gấp có ghim rõ.
- HC-CHR-102 (74): Cao lêu nghêu, tạp dề mộc rõ; bút ở trán và chỏm tóc như móc câu.
- HC-CHR-105 (74): Cổ áo trắng tốt; tóc tết vòng nhìn như mũ len/bờ đê, nên thêm múi bện.
- HC-MOT-154 (52): Hỏng hình: tay xa lật khuỷu 53 lần trong 8 giây, suốt chu kỳ chạy, cẳng tay quất ra rồi biến mất; "ngoái lại" chỉ là liếc ngang. Neo hai tay theo vai thay vì tọa độ tuyệt đối, tăng góc quay đầu.
- HC-MOT-203 (56): Tên hứa "ba ngón" nhưng không có ngón nào, nhìn ra chỉ đường. Đổi tên thành "Giơ tay ra dấu, chỉ xuống đất" hoặc vẽ bàn tay ba ngón.
- HC-MOT-137 (62): Tên "nằm co" nhưng người nằm ngửa gối dựng; đầu nhấc khỏi sàn không có gối đỡ. Cho nằm nghiêng gập gối, đầu chạm sàn, hoặc đổi tên.
- HC-MOT-165 (62): Chỗ nối vòng lặp giật (.29H) và tay xa lật 8 lần (.30H), thấy ngay ở 0,2 giây đầu. Neo tay theo vai, khớp khung cuối với khung đầu.
- HC-MOT-202 (62): Không có ngón rời nên đoán đọc thư hoặc bấm điện thoại; gần 036, 218, 220. Thêm hình bàn tay có ngón gập dần.
- HC-MOT-076 (64): Kéo dây vắt vai: cẳng tay thắt nút trước ngực, lật 4 lần (.30H); chưa ra lực kéo của cả thân.
- HC-MOT-078 (64): Thiếu mâm bát thì chỉ là quơ tay; khuỷu lật 7 lần. Tách ba nhịp lấy, úp, đậy cho khác hẳn nhau.
- HC-MOT-228 (64): Đoán kinh ngạc hoặc sợ: không có má phồng, miệng không mím cong. Thêm môi mím cong, má phồng, mắt híp xen kẽ.
- HC-MOT-069 (66): Xúc rồi chuyền đọc được một phần, nhưng khuỷu lật 10 lần (.29H) nên cẳng tay giật liên tục khi tay cắt qua đường vai.
- HC-MOT-093 (66): Đoán thành hút tẩu: tay đục gần miệng, búa gõ quá nhỏ. Hạ hai tay xuống ngang bụng, tăng nhịp búa.
- HC-MOT-106 (66): Từ 3,9 tới 5,7 giây hai cẳng tay thắt nút và lật 14 lần; đoạn đều tay thành rung tay.
- HC-MOT-132 (66): Hai tay ôm thắt nút, lật 8 lần (.22H); gật chào đọc được.
- HC-MOT-157 (66): Không thấy giày rộng thì chỉ là đi cúi đầu, gần 018. Cho gót trượt khỏi giày, kéo lê bàn chân, chân dạng hơn.
- HC-MOT-237 (66): Đoán cau có nghi ngờ: mũi không nhăn, mặt không co. Thêm nếp mũi, nhắm một mắt, rụt đầu.
- HC-MOT-109 (67): Đoán khâu hoặc đưa tay lên môi; ý "áp tay lên dấu tay" không ra vì không có mặt phẳng để áp; lật 2 lần (.29H). Áp bàn tay cao ngang ngực và giữ lâu.
- HC-MOT-065 (68): Đoán "đẩy/kéo vật nặng", không ra gõ chuông khi thiếu vồ; khuỷu tay lật bên trong 1 khung, 4 lần. Cần vồ trong tay và biên độ vung lùi rõ hơn.
- HC-MOT-187 (68): Hai tay không khum sát miệng nên đoán sai; lật 2 lần (.27H). Đưa tay chạm môi, thêm hơi thở VFX-006.
- HC-MOT-204 (68): Cẳng tay quét qua mặt, lật 6 lần (.25H); gãi đọc được.
- HC-MOT-074 (69): Tên nói "mệt dần" nhưng clip là dáng đi hằng, đầu cuối như nhau. Cho độ còng và biên độ tay đổi theo thời gian, hoặc bỏ chữ "mệt dần".
- HC-MOT-114 (69): Tên "quay lưng" mà chỉ đầu quay, thân vẫn nhìn trước; khoanh tay thành tay chìa. Quay cả thân hoặc đổi hướng mặt nhân vật.
- HC-MOT-118 (69): Nhìn ra rón rén chứ không phải chạy lách; tay cố định. Tăng tốc bước, nghiêng người, cho tay sau đánh.
- HC-MOT-164 (69): Tay đặt quá cao, đoán cầm vật lên xem. Hạ tay theo cán, tăng biên độ đẩy kéo.
- HC-MOT-199 (69): Vẫy quá nhỏ, đoán bắt tay hụt. Tăng góc lắc cổ tay, giữ cẳng tay dựng.
- HC-MOT-107 (70): Clip dáng đi không có nhịp "dừng đúng chỗ"; nhìn ra cầm đèn hoặc dắt ai. Thêm nhịp dừng hoặc đổi tên.
- HC-MOT-123 (70): Bày đũa quá nhỏ, khuỷu lật 6 lần (.23H).
- HC-MOT-129 (70): Năm cử chỉ đều nhỏ, ở 640 px chỉ thấy vặn vẹo tay.
- HC-MOT-220 (70): Cần bánh; gần 202.
- HC-MOT-222 (70): Đụng đầu rõ nhưng xoa đầu bị lật 10 lần (.29H).
- HC-MOT-067 (72): Nhịp kéo chỉ và cúi cắn đọc được; cỡ điện thoại hơi nhỏ, cần mảnh vải.
- HC-MOT-094 (72): Đi vòng, ngoái xuống; gần 107 và 146 vì tay bất động phía trước.
- HC-MOT-100 (72): Gõ và vuốt mộng nhỏ, cần vật.
- HC-MOT-102 (72): Dừng tay giữa không trung đọc được; gần nghĩa với 112, 212.
- HC-MOT-128 (72): Tô chì nhỏ, gần 085 và 093.
- HC-MOT-136 (72): Ba lần dập đầu rất rõ nhưng khuỷu lật 10 lần (.26H) khi thân gập.
- HC-MOT-140 (72): Bò tìm rõ, nhưng hai tay thắt nút trước ngực và lật 6 lần (.29H).
- HC-MOT-151 (72): Cần nạng; gần 020.
- HC-MOT-159 (72): Quạt bếp nhỏ, cần quạt.
- HC-MOT-161 (72): Múc, chìa bát, cần muôi và bát.
- HC-MOT-163 (72): Lau rất lâu: đúng, ít biến hóa.
- HC-MOT-190 (72): Cần đứa trẻ mới ra che chở.
- HC-MOT-213 (72): Tay duỗi thẳng, chưa ra gõ; nên gập cổ tay và gõ hai nhịp.
- HC-MOT-218 (72): Cần diêm và lửa.
- HC-MOT-223 (72): Cười gập bụng rất rõ, lật 16 lần (.26H) theo nhịp rung.
- HC-MOT-231 (72): Đứng hình quá nhẹ, nên giật nhỏ rồi khóa.
- HC-MOT-071 (73): Dò từng thẻ đọc ra "đọc", nhưng tay áo che mất đầu ngón đang lướt.
- HC-MOT-116 (73): Vụng về đọc được, "ngón tay ra hiệu" thì khung xương không có ngón.
- HC-MOT-097 (74): Chèo rồi dừng nghe, cần mái chèo.
- HC-MOT-098 (74): Đẩy sào, ngả người đọc được, cần mái chèo.
- HC-MOT-101 (74): Kể bằng tay, chân đứng yên: đúng, hơi chung chung.
- HC-MOT-103 (74): Vác bao, đặt xuống rất rõ nhưng khuỷu lật 12 lần (.30H).
- HC-MOT-111 (74): Tay không thì đoán gõ máy chữ; chân đạp nhỏ, cần máy khâu.
- HC-MOT-117 (74): Nhấc nhẹ hai tay, cần que và giấy.
- HC-MOT-121 (74): Vắt xoắn đọc được, cần tấm ga.
- HC-MOT-124 (74): Lật ghế đọc được, cần ghế.
- HC-MOT-141 (74): Cõng, xốc lại rõ; lật 3 lần (.20H).
- HC-MOT-166 (74): Thắt nút nhỏ, đọc được khi có dây.
- HC-MOT-173 (74): Xắt rau được, nếm trộm nhỏ.
- HC-MOT-183 (74): Khoác áo cần người nhận mới rõ.
- HC-MOT-191 (74): Kéo đi rất rõ; lật 6 lần (.26H), trôi về cuối clip.
- HC-PRP-115 (64): Dây dù gần như vô hình trên nền WW3 nên vòm và thùng rời nhau, một vòng tròn lơ lửng. Sửa: dây sáng màu, dày gấp đôi, nối rõ vào thùng.
- HC-PRP-079 (66): Mặc định ba thuyền xếp chồng, hai chiếc trên lơ lửng trên tường, sai nét nổi. Sửa: mặc định co=1 (một thuyền chạm đất) hoặc xếp ba chiếc cùng mặt đất.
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
- HC-TPL-020 (74): Hai người trong vết ố chỉ đứng nói, không thấy thứ gây ra vết; tắt tiếng thì không hiểu. Cú cắt 7,75 s không đổi khung, đuôi tĩnh. Đặt bát súp vào demo bằng vat, thêm động tác đánh đổ, rút đuôi.
- HC-TPL-027 (74): Ý vòng lặp rất rõ, nhưng bóng giàn cầu quét ở ba chỗ nối làm khoảng 27-58% khung đổi sáng 6-9 lần mỗi giây (quanh 3,3, 5,7 và 7,4 s). Mẫu đang truyền cứng nhip=4.2 cho HC-VFX-073 dù hiệu ứng đã hạ mặc định còn 1.15; bỏ số này hoặc làm bóng nhạt và mềm hơn.
- HC-VFX-042 (60): Đoán thành sữa hoặc sơn đổ: vệt trắng chạy thẳng từ mặt xuống đất như sợi dây, đè lên áo. Cho vệt bám theo mặt và cổ, ngắn, nhạt dần, và đặt lên nhân vật có phấn.
- HC-VFX-044 (66): Bông tuyết là vạch dài, dày, đều nhau, nhìn ra mưa sao; tràn khắp khung chứ không chỉ trong quầng đèn; cụm hơi thở thứ hai lơ lửng khi không có người. Rút ngắn vạch, pha chấm tròn, thu theo quầng, mặc định một miệng thở.
- HC-VFX-089 (68): Chân cột khói bên trái lơ lửng trên trời, cách đỉnh đồi một khoảng, còn có quầng sáng riêng. Kéo gốc khói xuống sau sườn đồi.
- HC-VFX-055 (72): Phép tính rõ, nhưng hình thứ hai là khung méo không ai đọc ra bản đồ. Thêm sông, chấm thành phố, nét bờ biển.
- HC-VFX-056 (72): Hai dòng hai màu đọc được; chữ nhỏ và nghiêng, nên to thêm khoảng 20%.
- HC-VFX-070 (72): Đốm lửa đẹp nhưng ở 3,92 giây một ngọn lớn hiện nguyên cỡ trong đúng một khung. Cho cỡ và độ sáng bằng 0 ở chỗ quay vòng.
- HC-VFX-061 (74): Sân khấu báo cắt rất hay, nhưng dấu tiếng Việt của dòng tít bị lớp sóng giấy che, còn "TIN TU BIEN LON". Hạ dòng tít xuống dưới lớp hình.
- HC-VFX-073 (74): Bóng dầm rõ, nhưng nhịp chớp quá 3 lần mỗi giây trên khoảng 19% khung. Hạ nhip từ 2,6 xuống khoảng 1,5 hoặc giảm độ tối.
- HC-WPN-053 (66): Dây néo trái là một đoạn thẳng cứng dừng giữa trời, hụt thân cột khoảng 70 đơn vị nên thành cái que lơ lửng. Sửa: nối đầu dây vào đai cột; chỉ để dây phải chùng là dây tuột.
- HC-WPN-083 (67): Bảy cây cung uốn lượn như que xoắn, nhìn ra đàn hạc hoặc lan can, không ra cung. Sửa: cho cánh cung cong một chiều rõ, dây căng hai đầu, tay nắm giữa đậm hơn.
- HC-WPN-091 (68): Dải nước là hình chữ nhật bán trong suốt, hai đầu cắt đứng lộ rõ giữa khung. Sửa: vuốt mờ hoặc cho dải nước rộng hết khung như các bóng xa khác.
- HC-WPN-104 (68): Cả mã là tường đất nện nhưng mặt vẽ như ván gỗ ngang, chữ U rộng không ra lỗ châu mai. Sửa: đổi vân thành lớp đất nén có rạn và sỏi, thêm răng tường hai bên.
- HC-WPN-044 (69): Đọc ra nồi gang có quai, mất ý mũ sắt. Sửa: dùng đúng dáng mũ của 045 lật ngửa, để lộ quai cằm da và lòng lót, bỏ vành loe.
- HC-WPN-061 (71): Ba dáng lạ nhìn như máy sấy tóc hoặc súng ngắn; tương phản thấp nhất gói. Nên sáng hơn và lạ hơn.
- HC-WPN-072 (71): Ba lô và đèn pin rõ; băng tay giống cái vòng, cột đổ giống tấm ván; nên bớt chồng.
- HC-WPN-113 (71): Rừng kích rõ; quả đồi hai đầu tròn phồng như ổ bánh đặt trên đất, nên vuốt thoải như 112.
- HC-WPN-031 (73): Đẹp, dấu tay rõ; nhìn trơ dễ tưởng lều vải, cần thoại hoặc thêm miệng vỏ khí cầu.
- HC-WPN-098 (73): Hình đẹp, đúng tên, nhưng NEED_MAP gán cho câu CQ-05 cần kích nghi lễ cán quấn vải. Sửa bảng nối: CQ-05 dùng 097 hoặc làm mã kích quấn vải.
- HC-WPN-099 (73): Xe đẹp, đúng tên, nhưng NEED_MAP gán cho câu CQ-07 cần mộc xếp chân tường và giáo dựng hàng. Sửa bảng nối: CQ-07 dùng 098, thêm 097.
- HC-WPN-106 (73): Vách nỏ và vệt trống rất hay, không cơ cấu, nhưng NEED_MAP gán cho câu CQ-06 cần giá giáo trước huyện đình. Sửa bảng nối: CQ-06 dùng 105.
- HC-WPN-052 (74): Khối chắn sọc vàng rõ; chân chạc khiến giống ghế dài, cuộn cáp ổn.
- HC-WPN-057 (74): Khung giáp không đầu treo thõng, từ xa dễ thành dãy người bị treo; nên thêm giá vai hoặc nhãn kho, tránh cảnh buồn.
- HC-WPN-067 (74): Bóng lớn ấn tượng; cổ và chân trước dính nhau nên thế quỳ khó đọc, dễ tưởng con bọ.
