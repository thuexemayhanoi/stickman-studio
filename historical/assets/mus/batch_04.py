"""20 bản nhạc 061–080: nhạc dùng chung theo công dụng, bù chỗ kho lõi còn trống.

Lõi 001–020 có đủ bộ nền thoại, căng, hài, mất mát, kết cho CQ, WW1 và WW3 nhưng chưa có bản nào cho MED và WW2; lô này bù
hai thời kỳ ấy trước, rồi thêm vài khúc kịch bản gọi đích danh (gõ tay CQ-02, kèn đói WW1-05, tứ tấu thiếu dây WW2-08) và ba
bản không gắn thời kỳ. Giai điệu tự viết cả; 070 và 074 cố ý nhắc lại chủ đề 051 và 022 của chính bộ phim này.
"""
import numpy as np

from historical.assets.mus import batch_03
from historical.assets.mus.batch_02 import NHA_1, NHA_2, NHA_3, S, lacks, score
from historical.audio import dsp, music
from historical.audio.foley import hit
from historical.audio.foley2 import SR

DOWN = batch_03.DOWN


def mus(id, name, era, desc, *, tags=(), **piece):
    return score(__name__, id, name, era, desc, tags, piece)


def tay(notes, n, rng, kind):
    """Ngón tay gõ lên lòng bàn tay: `o` cả bàn, trầm; `x` hai ngón, cao; `k` móng tay."""
    make = {'o': lambda: hit(rng, .22, np.array([205, 390, 640]), [.035, .02, .012], [1, .5, .3], .9, 350, 2600, 5),
            'x': lambda: hit(rng, .16, np.array([430, 780, 1250]), [.022, .014, .01], [1, .6, .3], .9, 700, 4200, 3.5),
            'k': lambda: .5 * hit(rng, .08, np.array([1300, 2300]), [.008, .006], [1, .5], .8, 1800, 7000, 1.2)}
    out = np.zeros((n, 2))
    for t, _, m, v, _ in notes:
        dsp.add(out, dsp.pan(make[m]() * v ** 1.2, {'o': -.08, 'x': .08, 'k': 0}[m]), int(t * SR))
    return out


music.PLAYERS['tay'] = tay

# ── Trung cổ ─────────────────────────────────────────────────
mus('HC-MUS-061', 'Bên bếp lửa Trung cổ, nền thoại thưa', 'MED', 'Dây ù rất nhỏ, vài nốt gusli rơi cách nhau, sáo gỗ thở một hơi; chừa chỗ cho người nói', tags=('nền thoại', 'ấm'),
    bpm=60, meter=4, natural=6, rubato=.05, lean=.07, ring=5.,
    voices={'gusli': ('gusli', 0, -.2, -9), 'u': ('vielle', -13, .15, -8), 'sao': ('recorder', -8, .35, -7), 'day': ('harp', -7, .1, -9)},
    intro=S(2, dyn=.5, u='G2+D3:8-'),
    body=[S(2, dyn=.58, gusli='D4:1 G4:3- | r:2 B3:2-', u='G2+D3:8-'),
          S(2, dyn=.6, gusli='r:1 A3:1- B3:2- | D4:4-', u='G2+D3:8-', day='G2:4- | r:4'),
          S(2, dyn=.62, sao='r:2 D5:1.5- B4:.5-~ | A4:3- r:1', u='G2+D3:8-', day='C3:4- | G2:4-'),
          S(2, dyn=.58, gusli='E4:1- D4:1- B3:2- | r:4', u='C3+G3:4- G2+D3:4-'),
          S(2, dyn=.6, gusli='r:4 | r:1 G3:1- A3:2-', sao='r:1 B4:1-~ A4:2-~ | G4:3- r:1', u='G2+D3:8-', day='E3:4- | D3:4-'),
          S(2, dyn=.54, u='G2+D3:8-', day='r:4 | G3:4-')],
    end=S(2, dyn=.5, gusli='D4:1- B3:1- G3:2- | r:4', u='G2+D3:6- r:2'))

TIM = 'o:.5 o:.5- r:4 | '
mus('HC-MUS-062', 'Trống xa có thể là tim, khúc căng Trung cổ', 'MED', 'Nhịp năm như tim hụt; dây ù trượt nửa cung mà không giải, không có tiếng nện bất ngờ', tags=('căng', 'chờ'),
    bpm=76, meter=5, natural=6, rubato=.015,
    voices={'dai': ('dai', -4, 0, -11), 'u': ('vielle', -7, -.1, -9), 'tram': ('contra', -5, .1, -11), 'mo': ('mo', -14, .4, -10), 'hoi': ('hoi', -10, 0, -8), 'cao': ('sarangi', -9, .3, -6)},
    intro=S(2, dyn=.5, dai=(TIM * 2)[:-3], hoi='D3+A3:5 | D3+A3:5'),
    body=[S(2, dyn=.58, dai=(TIM * 2)[:-3], u='D3:5- | D3:3- Eb3:2-~', hoi='D3+A3:5 | D3+A3:5'),
          S(2, dyn=.64, dai=(TIM * 2)[:-3], u='Eb3:3- D3:2-~ | D3:5-', tram='D2:5 | Eb2:3 D2:2~', mo='r:3 k:1- r:1 | r:5'),
          S(2, dyn=.7, dai='o:.5 o:.5- r:2 o:.5 o:.5- r:1 | o:.5 o:.5- r:4', u='D3+A3:5- | Eb3+Bb3:5-', tram='D2:5 | C2:5', cao='r:5 | r:1 G4:2-~ F#4:2-~'),
          S(2, dyn=.5, hoi='D3+A3:5 | D3+G#3:5', mo='r:2 k:1- r:2 | r:4 k:1-', cao='A4:2- G#4:3-~ | r:5'),
          S(2, dyn=.74, dai='o:.5 o:.5- r:1.5 o:.5 o:.5- r:1.5 | o:.5 o:.5- r:1.5 o:.5 o:.5- r:1.5', u='D3+A3:3- Eb3+Bb3:2-~ | D3+A3:5-', tram='D2:3 Eb2:2~ | D2:5', cao='r:2 A4:1-~ Bb4:2-~ | A4:4- r:1'),
          S(2, dyn=.55, dai=(TIM * 2)[:-3], tram='D2:5 | r:5', hoi='D3+A3:5 | D3+A3:5')],
    end=S(2, dyn=.45, dai='o:.5 o:.5- r:4 | r:5', hoi='D3+A3:5 | D3+A3:5', tram='D2:5- | r:5'))

CAI = "G4:1' A4:1' B4:1' D5:2 B4:1' | C5:1' B4:1' A4:1' G4:2' r:1"
CAI_L = "G2:1' r:2 D3:2 B2:1' | C3:1' B2:1' A2:1' G2:2' r:1"
mus('HC-MUS-063', 'Cãi nhau quanh nồi cháo, sáo gỗ và kèn trầm', 'MED', 'Sáo nói, kèn trầm cãi, chen vào mỗi lúc một sớm tới khi nói cùng lúc rồi cùng im', tags=('hài', 'bữa ăn'),
    bpm=200, meter=6, natural=5, rubato=.015, lean=.03,
    voices={'sao': ('recorder', 0, .3, -13), 'tram': ('bassoon', -1, -.3, -13), 'bau': ('trongbau', -9, 0, -15), 'lac': ('lac', -15, .15, -15), 'day': ('gusli', -8, -.05, -14)},
    intro=S(4, dyn=.66, bau='o:3 x:2 k:1- | o:3 x:3 | o:3 x:2 k:1- | o:3 r:3', day="G2:1' r:1 B3+D4:1'- G2:1' r:1 B3+D4:1'- | C3:1' r:1 C4+E4:1'- G2:1' r:2 | G2:1' r:1 B3+D4:1'- G2:1' r:1 B3+D4:1'- | D3:1' r:1 A3+C4:1'- G2:1' r:2"),
    body=[S(4, dyn=.7, sao=CAI + ' | r:6 | r:6', tram='r:6 | r:6 | ' + CAI_L, bau='o:3 x:2 k:1- | o:3 x:3 | o:3 x:2 k:1- | o:3 x:3'),
          S(4, dyn=.74, sao="E5:1' D5:1' B4:1' A4:2 B4:1' | G4:2' r:4 | D5:1' B4:1' G4:1' A4:3 | r:6", tram="r:6 | r:3 E3:1' D3:1' B2:1' | A2:3 r:3 | D3:1' C3:1' A2:1' G2:3", bau='o:3 x:2 k:1- | o:3 x:3 | o:3 x:2 k:1- | o:3 x:3', day="G2:1' r:5 | C3:1' r:5 | D3:1' r:5 | G2:1' r:5"),
          S(4, dyn=.8, sao="G5:1' r:2 G5:1' r:2 | G5:1' F5:1' D5:1' B4:1' r:2 | C5:1' r:2 C5:1' r:2 | C5:1' B4:1' A4:1' G4:1' r:2", tram="r:2 G3:1' r:2 G3:1' | r:3 r:1 D3:1' B2:1' | r:2 E3:1' r:2 E3:1' | r:4 D3:1' B2:1'", bau='o:3 x:3 | o:3 x:3 | o:3 x:3 | o:3 x:3', lac='r:3 x:3- | r:3 x:3- | r:3 x:3- | r:3 x:3-'),
          S(4, dyn=.92, sao=CAI + " | G5:1' F5:1' G5:1' D5:1' F5:1' D5:1' | B4:1' D5:1' B4:1' r:3", tram="G3:1' F3:1' D3:1' B2:2 D3:1' | E3:1' D3:1' C3:1' B2:2' r:1 | B2:1' D3:1' B2:1' G2:1' D3:1' B2:1' | G2:1' B2:1' G2:1' r:3", bau='o:3 x:3 | o:3 x:3 | o:1 x:1 k:1 o:1 x:1 k:1 | o:1 x:1 k:1 r:3', lac='x:3- x:3- | x:3- x:3- | x:3- x:3- | x:2- r:4'),
          S(4, dyn=.55, sao="r:6 | r:3 D5:1'- r:2 | r:6 | r:6", tram="r:6 | r:6 | G2:1'- r:5 | r:6", bau='r:6 | r:6 | r:6 | r:3 k:1- r:2')],
    end=S(4, dyn=.66, sao="G4:1' A4:1' B4:1' D5:3 | r:6 | B4:1' A4:1' F#4:1' G4:2' r:1 | r:6", tram="r:6 | G2:1' B2:1' D3:1' C3:3 | D3:3 G2:2' r:1 | r:6", bau='o:3 x:2 k:1- | o:3 x:3 | o:3 x:3 | r:6'))

mus('HC-MUS-064', 'Đọc tên người đã khuất, đàn kéo và bè trầm', 'MED', 'Bè nam giữ một nốt như đọc sổ, đàn kéo đi xuống từng bậc; mỗi câu một tiếng khánh', tags=('mất mát', 'giọng người'),
    bpm=54, meter=4, natural=6, rubato=.045, lean=.05, ring=5.,
    voices={'keo': ('vielle', 0, .1, -7), 'nam': ('nam', -3, -.1, -7), 'khanh': ('khanh', -9, .3, -6), 'cello': ('cello', -9, -.3, -9)},
    intro=S(2, dyn=.5, khanh='B4:4- | r:4', nam='r:2 E3:2- | E3:4-'),
    body=[S(2, dyn=.6, nam='E3:3 r:1 | E3:2 D3:1~ E3:1~', khanh='B4:4- | r:4'),
          S(2, dyn=.68, keo='B4:2v A4:1~ G4:1~ | F#4:1.5 E4:.5~ E4:2v', nam='E3:4 | E3:4', khanh='B4:4- | r:4'),
          S(2, dyn=.72, keo='G4:1.5 F#4:.5~ E4:1~ D4:1~ | E4:4v', nam='E3:2 D3:2~ | C3:2 E3:2~', khanh='G4:4- | r:4', cello='E2:4 | C3:2 E3:2'),
          S(2, dyn=.55, nam='E3:3 r:1 | D3:2 E3:2~', khanh='B4:4- | r:4'),
          S(2, dyn=.8, keo='D5:2v B4:1~ C5:1~ | B4:1 A4:1~ F#4:2v', nam='G3:4 | D3:4', cello='G2:4 | D3:4', khanh='D5:4- | r:4'),
          S(2, dyn=.74, keo='G4:1 A4:.5~ G4:.5~ F#4:1 D#4:1~ | E4:4v', nam='C3:2 B2:2~ | E3:4', cello='C3:2 B2:2 | E3:4', khanh='B4:4- | r:4')],
    end=S(2, dyn=.48, nam='E3:4 | E3:3 r:1', khanh='B4:4- | E4:4-', keo='r:4 | E4:3- r:1'))

VE_1 = 'D4:1 F#4:1 G4:1 | A4:2 B4:1 | A4:1 G4:.5 F#4:.5 E4:1 | F#4:3'
VE_2 = 'A4:1 B4:1 D5:1 | C5:2 B4:1 | A4:1 F#4:1 G4:1 | E4:3'
VE_3 = 'D5:1 C5:.5 B4:.5 A4:1 | B4:1 G4:2 | A4:1 F#4:.5 E4:.5 F#4:1 | D4:3'
NHIP_3 = 'o:1 k:1- x:1- | o:1 k:1- x:.5- x:.5- | o:1 k:1- x:1- | o:1 x:1- k:1-'
mus('HC-MUS-065', 'Kết phim Trung cổ: trời sáng trên đường về', 'MED', 'Oud mở đường, sáo gỗ và đàn kéo nhập vào, cuối cùng cả đoàn cùng ngân', tags=('kết', 'ấm'),
    bpm=108, meter=3, natural=6, rubato=.02, lean=.02,
    voices={'oud': ('oud', 0, -.2, -13), 'sao': ('recorder', -3, .3, -11), 'keo': ('vielle', -7, -.35, -11), 'dong': ('dong', -3, 0, -9), 'bau': ('trongbau', -7, .1, -14), 'harp': ('harp', -7, .2, -12), 'cello': ('cello', -8, 0, -11)},
    intro=S(4, 'D5 D5 D5 D5', .6, harp='rock3', oud='r:3 | r:3 | A3:1 D4:1 E4:1 | D4:3'),
    body=[S(4, 'D G Em D', .66, oud=VE_1, harp='rock3'), S(4, 'G Am D D5', .72, oud=VE_2.replace('E4:3', 'D4:3'), harp='rock3', bau=NHIP_3),
          S(4, 'D G Em D', .78, sao=VE_1, oud='D3:1 A3:1 D4:1 | G2:1 D3:1 G3:1 | E3:1 B3:1 G3:1 | D3:1 A3:1 F#3:1', bau=NHIP_3, keo='A3:3 | B3:3 | G3:3 | A3:3'),
          S(4, 'G Em D G', .84, sao=VE_3.replace('D4:3', 'G4:3'), oud='G2:1 D3:1 G3:1 | E3:1 B3:1 E4:1 | D3:1 A3:1 D4:1 | G2:1 D3:1 B3:1', bau=NHIP_3, keo='B3:3 | B3:3 | A3:3 | B3:3', cello='G2:3 | E3:3 | D3:3 | G2:3'),
          S(4, 'D G Em D', .94, dong=DOWN(VE_1), sao=VE_1, harp='rock3', bau=NHIP_3, cello='D3:3 | G2:3 | E3:3 | D3:3', keo='A3:3 | B3:3 | G3:3 | A3:3'),
          S(4, 'G Em D D', 1., dong=DOWN(VE_3), sao=VE_3, oud=VE_3, harp='rock3', bau=NHIP_3, cello='G2:3 | E3:3 | A2:3 | D3:3', keo='D4:3 | E4:3 | F#4:3 | D4:3')],
    end=S(4, 'G D5 D5 D5', .66, dong='B3:1 A3:1 G3:1 | A3:3 | D3:3 | r:3', sao='G4:1 F#4:1 E4:1 | F#4:3 | r:3 | r:3', harp='rock3', cello='G2:3 | D3:3 | D3:3 | r:3', oud='r:3 | r:3 | D3:1 A3:1 D4:1 | r:3', bau='o:3- | o:3- | o:3- | r:3'))

# ── Thế chiến II ─────────────────────────────────────────────
mus('HC-MUS-066', 'Đèn che vải, nền thoại thưa Thế chiến II', 'WW2', 'Dương cầm hai nốt một, kèn gỗ trầm đáp sau người nói; không câu nào đòi được nghe', tags=('nền thoại',),
    bpm=62, meter=4, natural=6, rubato=.04, lean=.05, ring=4.5,
    voices={'piano': ('piano', 0, -.1, -10), 'cla': ('clarinet', -6, .3, -9), 'nen': ('nen', -12, 0, -9), 'vibes': ('vibes', -10, -.3, -8)},
    intro=S(2, dyn=.5, piano='Bb2:4- | r:2 F3:2-', nen='Bb2+F3:4 | Bb2+F3:4'),
    body=[S(2, dyn=.58, piano='D4:1- F4:3- | r:2 Eb4:2-', nen='Bb2+F3:4 | Eb3+Bb3:4'), S(2, dyn=.6, piano='G3:1- D4:3- | r:4', cla='r:4 | F4:1.5- Eb4:.5-~ D4:2-~', nen='G2+D3:4 | Bb2+F3:4'),
          S(2, dyn=.62, piano='C4:1- G4:3- | r:2 F4:2-', nen='C3+G3:4 | F2+C3:4', vibes='r:4 | r:3 A4:1-'), S(2, dyn=.6, cla='Bb3:2- C4:1-~ D4:1-~ | F4:3- r:1', piano='Eb3:4- | F3:4-', nen='Eb3+Bb3:4 | F2+C3:4'),
          S(2, dyn=.56, piano='D4:1- F4:1- Bb4:2- | r:4', nen='G2+D3:4 | Eb3+Bb3:4', vibes='r:4 | D5:4-'), S(2, dyn=.58, piano='r:4 | Eb4:1- D4:3-', cla='G4:1.5- F4:.5-~ D4:2-~ | r:4', nen='C3+G3:4 | F2+C3:4')],
    end=S(2, dyn=.48, piano='D4:1- Bb3:3- | Bb2:4-', nen='Bb2+F3:4 | Bb2+F3:4'))

mus('HC-MUS-067', 'Nín thở nghe tiếng giày trên gác', 'WW2', 'Bốn bước dây bật rồi dừng, dây trên cao giữ hơi; mỗi câu người trên gác lại đi thêm một bước', tags=('căng', 'chờ'),
    bpm=80, meter=4, natural=6, rubato=.01, lean=.02,
    voices={'giay': ('pizz', 0, -.1, -10), 'day': ('strings', -9, .1, -8), 'contra': ('contra', -7, 0, -11), 'cla': ('bassoon', -6, .3, -9), 'kim': ('but', -16, .45, -13), 'piano': ('piano', -7, -.3, -8)},
    intro=S(2, dyn=.5, day='E4+F4:4- | E4+F4:4-', giay="r:4 | E2:1' E2:1' r:2"),
    body=[S(2, dyn=.58, giay="E2:1' E2:1' E2:1' r:1 | r:4", day='E4+F4:4- | E4+F4:4-', kim='r:4 | k:1- k:1- k:1- k:1-'),
          S(2, dyn=.62, giay="E2:1' E2:1' F2:1' E2:1' | r:4", day='D4+F4:4- | D4+E4:4-', cla='r:4 | r:1 B2:1~ C3:2~', kim='r:4 | k:1- k:1- k:1- k:1-'),
          S(2, dyn=.68, giay="E2:1' E2:1' F2:1' G2:1' | F2:1' r:3", day='D4+G#4:4- | D4+F4:4-', contra='E2:4 | D2:4', piano='r:4 | r:2 B4:2-'),
          S(2, dyn=.45, kim='k:1- k:1- k:1- k:1- | k:1- k:1- k:1- k:1-', day='E4+F4:4- | E4+F4:4-'),
          S(2, dyn=.74, giay="E2:1' G2:1' F2:1' G#2:1' | A2:1' G#2:1' r:2", day='C4+A4:4- | B3+G#4:4-', contra='A1:4 | E2:4', cla='E3:2 F3:2~ | E3:4', piano='r:4 | r:2 D5:2-'),
          S(2, dyn=.6, giay="A2:1' G#2:1' F2:1' E2:1' | r:4", day='C4+E4:4- | B3+E4:4-', kim='r:4 | k:1- k:1- k:1- k:1-')],
    end=S(2, dyn=.45, giay="E2:1' r:3 | r:4", day='B3+E4:4- | B3+E4:3- r:1', contra='E2:4- | r:4'))

mus('HC-MUS-068', 'Xếp tem phiếu, khúc hài nhẹ', 'WW2', 'Dây bật đi kiễng chân, kèn gỗ mặc cả, chuông kim loại bấm lỗ tờ phiếu', tags=('hài',),
    bpm=118, meter=4, natural=5, rubato=.015, lean=.02,
    voices={'pizz': ('pizz', 0, -.1, -14), 'cla': ('clarinet', -2, .25, -13), 'bas': ('bassoon', -3, -.3, -13), 'vibes': ('vibes', -7, .35, -13), 'but': ('but', -11, .1, -15)},
    intro=S(2, dyn=.65, pizz="F2:1' C3:1' F2:1' C3:1' | G2:1' C3:1' F2:1' r:1", but='r:4 | r:3 x:.5- x:.5-'),
    body=[S(4, dyn=.7, pizz="F2:1' C3:1' F2:1' C3:1' | D2:1' A2:1' D2:1' A2:1' | G2:1' D3:1' C3:1' G2:1' | F2:1' C3:1' F2:1' r:1", cla="r:.5 C5:.5' A4:.5' C5:.5' F5:1' E5:.5' Eb5:.5' | D5:1' A4:1' r:2 | r:.5 Bb4:.5' G4:.5' Bb4:.5' D5:1' C5:.5' B4:.5' | C5:1' A4:1' r:2", but='r:4 | r:2 x:.5- x:.5- o:1- | r:4 | r:2 x:.5- x:.5- o:1-'),
          S(4, dyn=.74, pizz="Bb2:1' F3:1' Bb2:1' F3:1' | A2:1' E3:1' D3:1' A2:1' | G2:1' D3:1' G2:1' B2:1' | C3:1' G2:1' C3:1' r:1", bas="r:.5 F3:.5' D3:.5' F3:.5' Bb3:1' A3:.5' Ab3:.5' | G3:1' E3:1' F3:1' r:1 | r:.5 D3:.5' B2:.5' D3:.5' G3:1' F3:1' | E3:.5' F3:.5' G3:.5' Bb3:.5' C4:1' r:1", vibes='r:4 | r:3 A5:1- | r:4 | r:3 E5:1-'),
          S(2, dyn=.6, pizz="F2:1' r:3 | r:4", cla="r:1 A4:.5' r:.5 A4:.5' r:1.5 | A4:.5' Bb4:.5' B4:.5' C5:.5' r:2", bas="r:4 | r:2 C3:.5' B2:.5' Bb2:.5' A2:.5'", but='r:4 | r:4'),
          S(4, dyn=.84, pizz="D2:1' A2:1' G2:1' D3:1' | C3:1' G2:1' A2:1' E3:1' | D2:1' A2:1' G2:1' D3:1' | C3:1' G2:1' C3:1' G2:1'", cla="D5:.5' E5:.5' F5:.5' D5:.5' B4:1' G4:1' | E5:.5' D5:.5' C5:.5' G4:.5' A4:1' r:1 | D5:.5' E5:.5' F5:.5' A5:.5' G5:1' F5:1' | E5:.5' G5:.5' D5:.5' E5:.5' C5:1' r:1",
            bas="D3:1' F3:1' G3:1' F3:1' | E3:1' G3:1' A3:1' G3:1' | F3:1' D3:1' B2:1' D3:1' | C3:1' E3:1' G3:1' Bb2:1'", vibes='r:3 D5:1- | r:4 | r:3 D5:1- | r:4', but='x:1- x:1- x:1- x:1- | x:1- x:1- x:1- x:1- | x:1- x:1- x:1- x:1- | x:1- x:1- o:1- r:1'),
          S(4, dyn=.78, pizz="F2:1' C3:1' F2:1' C3:1' | D2:1' A2:1' D2:1' A2:1' | G2:1' D3:1' C3:1' G2:1' | F2:1' C3:1' F2:1' r:1", cla="r:.5 C5:.5' A4:.5' C5:.5' F5:1' E5:.5' Eb5:.5' | D5:1' A4:1' r:2 | r:.5 Bb4:.5' G4:.5' Bb4:.5' D5:1' E5:1' | F5:1' r:3", bas="A2:1' r:1 A2:1' r:1 | F3:1' r:1 F3:.5' E3:.5' D3:1' | Bb2:1' r:1 E3:1' r:1 | F3:1' r:3", vibes='r:4 | r:4 | r:4 | r:2 F5:2-')],
    end=S(2, dyn=.62, pizz="G2:1' C3:1' F2:1' r:1 | r:1 F2:1' r:2", cla="Bb4:.5' A4:.5' G4:.5' E4:.5' F4:1' r:1 | r:4", bas="r:4 | r:1 F2:1' r:2", but='r:3 x:1- | r:4'))

mus('HC-MUS-069', 'Chỗ ngồi còn trống, đàn viola và dương cầm cũ', 'WW2', 'Điệu ba phách như của một đôi, chỉ có một người bước; phím cũ lệch giọng đỡ bên dưới', tags=('mất mát',),
    bpm=72, meter=3, natural=5, rubato=.05, lean=.05, ring=4.5,
    voices={'viola': ('viola', 0, .1, -8), 'cu': ('cu', -4, -.2, -10), 'cello': ('cello', -8, -.35, -9)},
    intro=S(4, dyn=.5, cu='C3:1- Eb4+G4:1- r:1 | C3:1- Eb4+G4:1- r:1 | Ab2:1- C4+Eb4:1- r:1 | G2:1- B3+D4:1- r:1'),
    body=[S(4, dyn=.62, viola='G4:2 Eb4:1~ | D4:1.5 C4:.5~ D4:1~ | Eb4:2 C4:1~ | B3:3v', cu='C3:1- Eb4+G4:1- r:1 | G2:1- B3+F4:1- r:1 | Ab2:1- C4+Eb4:1- r:1 | G2:1- B3+D4:1- r:1'),
          S(4, dyn=.68, viola='C4:1 Eb4:1 G4:1~ | Ab4:2 G4:1~ | F4:1 Eb4:1 D4:1~ | C4:3v', cu='C3:1- Eb4+G4:1- r:1 | F2:1- C4+F4:1- r:1 | G2:1- B3+F4:1- r:1 | C3:1- Eb4+G4:1- r:1', cello='C3:3 | F2:3 | G2:3 | C3:3'),
          S(4, dyn=.5, cu='C3:1- Eb4+G4:1- r:1 | C3:1- Eb4+G4:1- r:1 | Ab2:1- C4+Eb4:1- r:1 | r:3'),
          S(4, dyn=.78, viola='C5:2v Bb4:1~ | Ab4:1 G4:1~ F4:1~ | G4:2 Eb4:1~ | D4:3v', cello='Ab2:3 | F2:3 | C3:3 | G2:3', cu='Ab2:1- C4+Eb4:1- r:1 | F2:1- Ab3+C4:1- r:1 | C3:1- Eb4+G4:1- r:1 | G2:1- B3+D4:1- r:1'),
          S(4, dyn=.7, viola='G4:2 Eb4:1~ | D4:1.5 C4:.5~ Ab3:1~ | G3:1 B3:1 D4:1~ | C4:3v', cello='C3:3 | F2:3 | G2:3 | C3:3', cu='C3:1- Eb4+G4:1- r:1 | F2:1- Ab3+C4:1- r:1 | G2:1- B3+F4:1- r:1 | C3:1- Eb4+G4:1- r:1')],
    end=S(4, dyn=.45, cu='Ab2:1- C4+Eb4:1- r:1 | G2:1- B3+D4:1- r:1 | C3:3- | r:3', viola='Eb4:3- | D4:3-~ | C4:3-~ | r:3'))

BAN_1 = 'A4:1 E4:1 C5:1 G4:1 | D5:1 F4:1 E4:2'
BAN_2 = 'A4:1 C5:1 E5:1 D5:1 | C5:1 B4:1 G4:2'
mus('HC-MUS-070', 'Dương cầm bằng cả hai tay, khúc kết Thế chiến II', 'WW2', 'Giai điệu một ngón của bàn đồ vật nay có tay trái, rồi có dây kéo đứng sau', tags=('kết', 'ấm'),
    bpm=80, meter=4, natural=6, rubato=.035, lean=.03, ring=5.,
    voices={'phai': ('piano', 0, .1, -11), 'trai': ('piano', -4, -.15, -11), 'day': ('strings', -8, 0, -9), 'cello': ('cello', -6, -.3, -10), 'vio': ('violin', -5, .3, -9)},
    intro=S(2, 'C G5/D', .55, phai='A4:1 E4:1 C5:2 | r:4'),
    body=[S(2, 'Am7 Dm7', .62, phai=BAN_1, trai='late4'), S(2, 'Fmaj7 G', .68, phai=BAN_2, trai='arp4'),
          S(2, 'Am7 Dm7', .76, phai=BAN_1, trai='arp4', cello='A2:4 | D3:2 C3:2~'), S(2, 'F G', .84, phai=BAN_2, trai='arp4', cello='F2:4 | G2:4', day='hold', vio='A4:4 | G4:2 D5:2~'),
          S(2, 'C G', .95, phai='E5:1 G5:1 E5:1 D5:1 | D5:1 B4:1 G4:2', trai='arp4', cello='C3:4 | B2:4', day='hold', vio='C5:2 E5:2~ | D5:4v'),
          S(2, 'F C', .9, phai='C5:1 A4:1 F4:1 A4:1 | G4:1 E4:1 C5:2', trai='arp4', cello='F2:4 | E2:2 C3:2', day='hold', vio='F4:2 A4:2~ | G4:4v')],
    end=S(4, 'F G C C', .6, phai='A4:1 E4:1 C5:1 G4:1 | D5:2 B4:2 | C5:4 | r:4', trai='late4', cello='F2:4 | G2:4 | C3:4 | r:4', day='hold'))

TU_1 = 'D5:1 A4:1 B4:.5 C#5:.5 D5:1 | E5:1 D5:.5 C#5:.5 B4:1 A4:1 | G4:1 B4:1 A4:1 F#4:1 | E4:2 A4:2'
TU_1B = 'F#4:1 F#4:1 G4:.5 A4:.5 B4:1 | C#5:1 B4:.5 A4:.5 G4:1 F#4:1 | E4:1 G4:1 F#4:1 D4:1 | C#4:2 E4:2'
TU_2 = 'F#5:1.5 E5:.5 D5:1 A4:1 | B4:1 G5:1 F#5:1 E5:1 | D5:1 A4:.5 B4:.5 C#5:1 E5:1 | D5:3 r:1'
mus('HC-MUS-071', 'Tứ tấu, một cây đàn thiếu dây', 'WW2', 'Bốn đàn kéo chơi điềm đạm; vĩ cầm thứ nhất đứt dây la nên cứ tới nốt ấy là hẫng, tới giữa bài thì viola đỡ hộ', tags=('hài', 'ấm'),
    bpm=100, meter=4, natural=5, rubato=.03, lean=.025,
    voices={'mot': ('violin', 0, -.4, -11), 'hai': ('fiddle', -6, -.15, -11), 'ba': ('viola', -4, .2, -11), 'bon': ('cello', -3, .4, -11)},
    intro=S(2, dyn=.6, mot='D5:2- r:2 | r:4', bon='D3:2- A2:2-~ | r:4', ba='r:2 F#4:2-~ | r:4'),
    body=[S(4, dyn=.7, mot=lacks(TU_1, 'A4'), hai=TU_1B, ba='A3:2 G3:2 | A3:2 D4:2 | B3:2 A3:2 | A3:4', bon='D3:2 G2:2 | A2:2 D3:2 | E3:2 F#3:1 D3:1 | A2:4'),
          S(4, dyn=.72, mot=lacks(TU_2, 'A4'), hai='D5:2 F#4:2 | G4:2 B4:2 | F#4:2 G4:2 | F#4:3 r:1', ba='A3:2 D4:2 | D4:2 C#4:2 | A3:2 A3:2 | A3:3 r:1', bon='D3:2 F#3:2 | G2:2 A2:2 | B2:2 A2:2 | D3:3 r:1'),
          S(2, dyn=.6, mot='r:1 D5:.5 C#5:.5 B4:1 r:1 | r:1 D5:.5 C#5:.5 B4:1 r:1', ba='r:4 | r:3 A4:1', bon='G2:4 | G2:3 r:1', hai='r:4 | r:4'),
          S(4, dyn=.82, mot=lacks(TU_1, 'A4'), ba='r:1 A4:1 G4:1 F#4:1 | A4:2 E4:1 A4:1 | D4:2 A4:1 D4:1 | C#4:2 A4:2', hai=TU_1B, bon='D3:2 G2:2 | A2:2 D3:2 | E3:2 F#3:1 D3:1 | A2:4'),
          S(4, dyn=.9, mot=lacks(TU_2, 'A4'), ba='D4:3 A4:1 | G4:2 C#4:2 | r:1 A4:1 G4:2 | F#4:3 r:1', hai='D5:2 F#4:2 | G4:2 B4:2 | F#4:2 G4:2 | A4:3 r:1', bon='D3:1 A2:1 F#2:1 D3:1 | G2:1 B2:1 A2:1 C#3:1 | B2:2 A2:2 | D3:3 r:1')],
    end=S(2, dyn=.66, mot='E5:1 C#5:1 D5:2 | r:4', ba='G4:1 A4:1 A4:2 | r:4', hai='B4:1 G4:1 F#4:2 | r:4', bon='G2:1 A2:1 D3:2 | r:4'))

# ── Thế chiến I ──────────────────────────────────────────────
KD_1, KD_2 = 'F4:1 Bb4:1 D5:1.5 C5:.5 | Bb4:1 G4:1 F4:2', 'G4:1 C5:1 Eb5:1.5 D5:.5 | C5:1 A4:1 Bb4:2'
mus('HC-MUS-072', 'Kèn đồng hụt hơi vì nhạc công đói', 'WW1', 'Ban kèn phố định thổi cho oai; câu nào cũng đứt sớm hơn câu trước, tay kèn nghỉ dần, còn một người thổi nốt', tags=('hài', 'mất mát', 'đường phố'),
    bpm=88, meter=4, natural=6, rubato=.03, lean=.05,
    voices={'cao': ('trumpet', 0, .15, -11), 'giua': ('horn', -3, -.25, -10), 'tram': ('tuba', -3, 0, -12), 'trong': ('dai', -9, .05, -13)},
    intro=S(1, dyn=.7, trong='o:1- x:1- o:1- x:.5- x:.5-', tram="Bb1:1' F2:1' Bb1:1' r:1"),
    body=[S(2, dyn=.85, cao=KD_1, giua='D4:1 F4:1 F4:2 | Eb4:2 D4:2', tram="Bb1:1' F2:1' Bb1:1' F2:1' | Eb2:1' C2:1' Bb1:1' r:1", trong='o:1- x:1- o:1- x:1- | o:1- x:1- o:1- r:1'),
          S(2, dyn=.8, cao='G4:1 C5:1 Eb5:1 D5:.5~ r:.5 | C5:.5 r:.5 A4:1 Bb4:1 r:1', giua='Eb4:1 G4:1 G4:2 | F4:2 D4:1 r:1', tram="C2:1' G1:1' C2:1' r:1 | F1:1' r:1 Bb1:1' r:1", trong='o:1- x:1- o:1- x:1- | o:1- r:1 o:1- r:1'),
          S(2, dyn=.7, cao='F4:1 Bb4:1 D5:.75~ C#5:.25-~ r:1 | r:2 F4:.5- r:1.5', giua='D4:1 F4:1 F4:1 r:1 | Eb4:2 D4:1 r:1', tram="Bb1:1' r:1 Bb1:1' r:1 | r:4", trong='o:1- r:1 o:1- r:1 | r:4'),
          S(2, dyn=.6, giua='D4:1 F4:1 Bb4:1 A4:.5-~ r:.5 | G4:1 r:3', tram="r:2 Bb1:1'- r:1 | r:4", cao='r:4 | r:2 D4:.5- r:1.5'),
          S(2, dyn=.5, giua='F4:1- D4:1- C4:1-~ r:1 | r:4', trong='r:4 | o:1- r:3'),
          S(2, dyn=.62, giua='F4:1 Bb4:1~ A4:1.5 G4:.5~ | F4:1 Eb4:1~ D4:2v')],
    end=S(2, dyn=.5, giua='C4:1- Eb4:1-~ D4:2-~ | Bb3:3- r:1', trong='r:4 | o:1- r:3'))

BUOC = 'x:1- k:1- x:1- k:1- | x:1- k:1- x:1- k:1-'
mus('HC-MUS-073', 'Đường tuyết lúc nửa đêm, khúc căng Thế chiến I', 'WW1', 'Bước chân đều của cả hàng người, vài nốt lạnh trên cao; giữa chừng tất cả đứng lại nghe', tags=('căng', 'đi đường'),
    bpm=74, meter=4, natural=6, rubato=.012,
    voices={'buoc': ('trong', -7, 0, -12), 'bang': ('celesta', -3, .35, -6), 'contra': ('contra', -4, -.1, -10), 'thim': ('thim', -9, -.3, -8), 'day': ('strings', -10, .1, -8), 'hoi': ('hoi', -13, 0, -8)},
    intro=S(2, dyn=.5, buoc=BUOC, hoi='F#3+C#4:4 | F#3+C#4:4'),
    body=[S(2, dyn=.58, buoc=BUOC, contra='F#2:4 | F#2:2 G2:2~', bang='r:4 | r:2 C#6:2-'),
          S(2, dyn=.64, buoc=BUOC, contra='F#2:4 | E2:4', bang='r:1 D6:1- r:2 | r:4', thim='F#4:2- G4:1-~ F#4:1-~ | E4:3- r:1'),
          S(2, dyn=.7, buoc=BUOC, contra='D2:4 | C#2:4', day='F#4+A4:4- | E#4+G#4:4-'.replace('E#', 'F'), bang='A5:2- G#5:2- | r:4'),
          S(2, dyn=.42, hoi='F#3+C#4:4 | F#3+C#4:4', bang='r:2 C#6:2- | r:4'),
          S(2, dyn=.74, buoc=BUOC, contra='F#2:2 A2:2~ | G2:4', day='C#4+F#4:4- | B3+G4:4-', thim='C#5:2- B4:1-~ A4:1-~ | G4:3- r:1', bang='r:4 | r:3 D6:1-'),
          S(2, dyn=.62, buoc=BUOC, contra='F#2:4 | F#2:4', day='C#4+F#4:4- | C#4+F#4:4-', bang='r:2 A5:2- | F#5:4-')],
    end=S(2, dyn=.45, buoc='x:1- k:1- x:1- k:1- | x:1- r:3', contra='F#2:4- | F#2:4-', hoi='F#3+C#4:4 | F#3+C#4:4'))

# ── Chiến Quốc ───────────────────────────────────────────────
GO_1, GO_2, GO_3 = 'o:1 x:1 o:1 x:1 | o:1 x:1 o:2', 'o:1 x:.5 x:.5 o:1 x:1 | o:1 x:1 o:2', 'x:1 o:1 x:1 o:1 | o:1 x:1 o:2'
mus('HC-MUS-074', 'Khúc về nhà gõ trên lòng bàn tay, không có chuông', 'CQ', 'Một người gõ nhịp hai tiếng của khúc chuông lên lòng bàn tay, người khác nhận ra và gõ theo, rồi cả xưởng ngân thay chuông', tags=('chủ đề', 'ấm', 'giọng người'),
    bpm=72, meter=4, natural=6, rubato=.02,
    voices={'mot': ('tay', 0, -.1, -11), 'hai': ('tay', -3, .5, -11), 'ba': ('tay', -4, -.55, -11), 'ham': ('ham', -2, .2, -9), 'dong': ('dong', -2, 0, -9), 'tre': ('tre', -7, -.3, -9)},
    intro=S(2, dyn=.55, mot='o:1 x:1 r:2 | o:1 x:1 r:2'),
    body=[S(2, dyn=.62, mot=GO_1), S(2, dyn=.66, mot=GO_2, hai='r:4 | r:2 o:1- x:1-'),
          S(2, dyn=.7, mot=GO_1, hai=GO_1, ham=NHA_1), S(2, dyn=.76, mot=GO_2, hai=GO_2, ba='r:2 k:1- k:1- | k:1- k:1- o:2', ham=NHA_2),
          S(2, dyn=.88, mot=GO_3, hai=GO_3, ba='x:.5 x:.5 o:1 x:.5 x:.5 o:1 | o:1 x:1 o:2', ham=NHA_3, dong='G3:2 A3:2~ | G3:2 E3:2~'),
          S(2, dyn=.95, mot=GO_1, hai=GO_2, ba=GO_1, dong=DOWN(NHA_1), ham='B4:2 G4:2~ | C5:2 B4:2~', tre=NHA_1)],
    end=S(2, dyn=.6, mot='o:1 x:1 o:1 x:1 | o:1- r:3', dong='E3:1 G3:1 A3:1 C4:1 | G3:1 B3:3', ham='E4:2 A4:2~ | G4:1 B4:3-'))

mus('HC-MUS-075', 'Thẻ tre bỏ lại, khúc mất mát cho tiêu và đàn cầm', 'CQ', 'Trống tang rất xa cứ hai ô một tiếng; đàn cầm buông bồi âm, tiêu đi xuống mà không về được nốt gốc cho tới cuối', tags=('mất mát',),
    bpm=54, meter=4, natural=6, rubato=.055, lean=.06, ring=5.,
    voices={'tieu': ('tieu', 0, .1, -6), 'cam': ('cam', -4, -.2, -9), 'tang': ('dai', -9, 0, -4), 'hoi': ('hoi', -14, 0, -8)},
    intro=S(2, dyn=.5, tang='o:4- | r:4', cam='r:2 E3:2h | r:4'),
    body=[S(2, dyn=.62, tieu='D5:1.5v B4:.5~ A4:1~ F#4:1~ | E4:3v r:1', tang='o:4- | r:4', cam='r:4 | r:2 B3:2h'),
          S(2, dyn=.58, cam='B2:1 F#3:1~ E3:2 | D3:1 E3:1~ B2:2', tang='o:4- | r:4', hoi='B2+F#3:4 | B2+F#3:4'),
          S(2, dyn=.7, tieu='F#4:1 A4:.5~ B4:.5~ D5:2v | B4:1 A4:1~ F#4:1.5~ r:.5', tang='o:4- | r:4', cam='D3:4 | r:2 F#3:2h', hoi='D3+A3:4 | B2+F#3:4'),
          S(2, dyn=.5, tang='o:4- | r:4', cam='r:2 E3:2h | r:4', hoi='B2+F#3:4 | B2+F#3:4'),
          S(2, dyn=.76, tieu='E5:1.5v D5:.5~ B4:1~ A4:1~ | B4:.5 A4:.5~ F#4:3v', tang='o:4- | r:4', cam='E3:2 B2:2~ | F#3:4', hoi='E3+B3:4 | F#3+C#4:4'),
          S(2, dyn=.6, tieu='E4:1 F#4:.5~ E4:.5~ D4:2~ | E4:2v r:2', tang='o:4- | r:4', cam='r:4 | r:2 E3:2h', hoi='G2+D3:4 | E3+B3:4')],
    end=S(2, dyn=.46, tieu='D4:1 C#4:1~ B3:2~v | r:4', cam='G2:2 F#2:2~ | B2:4', tang='r:4 | o:4-', hoi='B2+F#3:4 | B2+F#3:4'))

# ── Thế chiến III giả tưởng ──────────────────────────────────
DEM = "E3:1' r:1 E3:1' F3:1' r:1 E3:1' r:1 | "
mus('HC-MUS-076', 'Đếm trong bóng tối, khúc căng Thế chiến III', 'WW3', 'Nhịp bảy của đàn gỗ thấp như người đếm thầm, mỗi vòng rơi mất một số; bên dưới là tiếng u đổi cao độ', tags=('căng', 'chờ'),
    bpm=168, meter=7, natural=5, rubato=.006,
    voices={'dem': ('marimba', 0, -.15, -12), 'u': ('nen', -5, 0, -10), 'tram': ('contra', -5, .1, -11), 'kim': ('may', -15, .4, -13), 'cao': ('vibes', -9, .35, -7), 'hai': ('kalimba', -7, .3, -11)},
    intro=S(4, dyn=.55, dem='r:7 | r:7 | ' + (DEM * 2)[:-3], u='E2+B2:14 | E2+B2:14'),
    body=[S(4, dyn=.6, dem=(DEM * 4)[:-3], u='E2+B2:14 | E2+B2:14', kim='k:1- r:6 | k:1- r:6 | k:1- r:6 | k:1- r:6'),
          S(4, dyn=.66, dem=(DEM * 3) + "E3:1' r:1 E3:1' r:4", u='E2+B2:14 | F2+C3:14', tram='E2:7 | E2:7 | F2:7 | F2:7', cao='r:7 | r:4 B4:3- | r:7 | r:7'),
          S(4, dyn=.72, dem=DEM + "E3:1' r:1 E3:1' F3:1' r:3 | " + DEM + "E3:1' r:1 E3:1' r:4", hai="r:7 | r:5 G4:1' A4:1' | r:7 | r:3 Bb4:1' r:1 G4:1' r:1", u='F2+C3:14 | D2+A2:14', tram='F2:7 | F2:7 | D2:7 | D2:7', kim='k:1- r:6 | k:1- r:6 | k:1- r:6 | k:1- r:6'),
          S(4, dyn=.45, u='E2+B2:14 | E2+Bb2:14', cao='r:7 | r:7 | r:2 Bb4:5- | r:7', kim='k:1- r:6 | k:1- r:6 | k:1- r:6 | r:7'),
          S(4, dyn=.8, dem=(DEM * 4)[:-3], hai="r:1 B4:1' r:2 C5:1' r:2 | r:1 B4:1' r:2 G4:1' r:2 | r:1 B4:1' r:2 C5:1' r:2 | r:1 D5:1' r:2 B4:1' r:2", tram='E2:7 | E2:7 | C2:7 | D2:7', u='E2+B2:14 | C2+G2:7 D2+A2:7', kim='k:1- r:6 | k:1- r:6 | k:1- r:6 | k:1- r:6')],
    end=S(4, dyn=.5, dem="E3:1' r:1 E3:1' F3:1' r:3 | E3:1' r:1 E3:1' r:4 | E3:1' r:6 | r:7", u='E2+B2:14 | E2+B2:14', tram='E2:14 | r:14'))

mus('HC-MUS-077', 'Câu sáo xa, khoảng trống, rồi nốt trả lời', 'WW3', 'Ai đó huýt nửa câu ru ngoài gió; khoảng im dài thật; lần nào cũng chỉ có một nốt đáp, lần cuối đáp trọn câu', tags=('mất mát', 'ru', 'chờ'),
    bpm=60, meter=4, natural=5, rubato=.04, lean=.05, ring=5.,
    voices={'xa': ('huyt', 0, -.35, -1), 'dap': ('harp', -2, .3, -8), 'gan': ('clarinet', -4, .25, -9), 'hoi': ('hoi', -16, 0, -8), 'cello': ('cello', -8, .1, -9)},
    intro=S(1, dyn=.5, hoi='G3+D4:4'),
    body=[S(3, dyn=.58, xa='D5:1.5- G5:.5-~ F#5:1-~ D5:1-~ | E5:2- r:2 | r:4', dap='r:4 | r:4 | r:2 G4:2-', hoi='G3+D4:12'),
          S(3, dyn=.6, xa='B4:1.5- D5:.5-~ E5:1-~ G5:1-~ | D5:3- r:1 | r:4', dap='r:4 | r:4 | r:1 D4:1- G4:2-', hoi='G3+D4:12'),
          S(3, dyn=.5, hoi='G3+D4:12', dap='r:4 | r:4 | r:3 B4:1-'),
          S(3, dyn=.64, xa='D5:1.5- G5:.5-~ F#5:1-~ D5:1-~ | E5:2- r:2 | r:4', gan='r:4 | r:3 C5:1- | B4:1.5- A4:.5-~ G4:2-~', dap='r:4 | r:4 | G3:1- D4:1- G4:2-', hoi='C3+G3:12'),
          S(3, dyn=.7, xa='B4:1.5- D5:.5-~ E5:1-~ G5:1-~ | D5:2- r:2 | r:4', gan='r:4 | r:2 E5:1- D5:1-~ | B4:1- A4:1-~ G4:2-~', dap='G3:2- D4:2- | C4:2- G4:2- | D4:2- G4:2-', cello='G2:4 | C3:4 | D3:2 G2:2~')],
    end=S(3, dyn=.5, xa='r:4 | r:4 | r:4', gan='D4:1.5- G4:.5-~ F#4:1-~ D4:1-~ | G4:3- r:1 | r:4', dap='G2:4- | r:2 G4:2- | r:4', cello='G2:4 | G2:4 | r:4'))

# ── dùng cho mọi thời kỳ ─────────────────────────────────────
mus('HC-MUS-078', 'Nối hồi, một câu ngắn để sang cảnh', 'ALL', 'Đàn hạc đi lên bốn bậc rồi mở ra, đủ ngắn để đặt giữa hai cảnh', tags=('chuyển cảnh',),
    bpm=84, meter=4, natural=1, rubato=.03, lean=.04, ring=4.,
    voices={'harp': ('harp', 0, -.1, -10), 'khanh': ('khanh', -9, .3, -6), 'day': ('strings', -8, 0, -8), 'cello': ('cello', -6, .15, -10)},
    intro=S(1, 'Am7', .55, harp='A2:.5 E3:.5 G3:.5 C4:.5 E4:2'),
    body=[S(2, 'Fmaj7 G6', .7, harp='F2:.5 C3:.5 A3:.5 E4:.5 G4:2 | G2:.5 D3:.5 B3:.5 E4:.5 A4:2', cello='C4:3 A3:1~ | B3:4v', day='hold', khanh='r:4 | r:2 D5:2-'),
          S(2, 'Dm7 Em7', .7, harp='D3:.5 A3:.5 C4:.5 F4:.5 A4:2 | E3:.5 B3:.5 D4:.5 G4:.5 B4:2', cello='A3:3 F3:1~ | G3:4v', day='hold')],
    end=S(2, 'Fmaj7 C', .6, harp='F2:.5 C3:.5 A3:.5 E4:.5 C5:2 | C3:.5 G3:.5 E4:.5 G4:.5 C5:2-', cello='A3:2 F3:2~ | E3:4v', day='hold', khanh='r:4 | G4:4-'))

LAT = lambda a, b, c, d: f'{a}:.5 {b}:.5 {c}:.5 {d}:.5 {c}:.5 {b}:.5 {c}:.5 {d}:.5'
mus('HC-MUS-079', 'Lật sang năm khác, chuyển thời gian', 'ALL', 'Đồng hồ giữ nhịp, mỗi câu sang một giọng khác cách nhau quãng ba, nốt dương cầm quay ngược kéo câu sau tới', tags=('chuyển cảnh', 'thời gian'),
    bpm=92, meter=4, natural=4, rubato=.012,
    voices={'cel': ('celesta', 0, .15, -8), 'kim': ('may', -14, .4, -13), 'nguoc': ('nguoc', -4, -.2, -9), 'vibes': ('vibes', -6, -.35, -9), 'cello': ('cello', -6, 0, -10), 'nen': ('nen', -13, 0, -9)},
    intro=S(1, dyn=.5, kim='k:1- k:1- k:1- k:1-', nguoc='D3+A3:4'),
    body=[S(3, dyn=.62, cel=LAT('D4', 'A4', 'D5', 'F#5') + ' | ' + LAT('D4', 'B4', 'D5', 'G5') + ' | r:4', kim='k:1- k:1- k:1- k:1- | k:1- k:1- k:1- k:1- | k:1- k:1- k:1- k:1-', nen='D3+A3:12', nguoc='r:4 | r:4 | F3+C4:4'),
          S(3, dyn=.66, cel=LAT('F4', 'C5', 'F5', 'A5') + ' | ' + LAT('F4', 'D5', 'F5', 'Bb5') + ' | r:4', kim='k:1- k:1- k:1- k:1- | k:1- k:1- k:1- k:1- | k:1- k:1- k:1- k:1-', nen='F3+C4:12', cello='F3:4 | D3:4 | F3:4', nguoc='r:4 | r:4 | Ab3+Eb4:4'),
          S(3, dyn=.72, cel=LAT('Ab4', 'Eb5', 'Ab5', 'C6') + ' | ' + LAT('Ab4', 'F5', 'Ab5', 'Db6') + ' | r:4', kim='k:1- k:1- k:1- k:1- | k:1- k:1- k:1- k:1- | k:1- k:1- k:1- k:1-', nen='Ab2+Eb3:12', cello='Ab2:4 | Db3:4 | Ab2:4', vibes='r:2 Eb5:2- | r:2 F5:2- | r:4', nguoc='r:4 | r:4 | B3+F#4:4'),
          S(3, dyn=.76, cel=LAT('B3', 'F#4', 'B4', 'D#5') + ' | ' + LAT('B3', 'G#4', 'B4', 'E5') + ' | r:4', kim='k:1- k:1- k:1- k:1- | k:1- k:1- k:1- k:1- | k:1- k:1- k:1- k:1-', nen='B2+F#3:12', cello='B2:4 | E3:4 | B2:4', vibes='r:2 F#5:2- | r:2 G#5:2- | r:4', nguoc='r:4 | r:4 | D3+A3:4')],
    end=S(3, dyn=.6, cel=LAT('D4', 'A4', 'D5', 'F#5') + ' | A4:4- | r:4', nen='D3+A3:8 r:4', cello='D3:4 | D3:4 | r:4', kim='k:1- k:1- k:1- k:1- | k:1- r:3 | r:4', vibes='r:4 | D5:4- | r:4'))

TEN_1 = 'D4:1 G4:1.5 A4:.5~ B4:1 | A4:1 G4:1~ E4:2'
TEN_2 = 'G4:1 C5:1.5 B4:.5~ A4:1 | B4:1 A4:1~ D4:2'
TEN_3 = 'E4:1 G4:1 B4:1.5 A4:.5~ | G4:1 E4:1~ D4:2'
mus('HC-MUS-080', 'Khúc kết chung: đọc tên người', 'ALL', 'Bản dài cho phần chữ cuối phim: đàn hạc đi bộ, mỗi câu một tiếng khánh như một cái tên, giọng ngân tới sau cùng', tags=('kết', 'ấm'),
    bpm=66, meter=4, natural=9, rubato=.03, lean=.03, ring=5.,
    voices={'harp': ('harp', -2, -.15, -11), 'khanh': ('khanh', -9, .35, -6), 'cello': ('cello', 0, .1, -9), 'cla': ('clarinet', -3, .25, -10), 'day': ('strings', -8, 0, -9), 'dong': ('dong', -5, 0, -8), 'bas': ('contra', -8, 0, -11)},
    intro=S(2, 'G5 G5', .5, harp='late4', khanh='D5:4- | r:4'),
    body=[S(2, 'G Em', .58, cello=DOWN(TEN_1), harp='late4', khanh='G4:4- | r:4'), S(2, 'C D', .62, cello=DOWN(TEN_2), harp='late4', khanh='C5:4- | r:4'),
          S(2, 'G Em', .68, cla=TEN_1, harp='arp4', khanh='D5:4- | r:4', cello='B3:2 D4:2~ | G3:4v'), S(2, 'Am7 D', .7, cla=TEN_2.replace('B4:1 A4:1~ D4:2', 'F#4:1 A4:1~ D4:2'), harp='arp4', khanh='E5:4- | r:4', cello='A3:4 | F#3:4'),
          S(2, 'Em D', .74, cla=TEN_3, cello='E3:4 | D3:2 F#3:2~', harp='arp4', day='hold', khanh='B4:4- | r:4', bas='E2:4 | D2:4'), S(2, 'C G', .78, cla='C5:1.5 B4:.5~ A4:1 E4:1~ | G4:4v', cello='C3:4 | B2:4', harp='arp4', day='hold', khanh='G4:4- | r:4', bas='C2:4 | G1:4'),
          S(2, 'G Em', .9, dong=DOWN(TEN_1), cello=DOWN(TEN_1), harp='arp4', day='hold', khanh='D5:4- | r:4', bas='G1:4 | E2:4'), S(2, 'C D', .96, dong=DOWN(TEN_2), cla=TEN_2, cello='C3:4 | D3:4', harp='arp4', day='hold', khanh='E5:4- | r:4', bas='C2:4 | D2:4'),
          S(2, 'C G', .8, dong=DOWN(TEN_3), cello='C3:4 | B2:2 G2:2', harp='late4', day='hold', khanh='G4:4- | r:4', bas='C2:4 | G1:4')],
    end=S(4, 'Am7 D G G5', .55, cello='C4:1 A3:1~ E3:2 | F#3:1 A3:1~ D3:2 | G3:4v | r:4', harp='late4', khanh='r:4 | r:4 | D5:4- | r:4', day='hold', bas='A1:4 | D2:4 | G1:4 | r:4'))
