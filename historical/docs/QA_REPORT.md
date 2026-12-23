# QA ba đoạn thử

Sinh tự động bằng `python -m historical.qa.report` từ `qa/evidence/trials/`. Mỗi bảng chỉ nói về đúng file MP4 có SHA-256 ghi dưới đây.

## Tình trạng

| Đoạn | SHA-256 | Dài | QA kỹ thuật (máy đo) | Tác nhân QA độc lập | Người duyệt |
| --- | --- | --- | --- | --- | --- |
| WW1-01 | `d7017e3b782bf004…` | 215,8 giây | 16/16 | 77/100, không lỗi chặn | **CHỜ NGƯỜI DUYỆT** |
| CQ-01 | `b8a12f128e07e385…` | 212,4 giây | 16/16 | 78/100, không lỗi chặn | **CHỜ NGƯỜI DUYỆT** |
| WW3-01 | `b4e95e201a02cf62…` | 211,9 giây | 16/16 | 78/100, không lỗi chặn | **CHỜ NGƯỜI DUYỆT** |

Điểm của tác nhân là máy chấm: xem khung hình và số đo âm thanh, không nghe được như người. Điểm này chỉ quyết định việc đẩy và hợp nhất mã. Chưa có người duyệt thì chưa đoạn nào được ghi "Đạt".

## Điểm từng mục của tác nhân QA độc lập

| Mục | Tối đa | WW1-01 | CQ-01 | WW3-01 |
| --- | --- | --- | --- | --- |
| Kể chuyện và nhịp | 20 | 17 | 17 | 15 |
| Diễn xuất | 15 | 10 | 11 | 11 |
| Nhận ra nhân vật | 10 | 8 | 7 | 8 |
| Bối cảnh, ánh sáng, máy quay | 15 | 12 | 12 | 13 |
| Bố cục điện thoại | 10 | 8 | 8 | 7 |
| Lời và khẩu hình | 10 | 7 | 7 | 7 |
| Nhạc, tiếng động, khoảng lặng | 10 | 7 | 8 | 8 |
| Nhất quán lịch sử | 10 | 8 | 8 | 9 |

## Benchmark thật trên máy này

| Đoạn | Máy | Tiến trình | Khung | Thời gian dựng | So với thời lượng phim | ms/khung/tiến trình | RAM đỉnh | MP4 | Tải máy trước khi chạy |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| WW1-01 | 4 vCPU 2.30GHz, 15,7 GB, không GPU | 4 | 5180 | 12,0 phút | 3,3 lần | 527 | 2,66 GB | 144,9 MB | 4,2 |
| CQ-01 | 4 vCPU 2.30GHz, 15,7 GB, không GPU | 4 | 5097 | 11,6 phút | 3,3 lần | 519 | 2,68 GB | 142,9 MB | 5,1 |
| WW3-01 | 4 vCPU 2.30GHz, 15,7 GB, không GPU | 4 | 5085 | 11,9 phút | 3,4 lần | 537 | 2,51 GB | 145,6 MB | 4,0 |

Số đo dựng đủ từ đầu, không dùng lại khúc cũ. Không suy từ benchmark Shorts. Lời thoại lấy từ kho đệm nên thời gian đọc giọng không nằm trong số này. Tải máy là trung bình một phút ngay trước khi chạy, còn dư từ việc vừa xong; trong lúc dựng không chạy việc nặng nào khác.

## QA kỹ thuật từng đoạn

### WW1-01

- h264 1920x1080 24/1 yuv420p bt709, aac 48000 2ch, 5180 khung, 5,37 Mbps, 144,9 MB
- Độ lớn -15,1 LUFS, đỉnh thật -1,5 dBTP; lời cao hơn nhạc ít nhất 14,0 dB (đo trên 17 đoạn có nhạc nền)
- Khẩu hình: 30/30 câu khớp trong ±2 khung; 49 phụ đề
- Máy nghe lại lời: CER trung bình 3,8% trên 40 câu
- Mọi mục đều đạt

### CQ-01

- h264 1920x1080 24/1 yuv420p bt709, aac 48000 2ch, 5097 khung, 5,38 Mbps, 142,9 MB
- Độ lớn -15,1 LUFS, đỉnh thật -1,6 dBTP; lời cao hơn nhạc ít nhất 14,0 dB (đo trên 9 đoạn có nhạc nền)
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

- 205,2 s, nặng: Hạt thóc hiện ra giữa không trung cạnh cằm Táo trong khi tay em đã rơi xuống mép giỏ (khung 205.208, 205.250, 205.291); tay giật xuống rồi bật lên trong khoảng 5 khung. Đến khoảng 205.7 nguồn hạt vẫn nằm cao hơn bàn tay. Không xếp lỗi chặn vì tay hở khỏi hạt chỉ 3 khung (~0,13 giây), cụm hạt nhỏ, xem tốc độ thường thành hạt đang rơi; nhưng đây là hành động chốt phim nên phải sửa. Gợi ý: giữ tay ở tư thế với đến hết 205.8, gắn nguồn hạt vào lòng bàn tay.
- 88,5 s, nặng: Dáng ngồi của Bà Lưu vỡ váy suốt cảnh ăn tối 88.5-109.1, kể cả cận 93.96-98.2: váy dài co thành mảnh vụn, lộ hai ống chân, một dải gấu váy nằm rời ngang đùi, hông cao hơn đế giày mà không thấy chỗ ngồi. Trang phục lệch với chính bà lúc ngồi ở 163.6-180. Không xếp lỗi chặn: không có vật rời bay, tay và mặt đủ, vùng này tối. Gợi ý: vẽ riêng thân váy tư thế ngồi, hạ hông xuống chiếu.
- 129,2 s, vừa: Nhảy hình trong cùng một cú máy (129.208 sang 129.250): cỡ cảnh giữ nguyên, khung dịch ngang khoảng 27% bề rộng và Khuyến lật gương trong một khung. Gợi ý: lia nhanh 6-8 khung hoặc cắt sang cỡ cảnh khác.
- 10,3 s, vừa: Nhân vật quay người bằng lật gương đúng một khung: người mẹ địu con 10.29-10.33, chú vác thừng 74.25-74.29 (cuộn thừng nhảy sang vai kia). Gợi ý: thêm 2-4 khung quay, đầu quay trước, giữ cuộn thừng đúng vai.
- 190,8 s, vừa: Đống thóc vẽ sai lớp ở cận giỏ 190.7-193.3: ngọn thóc nhô lên phía sau vành giỏ sau, vành cắt đôi đống thóc nên trông như có đống thứ hai sau giỏ; hạt rơi ở 191.8 đáp lên vành. Gợi ý: cho phần ngọn đè lên vành sau.
- 74,8 s, vừa: Tay chú vác thừng đặt lên râu và ngực ông cụ khoảng 2,2 giây (74.83-77.0), đọc ra là nắm râu; mặt đang mừng chuyển rầu ở 75.5 ngay sau tin vui. Gợi ý: dời tay lên vai, giữ mặt vui tới hết nhịp.
- 47,0 s, vừa: Hứa đứng gần như yên và nhắm mắt nhiều đoạn khi đang nói (41.5-42.5, 47-48.5, 50-51); đám đông ở nền cũng ít động. Gợi ý: mở mắt nhìn Mạc ở chữ chốt, thêm một cử động tay hoặc đầu.
- 64,8 s, nhẹ: Thẻ nằm trên đùi Mạc ở cảnh rộng (51.7-60) nhưng nằm phẳng trên mặt gỗ ở cận khắc (64.75-66.9).
- 73,2 s, nhẹ: Ngón tay người mẹ chọc vào cổ, vai Bà Lưu (73.25-74.3), chưa ra cái vỗ vai.
- 53,5 s, nhẹ: Vòng chuôi dao chạm cằm Mạc khi khắc; chỉ là nét chồng 2D.
- 105,5 s, nhẹ: Đầu Bà Lưu ngả quá đà khi cười (105.4-105.7), khăn xô lệch; không rời đầu.
- 163,4 s, nhẹ: Bà Lưu từ đứng xuống ngồi trong khoảng 0,25 giây (163.33-163.58), mất sức nặng tuổi già ngay trước câu quan trọng. Nên kéo ra 0,6-0,8 giây.
- 183,5 s, nhẹ: Vệt cong tối mờ ở góc phải dưới (183.5-187.2) không rõ là vật gì, dễ tưởng lỗi hình.
- 195,3 s, nhẹ: Gậy của Táo vung ngang, đầu gậy cụt không có nét viền; ở 202-212 em không còn gậy.
- 110,0 s, nhẹ: Phụ đề ngắt dòng giữa cụm từ: "Hôm / nay" (110.03), "dậy / sớm" (138.05), "thằng bé / coi kho" (177.13); câu 29 (117.06) chỉ hiện 0,92 giây.
- 94,7 s, nhẹ: Người xem lần đầu có thể không hiểu "đi Trường Bình" là đi trận; ngoài Thạch, không nhân vật nào được gọi tên trong lời.
- 77,7 s, nhẹ: Máy nghe lại sai nhiều hơn ở 77.72, 89.89, 127.12, 131.81, 146.68 (CER 0,24-0,30). Phần lớn là thanh điệu, chưa kết luận là lỗi giọng; cần người nghe lại.
- 187,3 s, nhẹ: Tiếng đổ thóc 187.3-193.3 (RMS -21,5 dB) gần bằng câu Táo ngay sau (-20,4 dB). Không đè lời, nhưng nên hạ 2-3 dB.

Cách chấm: Kiểm sha256 khớp trước khi chấm. Xem bộ ảnh rút sẵn, rồi tự rút hơn 60 khung từ chính MP4 bằng ffmpeg (dải 2-24 khung/giây và ảnh phóng to có tăng sáng) ở chỗ chạm, cầm, khắc, đi, chỉ tay, chuyển cảnh; xem 12 khung ở bề ngang 640. Đọc phụ đề như người xem lần đầu. Khớp miệng: lấy mẫu 6 đoạn thoại ở 12 khung/giây đối chiếu mức âm. Âm thanh đo bằng máy: ebur128 -15,1 LUFS, LRA 9,7 LU, đỉnh thật -1,6 dBFS; astats; silencedetect ở -45 dB (lặng 135.5-137.3 và 159.3-160.2); mức RMS từng câu; cao độ F0 từng giọng; phổ và heard.json (CER trung bình 0,123, đủ mọi câu). Tôi KHÔNG nghe bằng tai người và không xem phim chạy liên tục, chỉ xem khung và dải khung; điểm lời và âm vì thế dựa trên số đo, thanh điệu và cảm xúc giọng cần người nghe. Whisper-small hay sai thanh điệu nên không coi mỗi lỗi của nó là lỗi giọng. Đây là điểm của tác nhân, không thay điểm của người.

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
