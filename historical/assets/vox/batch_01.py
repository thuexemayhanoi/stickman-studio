"""14 hồ sơ giọng lõi. Mỗi mã một giọng gốc riêng của VieNeu-TTS v3 Turbo (Apache-2.0).

pitch, formant: nửa cung (formant dương = ống thanh ngắn lại, nghe nhỏ tuổi). speed: tốc độ đọc.
age: độ run của giọng già (0..1). breath: hơi lẫn trong tiếng (0..1). accent: xem tts_worker.accent.
line là câu mẫu cho preview. space là không gian mặc định cho bản trộn, không in sẵn vào wav để căn khẩu hình trên tiếng khô.
"""
import sys

from historical.core.registry import asset

ENGINE = ('VieNeu-TTS v3 Turbo (Apache-2.0)',)


def vox(id, name, era, voice, desc, line, *, speed=1., pitch=0., formant=0., eq=(), space='room', age=0., breath=0.,
        accent=None, temperature=.8, tags=()):
    profile = dict(voice=voice, speed=speed, pitch=pitch, formant=formant, eq=list(eq), space=space, age=age,
                   breath=breath, accent=accent, temperature=temperature, desc=desc)

    def fn():
        return dict(profile)
    fn.__module__ = sys._getframe(1).f_globals['__name__']      # mã thuộc về file khai báo nó
    return asset(id, name, era=era, basis='hư cấu, giọng tổng hợp có sẵn, không theo người thật nào', tags=('giọng', *tags),
                 deps=ENGINE, source=f'Giọng mẫu "{voice}" kèm model VieNeu-TTS v3 Turbo; hồ sơ xử lý tự viết', qa='AUD-VOX',
                 line=line)(fn)


vox('HC-VOX-001', 'Người kể nam trầm', 'ALL', 'Thiện Minh', 'Chậm, trầm, gần micro, không lên gân',
    'Mùa đông năm ấy, người ta đếm thời gian bằng những lá thư không tới.',
    speed=0.92, pitch=-.8, formant=-.5, space='narrator', temperature=.7, tags=('kể',),
    eq=[('hp', 60), ('low', 160, 2.0, .7), ('peak', 380, -1.5, 1.), ('peak', 3200, 1.5, .9)])
vox('HC-VOX-002', 'Lành', 'WW1', 'Quốc Tuấn', 'Nam 22, giọng Bắc, ấm, dè dặt, hay dừng trước chữ khó nói',
    'Tôi viết là tôi khỏe. Mẹ tôi đọc, chắc mẹ biết là tôi nói dối.',
    speed=0.92, pitch=-.3, space='hut', breath=.10,
    eq=[('hp', 75), ('low', 220, 1.5, .7), ('high', 5200, -2., .7)])
vox('HC-VOX-003', 'Tư Kèn', 'WW1', 'Thiền Tâm Đức', 'Nam già, giọng Bắc, tỉnh bơ, hài khô, từng thổi kèn đám ma ở quê',
    'Người ta bảo sưng phổi. Đi lúc gà gáy. Mà ở đây làm gì có gà.',
    speed=1.08, pitch=1.2, formant=.5, space='hut', age=.40, breath=.12, temperature=.85,
    eq=[('hp', 95), ('low', 200, -3., .7), ('peak', 950, 3., 1.), ('peak', 2700, 4., .9), ('high', 6000, 2., .7)])
vox('HC-VOX-004', 'Jeanne', 'WW1', 'Đoan Trang', 'Nữ Pháp 22, nói tiếng Việt lơ lớ vừa phải, thanh hỏi ngã nhẹ đi',
    'Anh Lành, tôi không được phép đọc hết lá thư này cho anh nghe.',
    speed=0.88, pitch=-.6, formant=.3, space='office', accent='fr',
    eq=[('hp', 110), ('peak', 2400, 1.5, 1.), ('high', 7000, 1., .7)])
vox('HC-VOX-005', 'Mặc', 'CQ', 'Hải Đăng', 'Nam 22, thư lại, đọc gọn, nhấn rõ từng chữ, hơi khô',
    'Kho phía đông, ba trăm hai mươi đấu. Thẻ ghi như vậy.',
    speed=0.95, pitch=1.1, formant=.5, space='store',
    eq=[('hp', 95), ('low', 200, -1.5, .7), ('peak', 1800, 1.8, 1.)])
vox('HC-VOX-006', 'Bà Lựu', 'CQ', 'Kim Thanh', 'Nữ ngoài 60, chậm, ấm, giọng run nhẹ cuối câu',
    'Cháu ăn đi, bà già rồi, bà ngửi mùi cơm cũng đủ no.',
    speed=1.02, pitch=-2.0, formant=-.4, space='store', age=.40, breath=.08,
    eq=[('hp', 90), ('peak', 750, 1., 1.), ('peak', 2900, 2., 1.)])
vox('HC-VOX-007', 'Bé Tảo', 'CQ', 'Trúc Ly', 'Bé gái chừng 8 tuổi, trong, tò mò, nói nhanh lúc hỏi',
    'Sao cái đấu này lại nhỏ hơn cái đấu hôm qua hả bà?',
    speed=0.90, pitch=2.6, formant=2.6, space='store', temperature=.9,
    eq=[('hp', 170), ('peak', 3200, 1.5, .9), ('low', 260, -3., .7)])
vox('HC-VOX-008', 'Quan kho Hứa', 'CQ', 'Xuân Vĩnh', 'Nam trung niên, bụng to tiếng nặng, bằng phẳng khi giấu chuyện',
    'Ngươi chỉ cần khắc số, đừng hỏi số ấy từ đâu ra.',
    speed=0.87, pitch=-1.2, formant=-.8, space='store', temperature=.7,
    eq=[('hp', 60), ('low', 150, 1.5, .7), ('peak', 2700, 1.5, 1.)])
vox('HC-VOX-009', 'An', 'WW3', 'Quỳnh Anh', 'Nữ 24, trực tổng đài, tỉnh táo, mệt nhưng rõ lời',
    'Đường dây số bốn vẫn còn tín hiệu, xin đừng gác máy.',
    speed=0.94, pitch=-1.0, formant=-.2, space='station', breath=.06,
    eq=[('hp', 100), ('peak', 300, -1.5, 1.), ('peak', 2800, 1.2, 1.)])
vox('HC-VOX-010', 'Ông Bách', 'WW3', 'Đức Trí', 'Nam ngoài 70, giọng Nam, rất chậm, trầm, nói ít',
    'Tôi chờ được. Cả đời tôi quen chờ rồi.',
    speed=.98, pitch=-.8, formant=-.5, space='station', age=.55, breath=.14, temperature=.7,
    eq=[('hp', 60), ('low', 160, 1.5, .7), ('peak', 1300, 1.5, .9), ('high', 5000, -2., .7)])
vox('HC-VOX-011', 'Bé Nhím', 'WW3', 'Mai Anh', 'Bé gái 7 tuổi, thẳng thừng, hơi ngái ngủ',
    'Chị ơi, bao giờ thì mình được lên trên kia?',
    speed=0.88, pitch=4.4, formant=3.0, space='station', temperature=.95,
    eq=[('hp', 180), ('peak', 1200, 1.5, 1.), ('peak', 4200, -1.5, 1.)])
vox('HC-VOX-012', 'Khôi', 'WW3', 'Thanh Bình', 'Nam 30, đầu dây bên kia, cố giữ giọng bình thường',
    'Anh vẫn ổn, ở đây trời đang mưa, em nghe thấy không?',
    speed=0.93, pitch=-1.5, formant=-.6, space='phone', breath=.08,
    eq=[('hp', 80), ('low', 200, 2., .7)])
vox('HC-VOX-013', 'Người kiểm duyệt', 'WW1', 'Minh Đức', 'Nam 45, đọc thư người khác quen giọng, lạnh nhưng không ác',
    'Câu này phải bôi đi. Câu sau cũng vậy.',
    speed=0.93, pitch=-.2, formant=-1.1, space='office', temperature=.65,
    eq=[('hp', 110), ('peak', 350, -3., 1.), ('peak', 1050, 3., 1.2), ('peak', 2400, 2., 1.)])
vox('HC-VOX-014', 'Phát thanh viên', 'WW3', 'Thùy Dung', 'Nữ, giọng Nam, đọc thông báo đều và sạch qua loa hoặc radio',
    'Xin mời bà con di chuyển về phía sân ga số hai.',
    speed=0.88, space='radio', temperature=.6,
    eq=[('hp', 120), ('peak', 2500, 2., 1.)])
