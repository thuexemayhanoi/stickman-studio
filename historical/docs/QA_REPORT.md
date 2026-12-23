# QA ba đoạn thử

Sinh tự động bằng `python -m historical.qa.report` từ `qa/evidence/trials/`. Mỗi bảng chỉ nói về đúng file MP4 có SHA-256 ghi dưới đây.

## Tình trạng

| Đoạn | SHA-256 | Dài | QA kỹ thuật (máy đo) | Tác nhân QA độc lập | Người duyệt |
| --- | --- | --- | --- | --- | --- |
| WW1-01 | `78cadf125a7bda63…` | 213,1 giây | 16/16 | 80/100, 2 lỗi chặn | **CHỜ NGƯỜI DUYỆT** |
| CQ-01 | `5dff995a3fe26442…` | 211,7 giây | 16/16 | 76/100, 1 lỗi chặn | **CHỜ NGƯỜI DUYỆT** |
| WW3-01 | `7d48a5d5141691c0…` | 207,4 giây | 16/16 | 77/100, 1 lỗi chặn | **CHỜ NGƯỜI DUYỆT** |

Điểm của tác nhân là máy chấm: xem khung hình và số đo âm thanh, không nghe được như người. Điểm này chỉ quyết định việc đẩy và hợp nhất mã. Chưa có người duyệt thì chưa đoạn nào được ghi "Đạt".

## Điểm từng mục của tác nhân QA độc lập

| Mục | Tối đa | WW1-01 | CQ-01 | WW3-01 |
| --- | --- | --- | --- | --- |
| Kể chuyện và nhịp | 20 | 17 | 17 | 16 |
| Diễn xuất | 15 | 11 | 11 | 10 |
| Nhận ra nhân vật | 10 | 8 | 6 | 7 |
| Bối cảnh, ánh sáng, máy quay | 15 | 12 | 12 | 12 |
| Bố cục điện thoại | 10 | 8 | 7 | 8 |
| Lời và khẩu hình | 10 | 8 | 8 | 7 |
| Nhạc, tiếng động, khoảng lặng | 10 | 8 | 7 | 8 |
| Nhất quán lịch sử | 10 | 8 | 8 | 9 |

## Benchmark thật trên máy này

| Đoạn | Máy | Tiến trình | Khung | Thời gian dựng | So với thời lượng phim | ms/khung/tiến trình | RAM đỉnh | MP4 | Tải máy trước khi chạy |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| WW1-01 | 4 vCPU 2.30GHz, 15,7 GB, không GPU | 4 | 5115 | 9,4 phút | 2,6 lần | 410 | 2,63 GB | 141,1 MB | 5,6 |
| CQ-01 | 4 vCPU 2.30GHz, 15,7 GB, không GPU | 4 | 5080 | 11,6 phút | 3,3 lần | 526 | 2,58 GB | 143,0 MB | 5,5 |
| WW3-01 | 4 vCPU 2.30GHz, 15,7 GB, không GPU | 4 | 4978 | 13,3 phút | 3,8 lần | 610 | 2,50 GB | 142,8 MB | 4,9 |

Số đo dựng đủ từ đầu, không dùng lại khúc cũ. Không suy từ benchmark Shorts. Lời thoại lấy từ kho đệm nên thời gian đọc giọng không nằm trong số này. Tải máy là trung bình một phút ngay trước khi chạy, còn dư từ việc vừa xong; trong lúc dựng không chạy việc nặng nào khác.

## QA kỹ thuật từng đoạn

### WW1-01

- h264 1920x1080 24/1 yuv420p bt709, aac 48000 2ch, 5115 khung, 5,30 Mbps, 141,1 MB
- Độ lớn -15,1 LUFS, đỉnh thật -1,5 dBTP; lời cao hơn nhạc ít nhất 14,0 dB (đo trên 16 đoạn có nhạc nền)
- Khẩu hình: 29/29 câu khớp trong ±2 khung; 48 phụ đề
- Máy nghe lại lời: CER trung bình 3,9% trên 39 câu
- Mọi mục đều đạt

### CQ-01

- h264 1920x1080 24/1 yuv420p bt709, aac 48000 2ch, 5080 khung, 5,40 Mbps, 143,0 MB
- Độ lớn -15,1 LUFS, đỉnh thật -1,3 dBTP; lời cao hơn nhạc ít nhất 14,0 dB (đo trên 10 đoạn có nhạc nền)
- Khẩu hình: 36/36 câu khớp trong ±2 khung; 49 phụ đề
- Máy nghe lại lời: CER trung bình 8,6% trên 38 câu
- Mọi mục đều đạt
- Câu cần tai người nghe lại: S1.01.0 “Sao hôm nay mở muộn? Hết rồi phải không?” (máy nghe: “Sáu hôm nay mựa muôn, hề trôi phải không?”)

### WW3-01

- h264 1920x1080 24/1 yuv420p bt709, aac 48000 2ch, 4978 khung, 5,51 Mbps, 142,8 MB
- Độ lớn -15,1 LUFS, đỉnh thật -1,5 dBTP; lời cao hơn nhạc ít nhất 13,9 dB (đo trên 9 đoạn có nhạc nền)
- Khẩu hình: 32/32 câu khớp trong ±2 khung; 53 phụ đề
- Máy nghe lại lời: CER trung bình 6,7% trên 44 câu
- Mọi mục đều đạt
- Câu cần tai người nghe lại: S12.03.0 “A lô? Cô An à?” (máy nghe: “À lô! Cô Anna.”); S13.01.0 “Anh giữ hai đêm liền rồi mà.” (máy nghe: “Anh giữ hai đêm liền xuống mà.”)

## Lỗi tác nhân QA tìm thấy

### WW1-01

- **Lỗi chặn:** 6,917 s (khung 165 sang 166): người đứng đầu hàng, đội mũ lưỡi trai nâu, biến mất nguyên cả người, gồm mặt và tay, trong đúng một khung. Khung 6,875 s còn đủ; khung 6,917 s chỉ còn nền. Không mờ dần, không bước ra, không có vật che, máy không cắt cảnh. Người này cao khoảng 310 px, đứng gần giữa khung. Thuộc mục 'mặt hoặc tay biến mất'.
- **Lỗi chặn:** 179,25-199,67 s, rõ nhất ở cỡ trung 183,1-199,7 s: đùi và vạt váy của Gấm xuyên vào lòng hòm thư. Váy vẽ đè lên các lá thư và nắp hòm phía sau, nhưng lại bị thành trước của hòm che, tức là chân nằm trong lòng hòm; bàn chân lại ló ra ngoài cạnh trái hòm. Soi ở cỡ gốc tại 185,6 s và 197,0 s. Đây là xuyên thật, không phải che khuất đúng lớp; mức 'thấy rõ' là phán đoán của người chấm. Từ 203,0 s hòm đặt tách ra thì hết lỗi.
- 6,9 s, nặng: Người đứng đầu hàng biến mất trong một khung (xem blockers).
- 185,6 s, nặng: Đùi và vạt váy Gấm nằm trong lòng hòm thư suốt cảnh lật chuyện (xem blockers).
- 57,2 s, vừa: Khoác áo, động tác quan trọng nhất phim: áo nhảy trong một khung từ tay Thìn sang vai Lành (57,125 sang 57,167 s), không có động tác quàng; áo che nửa mặt Lành tới khoảng 57,4 s.
- 189,0 s, vừa: Phu trạm chìa thư rồi rút thư về hông, giữ tới 189,95 s; cắt sang 190,0 s thư đã ở tay Gấm. Thiếu động tác trao thư.
- 113,0 s, vừa: Thời gian khó theo: mở đầu tháng Giêng 1917, giấy báo tử ghi 24 tháng Tư mà không có mốc chuyển. Cảnh hiên quanh ngày 29 tháng Tư vẫn tuyết rơi và đụn tuyết dày, khó tin ở Angoulême.
- 121,8 s, vừa: Cổ áo khoác che gần hết miệng Lành suốt câu 'Bà cụ chỉ có mỗi anh ấy' (121,85-123,4 s); 129,1-130,1 s và 171,3-171,5 s bị che nhẹ hơn. Không xem được khẩu hình.
- 79,1 s, vừa: Chồng áo xanh lọt vào mép phải trên, bị cắt khung và không thấy tay ôm (79,1-81,0 s), trông như lơ lửng. Cảnh kế cho thấy Lành đang ôm áo nên xếp là lỗi khung hình.
- 203,0 s, vừa: Hòm thư đổi chỗ giữa hai cảnh cùng bối cảnh: sát chân Gấm tới 199,67 s, cách hẳn sang phải từ 203,0 s.
- 1,0 s, vừa: Dòng 'Nhân vật và thư từ hư cấu trên nền lịch sử có thật.' quá nhỏ ở khung rộng 640 px và chỉ hiện khoảng 3 giây. Chữ kết ở 210 s cũng nhỏ.
- 104,6 s, vừa: Máy nghe lại kém ở vài câu: 'Mẹ ơi, con vẫn khỏe.' (CER 0,429), 'Có thịt hôm nào?' ở 31,77 s (0,417), 'Trước cả lá thư đầu tiên.' ở 184,18 s (0,316). Cần người nghe lại.
- 162,0 s, nhẹ: Nhạc nền chỉ thấp hơn lời khoảng 5 dB quanh câu 'Trước chỉ khoe thịt' (161,98 s) và 'Hai người viết thuê, hai đầu biển' (200,52 s); các câu khác phần lớn chênh 8-26 dB.
- 90,5 s, nhẹ: Đầu nhân vật đổi góc mặt trong một khung, trông giật: 25,79; 85,50; 90,50; 92,75; 120,13; 171,33; 195,58 s.
- 68,0 s, nhẹ: Cửa tự mở, tay Thìn không chạm nắm (68,05-68,45 s), rồi tự đóng ở 70,7-71 s.
- 81,0 s, nhẹ: Khói tẩu của bác Kèn là các bong bóng tròn cạnh trán, không bốc từ nõ tẩu (cả 21-23 s, 116-127 s).
- 74,0 s, nhẹ: Người thợ ở mép phải ngồi hoặc quỳ sát sàn với tư thế khó hiểu (74-77 s).
- 41,2 s, nhẹ: Lá thư che một phần mặt Lành khi đọc (41,2-44,5 s; 161-164 s).
- 158,1 s, nhẹ: Tay cầm dấu đứng yên ở mép phải khoảng 1 giây sau khi đóng.
- 181,0 s, nhẹ: Nhãn ghi 'Một làng ven sông' nhưng cảnh không có sông.
- 137,1 s, nhẹ: Điểm lịch sử còn ngờ: giấy báo tử và dấu 'ĐÃ KIỂM DUYỆT' bằng tiếng Việt, trong khi giấy tờ thật nhiều khả năng bằng tiếng Pháp. Chấp nhận được nếu coi là ước lệ.

Cách chấm: Kiểm sha256 trước khi chấm và ngay trước khi ghi phiếu. Xem hết gói ảnh review, phụ đề và heard.json; tự trích ảnh nhiều đoạn trải suốt phim; quét chênh lệch từng cặp khung của cả 5115 khung để tìm cú nhảy, rồi soi ở cỡ gốc các chỗ nghi. KHÔNG NGHE ĐƯỢC NHƯ NGƯỜI: mục lời và âm chấm bằng phổ, ebur128 (-15,1 LUFS, LRA 14,3 LU, đỉnh thật -1,5 dBFS), silencedetect (ngưỡng -50 dB, từ 0,4 s: chỉ lặng ở 212,7 s cuối phim), mức lời so với nền quanh từng câu và lời nhận dạng lại (CER trung bình 0,106, không câu nào mất tiếng). Mốc tiếng đóng dấu (khoảng 157,2 s) và đóng cửa (khoảng 70,8 s) khớp hình. Chất giọng, cảm xúc giọng và độ hay của nhạc chưa được đánh giá. Khẩu hình chỉ xem qua khung hình. Lịch sử chấm theo hiểu biết, không tra mạng. Không đọc phiếu hay báo cáo vòng trước. Đây là điểm của tác nhân, không thay điểm người duyệt.

### CQ-01

- **Lỗi chặn:** 13,17–27,3 s (S1.2 và S1.3, khoảng 14 giây): búi tóc và trâm của người đàn bà địu con nằm trên mặt, che gần hết mắt trái, vì không lật theo đầu khi đầu quay ngược hướng thân. Thuộc loại vật lơ lửng hoặc xuyên người thấy rõ. Bằng chứng: khung 13,2; 14,5; 16,0; 20,0; 22,3; 23,5; 25,5; 27,0 s trích từ MP4; thấy được cả ở khổ 640 px trong out/historical/CQ-01/review/phone_01.jpg (13,7 và 23,7 s). Đối chứng đúng: 9,0–13,0 s và 72,9–76,8 s.
- 10,2 s, nhẹ: 10,0–10,3 s: cuộn dây chạm cằm và khóe miệng người đàn ông đang nói; ông già phía sau bị che nửa mặt gần hết S1.1.
- 13,2 s, nặng: LỖI CHẶN. 13,17–27,3 s (hai cỡ máy liền nhau): người đàn bà địu con quay đầu sang trái, thân hướng phải; búi tóc và trâm không lật theo đầu nên nằm trên mặt, che gần hết mắt trái, đầu trâm chạm sống mũi. Đối chứng 9,0–13,0 s búi tóc nằm đúng sau gáy ở cả hai hướng.
- 27,9 s, vừa: Tiếng bước chân lệch hình: mẫu bốn bước rơi ở 27,3; 27,9; 28,5; 29,1 s, còn Mặc bước nhanh hơn và đi tới khoảng 31,1 s. Từ khoảng 29,7 s chân đi mà chỉ còn nền kho. Đây lại là chỗ thoại dựa vào: 'Cậu nghe thấy gì?' / 'Dạ, tiếng chân con.'
- 54,4 s, nhẹ: Dăm tre vẫn bắn ở mép trên khi lưỡi dao đã ở giữa mặt thẻ.
- 61,6 s, nhẹ: 60,3–64,6 s và các cận Quan Hứa: quai mũ phía xa cắt ngang mắt, râu là các nét rời, có sợi thò sau hàm khi đầu nghiêng.
- 85,8 s, vừa: 85,6–86,8 s: cánh tay chỉ của bà Lựu che miệng đúng lúc nói câu gài 'Khía cuối hơi sâu tay'.
- 89,9 s, vừa: 88,5–109 s: bà Lựu ngồi, váy thu thành hai ống chân co sát, không rõ ngồi trên gì, vẫn đeo giỏ trong bữa ăn. Lời giục 'Cháu ăn đi' nhưng không ai động vào bát.
- 110,0 s, nhẹ: Phụ đề ngắt giữa cụm: 'Hôm / nay bớt bốn mươi' (110 s), 'chỉ / hơn nhau một khía' (57 s).
- 129,8 s, vừa: Người đàn bà địu con ở S1 và S4 mặc áo nâu cam, địu xanh, váy nâu; ở S7 cùng búi tóc, cùng em bé nhưng áo xanh lá, địu tím, váy rêu. Đọc như một người bị đổi áo.
- 129,8 s, vừa: 129,3–131,4 s và 133,7–137,5 s: người đeo dây đứng đè lên người đàn bà địu con, đầu và cuộn dây che gần nửa mặt chị.
- 134,0 s, vừa: Hàng người bị nhân bản: hai người đeo cuộn dây cùng mẫu đứng gần nhau ở 133,7–137,5 s và 152–155 s (lần sau chỉ khác màu khăn); hai người đàn bà cùng mẫu ở 72–77 s.
- 135,5 s, nhẹ: 135,5–137,3 s: sau 'Thằng này nó bịp cả phố!' tiếng tụt còn khoảng -70 dBFS vì nền đám đông dừng và nền chim không có tiếng. Lặng có chủ ý kịch nhưng dễ bị tưởng mất tiếng.
- 137,8 s, vừa: 137,5–143,4 s: tay chống hông phía xa của Khuyển chỉ lộ mẩu tay áo rồi khuất hẳn sau thân, nhìn như cụt tay ở cỡ trung cận.
- 143,9 s, vừa: 143,7–151,2 s: Khuyển ôm người 'đứng cho ấm', tay phía xa vòng ra sau thân và các ngón thò ra ở mép lưng. Đúng thứ tự lớp nên chưa xếp là xuyên người, nhưng tư thế sai ý và nằm ngay ở điểm gây cười.
- 151,5 s, nhẹ: Chuyển cảnh bằng khói xám đặc dùng ba lần (khoảng 151,5; 181; 201 s), lặp và che nhân vật. Bé Tảo vào cảnh cuối từ trong đám khói này.
- 164,5 s, vừa: 164,0–172,5 s và 178,5–181 s: bà Lựu duỗi thẳng tay về phía vai Mặc nhưng bàn tay dừng lưng chừng, không chạm vào người, giữ cứng nhiều giây ngay cao trào.
- 177,4 s, nhẹ: 36,6; 57,8; 177,4 s: khóe miệng Mặc tràn qua viền mặt khi quay ba phần tư.
- 185,0 s, nhẹ: 184–187 s: vòng sẫm mờ ở tiền cảnh dưới phải không rõ là vật gì; nửa phải khung là tường trống.
- 191,6 s, nhẹ: Điểm ngờ lịch sử: hạt vẽ dài như thóc lúa, trong khi miền Bắc Trung Quốc thời ấy chủ yếu ăn kê; khăn quấn của bà Lựu và mũ của Hứa chưa rõ có căn cứ; 'phường' là đơn vị đời sau, chấp nhận được khi Việt hóa.
- 191,8 s, nhẹ: 190,8–192,6 s: đỉnh đống thóc nằm sau vành sau của thúng, tách khỏi mặt thóc bên trong; sai lớp trong cận cảnh trả ý của phim.
- 193,0 s, nhẹ: 193,0–193,5 s: đuôi tiếng thóc đổ chồng lên đầu câu của bé Tảo; lời chỉ hơn nền khoảng 7 dB, thấp nhất phim (các câu khác từ 10 dB).
- 206,6 s, nhẹ: Sau khi thả thóc, tay bé Tảo che miệng; Mặc ngủ ngồi với bàn tay cứng lưng chừng trên bàn.
- 208,0 s, nhẹ: Nhãn 'Câu chuyện và nhân vật hư cấu trên nền thời Chiến Quốc' có, đúng chính tả, nhưng chỉ hiện ở vài giây cuối.

Cách chấm: Tự tính lại sha256 trước khi chấm, khớp. Xem hết ảnh trong gói review, rồi tự trích khung từ MP4 bằng ffmpeg và phóng to các chỗ nghi ngờ; lỗi chặn và các lỗi vừa về hình được soi qua nhiều khung trong cùng cỡ máy, có khung đối chứng cho lỗi chặn. Không xem phim chạy liên tục như người: nhịp và chuyển động suy từ chuỗi khung, dải motion và hiệu số khung. Tiếng: KHÔNG nghe được như người. Mục lời và âm chấm bằng phổ, ebur128 (-15,1 LUFS, LRA 8,6 LU, đỉnh thật -1,3 dBFS trên tiếng trích từ MP4), silencedetect (-45 dB và -60 dB: một khoảng, 135,5–137,3 s), lời nhận dạng lại trong heard.json (CER trung bình 0,121; không câu nào mất tiếng), mức lời so với nhạc cộng tiếng động từng câu trên các rãnh trong stems (thấp nhất 6,8 dB), và so mốc tiếng với khung hình. Độ tự nhiên, cảm xúc và ngữ điệu của giọng, cùng chất nhạc, cần người nghe. Lịch sử chấm theo hiểu biết sẵn có, không tra mạng. Không đọc phiếu cũ, thư mục rounds, git log, STATUS hay QA_REPORT. Đây là điểm của tác nhân, không thay điểm người duyệt.

### WW3-01

- **Lỗi chặn:** 146,42–148,4 s: cuốn sổ đỏ của Tuyên lơ lửng. Tay gần rời sổ để nắm phích cắm, tay xa buông thõng, bàn tay trống; sổ vẫn dính trước ngực và nghiêng theo thân, cánh tay gần chỉ chạm mép trên. Khung còn sáng rõ tới khoảng 147,6 s, cỡ trung, đúng cú rút dây là cao trào của phim. Đã soi chuỗi 12 khung/giây từ 146,25 đến 147,75 s và khung 1920 px tại 147,00 s: không phải che khuất, không có tay hay dây đeo nào giữ sổ.
- 182,3 s, nặng: Ống nghe của Khôi lật ngược trong đúng một khung (182,25 sang 182,29 s), đầu nghe vọt lên trên đỉnh đầu, dây xoắn vắt ngang mặt và miệng khoảng 8 khung rồi bật về. Lặp lại ở 185,13–185,33 s và ngắn hơn ở 51,88–51,96 s (3 khung). Tay vẫn chạm ống nên không tính là lơ lửng, nhưng hai lần sau rơi đúng câu xúc động nhất: 'Giữ ca tám giờ… đèn trẻ con thì tôi vẫn phải giữ chứ'.
- 148,6 s, vừa: Phích cắm vừa rơi thì đứng dựng cạnh chân Tuyên, chấu chĩa lên trời, dây đi từ dưới lên, không có gì giữ, yên khoảng 1 s tới lúc cắt cảnh (149,55 s). Cảnh đã tối (độ sáng trung bình khoảng 37/255) nên không ghi thành lỗi chặn riêng, nhưng cùng loại với cuốn sổ. Ở 147,75–148,38 s phích đang do tay gần cầm lại bị vẽ sau tay xa.
- 149,6 s, vừa: Người nền bị nhân bản trong cùng khung: 149,6–153 s có hai người áo mũ xanh, hai nhạc công râu với hộp đàn và hai người mẹ địu con giống hệt nhau; 0–5 s và 22–25 s có hai đầu bếp giống hệt; 11,0–11,7 s có hai người giao hàng mũ đỏ. Ở 151–153 s người áo xanh bên phải còn chồng gần hết lên ông cụ.
- 123,6 s, vừa: Nối cảnh hỏng khi Tuyên vào chuyện: An quay phắt sang trái trong một khung ở 122,54 s như có người đến từ trái, cắt sang thì Tuyên đứng bên phải và An đã nhìn phải. Bảng vẽ, ông Bách và túi bút của Nhím biến mất trong cùng nhát cắt dù An và Nhím vẫn ở chỗ cũ.
- 199,5 s, vừa: Cơ chế chia đèn khó hiểu ở đoạn kết: cần gạt của Khôi ở trên suốt lúc anh nói đang giữ ca, đèn ga An sáng lại từ khoảng 192,4–193,5 s, mãi khoảng 200 s anh mới gạt xuống và phòng anh mới tối. Kết quả đến trước nguyên nhân, làm yếu câu chốt 'có người vừa bớt đi một dãy đèn'.
- 62,6 s, vừa: Câu giải thích luật chơi của cả phim ('Cô bớt đi thì chỗ tôi sáng, tôi bớt đi thì chỗ cô sáng') là câu dài khó nghe nhất: máy nhận dạng lại sai 0,35, thành 'Tụi bất đi thì chỗ tôi xa'. Lúc đó hình chỉ có Khôi cầm ống nghe, không có hình ảnh nào minh hoạ hai đầu dây sáng tối thay nhau.
- 194,5 s, vừa: Câu báo tin vui của Nhím 'Tám giờ rồi ông ơi. Đèn về.' bị nhận dạng sai 0,42 ('Khánh sờ rồi ông ươi đẹp về'), dấu hiệu giọng trẻ con đọc chưa rõ ở đúng điểm chốt cảm xúc. Các câu ngắn 142,72 s (0,38), 176,22 s (0,38), 172,05 s (0,30) và 153,65 s (0,25) cũng sai nhiều.
- 164,0 s, vừa: 149,6–153 s, 163–171 s và 200–207 s tối: độ sáng trung bình 41–49/255 so với khoảng 76 ở cảnh gọi điện. Trên điện thoại giữa ban ngày khó thấy mặt và hành động cắm lại dây.
- 33,6 s, vừa: Khi nhấc máy, ống nghe đổi kiểu trong một khung: ống treo to, bẹt, một màu thành ống nhỏ hơn có đổ bóng (33,53 sang 33,62 s). Lặp lại ở 168,33 sang 168,46 s.
- 41,0 s, vừa: Khoảng 41–90 s An và Khôi gần như giữ nguyên một dáng áp ống nghe. Có ngả người, chớp mắt, đổi nét mặt và tay kia ra điệu, nhưng thân dưới đứng im, cảnh gọi dài nhất phim hơi tĩnh.
- 105,0 s, nhẹ: Mảnh mặt lọt mép khung: nửa con mắt của Nhím ở góc dưới trái 105–108 s và 121,4–121,9 s; vệt mặt An ở mép trái 135,6–136,3 s.
- 124,0 s, nhẹ: Miếng vá màu be ở khuỷu tay áo Tuyên trông như một bàn tay rời đặt trên sổ (124–148 s). Ở 124,4–125,4 s sổ chỉ được ép bằng bắp tay, chưa có bàn tay đỡ, là gốc của lỗi chặn về sau.
- 107,5 s, nhẹ: Hết câu 'Tân Khê là… bên kia' ở 107,45 s, miệng An giữ nguyên hình mở tới lúc cắt (107,93 s). Có thể đọc là sững sờ, nhưng miệng cứng không khép.
- 172,1 s, nhẹ: Khôi đếm 'Ba nghìn bốn trăm hai, ba nghìn bốn trăm ba' mà phim không cho biết đếm gì.
- 203,5 s, nhẹ: Chữ nhỏ ở thẻ 'Hai đêm sau' và thẻ kết khó đọc ở 640 px; thẻ kết đè lên chân Khôi.
- 5,0 s, nhẹ: MẶT ĐƯỢC: nhãn giả tưởng rõ ở cả hai đầu phim (thẻ 'TRUYỆN GIẢ TƯỞNG · mọi địa danh và sự kiện đều hư cấu' khoảng 0,7–10 s, lời dẫn 'Một thành phố không có thật', thẻ kết). Không nhắc quốc gia hay sự kiện thật, không máu me, không hướng dẫn vũ khí, không thấy lỗi chính tả.
- 75,2 s, nhẹ: MẶT ĐƯỢC: lời thoại kín và có duyên, chi tiết cài trước được trả lại sau (canh mặn, con vẹt thành 'Ga Con Vẹt', 'Vì chú ấy ở xa quá', câu chốt về đầu bên kia chiến tuyến).
- 98,0 s, nhẹ: MẶT ĐƯỢC: hai ga phân biệt tức thì bằng ánh sáng, một bên ấm hổ phách, một bên lạnh xanh ngọc, có viền sáng, bụi và nền mờ; đèn vừa là ánh sáng vừa là chuyện phim.
- 191,0 s, nhẹ: MẶT ĐƯỢC: 189,6–191,9 s Khôi từ mệt, chớp mắt, ngẩng lên rồi cười ở 'Tay của tôi mỏi rồi' là đoạn diễn tốt nhất; mắt, đầu và miệng ăn với câu nói.
- 147,6 s, nhẹ: MẶT ĐƯỢC: tiếng động khớp hình trong khoảng 0,1–0,2 s ở nhấc máy (33,5 và 168,4 s), rút phích (147,6 s) và cắm lại (165,8 s); quãng lặng 163–165,6 s vẫn còn nền khoảng -59 dB nên là lặng có chủ ý, không phải mất tiếng.

Cách chấm: Tự tính lại sha256, khớp. Xem hết gói ảnh dựng sẵn; tự trích toàn phim 6 khung/giây ở 960 px và khung 1920 px tại các mốc nghi ngờ; soi chuỗi 8–24 khung/giây cho mọi lỗi nặng và lỗi chặn; so sai khác từng cặp khung trên cả 4978 khung để dò chỗ nhảy hình. TIẾNG: tác nhân không nghe được như người. Điểm lời và âm chỉ dựa trên phổ, độ lớn (ebur128: -15,1 LUFS, LRA 8,6 LU, đỉnh thật -1,5 dBFS), silencedetect (chỉ có 0,3 s lặng ở cuối phim), mức tiếng từng câu và từng khoảng nghỉ, lời máy nhận dạng lại từ bản trộn (tỉ lệ sai ký tự trung bình 0,113) và so mốc tiếng với hình; không đánh giá được độ tự nhiên, cảm xúc hay thanh điệu như tai người. Khớp miệng chỉ kiểm mẫu ở vài câu. Không xem phiếu cũ, lịch sử git hay tài liệu trạng thái. Đây là điểm của tác nhân, không thay cho người duyệt và không phải kết luận 'Đạt'. Ảnh bằng chứng nằm ở thư mục tạm /tmp/claude-0/s/587212969510/scratchpad/qa2_ww3/sheets/ (g1, h1: sổ; g2: phích; g3, g4, k1, p3: ống nghe; e1: nối cảnh 123,58 s; f1: người nền).
