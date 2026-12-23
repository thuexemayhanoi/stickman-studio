"""20 bản nhạc 041–060: ba khúc Thế chiến I, mười hai khúc Thế chiến II, năm khúc Thế chiến III giả tưởng.

Giai điệu tự viết cả. Hai chỗ cố ý khác lời kịch bản: 042 không phải Khải hoàn ca có thật mà là một khúc đồng ca mới, đứng ở
đúng vai ấy trong phim; 044, 050 và 054 chỉ mượn lối hát và nhịp, không mượn điệu hò, bài hát Crete hay bản khiêu vũ nào.
"""
import numpy as np

from historical.assets.mus.batch_02 import DAY, GIONG, S, UP, day, giong, late, rev, score, slow
from historical.audio import dsp, music
from historical.audio.foley2 import SR


def mus(id, name, era, desc, *, tags=(), **piece):
    return score(__name__, id, name, era, desc, tags, piece)


# ── nhạc cụ riêng của lô ─────────────────────────────────────
DAY['caipira'] = (18, 1.8, 3900, .15, .07, .06, (165, 330), 0, .0024)      # đàn viola mười dây vùng đông bắc Brazil, dây đôi
GIONG.update(gai=(1, .84, .05, .16, 'aoư', 0, 0), sina=(1, .90, .05, .20, 'aơa', 0, 0))
DOWN = lambda text: ' '.join(t if t[0] in 'r|' else t.split(':')[0][:-1] + str(int(t.split(':')[0][-1]) - 1) + ':' + t.split(':')[1] for t in text.split())


def cu(notes, n, rng, kind):
    """Dương cầm lâu không lên dây: mỗi phím lệch một kiểu, dây đôi không khớp nhau, có tiếng phím gỗ."""
    keys, gap = sorted({e[2] for e in notes}), 6.
    if not keys:
        return np.zeros((n, 2))
    bank = music.sampled([(i * gap + .05, 4., m, .55, '') for i, m in enumerate(keys)], int(gap * len(keys) * SR), rng, 'piano')
    out = np.zeros((n, 2))
    for t, d, m, v, _ in notes:
        i, own = keys.index(m), np.random.default_rng(int(m) * 13 + 5)
        x = bank[int(i * gap * SR):int((i + .98) * gap * SR)]
        a, pitch = int(t * SR), own.normal(0, .17)
        k = min(n - a, int((d + .5) * SR), len(x) - 4000)
        if k < 2000:
            continue
        y = sum(g * np.stack([np.interp(np.arange(k) * 2 ** ((pitch + w) / 12), np.arange(len(x)), x[:, c]) for c in (0, 1)], 1)
                for g, w in ((.62, 0), (.48, own.uniform(.05, .13))))
        dsp.add(out, y * v * dsp.fade(np.ones(k), 0, .25)[:, None], a)
    return out


def nguoc(notes, n, rng, kind):
    """Dương cầm quay ngược băng: mỗi nốt phồng lên rồi tắt phụt đúng lúc nốt kết thúc."""
    T = n / SR
    return music.sampled(sorted((T - t - d, d, m, v, '') for t, d, m, v, _ in notes if T - t - d > 0), n, rng, 'piano')[::-1].copy()


music.PLAYERS.update(caipira=day, gai=giong, sina=giong, cu=cu, nguoc=nguoc)

# ── Thế chiến I ──────────────────────────────────────────────
RU_A, RU_A2 = 'D4:1 G4:1 B4:1 | A4:1.5 G4:.5~ E4:1 | G4:1 A4:1 B4:1~ | D4:3v', 'B3:1 D4:1 G4:1 | E4:1.5 D4:.5~ C4:1 | D4:1 F#4:1 G4:1~ | B3:3v'
RU_B, RU_B2 = 'E4:1 G4:1 C5:1 | B4:1.5 A4:.5~ G4:1 | A4:1 B4:1 A4:1~ | G4:3v', 'C4:1 E4:1 G4:1 | G4:1.5 F#4:.5~ D4:1 | F#4:1 G4:1 F#4:1~ | D4:3v'
mus('HC-MUS-041', 'Một giai điệu ru hai bè, bè hai đến trễ nửa nhịp', 'WW1', 'Hai giọng ngân không lời qua mặt nước; bè hai luôn đến sau nửa phách, có câu chờ mà không thấy đến', tags=('ru', 'giọng người'),
    bpm=76, meter=3, natural=6, rubato=.03,
    voices={'mot': ('ham', 0, -.25, -10), 'hai': ('sina', -2, .35, -8), 'dan': ('guitar', -7, 0, -13), 'bien': ('bien', -17, 0, -14)},
    intro=S(4, 'G C G G', .55, dan='rock3', bien='o:6- o:6-'),
    body=[S(4, 'G Am Em G', .62, mot=RU_A, dan='rock3', bien='o:6- o:6-'),
          S(4, 'C G D G', .72, mot=RU_B, hai=late(RU_B2, .5), dan='rock3', bien='o:6- o:6-'),
          S(4, 'G Am Em G', .55, mot=RU_A, bien='o:6- o:6-'),
          S(4, 'G C G G', .5, bien='o:6- o:6-', dan='rock3', hai='r:9 | r:1 D4:2-v'),
          S(4, 'G Am Em G', .76, mot=RU_A, hai=late(RU_A2, .5), dan='rock3', bien='o:6- o:6-'),
          S(4, 'C G D G', .8, mot=RU_B, hai=late(RU_B2, .5), dan='rock3', bien='o:6- o:6-')],
    end=S(4, 'C D G G', .58, mot='E4:1 G4:1 E4:1~ | F#4:1 A4:2~ | G4:3v | r:3', hai='r:.5 C4:1 E4:1 C4:.5~ | r:.5 D4:1 F#4:1.5~ | r:.5 D4:2.5v | r:3', dan='rock3', bien='o:6- o:6-'))

CA_1 = 'D4:1 A4:2 F#4:1 | G4:1.5 E4:.5 A4:2 | B4:1 A4:1 D5:2 | C#5:1 B4:.5 A4:.5 E4:2'
CA_2 = 'F#4:1 D5:2 B4:1 | A4:1.5 F#4:.5 G4:2 | E4:1 B4:1 A4:1 G4:1 | F#4:1 E4:1 D4:2'
BASS_1, BASS_2 = 'D2:2 F#2:2 | E2:2 A2:2 | G2:2 B2:2 | A2:4', 'B2:2 G2:2 | D2:2 E2:2 | E2:2 A2:2 | A2:2 D2:2'
THUNG = 'o:1 x:1- o:1 x:1- | o:1 x:1- o:1 x:1- | o:1 x:1- o:1 x:1- | o:1 x:1- o:2'
mus('HC-MUS-042', 'Giai điệu Khải hoàn ca do vài nhạc cụ tự chế chơi, rồi dày dần', 'WW1', 'Khúc đồng ca mới viết: đàn hộp xì gà dò một mình, kèn ngậm và thùng gỗ vào sau; tới câu cao thì lạc, dừng, rồi cả đội kéo lại', tags=('đồng ca', 'ấm'),
    bpm=100, meter=4, natural=6, rubato=.03, lean=.03,
    voices={'hop': ('hopxiga', 0, -.2, -12), 'ngam': ('harmonica', -1, .25, -11), 'thung': ('chay', -8, 0, -13), 'bas': ('pizz', -5, -.05, -13), 'keo': ('vielle', -6, .4, -11), 'dong': ('dong', -3, 0, -9), 'ken': ('trumpet', -5, .1, -8), 'bat': ('bat', -14, .4, -13)},
    intro=S(2, dyn=.55, hop='D4:.5- A3:.5- D4:1- r:2 | F#4:.5- E4:.5- D4:1- r:2'),
    body=[S(4, dyn=.6, hop=CA_1), S(4, dyn=.66, hop=CA_2, bas=BASS_2, thung=THUNG),
          S(4, dyn=.74, ngam=CA_1, hop='D4+F#4:4 | E4+C#4:4 | D4+G4:4 | C#4+E4:4', bas=BASS_1, thung=THUNG, bat='r:3 k:1- | r:3 k:1- | r:3 k:1- | r:2 o:2-'),
          S(4, dyn=.78, ngam='F#4:1 D5:2 B4:1 | A4:1.5 F#4:.5 A#4:2~ | r:4 | r:4', keo='F#4:1 D4:2 D4:1 | F#4:2 G4:2 | r:4 | r:4', hop='r:4 | r:4 | r:2 A3:1- r:1 | A3:.5- B3:.5- C#4:1- r:2', bas='B2:2 G2:2 | D2:2 r:2 | r:4 | r:4', thung='o:1 x:1- o:1 x:1- | o:1 x:1- o:1 r:1 | r:4 | r:4'),
          S(4, dyn=.88, dong=DOWN(CA_1), ngam=CA_1, keo='F#4:4 | E4:4 | G4:4 | E4:4', bas=BASS_1, thung=THUNG, hop='D4:1 F#4:1 A3:1 F#4:1 | C#4:1 E4:1 A3:1 E4:1 | D4:1 G4:1 B3:1 G4:1 | C#4:1 E4:1 A3:1 E4:1'),
          S(4, dyn=1., dong=DOWN(CA_2), ken=CA_2, ngam=CA_2, keo='D5:2 D5:2 | D5:2 B4:2 | G4:2 E4:2 | A4:2 F#4:2', bas=BASS_2, thung='o:1 x:.5 x:.5 o:1 x:1 | o:1 x:.5 x:.5 o:1 x:1 | o:1 x:.5 x:.5 o:1 x:1 | o:1 x:1 o:2', bat='o:2- o:2- | o:2- o:2- | o:2- o:2- | o:4-')],
    end=S(2, dyn=.8, dong='G3:1 E3:1 F#3:1 C#3:1 | D3:4v', ngam='G4:1 E4:1 F#4:1 C#4:1 | D4:4', ken='B4:2 A4:2 | A4:4', keo='D4:2 A3:2 | F#4:4', bas='E2:2 A2:2 | D2:4', hop='r:4 | D3+A3+D4:4', thung='o:1 x:1 o:1 x:1 | o:4'))

mus('HC-MUS-043', 'Sarangi và phím dương cầm lạc, thưa', 'WW1', 'Đàn kéo Bắc Ấn ngân dài, thỉnh thoảng một phím dương cầm sai giọng rơi vào', tags=('nền thoại', 'mất mát'),
    bpm=54, meter=4, natural=6, rubato=.05, lean=.06, ring=5.,
    voices={'sarangi': ('sarangi', 0, -.1, -9), 'phim': ('cu', -4, .25, -9), 'nen': ('nen', -14, 0, -8)},
    intro=S(2, dyn=.55, phim='D4:4- | r:2 A4:2-', nen='D3+A3:4 | D3+A3:4'),
    body=[S(2, dyn=.64, sarangi='D4:2 Eb4:.5~ D4:1.5~v | C4:.5 Bb3:.5~ A3:3~v', phim='r:4 | r:3 F4:1-', nen='D3+A3:4 | D3+A3:4'),
          S(2, dyn=.68, sarangi='A3:1 Bb3:1~ D4:2~v | r:4', phim='r:4 | G4:2- F4:2-', nen='D3+A3:4 | D3+A3:4'),
          S(2, dyn=.74, sarangi='F4:1.5 G4:.5~ F4:1~ Eb4:1~ | D4:4v', phim='r:3 A3:1- | r:4', nen='Bb2+F3:4 | D3+A3:4'),
          S(2, dyn=.52, phim='A4:1- F4:1- r:2 | r:1 D4:3-', nen='D3+A3:4 | D3+A3:4'),
          S(2, dyn=.8, sarangi='A4:2v G4:.5~ F4:.5~ Eb4:1~ | F4:.5 Eb4:.5~ D4:3~v', phim='D3:4- | r:4', nen='D3+A3:4 | D3+A3:4'),
          S(2, dyn=.6, sarangi='C4:1 Bb3:.5~ A3:.5~ G3:2~v | Bb3:1 A3:3~v', phim='r:4 | r:2 D4:2-', nen='C3+G3:4 | D3+A3:4')],
    end=S(2, dyn=.5, sarangi='Eb4:1 D4:3~v | r:4', phim='r:4 | A4:1- D4:3-', nen='D3+A3:4 | D3+A3:4'))

# ── Thế chiến II ─────────────────────────────────────────────
HOI_1, HOI_2 = 'A3:2v C4:.5~ A3:.5~ G3:1~ | F3:1 G3:.5~ A3:.5~ D3:2v', 'C4:1.5 D4:.5~ C4:1~ A3:1~ | G3:.5 A3:.5~ F3:1~ D3:2v'
BAC_1, BAC_2 = 'D4:1 E4:.5~ D4:.5~ B3:1~ A3:1~ | D4:.5 B3:.5~ A3:3v', 'G4:1 E4:.5~ D4:.5~ E4:1 D4:1~ | B3:.5 D4:.5~ A3:3v'
VONG = 'D3:1 A3:1- D3:1- A3:1- | D3:1 A3:1- D3:1- A3:1-'
mus('HC-MUS-044', 'Hò miền Nam đổi dần thành hát ru miền Bắc', 'WW2', 'Giọng đàn ông hò dài với đàn nguyệt; giữa chừng hai giọng chen nhau, rồi chỉ còn giọng ru trên dây đung đưa; cần cue từ 50 giây để nghe chỗ đổi', tags=('ru', 'giọng người', 'chủ đề'),
    bpm=62, meter=4, natural=7, rubato=.05, lean=.05,
    voices={'ho': ('ho', 0, -.3, -8), 'ru': ('ham', 0, .3, -10), 'nguyet': ('nguyet', -5, -.15, -12), 'vong': ('day', -6, .15, -13), 'tieu': ('tieu', -9, .4, -8), 'nen': ('hoi', -16, 0, -10)},
    intro=S(2, dyn=.6, nguyet='D4:1 F4:.5 G4:.5~ A4:2v | G4:.5 F4:.5~ D4:3v', nen='D3+A3:4 | D3+A3:4'),
    body=[S(2, dyn=.75, ho=HOI_1, nguyet='r:4 | r:3 A3:.5- D4:.5-', nen='D3+A3:4 | D3+A3:4'),
          S(2, dyn=.8, ho=HOI_2, nguyet='r:3 C4:.5- A3:.5-~ | r:3 F3:.5- A3:.5-', nen='D3+A3:4 | D3+A3:4'),
          S(2, dyn=.74, ho='A3:2v G3:1~ A3:1~ | r:4', ru='r:4 | D4:1 E4:.5~ D4:.5~ B3:1~ A3:1~', nguyet='r:4 | D4:4-', nen='D3+A3:4 | D3+A3:4'),
          S(2, dyn=.74, ho='G3:1 A3:.5~ G3:.5~ E3:2v | r:4', ru='r:3 A3:.5 B3:.5~ | D4:.5 B3:.5~ A3:3v', vong=VONG, nen='D3+A3:4 | D3+A3:4'),
          S(2, dyn=.68, ru=BAC_1, vong=VONG, tieu='r:4 | r:2 D5:1- B4:1-~'),
          S(2, dyn=.7, ru=BAC_2, vong='G2:1 D3:1- G3:1- D3:1- | D3:1 A3:1- D3:1- A3:1-', tieu='r:4 | r:2 E5:1- D5:1-~'),
          S(2, dyn=.6, ru=BAC_1, vong=VONG)],
    end=S(2, dyn=.5, ru='E4:1 D4:1~ B3:1 D4:1~ | A3:4v', vong='G2:1 D3:1- G3:1- D3:1- | D3:4-', nen='G2+D3:4 | D3+A3:4'))

NHAI_1 = "D5:.75' B4:.25' G4:.5' B4:.5' D5:1' E5:1' | D5:.75' C5:.25' A4:.5' F#4:.5' G4:1' r:1"
NHAI_2 = "C5:.75' C5:.25' E5:.5' C5:.5' B4:1' G4:1' | A4:.5' B4:.5' A4:.5' F#4:.5' D4:1' r:1"
OOM = "G2:.5' B3+D4:.5'- D2:.5' B3+D4:.5'- G2:.5' B3+D4:.5'- D2:.5' B3+D4:.5'- | D2:.5' C4+F#4:.5'- A2:.5' C4+F#4:.5'- G2:.5' B3+D4:.5'- G2:1'"
OOM_2 = "C3:.5' C4+E4:.5'- G2:.5' C4+E4:.5'- G2:.5' B3+D4:.5'- D2:.5' B3+D4:.5'- | D2:.5' C4+F#4:.5'- A2:.5' C4+F#4:.5'- D2:.5' C4+F#4:.5'- D2:1'"
DAP_N = 'r:.5 D5:.5 B4:.25 A4:.25~ G4:.5 E4:.5 G4:.5~ A4:1v | B4:.5 A4:.25 B4:.25~ G4:.5 E4:.5 D4:1v r:1'
mus('HC-MUS-045', 'Phong cầm miền nam chơi nhại quân nhạc, có đàn nguyệt đáp', 'WW2', 'Phong cầm bắt chước dáng quân nhạc mà cứ hẫng chân, đàn nguyệt bẻ câu ấy thành lối chơi của mình', tags=('hài',),
    bpm=112, meter=4, natural=5, rubato=.015, lean=.02,
    voices={'phong': ('accordion', 0, -.2, -15), 'dem': ('accordion', -7, -.3, -15), 'nguyet': ('nguyet', 0, .3, -14), 'bas': ('tuba', -7, -.1, -15), 'phach': ('phach', -10, .35, -15)},
    intro=S(2, dyn=.7, dem=OOM, bas="G1:1' D1:1' G1:1' D1:1' | D1:1' A1:1' G1:1' r:1"),
    body=[S(2, dyn=.75, phong=NHAI_1, dem=OOM), S(2, dyn=.78, phong=NHAI_2, dem=OOM_2),
          S(4, dyn=.74, nguyet=DAP_N + ' | r:.5 E5:.5 D5:.5 B4:.5~ A4:.5 B4:.25 A4:.25~ G4:1 | A4:.5 G4:.5~ E4:.5 G4:.5~ G4:2v', phach='o:1- k:.5- k:.5- x:1- k:1- | o:1- r:1 x:.5- k:.5- k:1- | o:1- k:.5- k:.5- x:1- k:1- | o:1- r:1 x:1- r:1'),
          S(2, dyn=.8, phong="D5:.75' B4:.25' G4:.5' B4:.5' D5:1' r:1 | r:1.5 D5:.5' D5:.75' C#5:.25' C5:1'", dem="G2:.5' B3+D4:.5'- D2:.5' B3+D4:.5'- G2:.5' B3+D4:.5'- r:1 | r:4", nguyet='r:4 | r:.5 G4:.25 A4:.25 B4:.5 r:2.5'),
          S(2, dyn=.88, phong=NHAI_1, dem=OOM, nguyet='G4:.5 D5:.5 B4:.5 A4:.5~ G4:.5 E4:.5 G4:1 | A4:.5 B4:.5~ A4:.5 F#4:.5 G4:1 r:1', bas="G1:1' D1:1' G1:1' D1:1' | D1:1' A1:1' G1:1' r:1", phach='o:1- k:1- x:1- k:1- | o:1- k:1- x:1- r:1')],
    end=S(2, dyn=.62, phong="D5:.75' B4:.25' G4:.5' B4:.5' D5:2 | r:4", dem="G2:.5' B3+D4:.5'- D2:.5' B3+D4:.5'- r:2 | r:4", nguyet='r:4 | A4:.5 F#4:.5~ D4:.5 A4:.5~ G4:2v'))

TRANH = 'B3:1 E4:1.5~ F#4:.5~ G4:1 | F#4:1 B3:3~v'
mus('HC-MUS-046', 'Đàn dây thưa, một chủ đề ngắn lặp mỗi lần tả tranh', 'WW2', 'Hai ô nhạc giữ nguyên, mỗi lần quay lại thêm một lớp dây như thêm một lớp màu', tags=('chủ đề', 'nền thoại'),
    bpm=60, meter=4, natural=6, rubato=.035, lean=.05,
    voices={'viola': ('viola', 0, -.1, -8), 'cello': ('cello', -4, .2, -9), 'vio': ('violin', -5, -.35, -8), 'pizz': ('pizz', -7, .1, -10), 'day': ('strings', -8, 0, -8)},
    intro=S(2, dyn=.5, cello='E3:4 | E3:4'),
    body=[S(2, dyn=.6, viola=TRANH), S(2, dyn=.65, viola=TRANH, cello='E3:4 | D3:4'),
          S(2, dyn=.55, pizz='E3:1 B3:1 G3:1 r:1 | D3:1 B3:1 r:2'),
          S(2, dyn=.72, viola=TRANH, cello='C3:4 | B2:4', vio='r:4 | r:1 D5:2~ B4:1~'),
          S(2, dyn=.78, viola=TRANH, cello='A2:4 | B2:4', vio='E5:2 E5:1 D5:1~ | D#5:4', pizz='A3:1 r:3 | B3:1 r:3'),
          S(2, 'C D', .9, viola=TRANH, cello='C3:2 G2:2 | D3:4', vio='G4:1 B4:1.5~ D5:.5~ E5:1 | D5:4v', day='hold')],
    end=S(2, 'Em Em', .58, viola='B3:1 E4:3~v | r:4', cello='E3:4 | E3:4', vio='G4:4 | r:4', day='hold'))

MUA_1, MUA_2 = 'A4:1 B4:.5 D5:.5 B4:1 A4:1 | G4:1 E4:.5 G4:.5 A4:2', 'D5:1 E5:.5 D5:.5 B4:1 G4:1 | A4:.5 G4:.5 E4:1 D4:2'
MUA_SAI = 'A4:1 B4:.5 D5:.5 B4:1 C5:.5 r:.5 | r:.5 A4:.5 E4:.5 G4:.5 A4:2'
NHAT = 'D3:1- A3:1- r:1 A3:1- | E3:1- B3:1- r:2'
mus('HC-MUS-047', 'Bài hát thiếu nữ hát sai lời, đảo ngược giai điệu ở hồi đầu', 'WW2', 'Hai câu đầu hát từ nốt cuối về nốt đầu trên tiếng đàn quay ngược; mưa đổi chiều thì bài xuôi lại, chỗ hát sai vẫn sai; cần cue từ 45 giây', tags=('chủ đề', 'giọng người'),
    bpm=82, meter=4, natural=6, rubato=.03,
    voices={'gai': ('gai', 0, 0, -10), 'nguoc': ('nguoc', -5, -.2, -12), 'gay': ('pizz', -6, .2, -13), 'hop': ('vibes', -9, -.3, -10), 'tre': ('tre', -8, .4, -10)},
    intro=S(2, dyn=.55, nguoc='D3+A3:2 E4:2 | A3:2 D4:2'),
    body=[S(2, dyn=.62, gai=rev(MUA_2), nguoc=rev(NHAT)), S(2, dyn=.66, gai=rev(MUA_1), nguoc=rev(NHAT) ),
          S(2, dyn=.55, nguoc='E4:2 A3:2 | D3+A3:4', gay='r:4 | r:3 A3:1-'),
          S(2, dyn=.72, gai=MUA_SAI, gay=NHAT, hop='r:4 | r:2 E5:2-'),
          S(2, dyn=.76, gai=MUA_2, gay='G2:1- D3:1- r:1 D3:1- | A2:1- E3:1- D3:2-', hop='B4:4- | r:4', tre='r:4 | r:2 D4:2-'),
          S(2, dyn=.74, gai=MUA_SAI, gay=NHAT, tre='r:3 A4:1- | r:.5 A4:.5- E4:.5- G4:.5- A4:2-')],
    end=S(2, dyn=.55, gai='D5:1 B4:1 A4:.5 G4:.5 E4:1 | D4:4v', gay='G2:1- D3:1- A2:2- | D3:4-', hop='r:4 | A4:4-'))

VIEN_1 = 'E5:1.5 D5:.5 C5:1 | B4:1 C5:1 D5:1 | A5:2 G5:1~ | E5:3v'
VIEN_2 = 'F5:1.5 E5:.5 D5:1 | C5:1 B4:1 A4:1 | G4:1 B4:1 D5:1 | C5:3v'
NHI_1 = 'E5:1 G5:.5~ E5:.5~ D5:1 | C5:1 D5:1~ A4:1~ | C5:.5 D5:.5~ E5:1 G5:1~ | E5:3v'
NHI_2 = 'A5:1 G5:.5~ E5:.5~ D5:1 | E5:1 D5:.5~ C5:.5~ A4:1 | G4:1 A4:1~ D5:1~ | C5:3v'
mus('HC-MUS-048', 'Vĩ cầm quán cà phê Vienna và đàn nhị đối đáp', 'WW2', 'Điệu ba phách quán cà phê; vĩ cầm nói một câu, đàn nhị thưa lại bằng giọng mình, câu cuối hai cây cùng nói', tags=('chủ đề', 'ấm'),
    bpm=132, meter=3, natural=6, rubato=.04, lean=.03,
    voices={'vio': ('violin', 0, -.3, -11), 'nhi': ('nhi', -2, .3, -10), 'piano': ('piano', -7, 0, -13), 'bas': ('pizz', -8, .1, -14)},
    intro=S(4, 'C C Dm7 G7', .6, piano='rock3', bas='root'),
    body=[S(4, 'C G7 F C', .7, vio=VIEN_1, piano='rock3', bas='root'), S(4, 'Am Am F C', .72, nhi=NHI_1, piano='rock3', bas='root'),
          S(4, 'Dm Am G7 C', .74, vio=VIEN_2, piano='rock3', bas='root'), S(4, 'F Am G C', .76, nhi=NHI_2, piano='rock3', bas='root'),
          S(4, 'C G7 F C', .85, vio=VIEN_1, nhi='G4:3 | G4:3 | A4:2 C5:1~ | C5:3v', piano='rock3', bas='root'),
          S(4, 'F Am G7 C', .9, nhi=NHI_2, vio='C5:3 | C5:2 A4:1 | B4:2 F5:1 | E5:3v', piano='rock3', bas='root')],
    end=S(4, 'Dm7 G7 C C', .62, vio='F5:2 D5:1 | B4:1 A4:1 G4:1 | E5:3v | r:3', nhi='A4:3 | G4:2 B4:1~ | C5:3v | r:3', piano='rock3', bas='root'))

SOP_1, BAR_1 = 'E4:1 G4:1 A4:1 G4:1 | C5:2 B4:1 G4:1 | A4:1 F4:1 G4:1 E4:1 | D4:3 r:1', 'C3:2 F3:1 E3:1 | A2:2 G2:2 | F2:2 E2:1 A2:1 | G2:3 r:1'
SOP_2, BAR_2 = 'G4:1 C5:1 D5:1 E5:1 | C5:1.5 A4:.5 G4:2 | F4:1 A4:1 G4:1 D4:1 | E4:3 r:1', 'E3:2 G3:1 C3:1 | F3:2 C3:2 | D3:2 G2:2 | C3:3 r:1'
AN_1, AN_2 = 'G3:1 C4:1 C4:1 C4:1 | E4:2 D4:1 D4:1 | C4:1 A3:1 B3:1 C4:1 | B3:3 r:1', 'C4:1 E4:1 G4:1 G4:1 | A4:1.5 F4:.5 E4:2 | D4:1 F4:1 D4:1 B3:1 | G3:3 r:1'
mus('HC-MUS-049', 'Harmonium trường làng, một câu đồng ca thiếu bè', 'WW2', 'Đàn đạp hơi đệm bài đồng ca mà bè giữa để trống; tới câu cuối mới có người lấp chỗ ấy', tags=('mất mát', 'ấm'),
    bpm=76, meter=4, natural=4, rubato=.03, lean=.03,
    voices={'cao': ('reed', 0, -.1, -10), 'tram': ('reed', -4, .1, -10), 'giua': ('sina', -1, .25, -8), 'lop': ('tre', -4, -.3, -8), 'dan': ('viola', -9, .3, -10)},
    intro=S(2, dyn=.55, tram='C3+G3:4 | F2+C3:2 G2+D3:2'),
    body=[S(4, dyn=.66, cao=SOP_1, tram=BAR_1), S(4, dyn=.7, cao=SOP_2, tram=BAR_2, lop=SOP_2),
          S(4, dyn=.6, tram=BAR_1, lop='r:4 | r:4 | r:4 | r:2 D4:1- r:1'),
          S(4, dyn=.82, cao=SOP_2, tram=BAR_2, lop=SOP_2, giua=AN_2, dan='C4:4 | A3:2 C4:2 | A3:2 B3:2 | C4:3 r:1')],
    end=S(2, dyn=.55, cao='F4:1 A4:1 G4:1 F4:1 | E4:4', tram='F2:2 G2:2 | C3:4', giua='C4:1 F4:1 D4:1 B3:1 | C4:4v'))

MAN_1 = 'A4:.5 A4:.5 Bb4:.5 C5:.5 D5:1.5 C5:.5 | Bb4:.5 C5:.5 Bb4:.5 A4:.5 G4:1 A4:1'
MAN_2 = 'D5:.5 D5:.5 E5:.5 F5:.5 E5:1 D5:1 | C5:.5 D5:.5 C5:.5 Bb4:.5 A4:2'
LOI_1, LOI_2 = 'A3:1 Bb3:.5 C4:.5~ D4:1.5 C4:.5~ | Bb3:1 A3:.5~ G3:.5~ A3:2v', 'A3:.5 A3:.5 C4:1 D4:.5 D4:.5 C4:1~ | Bb3:.5 Bb3:.5 G3:1 A3:1 A3:1'
DAY_C = 'A2:1 E3+A3:.5- E3+A3:.5- A2:1 E3+A3:1- | G2:1 D3+G3:.5- D3+G3:.5- A2:1 E3+A3:1-'
mus('HC-MUS-050', 'Một điệu hát Crete dùng chung hai lời', 'WW2', 'Đàn mandolin dạo, đàn kéo quấn theo; hai giọng ngân hai lối ngắt chữ khác nhau trên cùng một điệu và khớp ở cuối câu', tags=('chủ đề', 'giọng người'),
    bpm=100, meter=4, natural=7, rubato=.025, lean=.02,
    voices={'man': ('mando', 0, -.2, -13), 'keo': ('sarangi', -5, .3, -11), 'ho': ('ho', -1, -.3, -10), 'gai': ('sina', -3, .35, -10), 'dem': ('guitar', -6, .05, -14), 'dong': ('nam', -6, 0, -9)},
    intro=S(2, dyn=.65, man='A4:2 E4:1 G4:1 | A4:4', dem='A2:1 E3+A3:1- A2:1 E3+A3:1- | A2:1 E3+A3:1- A2:2'),
    body=[S(2, dyn=.72, man=MAN_1, dem=DAY_C), S(2, dyn=.76, man=MAN_2, dem=DAY_C.replace('G2:1 D3+G3:.5- D3+G3:.5-', 'F2:1 C3+F3:.5- C3+F3:.5-'), keo='D4:4 | C4:2 A3:2~'),
          S(2, dyn=.7, ho=LOI_1, dem='A2:2 E3+A3:2- | G2:2 A2:2-'), S(2, dyn=.72, gai=UP(LOI_2), dem='A2:2 E3+A3:2- | G2:2 A2:2-'),
          S(2, dyn=.85, ho=LOI_1, gai=UP(LOI_2), man=MAN_1, dem=DAY_C, keo='A3:2 D4:2~ | G3:2 A3:2~'),
          S(2, dyn=.92, ho='D4:1 E4:.5 F4:.5~ E4:1 D4:1~ | C4:1 Bb3:1~ A3:2v', gai='D5:.5 D5:.5 F5:1~ E5:.5 E5:.5 D5:1~ | C5:.5 C5:.5 Bb4:1~ A4:2v', man=MAN_2, dem=DAY_C.replace('G2:1 D3+G3:.5- D3+G3:.5-', 'F2:1 C3+F3:.5- C3+F3:.5-'), dong='D3:4 | F3:2 E3:2~'),
          S(2, dyn=.6, man='A4:1 Bb4:.5 C5:.5 D5:2 | Bb4:1 G4:1 A4:2', dem='A2:4- | G2:2- A2:2-')],
    end=S(2, dyn=.66, ho='Bb3:1 G3:1~ A3:2v | r:4', gai='Bb4:.5 Bb4:.5 G4:1~ A4:2v | r:4', man='G4:2 A4:2 | A4:4', dem='G2:2 A2:2 | A2+E3+A3:4'))

mus('HC-MUS-051', 'Đàn dương cầm một ngón, mỗi món đồ một nốt', 'WW2', 'Mỗi câu thêm đúng một nốt như đặt thêm một món lên bàn; đủ sáu món thì thành giai điệu; cần cue từ 45 giây để đủ', tags=('chủ đề', 'nền thoại', 'mất mát'),
    bpm=66, meter=4, natural=7, rubato=.05, lean=.06, ring=5.,
    voices={'ngon': ('piano', 0, 0, -9), 'nen': ('nen', -13, 0, -8), 'cello': ('cello', -8, .2, -9)},
    intro=S(1, dyn=.5, ngon='r:4'),
    body=[S(2, dyn=.6, ngon='A4:4 | r:4'), S(2, dyn=.6, ngon='A4:2 E4:2 | r:4'), S(2, dyn=.62, ngon='A4:1 E4:1 C5:2 | r:4'),
          S(2, dyn=.64, ngon='A4:1 E4:1 C5:1 G4:1 | r:4', nen='r:4 | A2+E3:4'), S(2, dyn=.66, ngon='A4:1 E4:1 C5:1 G4:1 | D5:4', nen='A2+E3:4 | G2+D3:4'),
          S(2, dyn=.72, ngon='A4:1 E4:1 C5:1 G4:1 | D5:1.5 F4:.5 E4:2', nen='F2+C3:4 | G2+D3:2 C3+G3:2', cello='A3:4 | B3:2 C4:2~'),
          S(2, dyn=.76, ngon='A4:1 E4:1 C5:1 G4:1 | D5:1 F4:1 E4:2', nen='D3+A3:4 | G2+D3:2 C3+G3:2', cello='F3:4 | G3:2 E3:2~')],
    end=S(2, dyn=.5, ngon='A4:1 E4:1 r:2 | A4:4-', nen='A2+E3:4 | A2+E3:4'))

TUBA = "C2:1' r:1 G1:1' r:1 | C2:1' r:.5 E2:.5' G1:1' r:1"
mus('HC-MUS-052', 'Kèn tuba nhỏ và sáo thiếc, bước đi vụng', 'WW2', 'Tuba bước, vấp nửa phách, bước tiếp; sáo thiếc đi trước rồi phải quay lại đợi', tags=('hài', 'đi đường'),
    bpm=108, meter=4, natural=5, rubato=.02, lean=.04,
    voices={'tuba': ('tuba', 0, -.15, -14), 'sao': ('whistle', -3, .25, -13), 'phach': ('mo', -12, .3, -14), 'mar': ('marimba', -8, -.3, -14)},
    intro=S(2, dyn=.65, tuba=TUBA),
    body=[S(4, dyn=.7, tuba=TUBA + " | F1:1' r:1 C2:1' r:1 | G1:1' r:.5 A1:.5' B1:1' r:1", sao="r:1 G5:.5' A5:.5' C6:1 G5:1' | E5:.5' G5:.5' D5:1' r:2 | r:1 A5:.5' C6:.5' D6:1 C6:1' | B5:.5' A5:.5' G5:1' r:2"),
          S(4, dyn=.72, tuba=TUBA + " | r:.5 F1:.5' r:3 | G1:1' G1:1' C2:1' r:1", sao="r:1 G5:.5' A5:.5' C6:1 E6:1' | D6:.5' C6:.5' A5:1' r:2 | r:4 | A5:.5' G5:.5' F5:.5' D5:.5' C5:1' r:1", phach='r:4 | r:4 | r:1 k:1- k:1- k:1- | r:4'),
          S(2, dyn=.6, tuba="G1:1' r:3 | Ab1:1' r:1 G1:1' r:1", sao="r:2 D5:.5' r:1.5 | r:4", phach='r:4 | r:3 k:1-'),
          S(4, dyn=.8, tuba="C2:1' G1:1' C2:1' G1:1' | F1:1' C2:1' F1:1' C2:1' | D2:1' A1:1' G1:1' B1:1' | C2:1' r:.5 G1:.5' C2:1' r:1", mar='E4+G4:1- r:1 E4+G4:1- r:1 | F4+A4:1- r:1 F4+A4:1- r:1 | F4+A4:1- r:1 F4+G4:1- r:1 | E4+G4:1- r:3',
            sao="G5:.5' A5:.5' C6:.5' A5:.5' G5:1' E5:1' | A5:.5' C6:.5' D6:.5' C6:.5' A5:2 | F5:.5' A5:.5' D6:1' C6:.5' B5:.5' G5:1' | C6:1' r:3"),
          S(4, dyn=.76, tuba="A1:1' r:1 E1:1' r:1 | F1:1' r:.5 A1:.5' C2:1' r:1 | D2:1' r:1 G1:1' r:1 | C2:1' r:3", sao="r:1 C6:.5' B5:.5' A5:1 E5:1' | F5:.5' A5:.5' G5:1' r:2 | r:1 F5:.5' G5:.5' A5:.5' B5:.5' D6:1' | r:2 C6:1' r:1", phach='r:4 | r:4 | r:4 | r:1 k:1- r:2')],
    end=S(2, dyn=.62, tuba="G1:1' r:.5 G1:.5' G1:1' r:1 | C2:1' r:3", sao="B5:.5' A5:.5' G5:1' r:2 | r:1 G5:.5' C6:.5' r:2"))

GIAT = 'o:1 r:1 x:1 r:1 | o:1 r:1 x:1 r:1'
mus('HC-MUS-053', 'Accordion chậm, nhịp chày giặt', 'WW2', 'Chày giặt đập hai bên bờ suối, phong cầm thở dài theo nhịp tay', tags=('lao động', 'ấm'),
    bpm=66, meter=4, natural=6, rubato=.025, lean=.03,
    voices={'phong': ('accordion', 0, -.1, -11), 'dem': ('accordion', -9, .1, -11), 'chay': ('chay', -6, 0, -9), 'ho': ('ham', -6, .35, -9), 'cello': ('cello', -8, -.3, -10)},
    intro=S(2, dyn=.6, chay=GIAT),
    body=[S(2, dyn=.66, phong='E4:1.5 F4:.5~ E4:1 C4:1 | D4:1.5 E4:.5~ A3:2', dem='A2+E3:4 | F2+C3:2 A2+E3:2', chay=GIAT),
          S(2, dyn=.7, phong='A4:1.5 B4:.5~ C5:1 A4:1 | G4:1 E4:1~ D4:2', dem='F2+C3:4 | C3+G3:2 G2+D3:2', chay=GIAT),
          S(2, dyn=.74, phong='C5:1.5 B4:.5~ A4:1 F4:1 | E4:1 G#4:1 B4:2', dem='D3+A3:4 | E2+B2:4', chay=GIAT, ho='r:4 | E4:2 G#4:2~'),
          S(2, dyn=.78, phong='C5:1 D5:1~ E5:1.5 D5:.5~ | C5:1 B4:.5~ G#4:.5~ A4:2', dem='A2+E3:2 F2+C3:2 | E2+B2:2 A2+E3:2', chay='o:1 r:1 x:1 k:1- | o:1 r:1 x:1 k:1-', cello='A2:2 F2:2 | E2:2 A2:2', ho='E4:2 C4:2~ | B3:2 C4:2~'),
          S(2, dyn=.55, chay='o:1 r:1 x:1 r:1 | o:1 r:3', dem='D3+A3:4 | A2+E3:4', ho='F4:1 E4:.5~ D4:.5~ E4:2v | r:4'),
          S(2, dyn=.72, phong='F4:1 A4:1 D5:1.5 C5:.5~ | B4:1 C5:.5~ B4:.5~ A4:2', dem='D3+A3:4 | E2+B2:2 A2+E3:2', chay=GIAT, cello='D3:4 | E3:2 A2:2')],
    end=S(2, dyn=.55, phong='E4:1.5 F4:.5~ E4:1 B3:1 | A3:4', dem='E2+B2:4 | A2+E3:4', chay='o:1 r:1 x:1 r:1 | r:4'))

VU = 'r:1 C5:1 A4:.5 C5:.5 D5:1 | C5:2 A4:1 F4:1 | r:1 Bb4:1 G4:.5 Bb4:.5 C5:1 | A4:3 r:1'
VU_D = 'F3:1 A3+C4+D4:1- C3:1 A3+C4+D4:1- | D3:1 A3+C4+F4:1- A2:1 A3+C4+F4:1- | G2:1 Bb3+D4+F4:1- C3:1 Bb3+E4+G4:1- | F3:1 A3+C4+D4:1- C3:1 A3+C4:1-'
VU_K = 'r:4 | r:3 E5:1 | D5:3 r:1 | r:2 F5:1 D5:1'
mus('HC-MUS-054', 'Bản nhạc phòng khiêu vũ 1940 chơi chậm dần theo năm', 'WW2', 'Cùng một câu khiêu vũ mỗi lần chơi lại chậm hơn, vắng thêm một người chơi, tới gần đứng; câu kết trở lại đúng nhịp ban đầu; cần cue từ 60 giây', tags=('chủ đề', 'mất mát', 'kết'),
    bpm=112, meter=4, natural=4, rubato=.02, lean=.03,
    voices={'cla': ('clarinet', 0, -.15, -11), 'ken': ('trumpet', -7, .3, -10), 'piano': ('piano', -5, .1, -12), 'bas': ('pizz', -7, 0, -13), 'day': ('strings', -10, 0, -10)},
    intro=S(2, 'Gm7 C7', .6, piano='G2:1 Bb3+D4+F4:1- G2:1 Bb3+D4+F4:1- | C3:1 Bb3+E4+G4:1- C3:1 Bb3+E4:1-'),
    body=[S(4, 'F6 Dm7 Gm7 F6', .78, cla=VU, ken=VU_K, piano=VU_D, bas='F2:2 C2:2 | D2:2 A2:2 | G2:2 C2:2 | F2:2 C2:2', day='hold'),
          S(5, dyn=.72, cla=slow(VU, 1.25), piano=slow(VU_D, 1.25), bas=slow('F2:2 C2:2 | D2:2 A2:2 | G2:2 C2:2 | F2:2 C2:2', 1.25)),
          S(6, dyn=.64, cla=slow(VU, 1.5), piano=slow(VU_D, 1.5)),
          S(8, dyn=.52, piano=slow(VU, 2), bas=slow('F2:4 | D2:4 | G2:2 C2:2 | F2:4', 2))],
    end=S(4, 'F6 Dm7 Gm7 F6', .8, cla=VU, ken='r:4 | r:3 E5:1 | D5:3 r:1 | C5:4', piano=VU_D, bas='F2:2 C2:2 | D2:2 A2:2 | G2:2 C2:2 | F2:4', day='hold'))

BAI = 'o:1.5 x:.5 r:.5 x:.5 k:1- | o:1.5 x:.5 r:.5 x:.5 k:.5- k:.5-'
CAI_1 = 'D4:.5 F#4:.5 G#4:.5 A4:.5 r:.5 A4:.5 G#4:.5 F#4:.5 | E4:.5 F#4:.5 D4:.5 C4:.5~ D4:2'
CAI_2 = 'A4:.5 C5:.5 B4:.5 A4:.5 r:.5 G#4:.5 A4:1 | F#4:.5 A4:.5 G#4:.5 F#4:.5 E4:1 A3:1'
BON = 'D2:1.5 A2:.5 D3:1 A2:1 | C3:1.5 G2:.5 D3:1 A2:1'
mus('HC-MUS-055', 'Đàn viola và trống lục lạc vùng đông bắc Brazil', 'WW2', 'Đàn mười dây chạy điệu lydia bảy thứ trên nhịp lệch ba ba hai, trống lục lạc giữ chân', tags=('đi đường', 'hài'),
    bpm=100, meter=4, natural=7, rubato=.012, lean=.015,
    voices={'viola': ('caipira', 0, -.1, -14), 'lac': ('lac', -6, .2, -14), 'bas': ('caipira', -6, .25, -15), 'ngam': ('accordion', -4, -.35, -13), 'dai': ('dai', -12, 0, -14)},
    intro=S(2, dyn=.7, lac=BAI, bas='r:4 | r:3 A2:1'),
    body=[S(2, dyn=.74, viola=CAI_1, lac=BAI, bas=BON), S(2, dyn=.76, viola=CAI_2, lac=BAI, bas=BON),
          S(2, dyn=.8, viola='D4+A4:.5 D4+A4:.5 E4+B4:.5 F#4+C5:.5 r:.5 E4+B4:.5 D4+A4:1 | C4+G4:.5 C4+G4:.5 D4+A4:.5 E4+B4:.5 D4+A4:2', lac=BAI, bas=BON, dai='o:1.5- o:1.5- o:1- | o:1.5- o:1.5- o:1-'),
          S(2, dyn=.6, lac='o:1.5 x:.5 r:.5 x:.5 k:1- | o:1.5 x:.5 r:2', viola='r:4 | r:2 A3:.5- C4:.5- D4:1-'),
          S(2, dyn=.82, ngam='D5:1.5 C5:.5~ B4:.5 A4:.5 F#4:1~ | G#4:.5 A4:.5 F#4:.5 E4:.5~ D4:2', viola='D4:.5 A3:.5 F#4:.5 A3:.5 D4:.5 A3:.5 F#4:.5 A3:.5 | C4:.5 G3:.5 E4:.5 G3:.5 D4:.5 A3:.5 F#4:.5 A3:.5', lac=BAI, bas=BON),
          S(2, dyn=.86, ngam='F#5:1 E5:.5~ D5:.5 C5:.5 B4:.5 A4:1 | B4:.5 C5:.5 A4:.5 G#4:.5~ A4:2', viola=CAI_2, lac=BAI, bas=BON, dai='o:1.5- o:1.5- o:1- | o:1.5- o:1.5- o:1-'),
          S(2, dyn=.8, viola=CAI_1, ngam='F#4:4 | E4:2 D4:2~', lac=BAI, bas=BON)],
    end=S(2, dyn=.7, viola='E4:.5 F#4:.5 D4:.5 C4:.5~ D4:.5 A3:.5 C4:1 | D3+A3+D4:4', lac='o:1.5 x:.5 r:.5 x:.5 k:1- | o:1 r:3', bas='C3:1.5 G2:.5 A2:2 | D2:4'))

# ── Thế chiến III giả tưởng ──────────────────────────────────
DAU_1, DAU_2 = 'D4:.5 A4:.5 F#4:1', 'E4:.5 B4:.5 A4:1'
mus('HC-MUS-056', 'Chủ đề hai đầu dây, đàn gỗ và tiếng chuông tàu chậm', 'WW3', 'Hai cây đàn gỗ ở hai đầu, một bên hỏi một bên thưa; khoảng chờ ngắn dần cho tới khi hai bên nói cùng lúc', tags=('chủ đề', 'chờ'),
    bpm=72, meter=4, natural=5, rubato=.02,
    voices={'dau': ('marimba', 0, -.65, -10), 'cuoi': ('marimba', 0, .65, -10), 'chuong': ('khanh', -8, 0, -7), 'nen': ('nen', -11, 0, -10), 'cello': ('cello', -7, 0, -10), 'rung': ('hoi', -14, 0, -10)},
    intro=S(2, dyn=.55, chuong='D5:4- | r:4', rung='D2+A2:4 | D2+A2:4'),
    body=[S(4, dyn=.62, dau=DAU_1 + ' r:2 | r:4 | r:4 | r:4', cuoi='r:4 | r:4 | ' + DAU_2 + ' r:2 | r:4', chuong='r:4 | D5:4- | r:4 | A4:4-', rung='D2+A2:4 | D2+A2:4 | D2+A2:4 | D2+A2:4'),
          S(2, dyn=.68, dau=DAU_1 + ' r:2 | r:4', cuoi='r:4 | ' + DAU_2 + ' r:2', chuong='r:2 D5:2- | r:2 A4:2-', nen='D3+A3:4 | E3+A3:4'),
          S(2, dyn=.72, dau=DAU_1 + ' r:2 | B3:.5 F#4:.5 D4:1 r:2', cuoi='r:2 ' + DAU_2 + ' | r:2 A4:.5 E4:.5 F#4:1', nen='D3+A3:4 | B2+F#3:4', cello='D3:4 | B2:4'),
          S(2, dyn=.78, dau='D4:.5 A4:.5 F#4:.5 A4:.5 D4:.5 A4:.5 E4:1 | B3:.5 F#4:.5 D4:.5 F#4:.5 G3:.5 D4:.5 B3:1', cuoi='r:1 E5:.5 D5:.5 r:1 B4:.5 A4:.5 | r:1 D5:.5 B4:.5 r:1 A4:.5 F#4:.5', cello='D3:4 | B2:2 G2:2', chuong='r:4 | r:3 A4:1-', nen='D3+A3:4 | B2+F#3:2 G2+D3:2'),
          S(2, dyn=.85, dau='D4:.5 A4:.5 F#4:1 E4:.5 B4:.5 A4:1 | G4:.5 D4:.5 B3:1 A3:.5 E4:.5 C#4:1', cuoi='F#5:.5 A4:.5 A5:1 G5:.5 B4:.5 E5:1 | D5:.5 B4:.5 G5:1 E5:.5 C#5:.5 A4:1', cello='D3:2 E3:2 | G2:2 A2:2', nen='D3+A3:2 E3+B3:2 | G2+D3:2 A2+E3:2', chuong='D5:4- | r:4')],
    end=S(4, dyn=.55, dau='D4:.5 A4:.5 F#4:1 r:2 | r:4 | D4:4- | r:4', cuoi='r:2 E5:.5 A4:.5 D5:1 | r:4 | A4:4- | r:4', chuong='r:4 | D5:4- | r:4 | r:4', nen='D3+A3:4 | D3+A3:4 | D3+A3:4 | D3+A3:4'))

VIET = 'o:.5 k:.25- k:.25- x:.5 k:.5- o:.5 o:.25- k:.25- x:1 | o:.5 k:.25- k:.25- x:.5 k:.5- o:1 r:1'
CHI_1, LA_1 = 'E4:.5 G4:.5 A4:.5 E4:.5 B4:1 A4:1 | G4:.5 A4:.5 E4:.5 D4:.5 E4:2', 'r:2 B4:1.5 D5:.5~ | E5:1 D5:.5~ B4:.5~ A4:2v'
CHI_2, LA_2 = 'C5:.5 B4:.5 G4:.5 E4:.5 A4:1 G4:1 | E4:.5 G4:.5 D4:.5 E4:.5 B3:2', 'G5:1.5 E5:.5~ D5:1 E5:1~ | B4:1 D5:1~ E5:2v'
mus('HC-MUS-057', 'Hai chủ đề đan chéo, bút chì gõ và sáo lá', 'WW3', 'Bên này là bút chì gõ bàn với đàn phím nhỏ, bên kia là câu thổi lá; mỗi bên một mình, rồi lần đầu chạm nhau', tags=('chủ đề', 'hài'),
    bpm=92, meter=4, natural=6, rubato=.02,
    voices={'but': ('but', -5, -.3, -15), 'chi': ('kalimba', 0, -.25, -13), 'la': ('la', -3, .35, -10), 'dem': ('guitar', -8, .2, -13), 'bas': ('pizz', -7, 0, -14)},
    intro=S(2, dyn=.65, but=VIET),
    body=[S(2, dyn=.7, but=VIET, chi=CHI_1), S(2, dyn=.68, la=LA_1, dem='E3:1 B3:1- G3:1- B3:1- | C3:1 G3:1- D3:1 A3:1-'),
          S(2, dyn=.72, but=VIET, chi=CHI_2, bas="E2:1' r:1 A2:1' r:1 | C3:1' r:1 B2:1' r:1"), S(2, dyn=.7, la=LA_2, dem='C3:1 G3:1- E3:1- G3:1- | G2:1 D3:1- E3:1 B3:1-'),
          S(2, dyn=.82, but=VIET, chi=CHI_1, la=LA_1, bas="E2:1' r:1 E2:1' r:1 | C3:1' r:1 A2:1' r:1", dem='E3:1 B3:1- G3:1- B3:1- | C3:1 G3:1- A2:1 E3:1-'),
          S(2, dyn=.88, but=VIET, chi=CHI_2, la=LA_2, bas="C3:1' r:1 A2:1' r:1 | G2:1' r:1 E2:1' r:1", dem='C3:1 G3:1- A2:1 E3:1- | G2:1 D3:1- E3:1 B3:1-')],
    end=S(2, dyn=.6, but='o:.5 k:.25- k:.25- x:.5 k:.5- r:2 | r:3 o:1-', chi='E4:.5 G4:.5 A4:.5 B4:.5 r:2 | r:1 E4:1- r:2', la='r:2 D5:1 B4:1~ | E5:3v r:1', dem='A2:2 B2:2 | E3:4'))

KIM = 'k:1- k:1- k:1- k:1- | k:1- k:1- k:1- k:1-'
mus('HC-MUS-058', 'Mười một phút, một nốt giữ và năm nhạc cụ vào dần', 'WW3', 'Một nốt la không bao giờ dứt; cứ mỗi câu một người chơi nữa bước vào quanh nó', tags=('căng', 'chờ'),
    bpm=66, meter=4, natural=7, rubato=.01, lean=.03,
    voices={'giu': ('reed', -2, 0, -8), 'kim': ('mo', -15, .4, -14), 'mot': ('cello', -2, -.35, -10), 'hai': ('clarinet', -3, .3, -10), 'ba': ('harp', -4, -.15, -10), 'bon': ('viola', -4, .15, -10), 'nam': ('sao', -4, .4, -8)},
    intro=S(2, dyn=.5, giu='A3:4 | A3:4', kim=KIM),
    body=[S(2, dyn=.56, giu='A3:4 | A3:4', kim=KIM, mot='A2:2 F2:2~ | G2:4'),
          S(2, dyn=.62, giu='A3:4 | A3:4', kim=KIM, mot='D3:2 F2:2~ | G2:4', hai='r:1 E4:1 F4:1~ D4:1~ | E4:3 r:1'),
          S(2, dyn=.68, giu='A3:4 | A3:4', kim=KIM, mot='D3:2 Bb2:2~ | C3:4', hai='F4:2 E4:2~ | G4:3 r:1', ba='D4:1 A4:1 F4:1 A4:1 | C4:1 G4:1 E4:1 G4:1'),
          S(2, dyn=.75, giu='A3:4 | A3:4', kim=KIM, mot='Bb2:2 F2:2~ | C3:4', hai='D4:2 F4:2~ | E4:3 r:1', ba='Bb3:1 F4:1 D4:1 F4:1 | C4:1 G4:1 E4:1 G4:1', bon='D4:1 F4:1~ A4:2 | G4:4'),
          S(2, dyn=.85, giu='A3:4 | A3:4', kim=KIM, mot='F2:2 C3:2~ | D3:4', hai='A4:2 G4:2~ | F4:3 r:1', ba='F4:1 A4:1 C5:1 A4:1 | D4:1 A4:1 F4:1 A4:1', bon='C5:2 A4:2~ | A4:4', nam='A5:2v C6:1~ A5:1~ | F5:1 E5:1~ D5:2v'),
          S(2, dyn=.92, giu='A3:4 | A3:4', kim=KIM, mot='Bb2:2 C3:2~ | D3:4', hai='D4:2 E4:2~ | F#4:3 r:1', ba='Bb3:1 F4:1 C4:1 G4:1 | D4:1 A4:1 F#4:1 A4:1', bon='F4:2 G4:2~ | A4:4', nam='D5:1 F5:1~ E5:1 G5:1~ | F#5:4v'),
          S(2, dyn=.6, giu='A3:4 | A3:4', kim=KIM, ba='D4:4 | r:4')],
    end=S(2, dyn=.5, giu='A3:4 | A3:4', mot='D3:4 | D3:4', kim='k:1- k:1- k:1- r:1 | r:4'))

RAY = 'o:.5 x:.5- r:1 o:.5- x:.5- r:1 | o:.5 x:.5- r:1 o:.5- x:.5- r:1'
NGU_1, NGU_2 = 'E5:1 G5:1 C6:1 G5:1 | A5:1 F5:1 G5:2', 'D5:1 F5:1 A5:1 F5:1 | G5:1 E5:1 C5:2'
mus('HC-MUS-059', 'Khúc ru theo nhịp ray, hộp nhạc và kèn nhỏ', 'WW3', 'Bánh tàu làm nôi; có một nhịp cầu ray hụt mất; kèn nhỏ thổi khẽ, cuối cùng hộp nhạc hết dây cót', tags=('ru', 'đi đường'),
    bpm=84, meter=4, natural=6, rubato=.012,
    voices={'hop': ('musicbox', 0, .1, -11), 'ray': ('ray', -7, 0, -14), 'ken': ('trumpet', -5, -.25, -7), 'dem': ('guitar', -10, -.1, -13), 'cello': ('cello', -9, .2, -11)},
    intro=S(2, dyn=.6, ray=RAY),
    body=[S(2, dyn=.65, hop=NGU_1, ray=RAY), S(2, 'Dm7 C', .68, hop=NGU_2, ray=RAY, dem='late4'),
          S(2, dyn=.66, hop='E5:1 G5:1 C6:1 r:1 | r:2 G5:2', ray='o:.5 x:.5- r:1 o:.5- r:1.5 | r:4'),
          S(2, 'F C', .72, ken='C5:2 A4:1~ F4:1~ | G4:3 r:1', ray=RAY, dem='late4', cello='F2:4 | C3:4'),
          S(2, 'Dm G', .76, ken='A4:1 D5:1~ C5:1 A4:1~ | B4:3 r:1', hop='r:4 | r:2 D6:1- B5:1-', ray=RAY, dem='late4', cello='D3:4 | G2:4'),
          S(2, 'C F', .78, hop=NGU_1, ken='G4:4- | A4:2- G4:2-~', ray=RAY, dem='late4', cello='C3:4 | F2:2 C3:2')],
    end=S(4, dyn=.55, hop='D5:1 F5:1 A5:1 F5:1.25 | G5:1.5 E5:2 | D5:2.75 C5:5.5', ray='o:.5- x:.5- r:1 o:.5- x:.5- r:1 | o:.5- x:.5- r:3 | r:8'))

CANG_1 = "G4:1' B4:1' D5:1' E5:2 D5:1' | C5:1' A4:1' F#4:1' G4:2 r:1 | G4:1' B4:1' D5:1' G5:2 E5:1' | D5:1' B4:1' G4:1' A4:2 r:1"
CANG_2 = "E5:1' D5:1' C5:1' B4:2 A4:1' | G4:1' A4:1' B4:1' C5:2 r:1 | A4:1' B4:1' C5:1' D5:1' F#4:1' A4:1' | G4:3 r:3"
CANG_D = "G2:1' r:1 B3+D4:1'- D2:1' r:1 B3+D4:1'- | D2:1' r:1 C4+F#4:1'- G2:1' r:1 B3+D4:1'- | G2:1' r:1 B3+D4:1'- C3:1' r:1 C4+E4:1'- | G2:1' r:1 B3+D4:1'- D2:1' r:1 C4+F#4:1'-"
CANG_E = "C3:1' r:1 C4+E4:1'- G2:1' r:1 B3+D4:1'- | E2:1' r:1 B3+E4:1'- A2:1' r:1 C4+E4:1'- | D2:1' r:1 C4+F#4:1'- D2:1' r:1 C4+F#4:1'- | G2:1' r:1 B3+D4:1'- G2:1' r:2"
mus('HC-MUS-060', 'Khúc hài phong cầm cảng Sậy, có bản buồn', 'WW3', 'Điệu sáu phách của cảng, đông và vụng; hai câu sau vẫn giai điệu ấy sang giọng thứ, chậm gấp đôi, còn mỗi phong cầm; cần cue từ 45 giây để nghe bản buồn', tags=('hài', 'chủ đề'),
    bpm=226, meter=6, natural=5, rubato=.015, lean=.02,
    voices={'phong': ('accordion', 0, -.15, -13), 'dem': ('accordion', -8, -.25, -14), 'huyt': ('huyt', -8, .35, -9), 'bas': ('pizz', -8, .1, -15), 'chan': ('chay', -11, 0, -13), 'keo': ('fiddle', -7, .3, -12)},
    intro=S(4, dyn=.68, dem=CANG_D, chan='o:3- x:3- | o:3- x:3- | o:3- x:3- | o:3- x:3-'),
    body=[S(4, dyn=.74, phong=CANG_1, dem=CANG_D, chan='o:3- x:3- | o:3- x:3- | o:3- x:3- | o:3- x:3-'),
          S(4, dyn=.78, phong=CANG_2, dem=CANG_E, chan='o:3- x:3- | o:3- x:3- | o:3- x:3- | o:3- x:1- x:2-', huyt='r:6 | r:3 E5:2 r:1 | r:6 | r:3 B5:1 A5:1 G5:1'),
          S(4, dyn=.86, phong=CANG_1, keo="B3:3 C4:3 | A3:3 B3:3 | B3:3 C4:3 | B3:3 C4:3", huyt=CANG_1, dem=CANG_D, chan='o:3 x:3 | o:3 x:3 | o:3 x:3 | o:3 x:3', bas='G2:3 D2:3 | D2:3 G2:3 | G2:3 C3:3 | G2:3 D2:3'),
          S(8, dyn=.56, phong=slow(CANG_1.replace("'", '').replace('B4', 'Bb4').replace('E5', 'Eb5')), dem='G2+D3:6- C3+G3:4- G2+D3:2- | D3+A3:6- G2+D3:6- | G2+D3:6- C3+G3:6- | G2+D3:6- D3+A3:6-'),
          S(8, dyn=.52, phong=slow(CANG_2.replace("'", '').replace('B4', 'Bb4').replace('E5', 'Eb5')), dem='C3+G3:6- G2+D3:6- | Eb3+G3:6- A2+Eb3:6- | D3+A3:12- | G2+D3:12-', huyt='r:36 | r:6 D5:4 r:2')],
    end=S(2, dyn=.72, phong="D5:1' B4:1' G4:1' A4:1' F#4:1' D4:1' | G4:2' r:4", dem="D2:1' r:1 C4+F#4:1'- D2:1' r:1 C4+F#4:1'- | G2+B3+D4:2' r:4", chan='o:3 x:3 | o:2 r:4'))
