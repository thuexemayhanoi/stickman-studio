"""Giọng bổ sung cho ba đoạn thử, cùng khuôn với batch_01. Mỗi mã một giọng gốc chưa mã nào dùng."""
from historical.assets.vox.batch_01 import vox

vox('HC-VOX-015', 'Cả Thìn', 'WW1', 'Adam bựa', 'Nam 27, vang, vui, nói nhanh, hay cướp lời',
    'Có thư! Cả lán dậy đi, có thư nhà gửi sang đây này!',
    speed=1.03, pitch=1.2, formant=.2, space='hut', temperature=.9,
    eq=[('hp', 90), ('peak', 1500, 2., 1.), ('peak', 3000, 2., 1.)])
vox('HC-VOX-016', 'Bà cụ mẹ Thìn', 'WW1', 'Ngọc Linh', 'Nữ ngoài 60, nhẹ, như đang mỉm cười khi nói',
    'Nhà vẫn khỏe con ạ. Con lợn nó đẻ được tám con rồi đấy.',
    speed=.90, pitch=-.4, formant=.4, space='narrator', age=.35, breath=.20,
    eq=[('hp', 130), ('low', 260, -2., .7), ('peak', 2600, 2.5, .9)])
vox('HC-VOX-017', 'Cô Gấm', 'WW1', 'Mỹ Duyên', 'Nữ 21, rõ, bình tĩnh, không giục ai',
    'Em đọc lại từ đầu nhé. Chỗ nào chưa đúng thì anh bảo em.',
    speed=1.0, pitch=.2, formant=.1, space='room',
    eq=[('hp', 110), ('peak', 2800, 1., 1.)])
vox('HC-VOX-018', 'Khuyển', 'CQ', 'Thái Sơn', 'Nam 35, to, khàn, nóng, nói như quát dù không giận',
    'Xếp hàng lại! Ai chen thì nhịn, tao nói một lần thôi!',
    speed=1.02, pitch=1.3, formant=-.9, space='store', breath=.24, temperature=.9,
    eq=[('hp', 80), ('low', 180, 2., .7), ('peak', 1100, 3., .9), ('peak', 2900, 2., 1.)])
vox('HC-VOX-019', 'Cô Tuyến', 'WW3', 'Thục Đoan', 'Nữ 45, trưởng ga, dứt khoát, câu ngắn',
    'Đủ rồi. Ai có pin thì để lên bàn. Còn lại đi ngủ.',
    speed=.98, pitch=-2.6, formant=-.9, space='station', temperature=.7,
    eq=[('hp', 90), ('peak', 480, 1.5, 1.), ('peak', 2400, 2., 1.)])
vox('HC-VOX-020', 'Lính Đỗ', 'CQ', 'Minh Triết', 'Nam 19, thật thà, nói hơi vấp, ít khi nhìn thẳng',
    'Dạ, con chỉ gác cửa thôi. Con không biết trong đó còn bao nhiêu.',
    speed=.93, pitch=.9, formant=.7, space='store', temperature=.85,
    eq=[('hp', 100), ('peak', 1900, 1.5, 1.), ('high', 6000, 3., .7)])
vox('HC-VOX-021', 'Đám đông nam', 'CQ', 'Quang Sơn', 'Một người đàn ông bất kỳ trong hàng, đứng xa, không nổi hơn vai chính',
    'Hôm qua còn được một đấu, sao hôm nay có nửa?',
    speed=.98, pitch=-.5, formant=-.3, space='yard', temperature=.9,
    eq=[('hp', 160), ('high', 5000, -3., .7)])
vox('HC-VOX-022', 'Đám đông nữ', 'CQ', 'Ngọc Trân', 'Một người đàn bà bất kỳ trong hàng, đứng xa, không nổi hơn vai chính',
    'Nhà tôi còn hai đứa nhỏ, xin nhích lên một chút.',
    speed=.98, pitch=.6, formant=.4, space='yard', temperature=.9,
    eq=[('hp', 180), ('high', 5500, -3., .7)])
