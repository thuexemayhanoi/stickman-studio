# QA ba đoạn thử

Sinh tự động bằng `python -m historical.qa.report` từ `qa/evidence/trials/`. Mỗi bảng chỉ nói về đúng file MP4 có SHA-256 ghi dưới đây.

## Tình trạng

| Đoạn | SHA-256 | Dài | QA kỹ thuật (máy đo) | Tác nhân QA độc lập | Người duyệt |
| --- | --- | --- | --- | --- | --- |
| WW1-01 | `6540fae7516736e0…` | 183,7 giây | 16/16 | 67/100, 1 lỗi chặn | **CHỜ NGƯỜI DUYỆT** |
| CQ-01 | `60508c723db4d418…` | 194,2 giây | 16/16 | 64/100, 1 lỗi chặn | **CHỜ NGƯỜI DUYỆT** |
| WW3-01 | `90b877ab4c612ea9…` | 190,8 giây | 16/16 | 66/100, 1 lỗi chặn | **CHỜ NGƯỜI DUYỆT** |

Điểm của tác nhân là máy chấm: xem khung hình và số đo âm thanh, không nghe được như người. Điểm này chỉ quyết định việc đẩy và hợp nhất mã. Chưa có người duyệt thì chưa đoạn nào được ghi "Đạt".

## Điểm từng mục của tác nhân QA độc lập

| Mục | Tối đa | WW1-01 | CQ-01 | WW3-01 |
| --- | --- | --- | --- | --- |
| Kể chuyện và nhịp | 20 | 14 | 12 | 13 |
| Diễn xuất | 15 | 8 | 8 | 8 |
| Nhận ra nhân vật | 10 | 8 | 8 | 7 |
| Bối cảnh, ánh sáng, máy quay | 15 | 11 | 10 | 10 |
| Bố cục điện thoại | 10 | 6 | 6 | 6 |
| Lời và khẩu hình | 10 | 7 | 7 | 6 |
| Nhạc, tiếng động, khoảng lặng | 10 | 6 | 6 | 7 |
| Nhất quán lịch sử | 10 | 7 | 7 | 9 |

## Benchmark thật trên máy này

| Đoạn | Máy | Tiến trình | Khung | Thời gian dựng | So với thời lượng phim | ms/khung/tiến trình | RAM đỉnh | MP4 | Tải máy trước khi chạy |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| WW1-01 | 4 vCPU 2.30GHz, 15,7 GB, không GPU | 4 | 4408 | 8,2 phút | 2,7 lần | 415 | 2,60 GB | 120,5 MB | 5,8 |
| CQ-01 | 4 vCPU 2.30GHz, 15,7 GB, không GPU | 4 | 4660 | 9,4 phút | 2,9 lần | 460 | 2,57 GB | 137,1 MB | 5,9 |
| WW3-01 | 4 vCPU 2.30GHz, 15,7 GB, không GPU | 4 | 4579 | 10,0 phút | 3,1 lần | 492 | 2,55 GB | 139,4 MB | 5,9 |

Số đo dựng đủ từ đầu, không dùng lại khúc cũ. Không suy từ benchmark Shorts. Lời thoại lấy từ kho đệm nên thời gian đọc giọng không nằm trong số này. Tải máy là trung bình một phút ngay trước khi chạy, còn dư từ việc vừa xong; trong lúc dựng không chạy việc nặng nào khác.

## QA kỹ thuật từng đoạn

### WW1-01

- h264 1920x1080 24/1 yuv420p bt709, aac 48000 2ch, 4408 khung, 5,25 Mbps, 120,5 MB
- Độ lớn -15,0 LUFS, đỉnh thật -1,7 dBTP; lời cao hơn nhạc ít nhất 14,0 dB (đo trên 11 đoạn có nhạc nền)
- Khẩu hình: 27/27 câu khớp trong ±2 khung; 48 phụ đề
- Máy nghe lại lời: CER trung bình 7,7% trên 36 câu
- Mọi mục đều đạt
- Câu cần tai người nghe lại: S3.04.0 “Áo đâu?” (máy nghe: “ẢO ĐÔU”)

### CQ-01

- h264 1920x1080 24/1 yuv420p bt709, aac 48000 2ch, 4660 khung, 5,65 Mbps, 137,1 MB
- Độ lớn -15,0 LUFS, đỉnh thật -1,4 dBTP; lời cao hơn nhạc ít nhất 14,0 dB (đo trên 9 đoạn có nhạc nền)
- Khẩu hình: 34/34 câu khớp trong ±2 khung; 48 phụ đề
- Máy nghe lại lời: CER trung bình 9,7% trên 38 câu
- Mọi mục đều đạt
- Câu cần tai người nghe lại: S1.01.0 “Sao hôm nay mở muộn? Hết rồi phải không?” (máy nghe: “Sáu hôm nay mựa muôn, hề trôi phải không?”); S6.00.1 “Còn số thật?” (máy nghe: “Con sổ thật”)

### WW3-01

- h264 1920x1080 24/1 yuv420p bt709, aac 48000 2ch, 4579 khung, 5,85 Mbps, 139,4 MB
- Độ lớn -15,1 LUFS, đỉnh thật -1,6 dBTP; lời cao hơn nhạc ít nhất 14,0 dB (đo trên 8 đoạn có nhạc nền)
- Khẩu hình: 29/29 câu khớp trong ±2 khung; 53 phụ đề
- Máy nghe lại lời: CER trung bình 8,0% trên 43 câu
- Mọi mục đều đạt
- Câu cần tai người nghe lại: S12.01.0 “A lô? Cô An à?” (máy nghe: “À lô! Cô Anna.”)

## Lỗi tác nhân QA tìm thấy

### WW1-01

- **Lỗi chặn:** 59,7–61,0 s: cả Thìn đi xuyên giữa bàn và người Lành. Thân Thìn nằm sau mặt bàn nhưng trước Lành đang ngồi sát bàn; chân Thìn cắt qua ngăn dưới của bàn, thanh giằng và chân Lành; mặt Lành bị che gần trọn khoảng 0,5 s, ngay giữa vùng sáng và đúng câu "Tôi đạp chăn quen rồi." Ảnh chứng: /tmp/claude-0/s/587212969510/scratchpad/qa_ww1/f_60.35.jpg, /tmp/claude-0/s/587212969510/scratchpad/qa_ww1/f_60.5.jpg, /tmp/claude-0/s/587212969510/scratchpad/qa_ww1/walk1.jpg
- 0,0 s, nhẹ: lich_su: KHÔNG CHẮC, chưa tra nguồn độc lập: đèn chụp thủy tinh xanh đầu 1917, việc đặt phòng kiểm duyệt ở Marseille, trang phục lính thợ, giá "một hào", tuyết ở Angoulême tháng 1/1917, y phục phu trạm. Chưa thấy sai rõ.
- 1,0 s, nhẹ: dien_thoai: tiêu đề, dòng địa danh và phụ đề xếp thành ba tầng chữ cùng lúc (1,5–8 s); tiêu đề đè lên thùng và chân Lành, chân đám đông (không đè mặt).
- 8,6 s, nhẹ: boi_canh: hàng mười người chỉ có ba mẫu lặp lại, gần như đứng yên suốt cỡ AT.
- 16,0 s, vừa: dien_xuat: bút đỏ nằm dọc cẳng tay chứ không trong ngón tay, ngòi không chạm giấy, dù tiếng ngòi bút cào giấy chạy từ 14,8 s. Lặp lại với cô Gấm (160–173 s).
- 35,0 s, vừa: dien_xuat/ke_chuyen: ở bàn viết (S2, S3, S8) tờ giấy cắm nghiêng SAU mặt bàn, bàn tay kia thò xuống dưới mặt bàn (rõ ở 35,0 và 49,0 s). Phim tên "Người viết thư thuê" nhưng tôi không tìm được khung nào thấy ngòi bút chạm giấy.
- 53,9 s, nhẹ: dien_xuat: tay Thìn bật từ thấp lên cao trong khoảng ba khung rồi dừng sát hoặc chồng miệng bóng đèn đang cháy.
- 57,6 s, vừa: ke_chuyen/loi: "Áo đâu?" là mắt xích giải thích cái chết của Thìn nhưng hình không có cái áo nào; câu này máy nghe cũng ra "ẢO ĐÔU" (CER 0,4). Người xem dễ lỡ nhân quả ca đêm, thiếu áo, sưng phổi.
- 59,7 s, nặng: dien_xuat: LỖI CHẶN. Thìn đi xuyên giữa bàn và người Lành (xem blockers).
- 61,5 s, nhẹ: boi_canh: Thìn đi chồng lên bốn đến năm người ngồi xổm trên cùng một đường chân (61,5–63,5 s), hình rối ở lối ra quan trọng nhất của nhân vật.
- 62,3 s, vừa: am: tiếng cửa gỗ nặng nổ ra khi Thìn còn đang đi giữa đám người ngồi; không có cửa nào mở hay đóng trên hình, Thìn chỉ mờ đi ở mép phải dưới lớp chuyển cảnh.
- 64,9 s, vừa: dien_xuat: nhân vật gần như đứng tượng 64,9–69,8 s và 74,2–81 s; mày bác Kèn cau như giận trong câu báo tang.
- 66,5 s, vừa: am: 66,5–74,3 s bản trộn chỉ còn −48 đến −62 dBFS (tiếng gió tự tắt dần). Khoảng lặng có chủ ý, nhưng trên loa điện thoại gần như mất tiếng, cùng lúc hình gần đứng yên.
- 97,4 s, vừa: dien_thoai/ke_chuyen: lời đọc xong "mẹ đừng cười" lúc 97,36 s nhưng chữ viết mới tới "chữ còn xấ…" thì vệt chuyển cảnh phủ mất; câu "mẹ đừng cười" không bao giờ hiện trên thư. Chữ nghiêng đẹp như in cũng trái với lời "chữ còn xấu".
- 99,0 s, nhẹ: dien_xuat: câu thoại hay nhất phim (99,5–104,8 s) nằm trọn trong một cỡ FS gần như tĩnh, mặt rất nhỏ.
- 105,5 s, vừa: boi_canh: 105,4–108,3 s có vệt cam thẳng đứng dính mép phải khung, cao 64–90% chiều khung theo phép đo mép; đó là viền sáng của bác Kèn bị mép khung cắt. Nhìn như lỗi dựng hình.
- 112,0 s, nhẹ: boi_canh: đỉnh mũ bác Kèn chạm rồi bị mép trên khung cắt (112–117 s).
- 117,0 s, vừa: am: phòng kiểm duyệt không có nền phòng; giữa hai tiếng tích tắc tín hiệu rơi xuống −80 đến −100 dBFS (117–139 s), nghe theo số đo là tắt hẳn rồi bật lại.
- 123,3 s, vừa: ke_chuyen: "Chết ngày hai mươi tư. Viết thư ngày hai mươi chín." là nút thắt đối chiếu hai văn bản, nhưng hình chỉ có một tờ giấy với các vạch ngang, không thấy tên Thìn, ngày, hay tờ báo tử.
- 131,0 s, nhẹ: nhan_vat: khi viên kiểm duyệt xoay đầu, tròng kính phải lòi ra ngoài đường mặt và mảng tóc gáy nhảy hình (127–131,7 s).
- 139,1 s, nặng: am/dien_xuat: tiếng dấu cộp (đỉnh khoảng −16 dBFS ở 139,1 s) mà KHÔNG có hành động đóng dấu: con dấu đứng yên trên bàn suốt 135,8–139,3 s, tay vẫn cầm thư, người chúi mặt vào tờ giấy rồi bị cắt chuyển cảnh lúc 139,28 s. Cú "Cho qua" mất điểm rơi.
- 158,0 s, nhẹ: boi_canh: rễ đa thẳng đứng chạm đúng chóp nón phu trạm, trông như người bị treo trên dây; phu trạm gần như không động đậy từ đầu đến cuối cảnh.
- 161,5 s, nhẹ: ke_chuyen/loi: phu trạm hỏi ngoài khung, câu bị máy nghe sai nặng (CER 0,316). "Vâng." bị nghe thành "Dạ" (CER 1,0; câu một âm tiết nên con số ít tin cậy).
- 165,4 s, nhẹ: dien_xuat: cô Gấm cười suốt 165,4–172 s ngay sau khi lời kể báo bà cụ đã mất; sắc thái dễ đọc lệch thành vui.
- 168,9 s, vừa: dien_xuat/ke_chuyen: tờ thư trượt xuống SAU nắp hòm đang mở (168,7–169,1 s) và biến mất trong 0,4 s; không thấy nó vào hòm, tay không theo. Tiếng giấy thứ hai ở 169,3 s vang khi trên hình không còn tờ giấy.
- 174,3 s, vừa: ke_chuyen: cú xoắn (hai người viết thuê ở hai đầu biển) chỉ nằm trong lời kể trên một cỡ WS lùi gần như tĩnh 10 s; không có hình nối Lành với Gấm.
- 180,5 s, vừa: lich_su: không có dòng nào trên hình ghi nhân vật và thư từ là hư cấu; câu đó chỉ nằm trong thẻ comment của tệp MP4, người xem không thấy.

Cách chấm: Tác nhân máy, không phải người duyệt; phiếu này không thay cho người duyệt. Đã khớp sha256 MP4 với review/index.json. HÌNH: không xem phát liền mạch; trích chuỗi khung bằng ffmpeg cho đủ 9 cảnh (bước 0,08–0,5 s), khung gốc 1920 ở chỗ nghi lỗi, xem phone_01/02.jpg (640 px) và quét mép khung 2 khung/giây tìm vệt sáng. Lỗi giật ngắn hơn bước trích có thể bị sót. TIẾNG: KHÔNG nghe được như người; chỉ dựa vào heard.json (nghe lại bằng máy từ bản trộn, CER trung bình 0,143), RMS từng stem, phổ audio.png, và so mốc sfx trong cues.json với khung hình. Lời trên tổng nhạc và hiệu ứng thấp nhất khoảng 11,8 dB (câu 106,2 s), nên không thấy lời bị che theo số. Diễn cảm giọng, chất nhạc và độ tự nhiên của tiếng chưa ai chấm bằng tai trong phiếu này. LỊCH SỬ: đối chiếu với ghi chú nguồn trong kịch bản của chính dự án, không tra nguồn ngoài. QA kỹ thuật (16/16 đạt, −15,0 LUFS, −1,7 dBTP) ghi riêng, không cộng điểm. Tổng 67 dưới ngưỡng tác nhân 70, và có lỗi chặn nên không qua dù điểm bao nhiêu. Ảnh chứng nằm ở thư mục tạm, có thể bị dọn; dựng lại bằng ffmpeg -ss <giây>.

### CQ-01

- **Lỗi chặn:** {'t': 173.0, 'what': 'Vật lơ lửng: ngọn lửa cạnh cửa ở S9 không thấy giá đỡ, 173–183,5 s và 187,8–194 s, rõ nhất ở cỡ MS 179–183 s. Giá đuốc có trong mã nền HC-BG-013 nhưng chỉ chênh 1,04–1,07:1 với tường nên mắt không thấy. Đây là phán đoán theo hình người xem nhận được, không phải theo mã.', 'evidence': ['/tmp/claude-0/s/587212969510/scratchpad/qa_cq/l.png', '/tmp/claude-0/s/587212969510/scratchpad/qa_cq/ee.png', '/tmp/claude-0/s/587212969510/scratchpad/qa_cq/h.png']}
- 173,0 s, nặng: 173–194 s (trừ cỡ ECU 183,5–187,7 s): ngọn lửa cạnh cửa trông như treo lơ lửng trên tường. Bó đuốc và vòng sắt có vẽ, nhưng độ tương phản với tường chỉ 1,04–1,07:1 (đo ở 176 s) nên không nhìn thấy; ở cỡ MS 179–183 s lửa nằm sát góc phải trên, phía dưới không thấy giá. Đây là điểm sáng nhất của cảnh kết. Ghi vào blockers.
- 65,4 s, nặng: 64,8–66,6 s: máy đẩy vào mặt làm tay, dao và thẻ trôi khỏi mép dưới đúng lúc khắc nhát thừa. Khán giả chỉ nghe tiếng dao, không thấy khía sâu tay, trong khi cả câu lật truyện ở 155 s dựa vào khía này. Nét mặt Mặc lúc đó đọc như cười ranh, không phải sợ.
- 68,8 s, nặng: 13,6 s, 68–84 s và 119–144 s dùng cùng một thẻ treo: cùng nét khắc, cùng ba khía bằng nhau. Số từ ba trăm lên ba nghìn mà hình không đổi; câu "khía cuối hơi sâu tay" (80 s) sai với hình.
- 176,5 s, vừa: 172,5–194 s: cú lật "mỗi đêm đem trả lại một nắm" chỉ có trong lời kể. Hình chỉ có bà Lựu đứng cầm thúng đậy nắp trước cửa; không ai mở thúng, không thấy hạt thóc nào. Tiếng thóc ở 176,85 s thấp hơn lời kể khoảng 14 dB nên cũng khó nhận ra.
- 50,7 s, vừa: Tiếng nền tụt về gần câm tuyệt đối ở bốn chỗ nối cảnh: 50,7–51,2 s, 84,3–84,7 s, 103,3–103,8 s, 118,8–119,7 s (bản trộn −81 đến −86 dBFS, nền các cảnh khoảng −30 đến −54). Đo trên rãnh effects thì tiếng nền tắt hẳn rồi mới vào lại, dễ nghe như mất tiếng, không phải lặng có chủ ý.
- 114,3 s, vừa: 114,3–119,4 s: Mặc há miệng đứng yên khoảng 5 giây trong lúc Hứa nói câu "Chuột nhà này…", trông như Mặc đang nói hoặc hình bị kẹt.
- 69,3 s, vừa: 69,3–73,6 s: "Ba nghìn! Còn những ba nghìn!" nhưng cả hàng người giữ nguyên tư thế, không ai ngẩng lên, không rõ ai nói. Mất cao trào vui của lời nói dối.
- 37,0 s, vừa: 37–51 s, 69–84,5 s, 119–144 s: tay Mặc chìa ra, bàn tay mở, giữ gần nguyên một dáng; Hứa đứng yên tay sau lưng. Diễn chủ yếu bằng đầu, mắt, miệng. 95–103,4 s nhà bà Lựu cũng gần như tĩnh hơn 8 giây.
- 37,5 s, vừa: 37,5–42,7 s: Mặc bị mép phải cắt dần mất nửa mặt khi máy đẩy vào. Cùng kiểu: Lựu ở 92,5–95 s (mép trái), Khuyển ở 130,6–136,5 s (mép phải), Mặc ở 139,4–144,4 s (mép phải).
- 39,0 s, vừa: 37,5–42,7 s có vệt vàng sáng đứng rộng 5 px chạy dọc mép phải khung; 11,5–12,5 s vệt 3 px ở mép phải; 73,5–78,5 s vệt nhòe khoảng 5–8 px ở mép trái. Có vẻ viền sáng nhân vật được tính cả lên cạnh bị khung cắt.
- 53,0 s, vừa: 51–59 s: dao khắc là hình thoi xám tù, lưỡi không chạm mặt thẻ, có lúc nằm đè qua cổ tay kia và đùi; phoi bay ra từ đùi. Không tính là xuyên người vì nằm phía trước, nhưng hành động khắc không đọc ra.
- 1,3 s, vừa: 1–8,3 s: tựa phim nâu sẫm nét mảnh đè lên chân hàng người trên nền nâu, tương phản thấp, nặng nhất ở 1,3–4 s; dòng năm và nơi chốn nhỏ, khó đọc ở 640 px. Chính tả đúng.
- 190,0 s, vừa: Câu "Nhân vật và tấm thẻ hư cấu…" chỉ nằm trong metadata MP4, không hiện trên hình ở bất cứ đâu. Người xem không biết phần nào là hư cấu.
- 84,5 s, nhẹ: 84,5–88 s: toàn cảnh nhà bà Lựu tối và rộng, hai người và cái bát úp rất nhỏ đúng lúc Tảo hỏi về bát; không có cận cái bát. Sau đó nói "Cháu ăn đi" mà bát không có gì.
- 155,8 s, nhẹ: 155,8–172 s: đầu bà Lựu ép sát và che một phần thái dương, tóc Mặc suốt 16 giây; ý thân mật đọc được nhưng hai mặt dính nhau. Động tác ngồi 156,45–156,7 s quá nhanh cho người già, chân rời đất vài khung.
- 120,6 s, nhẹ: 119,5–121,3 s: Khuyển đi ngang trước hàng người, tay và thân che trọn mặt Tảo rồi mặt bà Lựu; khung chật và khó đọc.
- 8,6 s, nhẹ: 8,58–10,4 s: mảng cột tối mờ chiếm khoảng một phần tư khung trái, che hàng người ngay đầu cỡ máy.
- 13,2 s, nhẹ: 13,2–28 s: ông lão đứng đúng sau lưng bà Lựu, râu và mũ thò ra như dính vào người bà.
- 70,0 s, nhẹ: Đám đông lặp bản sao đứng gần nhau: S4 nhiều cô địu con và anh đeo cuộn thừng giống hệt, S8 có 3–4 người áo trắng khăn xanh.
- 53,5 s, nhẹ: S3 và S6: gốc cây Mặc ngồi nằm ở lớp nền mờ, nhìn như bóng, người hơi lệch khỏi chỗ ngồi.
- 108,7 s, nhẹ: Lời máy nghe lại sai nhiều nhất ở 108,7 s "Còn số thật?" (CER 0,56), 116,4 s câu chuột đem thóc (0,44), 35,9 s (0,42) và 155,2 s "Biết rồi. Biết từ hôm cậu khắc…" (0,31). Hai câu 116,4 s và 155,2 s là mấu chốt, cần người nghe lại.
- 57,0 s, nhẹ: Phụ đề đè lên tay và thẻ ở 56,5–59,3 s và 111–114,5 s. Không thấy phụ đề đè mặt trong các khung đã xem.
- 70,0 s, nhẹ: Không chắc về lịch sử: người áo trắng khăn xanh giống nho sinh đời sau; bát trắng có chân giống đồ sứ đời sau; kiểu mái và đấu củng. Cần nguồn đối chiếu, chưa coi là sai.

Cách chấm: Tác nhân không tham gia làm phim. Khớp sha256 của MP4 với index.json và technical.json. Tự trích khung bằng ffmpeg và xem ít nhất một chuỗi cho mỗi cảnh S1–S9 (2–8 khung/giây, riêng động tác ngồi ở S8 24 khung/giây), phóng cận độ phân giải gốc ở chỗ nghi, xem lưới 640 px. Quét vệt mép cả phim ở 2 khung/giây. Không xem phim chạy liên tục như người, nên cảm nhận nhịp là suy từ chuỗi khung và mốc thời gian. KHÔNG NGHE ĐƯỢC NHƯ NGƯỜI: mục lời và mục âm thanh chấm bằng phổ, độ lớn tự đo trên bản trộn và ba rãnh thành phần, report.json, technical.json và lời máy nghe lại trong heard.json (không chạy lại nhận dạng). Chưa kiểm được: giọng có tự nhiên, đúng dấu, phân biệt được từng người hay không; nhạc có hợp cảm xúc hay không. Khớp miệng lấy từ số đo kỹ thuật 34/34 trong ±2 khung, chỉ đối chiếu bằng mắt vài chỗ. Ảnh chứng nằm ở thư mục tạm, có thể bị dọn. Điểm này là của tác nhân, không thay điểm người duyệt.

### WW3-01

- **Lỗi chặn:** 45,5–50,5 s (S4, Khôi, vắt qua chỗ cắt 47,83 s, trúng câu "Ga tôi... biển rơi mất rồi"): ống nghe lơ lửng. Nắm tay đặt ở khóe miệng, còn thân ống nằm sau đầu và đầu nói đè sau vai; không ngón nào chạm ống. Nhìn rõ ở 1080p. Ảnh: /tmp/claude-0/s/587212969510/scratchpad/qa_ww3/z4.jpg (hai ô trên), /tmp/claude-0/s/587212969510/scratchpad/qa_ww3/hand_gap.jpg, /tmp/claude-0/s/587212969510/scratchpad/qa_ww3/f50_5.jpg
- 2,0 s, nhẹ: 1–10,7 s: tựa "GA SỐ 9" đè lên chân đám đông và phần dưới người Nhím; không che mặt. Chính tả đúng, nhãn giả tưởng rõ.
- 11,0 s, vừa: 11–16,5 s và mọi toàn cảnh sân ga (0–11, 22–27, 137–145, 179–191 s): đám đông là bản sao lộ liễu. Trong một khung có nhiều người áo phao đỏ, mũ bảo hiểm đỏ, mũ trùm xanh, đầu bếp và ông cụ giống hệt nhau.
- 12,0 s, vừa: 11–22 s: mặt người đám đông chồng lên nhau. Mũ bảo hiểm và mũ trùm dính mặt như đang hôn; người ngồi mũ xanh úp mặt vào hông người áo phao.
- 12,0 s, nhẹ: 11–16,5 s: loa ga nói nhưng trong khung không có loa; máy đẩy vào tấm áp phích trống.
- 28,0 s, nhẹ: 25–32,5 s: An chìa một tay vào khoảng không, không nhìn máy thoại cũng không nhìn ông Bách; khung đứng yên, nền trống nhiều.
- 33,6 s, nặng: S2: nhấc ống nghe bằng cú đổi hình một khung. Khung trước ống còn treo dọc trên máy, khung sau đã nằm chéo trong tay trước mặt An, không có động tác nắm. Cánh tay cắt ngang mặt 33,3–34,0 s và ống lướt qua mắt khoảng 34,3 s.
- 37,7 s, nhẹ: Bốn lỗ im dưới −50 dB ngay chỗ nối cảnh: 37,69–38,21; 41,13–41,83; 156,03–156,37; 167,12–167,66 s. Nền phòng tắt hẳn rồi bật lại; riêng 156,03 s nằm trong đoạn lặng có chủ ý. Có thể nghe như rớt tiếng, tôi không nghe được để chắc.
- 39,5 s, vừa: 39,5–41,5 s: miệng An đứng yên ở thế há to trong lúc câu đầu của Khôi "A lô? Ai đấy?" phát ra, khi người xem chưa thấy Khôi; dễ hiểu nhầm là An nói.
- 40,0 s, vừa: 34–94 và 156–179 s: ống nghe quá dài, đầu nói nằm ở ngực thay vì gần miệng; dây xoắn trông như xích sắt. Tay còn lại của An và Khôi gập ra sau thân nên bàn tay mất gần hết các cảnh gọi điện, trừ vài cử chỉ ngắn.
- 45,5 s, nặng: 45,5–50,5 s: ống nghe không nằm trong tay Khôi (xem blockers). Từ khoảng 49 s đầu nghe còn chạm mắt và nắm tay che một phần miệng đang nói.
- 59,5 s, vừa: Câu then chốt "Đèn hai bên chung một dây…" bị máy nhận dạng nghe sai (CER 0,53, câu đầu mất hẳn). Đây là lần duy nhất phim nói luật chung đèn, và hình không minh họa.
- 84,8 s, nặng: 84,8–86,8 s (Khôi) và 87,2–88,9 s (An): cùng lỗi với 45,5 s nhưng nhẹ hơn. Khi ngẩng đầu, nắm tay tì vào cằm còn cẳng tay vắt ngang ống, không nắm ống. Đầu nghe lấn vào mắt.
- 85,5 s, nhẹ: 85–93 s: bụi rơi vẽ thành vạch thẳng có chấm tròn ở đầu, trông như mưa hoặc nước nhỏ.
- 93,6 s, nhẹ: 93,3–94,3 s: chuyển cảnh nhiễu sóng che mặt An gần một giây; ý hợp với đường dây thoại.
- 98,0 s, vừa: 97,8–101,7 và 104,8–108,4 s: nửa mặt An bị cắt ở mép trái, có cả mắt đang nhìn, tranh chú ý với ông Bách đang nói. Lặp lại ở 127–131,7 s: máy trôi dần cắt đôi mặt An.
- 108,4 s, vừa: 108,4–118,6 s: hai người giữ một thế gần như không đổi suốt 10 giây, An chìa tay lơ lửng, tay ông Bách ở hông. Lời đang căng nhưng thân không đổi.
- 118,6 s, vừa: 118,6–145 s: sổ của cô Tuyến nằm phẳng trước ngực trong khi hai bàn tay đều ở chỗ khác. Thiết kế ghi "sổ kẹp nách", và ở 119 s đọc được như vậy; ở 129 s và lúc đi (142 s) sổ trông như dán vào áo. Không xếp là lỗi chặn vì ý kẹp nách có thật.
- 121,0 s, vừa: 118,6–131,7 s: ông cụ, người mẹ và đầu bếp chồng ba mặt thành một khối ở mép phải.
- 137,8 s, nhẹ: 137,8–140 s: tiếng "Cắt dây đi!" không gắn với ai trong khung; không thấy ai mở miệng ở cỡ toàn.
- 142,0 s, nặng: 141,9–145 s: cô Tuyến lùi về nhưng đi đè lên đầu bếp, người mũ trùm rồi dừng chồng lên người mẹ, che mặt từng người. Chân cô đứng cao hơn chân họ (tức xa hơn) mà hình lại vẽ phía trước, nên đọc như đi xuyên đám đông. Chưa xếp là lỗi chặn vì cô luôn ở lớp trên và ánh sáng đang tắt.
- 145,5 s, nặng: 145,5–155,75 s: cảnh tình cảm nhất. Đầu An lật ngược hẳn so với thân (ba lô bên trái, mặt cũng quay trái), mắt nhìn ngang rồi nhìn lên, không nhìn xuống Nhím đang hỏi.
- 145,5 s, nặng: Không hề thấy dây bị cắt sau "Cắt dây đi!", cũng không thấy nối lại trước 156 s. Người xem một lần phải tự đoán vì sao An gọi được.
- 156,3 s, vừa: Tiếng nhấc ống nghe phát lúc 156,35 s nhưng An đã áp ống vào tai từ khung đầu của cảnh (155,75 s). Tiếng cầu dao 157,95 s thì khớp lúc đèn sáng lại.
- 158,8 s, nặng: Cao trào "Ba nghìn bốn trăm hai. Ba nghìn bốn trăm ba." bị máy nghe thành "Mạng nguyên bản châm hài…" (CER 0,73). Nếu người nghe cũng mất câu này thì mất luôn ý Khôi vẫn đếm giữ đèn.
- 173,8 s, nặng: "Hai đêm rồi mà" có CER 1,09 (tệ nhất phim). Hình cũng không có dấu hiệu nào cho thấy hai đêm đã qua.
- 176,2 s, vừa: "Tay của tôi mỏi rồi" thiếu gốc: chưa cảnh nào cho thấy Khôi giữ cần hay giữ đèn, chỉ thấy anh cầm điện thoại.
- 180,0 s, vừa: 179,9–186,4 s: Nhím nói "Đèn về", người kể nói bên kia "vừa bớt đi một dãy đèn", nhưng hình đứng yên về ánh sáng (độ sáng trung bình 108 ở cả 180, 184 và 186 s). Câu kết không có hình trả lời.
- 187,2 s, nhẹ: 187,2–190,8 s: chữ kết đúng chính tả, không chạm phụ đề (câu cuối hết ở 186,40 s). An vắng mặt trong cảnh kết.

Cách chấm: Kiểm sha256 của MP4 bằng hashlib, trùng index.json. Xem hình bằng khung tự trích từ chính MP4 (dải 1–24 hình/giây cho cả 14 cảnh, phóng cỡ gốc ở chỗ nghi ngờ), thêm các tờ shots, phone và audio.png có sẵn; không xem tờ motion. Tác nhân không nghe được: mục loi và am chấm bằng phổ, độ to, silencedetect, số che lấp trong stems/report.json (giọng trên nhạc trung vị 14,0 dB; giọng trên tiếng động thấp nhất 13,1 dB), heard.json và so mốc tiếng động với mã cảnh. CER trung bình đo trên bản trộn là 0,172 (heard.json), cao hơn 0,08 trong technical.json; CER là dấu hiệu, không chứng minh người nghe không hiểu. Khớp môi lấy theo số máy của người làm (29/29 câu trong ±2 khung), tôi không đo lại. Không kiểm được: thanh điệu, độ tự nhiên và độ phân biệt của giọng, cảm giác nhạc, xem liền mạch theo thời gian thực. Không tra "Tân Khê" có trùng địa danh thật không. Ảnh bằng chứng nằm ở /tmp/claude-0/s/587212969510/scratchpad/qa_ww3/ (tạm, ngoài repo). Điểm của tác nhân, không thay điểm người xem.
