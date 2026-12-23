"""Phim kiểm 8 giây dùng mẫu 9xx: chạy hết đường ống trong vài chục giây. Không phải nội dung giao."""
from ..core.stage import Scene
from ..pipeline.film import Film
from ..qa import samples  # noqa: F401  đăng ký mã 9xx


def film():
    a = Scene('K1', 'Trong lán', bg='HC-BG-901', look='ww1_lan_dem', space='hut')
    a.cast('A', 'HC-CHR-901', x=820, face=1, base='HC-MOT-901', vox='HC-VOX-002', name='Anh thợ')
    a.cast('B', 'HC-CHR-902', x=1110, face=-1, base='HC-MOT-901', vox='HC-VOX-006', name='Cụ bà')
    a.vfx('HC-VFX-901', 960, 700)
    a.shot('MCU', on='A', lines=[('A', 'Bà ơi, đèn còn dầu không?')], do=[('L0', 'A', 'look', 'B')], cam='HC-CAM-901')
    a.shot('CU', on='B', lines=[('B', 'Còn. Cứ viết đi con.')])
    a.into('HC-VFX-902', .8)
    b = Scene('K2', 'Sáng', bg='HC-BG-901', look='ww1_binh_minh', space='hut')
    b.cast('A', 'HC-CHR-901', x=700, base='HC-MOT-901', name='Anh thợ')
    b.shot('WS', on='A', dur=2.6, do=[(.6, 'A', 'move', 1000)])
    return Film('KIEM-00', 'Phim kiểm', 'ALL', [a, b])
