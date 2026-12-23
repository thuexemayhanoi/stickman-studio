"""20 bản nhạc nguyên bản viết cho phim: nốt nằm ngay đây, dựng bằng historical/audio/music.py.

Không trích hay phỏng bản nhạc có sẵn nào. Nét kèn, đàn cầm, tiêu, trống là cách điệu, không phải phục dựng nhạc cổ.
WW1 dùng thang rê thứ năm cung và một chủ đề bài ru chung; Chiến Quốc dùng sol la đô rê mi; WW3 dùng mi thứ rồi mở ra sol trưởng.
"""
from historical.core.registry import asset

GM = 'nốt tự viết; nhạc cụ tự tổng hợp và FluidR3_GM (MIT)'


def S(bars, chords='', dyn=.7, **parts):
    return dict(bars=bars, chords=chords, dyn=dyn, parts=parts)


def mus(id, name, era, desc, *, tags=(), **piece):
    def fn():
        return {**piece, 'desc': desc}
    fn.__module__ = __name__
    return asset(id, name, era=era, basis='hư cấu, giai điệu mới', source=GM, deps=('FluidR3_GM.sf2',), qa='AUD-MUS',
                 tags=('nhạc', *tags))(fn)


# ── Thế chiến I ──────────────────────────────────────────────
RU_1 = 'D4:1 F4:1~ G4:1 | A4:2 G4:1 | F4:1 G4:.5~ F4:.5~ D4:1 | C4:3'
RU_2 = 'D4:1 F4:1~ G4:1 | A4:1.5 C5:.5~ A4:1~ | G4:1 F4:.5 G4:.5~ F4:1 | D4:3v'
mus('HC-MUS-001', 'Bài ru thổi kèn', 'WW1', 'Điệu kèn đám ma chậm lại, đu đưa ba phách, thành bài ru', tags=('chủ đề',),
    bpm=66, meter=3, natural=4, rubato=.05, lag={'ken': .03},
    voices={'ken': ('ken', 0, .08, -9), 'dem': ('piano', -7, -.2, -14), 'nen': ('reed', -14, .2, -12), 'cello': ('cello', -4, -.15, -12)},
    intro=S(4, 'D5 D5 D5 D5', .6, ken='A4:3v | A4:1.5 C5:.5~ A4:1~ | G4:1 F4:1~ G4:1~ | D4:3v', nen='fifth'),
    body=[S(4, 'Dm Dm Bb C', .7, ken=RU_1, dem='rock3', nen='root'),
          S(4, 'Dm F Gm Dm', .75, ken=RU_2, dem='rock3', nen='root'),
          S(4, 'F F C Dm', .85, ken='A4:1 C5:1~ D5:1 | C5:2v A4:1~ | G4:1 A4:1 C5:1~ | A4:3v', dem='rock3', cello='F3:3 | A3:2 F3:1 | E3:2 G3:1 | F3:3'),
          S(4, 'Gm Dm Am Dm', .75, ken='G4:1 F4:1 G4:1~ | A4:1 G4:1~ F4:1~ | D4:1 C4:1 D4:1~ | D4:3', dem='rock3', cello='Bb2:3 | A2:3 | E3:2 C3:1 | D3:3'),
          S(4, 'Dm Dm Bb C', .65, cello='D3:1 F3:1~ G3:1 | A3:2 G3:1 | F3:1 G3:.5 F3:.5 D3:1 | C3:3', ken='r:3 | r:3 | r:3 | G4:1 A4:1~ G4:1~', dem='rock3', nen='root'),
          S(4, 'Dm F Gm Dm', .8, ken=RU_2, cello='F3:3 | C4:2 A3:1~ | Bb3:2 A3:1 | D3:3', dem='rock3')],
    end=S(4, 'Bb Gm Dm Dm', .6, ken='A4:2 G4:1~ | F4:1 G4:1~ F4:1~ | D4:3v | r:3', dem='rock3', nen='root', cello='D3:3 | Bb2:3 | A2:3 | D3:3'))

mus('HC-MUS-002', 'Đêm lán', 'WW1', 'Vài nốt dương cầm khẽ và một cung trầm, để dưới lời thoại', tags=('nền thoại',),
    bpm=58, meter=4, natural=6, rubato=.05,
    voices={'piano': ('piano', 0, -.1, -12), 'cello': ('cello', -6, .15, -11), 'hoi': ('hoi', -11, 0, -10)},
    intro=S(2, 'Dm Dm', .5, piano='r:2 A3:2 | D4:3 r:1', hoi='hold'),
    body=[S(2, 'Dm Bbmaj7', .55, piano='F4:1.5 G4:.5 A4:2 | D4:4', cello='r:4 | D3:4', hoi='hold'),
          S(2, 'Gm Dm', .5, piano='r:1 G4:1 Bb4:2 | A4:4', cello='G2:4 | F2:2 D3:2', hoi='hold'),
          S(2, 'Bbmaj7 C', .6, piano='D5:1.5 C5:2.5 | G4:3 r:1', cello='Bb2:4 | C3:4', hoi='hold'),
          S(2, 'Dm Dm', .5, piano='F4:1 E4:1 D4:2 | r:4', cello='A2:3 r:1 | D3:4', hoi='hold'),
          S(2, 'Bb F', .5, piano='r:2 F4:1 D4:1 | C4:4', cello='Bb2:4 | A2:3 C3:1~', hoi='hold'),
          S(2, 'Gm Asus4', .55, piano='D4:1 Bb3:1 G3:2 | r:1 A3:1 D4:2', cello='D3:4 | E3:2 D3:2~', hoi='hold')],
    end=S(2, 'Bbmaj7 Dm', .5, piano='D5:2 A4:2 | D4:4', cello='Bb2:4 | D3:4', hoi='hold'))

MAY = 'o:1 k:.5- k:.5- x:1 k:1- | o:1 k:.5- k:.5- x:.5 x:.5- k:1-'
OST_D = 'D3:.5 A3:.5 D4:.5 A3:.5 F3:.5 A3:.5 D4:.5 A3:.5'
OST_F = 'F3:.5 C4:.5 F4:.5 C4:.5 A3:.5 C4:.5 F4:.5 C4:.5'
OST_G = 'G3:.5 D4:.5 G4:.5 D4:.5 Bb3:.5 D4:.5 G4:.5 D4:.5'
mus('HC-MUS-003', 'Nhịp máy', 'WW1', 'Mẫu gõ đều như máy dập, một câu kèn gỗ mệt mỏi đi ngang', tags=('công việc',),
    bpm=84, meter=4, natural=7, rubato=.008, lean=.012,
    voices={'may': ('may', -7, 0, -14), 'gox': ('marimba', -5, -.25, -13), 'bass': ('bass', -4, .1, -20), 'cla': ('clarinet', 0, .1, -10), 'cello': ('cello', -6, .2, -12)},
    intro=S(2, 'Dm Dm', .65, may=MAY, gox=f'{OST_D} | {OST_D}', bass='push4'),
    body=[S(2, 'Dm Dm', .7, may=MAY, gox=f'{OST_D} | {OST_D}', bass='push4', cla='r:1 A3:1 D4:1 F4:1~ | E4:1.5 D4:.5 A3:2'),
          S(2, 'F Gm', .75, may=MAY, gox=f'{OST_F} | {OST_G}', bass='push4', cla='r:1 C4:1 F4:1 G4:1~ | A4:2 G4:1 F4:1~'),
          S(2, 'Dm Dm', .6, may='o:1 k:.5- k:.5- r:2 | o:1 x:1 x:.5 x:.5 k:1-', gox=f'D3:.5 A3:.5 D4:.5 A3:.5 r:2 | {OST_D}', cla='D4:3 C4:1~ | D4:4'),
          S(2, 'Bb C', .8, may=MAY, gox='Bb2:.5 F3:.5 Bb3:.5 F3:.5 D3:.5 F3:.5 Bb3:.5 F3:.5 | C3:.5 G3:.5 C4:.5 G3:.5 E3:.5 G3:.5 C4:.5 G3:.5', bass='push4', cello='F3:2 D3:2 | E3:3 G3:1~')],
    end=S(2, 'Dm Dm', .6, may='o:1 k:1- x:1 r:1 | o:1 r:3', gox='D3:.5 A3:.5 D4:.5 A3:.5 F3:1 D3:1 | D3:1 r:3', cello='A2:4 | D3:4'))

mus('HC-MUS-004', 'Tin buồn', 'WW1', 'Đàn một dây, vài nốt luyến, phần còn lại để trống', tags=('buồn',),
    bpm=46, meter=4, natural=4, rubato=.06,
    voices={'bau': ('bau', 0, 0, -9), 'day': ('strings', -10, 0, -9), 'hoi': ('hoi', -14, 0, -10)}, registers={'day': (38, 57)},
    intro=S(2, 'Dm Dm', .5, bau='r:4 | A3:3v G3:1~', hoi='hold'),
    body=[S(2, 'Dm Gm', .55, bau='F3:1 D3:3v | r:4', day='hold'),
          S(2, 'Bb F', .65, bau='r:1 D4:2v C4:1~ | A3:4v', day='hold', hoi='hold'),
          S(2, 'Gm Dm', .6, bau='G3:1 A3:1~ G3:1~ F3:1~ | D3:4v', day='hold'),
          S(2, 'Bbmaj7 Asus4', .45, bau='r:4 | r:2 A3:2h', day='hold', hoi='hold')],
    end=S(2, 'Gm Dm', .5, bau='r:1 F3:1 G3:1~ F3:1~ | D3:4v', day='hold', hoi='hold'))

mus('HC-MUS-005', 'Hy vọng nhẹ', 'WW1', 'Bài ru đổi sang giọng trưởng, ghi-ta rải và kèn gỗ', tags=('ấm',),
    bpm=80, meter=3, natural=4, rubato=.035,
    voices={'cla': ('clarinet', 0, .12, -11), 'gui': ('guitar', -4, -.2, -14), 'cello': ('cello', -6, .2, -12), 'cel': ('celesta', -11, .3, -9)},
    intro=S(4, 'G G C D', .55, gui='arp3'),
    body=[S(4, 'G D C G', .7, cla='D4:1 E4:1~ G4:1 | A4:2 G4:1 | E4:1 G4:.5~ E4:.5~ D4:1 | D4:3', gui='arp3'),
          S(4, 'Em G C D', .75, cla='B4:1 D5:1~ B4:1 | A4:1 G4:2 | A4:1 B4:.5~ A4:.5~ G4:1 | A4:3', gui='arp3', cello='E3:3 | D3:3 | C3:3 | D3:3'),
          S(4, 'G Em C D', .7, cello='G3:1 B3:1~ D4:1 | B3:2 A3:1 | G3:1 A3:1 B3:1~ | D3:3', cel='r:3 | r:1 D5:1- B4:1- | r:3 | r:1 A5:1- D5:1-', gui='arp3'),
          S(4, 'Em C D G', .8, cla='D5:1.5 B4:.5 A4:1 | G4:1 A4:1~ G4:1 | E4:1 G4:1~ A4:1 | G4:3', gui='arp3', cello='B2:3 | C3:3 | D3:3 | G2:3')],
    end=S(4, 'C D G G', .6, cla='B4:2 A4:1~ | G4:1 E4:1~ D4:1 | G4:3 | r:3', gui='rock3', cello='C3:3 | D3:3 | G2:3 | G2:3', cel='r:3 | r:3 | r:1 D5:1- G5:1- | r:3'))

mus('HC-MUS-006', 'Kết: ru về nhà', 'WW1', 'Chủ đề bài ru trở lại đủ giọng rồi mở sang trưởng', tags=('kết',),
    bpm=61, meter=3, natural=4, rubato=.045, ring=4.5,
    voices={'ken': ('ken', 0, .05, -9), 'piano': ('piano', -5, -.2, -13), 'day': ('strings', -7, 0, -10), 'cello': ('cello', -4, -.12, -11),
            'vio': ('violin', -6, .25, -9), 'chuong': ('chuong', -12, 0, -7)},
    intro=S(4, 'Dm Dm Bb C', .5, piano='arp3', cello='r:3 | r:3 | D3:3 | C3:3'),
    body=[S(4, 'Dm Dm Bb C', .65, ken=RU_1, piano='arp3'),
          S(4, 'Dm F Gm Dm', .75, ken=RU_2, piano='arp3', day='hold', cello='D3:3 | F3:3 | G2:3 | D3:3'),
          S(4, 'F Dm Bb F', .92, ken='C5:1 D5:1~ F5:1~ | F5:1 D5:1~ C5:1~ | A4:1 C5:1 D5:1~ | C5:3v', piano='arp3', day='hold', cello='F2:3 | D3:3 | Bb2:3 | A2:1.5 F2:1.5'),
          S(4, 'Gm F C F', .85, ken='Bb4:1 A4:1~ G4:1~ | A4:2 F4:1~ | G4:1 A4:.5~ G4:.5~ F4:1 | F4:3v', piano='arp3', day='hold', cello='G2:3 | A2:3 | C3:3 | F2:3'),
          S(4, 'F Dm Bb C', .95, ken='C5:1 D5:1~ F5:1~ | A5:1 F5:1~ D5:1~ | C5:1 D5:1~ C5:1~ | C5:3v', vio='A4:3 | A4:1.5 F4:1.5~ | F4:3 | E4:3', piano='arp3', day='hold', cello='F2:3 | D3:3 | Bb2:3 | C3:3')],
    end=S(6, 'Dm Bb C F F F', .7, ken='A4:2 C5:1~ | A4:1 G4:1~ F4:1~ | G4:3 | F4:3v | r:3 | r:3', piano='rock3', day='hold',
          cello='D3:3 | Bb2:3 | C3:3 | F2:3 | F2:3 | F2:3', chuong='r:3 | r:3 | r:3 | F4:3 | r:3 | F4:3-'))

# ── Chiến Quốc ───────────────────────────────────────────────
CAM = ('cam', 0, 0, -13)
mus('HC-MUS-007', 'Đàn cầm và trống da', 'CQ', 'Đàn cầm thưa, trống nhỏ như người gõ cửa, tiêu trả lời', tags=('chủ đề', 'nền thoại'),
    bpm=58, meter=4, natural=6, rubato=.05,
    voices={'cam': CAM, 'tieu': ('tieu', -5, .22, -9), 'trong': ('trong', -9, 0, -12), 'hoi': ('hoi', -16, 0, -10)},
    intro=S(2, 'G5 G5', .6, cam='G2:2 D3:1h G3:1h | A3:1 G3:1~ E3:2v', trong='r:4 | r:3 o:1-', hoi='hold'),
    body=[S(2, 'G5 G5', .68, cam='G2:1 D3:1 E3:.5 G3:1.5~ | A3:1.5 G3:.5~ E3:2v', trong='o:2- r:1 x:1- | o:3- k:1-'),
          S(2, 'C5 C5', .7, cam='C3:1 G3:1 A3:.5 C4:1.5~ | A3:1 G3:1~ E3:2', tieu='r:4 | r:2 E4:1 G4:1~', trong='o:3- x:1- | r:4', hoi='hold'),
          S(2, 'D5 G5', .72, cam='D3:2 A3:1h D4:1h | G2:4', tieu='A4:3v G4:1~ | E4:1 D4:3v', trong='o:2- r:2 | o:2- x:1- r:1', hoi='hold'),
          S(2, 'C5 G5', .6, cam='E3:1 D3:1~ C3:1 D3:1 | G2:1 D3:1 G3:2h', trong='r:4 | o:4-'),
          S(2, 'A5 D5', .7, cam='G3:.5 A3:.5 C4:1~ A3:1 G3:1~ | E3:1 G3:1~ D3:2v', trong='o:1- r:1 o:.5- x:.5- r:1 | o:3- k:.5- k:.5-', hoi='hold'),
          S(2, 'C5 D5', .72, cam='C3:1.5 D3:.5 E3:2~ | A2:1 E3:1 D3:2~v', tieu='G4:1 A4:1~ C5:2~v | A4:2 G4:1~ E4:1~', hoi='hold')],
    end=S(2, 'C5 G5', .6, cam='C3:1 E3:1 D3:2~v | G2:1 D3:1h G3:2h', trong='r:4 | o:4-', hoi='hold'))

mus('HC-MUS-008', 'Khắc thẻ', 'CQ', 'Đàn cầm từng tiếng một, khánh đá xa', tags=('nền thoại',),
    bpm=50, meter=4, natural=5, rubato=.06,
    voices={'cam': CAM, 'khanh': ('khanh', -13, 0, -7), 'hoi': ('hoi', -15, 0, -10)},
    intro=S(2, 'D5 D5', .5, cam='D3:4h | r:2 A3:2h', hoi='hold'),
    body=[S(2, 'D5 G5', .6, cam="D3:1 E3:1~ r:2 | G3:1 E3:.5~ D3:2.5~v", hoi='hold'),
          S(2, 'A5 A5', .6, cam='A2:2 E3:1 G3:1~ | A3:4v', khanh='r:3 D5:1- | r:4', hoi='hold'),
          S(2, 'C5 A5', .62, cam='C3:1 D3:1~ C3:1~ A2:1~ | r:4', khanh='r:4 | A4:4-', hoi='hold'),
          S(2, 'D5 D5', .55, cam="r:1 D3:.5' D3:.5' D3:.5'- D3:1.5- | A2:1 D3:3h", hoi='hold'),
          S(2, 'G5 E5', .62, cam='G2:1 D3:1 G3:1 A3:1~ | E3:3v D3:1~', khanh='r:4 | r:2 E5:2-', hoi='hold')],
    end=S(2, 'C5 D5', .55, cam='C3:1 A2:1 D3:2v | D2:1 A2:1 D3:2h', hoi='hold'))

VAY = 'o:1 r:.5 x:.5- o:1 r:1 | o:1 r:.5 x:.5- x:.5- x:.5 o:1'
mus('HC-MUS-009', 'Trống vây thành', 'CQ', 'Trống lớn đi chậm, một nửa cung không chịu yên', tags=('căng',),
    bpm=72, meter=4, natural=6, rubato=.015, lean=.02,
    voices={'dai': ('dai', 0, 0, -10), 'trong': ('trong', -8, .25, -12), 'tieu': ('tieu', -5, .2, -7), 'contra': ('contra', -5, 0, -13), 'day': ('strings', -11, 0, -9)},
    intro=S(2, dyn=.7, dai='o:4 | o:3 x:1-', contra='D2:4 | D2:4'),
    body=[S(2, dyn=.75, dai=VAY, trong='r:2 k:1- r:1 | r:3 k:.5- k:.5-', contra='D2:4 | D2:4'),
          S(2, dyn=.8, dai=VAY, trong='r:2 k:1- r:1 | r:3 k:.5- k:.5-', tieu='r:1 A4:2v Bb4:1~ | A4:4v', day='D3+Eb3:4- | D3+A3:4-', contra='D2:4 | D2:4'),
          S(2, dyn=.85, dai='o:.5 x:.5- x:.5- x:.5 o:1 r:1 | o:1! r:3', trong='r:2 x:.25- x:.25- x:.25 x:.25 x:.5 x:.5 | r:4', tieu='D4:1 Eb4:1~ D4:2~ | r:4', contra='Eb2:4 | D2:4'),
          S(2, dyn=.75, dai=VAY, contra='Eb2:4 | D2:4', day='Bb3+D4:4- | A3+D4:4-', tieu='r:4 | r:2 G4:1 F4:1~')],
    end=S(2, dyn=.75, dai='o:1 x:1- o:1 x:.5- x:.5- | o:4!', contra='D2:4 | D2:4', day='D3+A3:4- | D3:4-'))

HANG = "G2:.5' r:.5 D3:.5' r:.5 E3:.5 G3:.5 D3:1' | G2:.5' r:.5 D3:.5' r:.5 A3:1 G3:1~"
GO_1 = 'o:1 k:1 o:.5 o:.5- k:1 | o:1 k:1 x:.5 k:.5 k:1-'
mus('HC-MUS-010', 'Xếp hàng', 'CQ', 'Bước nhích từng bước, có lúc cả hàng khựng lại', tags=('hài', 'đám đông'),
    bpm=88, meter=4, natural=7, rubato=.012, lean=.02,
    voices={'cam': ('cam', 0, -.1, -16), 'trong': ('trong', -6, 0, -15), 'tieu': ('tieu', -3, .2, -12)},
    intro=S(2, dyn=.65, trong='k:1 k:1 k:.5 k:.5- k:1 | o:1 r:1 k:.5 k:.5- r:1', cam='r:4 | r:2 D3:1 E3:1~'),
    body=[S(2, dyn=.7, cam=HANG, trong=GO_1),
          S(2, dyn=.75, cam="C3:.5' r:.5 G3:.5' r:.5 A3:.5 C4:.5 G3:1' | D3:.5' r:.5 A3:.5' r:.5 G3:1 E3:1~", trong=GO_1, tieu="D5:.5 E5:.5~ D5:1 C5:1 A4:1 | C5:.5 A4:.5~ G4:1 E4:2v"),
          S(2, dyn=.65, cam="D3:1' r:1 D3:.5' D3:.5' E3:1~ | r:2 A2:2v", trong='r:2 k:.5 k:.5- r:1 | r:1 o:1 r:2', tieu='r:4 | G4:1 A4:.5~ G4:.5~ r:2'),
          S(2, dyn=.75, cam=HANG, trong=GO_1, tieu='E4:.5 G4:.5~ A4:1 G4:.5 E4:.5 D4:1 | E4:1 G4:1~ D4:2v')],
    end=S(2, dyn=.65, cam="G2:.5' r:.5 D3:.5' r:.5 E3:1 D3:1 | G2:1' r:1 G3:2h", trong='o:1 k:1 o:1 k:1 | o:1 r:3', tieu='D5:1 C5:.5 A4:.5~ G4:2 | r:4'))

mus('HC-MUS-011', 'Sự thật', 'CQ', 'Một nốt gõ mãi, dây kéo dâng lên rồi tất cả ngừng', tags=('cú chuyển',),
    bpm=54, meter=4, natural=5, rubato=.04,
    voices={'cam': CAM, 'day': ('strings', -7, 0, -9), 'cello': ('cello', -4, -.15, -11), 'chuong': ('chuong', -9, 0, -7)},
    intro=S(2, dyn=.55, chuong='A3:4 | r:4', cam='r:4 | r:3 D3:1-'),
    body=[S(2, dyn=.6, cam='D3:1 D3:1- D3:1- E3:1~ | D3:4v', day='A3:4- | A3+D4:4-'),
          S(2, dyn=.68, cam='D3:1 D3:1- G3:1~ E3:1~ | D3:4v', day='C4:4- | B3:4-', cello='A2:4 | G2:4'),
          S(2, dyn=.88, cam='A2:1 E3:1 A3:2 | G2:1 D3:1 G3:2', day='E4:4 | D4+G4:4', cello='C3:2 D3:2~ | E3:3 D3:1~'),
          S(2, dyn=.5, cam='r:2 A3:2h | r:2 E3:1 D3:1~', chuong='A3:4- | r:4'),
          S(2, dyn=.65, cam='C3:1 D3:1~ E3:1 G3:1~ | D3:4v', cello='A2:4 | D3:4', day='E4:4- | D4:4-')],
    end=S(2, dyn=.55, cam='C3:1 E3:1 D3:2~v | D2:4', cello='A2:4 | D3:4', chuong='r:4 | A3:4-'))

DAI = 'o:4- | o:3- x:1-'
mus('HC-MUS-012', 'Kết: đấu đầy', 'CQ', 'Tiêu và đàn cầm có cả dàn dây đỡ, chuông khép lại', tags=('kết',),
    bpm=61, meter=4, natural=6, rubato=.04, ring=5.,
    voices={'cam': ('cam', -2, -.1, -13), 'tieu': ('tieu', 0, .12, -9), 'day': ('strings', -6, 0, -10), 'cello': ('cello', -6, -.15, -12),
            'dai': ('dai', -9, 0, -10), 'chuong': ('chuong', -10, 0, -7), 'vio': ('violin', -5, .2, -10)},
    intro=S(2, dyn=.55, cam='G2:1 D3:1 G3:2h | A3:1 G3:1~ E3:2v', chuong='D4:4- | r:4'),
    body=[S(2, 'C G', .65, cam='G3:1 A3:.5 C4:1.5~ A3:1 | G3:1 E3:1~ D3:2v', day='hold'),
          S(2, 'G Em', .75, tieu='D5:1.5 E5:.5~ D5:1 C5:1~ | A4:1 C5:1~ G4:2v', cam='G2:1 D3:1 G3:1 D3:1 | E2:1 G2:1 D3:1 G3:1', dai=DAI, day='hold'),
          S(2, 'C Dsus4', .85, tieu='E5:2v D5:1 C5:1~ | D5:3v A4:1~', cam='C3:1 G3:1 E3:1 G3:1 | D3:1 A3:1 G3:1 A3:1', cello='C3:4 | D3:4', dai=DAI, day='hold'),
          S(2, 'Am G', .7, tieu='C5:1 A4:1~ G4:1 E4:1~ | G4:4v', cam='A2:1 E3:1 C3:1 E3:1 | G2:1 D3:1 G3:2', cello='A2:4 | G2:4', day='hold'),
          S(2, 'G Em', .92, tieu='D5:1.5 E5:.5~ G5:1~ E5:1~ | D5:1 C5:1~ A4:2v', vio='D4:1.5 E4:.5 D4:1 C4:1 | A3:1 C4:1~ G3:2', cam='G2:1 D3:1 G3:1 D3:1 | E2:1 G2:1 D3:1 G3:1', dai='o:2 x:1- x:1- | o:3 x:.5- x:.5-', day='hold', cello='G2:4 | E3:4'),
          S(2, 'C G', .8, tieu='E5:1 D5:1 C5:1 A4:1~ | G4:4v', vio='G4:2 E4:2~ | D4:4', cam='C3:1 G3:1 C4:1 G3:1 | G2:1 D3:1 G3:2', cello='C3:4 | G2:4', dai=DAI, day='hold')],
    end=S(3, 'C Dsus4 G', .75, tieu='E5:2 D5:1 C5:1~ | D5:2 A4:1 C5:1~ | G4:4v', cam='C3:1 G3:1 C4:2 | D3:1 A3:1 D4:2 | G2:1 D3:1 G3:2h',
          cello='C3:4 | D3:4 | G2:4', day='hold', dai='r:4 | o:2- x:.5- x:.5- o:1- | o:4', chuong='r:4 | r:4 | D4:4'))

# ── Thế chiến III, giả tưởng ─────────────────────────────────
mus('HC-MUS-013', 'Đàn gỗ và chuông tàu chậm', 'WW3', 'Dây gảy đi vòng quanh một hợp âm, chuông ga xa', tags=('chủ đề', 'nền thoại'),
    bpm=62, meter=4, natural=6, rubato=.03,
    voices={'go': ('go', 0, -.1, -14), 'tau': ('tau', -13, 0, -5), 'nen': ('nen', -13, 0, -12), 'cello': ('cello', -6, .15, -11)},
    intro=S(2, 'Em Em', .6, go='E2:1 B2:1 F#3:1 G3:1 | r:1 B3:1 F#3:2', tau='B4:4- | r:4', nen='hold'),
    body=[S(2, 'Em Cmaj7', .65, go='E2:1 B2:.5 G3:.5 F#3:1 B2:1 | C3:1 G3:.5 B3:.5 E3:2', nen='hold'),
          S(2, 'Am D', .7, go='A2:1 E3:.5 B3:.5 C4:1 B3:1~ | D3:1 A3:1 F#3:2', tau='r:3 B4:1- | r:4', nen='hold'),
          S(2, 'Em Bm', .72, go='E2:1 B2:.5 G3:.5 F#3:1 G3:1 | B2:1 F#3:1 D4:1 A3:1', cello='B3:3 A3:1~ | F#3:4', nen='hold'),
          S(2, 'Cmaj7 Bsus4', .65, go='C3:1 G3:.5 E4:.5 D4:1 B3:1 | B2:1 F#3:1 E3:2', cello='G3:2 E3:2~ | F#3:4', tau='B4:4- | r:4', nen='hold'),
          S(2, 'G D/F#', .72, go='G2:1 D3:.5 B3:.5 A3:1 D4:1 | F#2:1 D3:1 A3:2', nen='hold'),
          S(2, 'Am Em', .65, go='A2:1 E3:.5 C4:.5 B3:1 A3:1 | E2:1 B2:1 F#3:2', cello='C3:4 | B2:4', nen='hold')],
    end=S(2, 'Cmaj7 Em', .58, go='C3:1 G3:.5 B3:.5 E4:2 | E2:1 B2:1 G3:1 B3:1h', tau='r:4 | B4:4-', nen='hold'))

TT = 'E4:.5- E4:.5- r:1 E4:.5- E4:.5- r:1'
mus('HC-MUS-014', 'Đường dây', 'WW3', 'Hai nốt nhấp nháy như máy đang chờ bên kia nhấc lên', tags=('nền thoại', 'điện thoại'),
    bpm=66, meter=4, natural=7, rubato=.02,
    voices={'xung': ('marimba', -8, .3, -9), 'go': ('go', 0, -.12, -14), 'hoi': ('hoi', -12, 0, -10), 'cello': ('cello', -6, .1, -11)},
    intro=S(2, 'Am Am', .6, xung=f'{TT} | {TT}', hoi='hold'),
    body=[S(2, 'Am Em', .62, xung='E4:.5- E4:.5- r:1 C4:.5- C4:.5- r:1 | D4:.5- D4:.5- r:1 B3:.5- B3:.5- r:1', go='r:2 A3:1 C4:1 | B3:1 G3:3', hoi='hold'),
          S(2, 'Am Fmaj7', .65, xung='E4:.5- E4:.5- r:3 | r:4', go='A2:1 E3:1 C4:2 | F2:1 C3:1 A3:2', hoi='hold'),
          S(2, 'G Em', .7, go='r:1 D4:1 E4:1 D4:1~ | B3:1 A3:1~ G3:2', cello='G2:4 | E3:3 D3:1~', hoi='hold'),
          S(2, 'Fmaj7 Am', .65, go='F3:1 A3:1 E4:2 | D4:1 C4:1~ A3:2', cello='C3:4 | A2:4', xung='r:4 | r:2 E4:.5- E4:.5- r:1', hoi='hold')],
    end=S(2, 'Fmaj7 Am', .55, go='F2:1 C3:1 A3:1 E4:1 | A2:1 E3:1 A3:2h', xung='r:4 | E4:.5- E4:.5- r:3', hoi='hold'))

TIM = 'o:.75- o:3.25-'
mus('HC-MUS-015', 'Mất điện', 'WW3', 'Nền thấp, nhịp như tim người ngồi cạnh, đôi tiếng bồi âm', tags=('tối', 'chờ'),
    bpm=52, meter=4, natural=4, rubato=.02,
    voices={'nen': ('nen', -8, 0, -10), 'tim': ('dai', -10, 0, -16), 'bau': ('bau', -1, .15, -7), 'cello': ('cello', -3, -.15, -10), 'hoi': ('hoi', -4, 0, -9)},
    intro=S(2, dyn=.55, nen='E2+B2+E3+B3:4 | E2+B2+E3+B3:4', tim=f'{TIM} | {TIM}'),
    body=[S(2, dyn=.6, nen='E2+B2+E3+B3:4 | E2+B2+E3+B3:4', tim=f'{TIM} | {TIM}', bau='r:2 F#4:2h | r:4', hoi='E4:4- | B4:4-'),
          S(2, dyn=.65, nen='C3+G3+E4:4 | C3+G3+B3:4', tim=f'{TIM} | r:4', bau='r:1 G3:1 F#3:2~v | r:4'),
          S(2, dyn=.68, nen='A2+E3+C4:4 | B2+F#3+B3:4', tim=f'{TIM} | {TIM}', cello='E3:3 D#3:1~ | E3:4', hoi='C4:4- | B3:4-'),
          S(2, dyn=.55, nen='E2+B2+E3+B3:4 | E2+B2+E3+B3:4', bau='B3:4h | r:4', hoi='F#4:4- | E4:4-')],
    end=S(2, dyn=.5, nen='E2+B2+E3+B3:4 | E2+B2+E3+B3:4', tim=f'{TIM} | r:4', bau='r:4 | E3:4h'))

mus('HC-MUS-016', 'Tiếng trẻ', 'WW3', 'Phím chuông nhỏ chạy nhảy trên đàn gỗ', tags=('vui',),
    bpm=96, meter=3, natural=5, rubato=.03,
    voices={'cel': ('celesta', 0, .15, -11), 'go': ('go', -4, -.15, -15), 'mar': ('marimba', -8, .25, -14)},
    intro=S(4, 'G D C D', .55, go='rock3'),
    body=[S(4, 'G D C D', .65, cel='D5:1 B4:1 G4:1 | A4:1 B4:.5 A4:.5 G4:1 | E4:1 G4:1 A4:1 | D5:3', go='rock3'),
          S(4, 'C G D G', .7, cel='E5:1 D5:1 B4:1 | A4:1 G4:1 E4:1 | D4:1 G4:.5 A4:.5 B4:1 | G4:3', go='rock3'),
          S(4, 'G D C D', .7, go='B3:1 D4:1 G4:1 | F#4:.5 E4:.5 D4:2 | E4:1 D4:1 B3:1 | A3:3', mar='rock3', cel='r:3 | r:2 D5:.5- E5:.5- | r:3 | r:1 F#5:1- A5:1-'),
          S(4, 'G Em C D', .72, cel='G5:.5 F#5:.5 E5:.5 D5:.5 B4:1 | r:3 | E5:.5 D5:.5 B4:.5 A4:.5 G4:1 | r:3', go='rock3')],
    end=S(4, 'C D G G', .6, cel='D5:1 B4:1 A4:1 | G4:3 | r:2 D5:1- | G5:3-', go='rock3'))

mus('HC-MUS-017', 'Kết: lên mặt đất', 'WW3', 'Chủ đề đàn gỗ mở sang trưởng, dàn dây vào dần', tags=('kết',),
    bpm=64, meter=4, natural=6, rubato=.035, ring=5.,
    voices={'go': ('go', -1, -.12, -14), 'piano': ('piano', -7, .15, -13), 'cla': ('clarinet', 0, .1, -10), 'day': ('strings', -6, 0, -10),
            'cello': ('cello', -5, -.15, -12), 'tau': ('tau', -13, 0, -6)},
    intro=S(2, 'Gadd9 Gadd9', .55, go='G2:1 D3:1 A3:1 B3:1 | r:1 D4:1 B3:2', tau='D5:4- | r:4'),
    body=[S(2, 'G Em', .65, go='B3:1 D4:1 E4:1 D4:1~ | B3:1 A3:1~ G3:2', piano='arp4'),
          S(2, 'C D', .72, go='D4:1 E4:1 G4:2 | F#4:1 E4:1~ D4:2', piano='arp4', day='hold'),
          S(2, 'Em C', .78, cla='B4:2 D5:1 B4:1~ | A4:1 G4:1~ E4:2', go='arp4', day='hold', cello='E3:4 | C3:4'),
          S(2, 'Am Dsus4', .82, cla='G4:1 A4:1 B4:1 D5:1~ | A4:4', go='arp4', day='hold', cello='A2:4 | D3:4'),
          S(2, 'G C', .95, cla='D5:2 E5:1 D5:1~ | B4:1 A4:1 G4:2', go='arp4', piano='arp4', day='hold', cello='G2:4 | C3:4', tau='D5:4- | r:4'),
          S(2, 'C D', .88, cla='E5:1.5 D5:.5 B4:2 | A4:1 B4:1~ A4:1 G4:1~', go='arp4', piano='arp4', day='hold', cello='C3:4 | D3:4')],
    end=S(3, 'Gadd9 C Gadd9', .65, cla='G4:4 | r:4 | r:4', go='G2:1 D3:1 A3:1 B3:1 | C3:1 G3:1 E4:2 | G2:1 D3:1 B3:2h', day='hold', cello='G2:4 | C3:4 | G2:4', tau='r:4 | r:4 | D5:4-'))

# ── dùng chung ───────────────────────────────────────────────
mus('HC-MUS-018', 'Mở phim', 'ALL', 'Trống xa, cung trầm hỏi, dàn dây đáp rồi buông', tags=('tựa phim',),
    bpm=54, meter=4, natural=2, rubato=.025, ring=5.,
    voices={'dai': ('dai', -5, 0, -8), 'nen': ('nen', -8, 0, -10), 'cello': ('cello', 0, -.1, -10), 'vio': ('violin', -1, .15, -9), 'day': ('strings', -5, 0, -9), 'chuong': ('chuong', -9, 0, -6)},
    intro=S(2, dyn=.6, nen='D2+A2:4 | D2+A2:4', dai='o:4- | r:3 x:.5- x:.5-'),
    body=[S(2, 'Dm Bb', .75, cello='D3:1.5 A3:2.5 | G3:1 F3:1~ D3:2', day='hold', dai='o:4- | o:4-', nen='D2+A2:4 | Bb2:4'),
          S(2, 'F C', .95, vio='A4:1.5 D5:2.5~ | C5:1 A4:1~ G4:2', cello='F3:4 | C3:4', day='hold', dai='o:2 x:1- x:1- | o:2 x:.5- x:.5- x:.5 x:.5')],
    end=S(3, 'Dm Dsus2 D5', .8, vio='A4:4 | r:4 | r:4', cello='D3:4 | A2:4 | D3:4', day='hold', dai='o:4! | r:4 | r:4', chuong='D4:4 | r:4 | r:4', nen='D2+A2:4 | D2+A2:4 | D2+A2:4'))

mus('HC-MUS-019', 'Căng thấp', 'ALL', 'Dây trầm nhấp đều, một nốt cao mỏng, dương cầm chen lệch', tags=('căng',),
    bpm=76, meter=4, natural=7, rubato=.012, lean=.02,
    voices={'cello': ('cello', -3, -.12, -14), 'contra': ('contra', -7, 0, -14), 'vio': ('violin', -13, .3, -6), 'piano': ('piano', -4, .1, -10), 'nen': ('nen', -11, 0, -10)},
    registers={'cello': (38, 60)},
    intro=S(2, 'D5 D5', .55, cello='tick8', nen='D2+A2:4 | D2+A2:4'),
    body=[S(2, 'D5 D5', .62, cello='tick8', piano='r:3 Eb4:1- | D4:4-', contra='D2:4 | D2:4'),
          S(2, 'D5 Eb5', .68, cello='tick8', vio='A5:4- | A5:4-', piano='r:4 | r:2 Bb3:2-', contra='D2:4 | Eb2:4'),
          S(2, 'D5 D5', .55, cello='D3:.5 D3:.5- r:3 | r:2 D3:.5- D3:.5- r:1', piano='D3:1 F3:1 Ab3:2- | r:4', vio='r:4 | A5:4-', nen='D2+A2:4 | D2+Ab2:4'),
          S(2, 'F5 Eb5', .72, cello='tick8', contra='F2:4 | Eb2:4', piano='r:1 C4:1- r:2 | r:3 Bb3:1-', vio='A5:4- | G5:4-')],
    end=S(2, dyn=.5, cello='D3:1 D3:1- D3:2- | r:4', contra='D2:4 | D2:4', nen='D2+A2:4 | D2+A2:4', piano='r:2 Eb4:2- | D4:4-'))

mus('HC-MUS-020', 'Khoảng lặng có nền', 'ALL', 'Gần như chỉ có hơi, thỉnh thoảng một bồi âm', tags=('lặng',),
    bpm=46, meter=4, natural=4, rubato=.03,
    voices={'hoi': ('hoi', 0, 0, -8), 'bau': ('bau', -9, .2, -5), 'nen': ('nen', -9, 0, -10)},
    intro=S(2, dyn=.6, hoi='A3+E4:4 | A3+E4:4'),
    body=[S(2, dyn=.6, hoi='A3+E4:4 | G3+D4:4', bau='r:4 | r:2 E4:2h', nen='A2:4 | G2:4'),
          S(2, dyn=.65, hoi='F3+C4:4 | A3+E4:4', nen='F2:4 | A2:4'),
          S(2, dyn=.6, hoi='D3+A3:4 | E3+B3:4', bau='r:1 A3:3h | r:4', nen='D3:4 | E3:4'),
          S(2, dyn=.55, hoi='C4+G4:4 | G3+D4:4', bau='r:4 | r:3 D4:1h', nen='C3:4 | G2:4')],
    end=S(2, dyn=.55, hoi='A3+E4:4 | A3:4', nen='A2:4 | A2:4'))
