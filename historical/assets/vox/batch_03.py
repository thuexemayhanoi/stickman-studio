"""Hai giọng gốc cuối cùng chưa mã nào dùng. Từ 025 trở đi để trống: hết giọng gốc, xem docs/AUDIO.md."""
from historical.assets.vox.batch_01 import vox

vox('HC-VOX-023', 'Nữ trầm ấm, rõ chữ', 'ALL', 'Ngọc Huyền', 'Nữ ngoài 30, giọng Bắc, ấm, rõ từng chữ, tả cái không còn đó như đang nhìn thấy',
    'Chỗ này từng treo một khung cửa sổ. Mời các anh nhìn theo tay tôi.',
    speed=.94, pitch=-.6, space='room', temperature=.7,
    eq=[('hp', 90), ('low', 210, 1.5, .7), ('peak', 2600, 1.5, 1.)])
vox('HC-VOX-024', 'Nam trầm miền Nam', 'ALL', 'Adam', 'Nam ngoài 40, giọng Nam, trầm, chậm, thật thà, đùa mà mặt không đổi',
    'Ruộng nhà tôi rộng lắm, đứng đầu này gọi, chiều đầu kia mới thưa.',
    speed=.95, pitch=.4, space='room', temperature=.75,
    eq=[('hp', 65), ('peak', 420, -1.5, 1.), ('peak', 2300, 2., 1.)])
