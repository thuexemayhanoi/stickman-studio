"""023, 024: hai giọng gốc cuối cùng chưa mã nào dùng.
025 đến 037: dùng lại giọng gốc của mã khác, đổi cao độ, cộng hưởng, tuổi và nhịp tới mức máy đo coi là người khác. Chủ dự án duyệt ngày 23/12/2026.
Đừng cho hai mã chung giọng gốc vào cùng một phim. 038 đến 040 để trống, xem docs/AUDIO.md."""
from historical.assets.vox.batch_01 import vox

vox('HC-VOX-023', 'Nữ trầm ấm, rõ chữ', 'ALL', 'Ngọc Huyền', 'Nữ ngoài 30, giọng Bắc, ấm, rõ từng chữ, tả cái không còn đó như đang nhìn thấy',
    'Chỗ này từng treo một khung cửa sổ. Mời các anh nhìn theo tay tôi.',
    speed=.94, pitch=-.6, space='room', temperature=.7,
    eq=[('hp', 90), ('low', 210, 1.5, .7), ('peak', 2600, 1.5, 1.)])
vox('HC-VOX-024', 'Nam trầm miền Nam', 'ALL', 'Adam', 'Nam ngoài 40, giọng Nam, trầm, chậm, thật thà, đùa mà mặt không đổi',
    'Ruộng nhà tôi rộng lắm, đứng đầu này gọi, chiều đầu kia mới thưa.',
    speed=.95, pitch=.4, space='room', temperature=.75,
    eq=[('hp', 65), ('peak', 420, -1.5, 1.), ('peak', 2300, 2., 1.)])

GIA = (('low', 220, -3., .7), ('peak', 1100, 3., 1.), ('peak', 2700, 2.5, 1.))
BE = (('hp', 170), ('low', 260, -3., .7))

vox('HC-VOX-025', 'Cậu bé lý sự', 'MED', 'Đoan Trang', 'Bé trai chừng 9 tuổi, nói gì cũng như đang làm chứng trước tòa',
    'Cháu không ăn vụng. Cháu chỉ thử xem cháo đã chín chưa thôi.',
    speed=1.0, pitch=2.8, formant=2.8, space='hut', temperature=.9, eq=BE)
vox('HC-VOX-026', 'Cô bé ít lời', 'WW2', 'Quỳnh Anh', 'Bé gái chừng 10 tuổi, giọng thấp hơn tuổi, hỏi một câu rồi chờ',
    'Bao giờ thầy về hả bác? Em để phần thầy cái ghế này rồi.',
    speed=.92, pitch=2.5, formant=2.4, space='room', temperature=.8, eq=BE)
vox('HC-VOX-027', 'Bà cụ khẽ mà dai', 'WW2', 'Thục Đoan', 'Nữ ngoài 70, giọng Nam, nhẹ, hỏi mãi một chuyện không buông',
    'Bà hỏi thôi mà. Cháu chưa muốn nói thì bà ngồi đây bà đợi.',
    speed=.88, pitch=1.0, formant=1.2, space='room', age=.60, breath=.26, temperature=.75,
    eq=[('hp', 120), ('low', 240, -2., .7), ('peak', 1100, 2., 1.)])
vox('HC-VOX-028', 'Bà già gắt, giấu mềm', 'MED', 'Mỹ Duyên', 'Nữ ngoài 60, giọng Nam, chua, ngắn, mắng xong mới gắp thức ăn cho',
    'Đứng đó làm gì? Vào ăn đi, để nguội rồi lại kêu.',
    speed=.98, pitch=-2.6, formant=-.6, space='hut', age=.50, breath=.12, temperature=.85, eq=[('hp', 120), *GIA])
vox('HC-VOX-029', 'Người đàn bà mệt mà chua', 'WW1', 'Ngọc Linh', 'Nữ ngoài 40, trầm, khô, thương người nhà bằng cách giục',
    'Xếp hàng từ bốn giờ sáng. Được đúng một củ cải, mà lại thối một nửa.',
    speed=.94, pitch=-2.6, formant=-2.0, space='room', breath=.08, temperature=.75, eq=[('hp', 95)])
vox('HC-VOX-030', 'Cô gái nhỏ mà cứng', 'MED', 'Trúc Ly', 'Nữ 20, nói nhỏ, không nhường',
    'Con không đi. Mẹ ở đâu thì con ở đấy.',
    speed=.97, pitch=-2.2, formant=-2.4, space='hut', temperature=.8, eq=[('hp', 110), ('peak', 2600, 1.5, 1.)])
vox('HC-VOX-031', 'Người đàn bà giọng khàn', 'WW3', 'Ngọc Trân', 'Nữ ngoài 40, giọng Trung, thấp, ngại nhận ơn',
    'Tôi ngồi nhờ một ga thôi. Cái khăn này để lại cho mấy đứa nhỏ.',
    speed=.96, pitch=-1.8, formant=-2.0, space='station', breath=.16, temperature=.8, eq=[('hp', 95)])
vox('HC-VOX-032', 'Cụ già thủng thẳng', 'MED', 'Quang Sơn', 'Nam ngoài 70, giọng Trung, hóm, câu nào cũng đến muộn một nhịp',
    'Tường đổ thì mình xây lại. Lần này là lần thứ ba rồi đấy.',
    speed=.90, pitch=1.4, formant=1.6, space='yard', age=.60, breath=.18, temperature=.8, eq=[('hp', 100), *GIA])
vox('HC-VOX-033', 'Ông già cằn nhằn', 'WW2', 'Minh Triết', 'Nam ngoài 60, giọng Nam, lầm bầm, tinh mắt',
    'Đèn thì thiếu dầu, người thì thiếu ngủ. Thế mà cái gì tôi cũng thấy.',
    speed=.88, pitch=-2.8, formant=-1.6, space='room', age=.60, breath=.26, temperature=.75, eq=[('hp', 75), *GIA])
vox('HC-VOX-034', 'Ông thầy già mỉa mai', 'MED', 'Thanh Bình', 'Nam ngoài 60, giọng cao, sắc, khen nghe như mắng',
    'Chữ đẹp lắm. Chỉ tiếc là không ai đọc được, kể cả người viết.',
    speed=.94, pitch=.8, formant=2.0, space='store', age=.45, breath=.04, temperature=.8, eq=[('hp', 110), *GIA])
vox('HC-VOX-035', 'Cậu trai vỡ giọng', 'WW2', 'Hải Đăng', 'Nam 16, cao, lễ phép, cố nói như người lớn',
    'Dạ, em mười tám rồi. Tháng sau nữa là em mười tám.',
    speed=1.0, pitch=3.4, formant=2.4, space='room', temperature=.9, eq=[('hp', 110)])
vox('HC-VOX-036', 'Chàng trai dễ hoảng', 'MED', 'Quốc Tuấn', 'Nam 20, nói nhanh, tưởng tượng ra chuyện xấu trước khi nó tới',
    'Khoan, khoan đã! Lửa tắt rồi. Có phải ai vừa đi qua đây không?',
    speed=1.06, pitch=3.0, formant=2.2, space='yard', temperature=.9, eq=[('hp', 110)])
vox('HC-VOX-037', 'Người đàn ông hay mỉa', 'WW2', 'Xuân Vĩnh', 'Nam ngoài 40, lưu loát, sĩ diện, đùa để khỏi phải than',
    'Cả nhà bốn người một phòng, nhưng được cái không ai phải đi xa để cãi nhau.',
    speed=1.02, pitch=2.8, formant=2.2, space='room', temperature=.85, eq=[('hp', 90), ('peak', 1700, 2., 1.)])
