"""Nguyên liệu tiếng người cho các âm đám đông: tự đọc bằng 14 hồ sơ giọng của phim, không dùng bản thu ngoài.

    python -m historical.audio.babble        # đọc lại và ghi historical/assets/sfx/babble/*.ogg

Các mã SFX trộn nhiều luồng chồng nhau, cắt cao tần và lệch nhịp nên không nghe ra lời.
"""
import subprocess
from functools import lru_cache
from pathlib import Path

import numpy as np
import soundfile as sf
from scipy import signal

FOLDER = Path(__file__).resolve().parents[1] / 'assets/sfx/babble'
SR16 = 16000
MURMUR = {
    1: 'Hôm qua cũng đứng ở đây, tới trưa mới tới lượt, về nhà thì trời đã đổ mưa rồi.',
    2: 'Nghe đâu ngoài kia người ta vẫn chờ, chẳng ai nói là chờ đến bao giờ.',
    3: 'Ối chà, chân tê hết cả rồi, nhích lên một chút đi chú, nhích lên cho người ta đứng với.',
    4: 'Đằng trước còn đông không, cho hỏi đằng trước còn đông không ạ.',
    5: 'Nhà tôi bốn miệng ăn, hôm qua được từng này, hôm nay chưa biết thế nào.',
    6: 'Thôi cứ đứng yên đấy, bà đứng đây với cháu, đừng có chạy lung tung.',
    8: 'Từ từ, đừng chen, ai cũng có phần, từ từ rồi đến lượt.',
    9: 'Chị giữ hộ em chỗ này nhé, em ra kia một lát rồi em quay lại ngay.',
    10: 'Ngày trước cũng thế, rồi đâu cũng vào đấy cả, ngồi xuống mà nghỉ đi.',
    12: 'Ừ thì biết vậy, nhưng mà về giờ này thì cũng chẳng làm được gì hơn.',
    13: 'Cứ đếm theo số mà gọi, thiếu ai thì gọi lại, đừng ồn ào quá.',
    14: 'Có ai thấy cái túi vải màu xám ở đâu không, tôi để ngay cạnh cột này mà.',
}
LAUGH = {
    'kid_a': (7, '[cười] Ha ha ha ha! Hi hi hi!'),
    'kid_b': (11, 'Hi hi hi hi! [cười] Ha ha ha!'),
    'kid_c': (7, 'A ha ha ha! Hi hi!'),
    'laugh_a': (3, '[cười] Hà hà hà hà.'),
    'laugh_b': (15, 'Ha ha ha ha ha! [cười]'),
    'laugh_c': (16, '[cười] Hì hì hì hì.'),
    'laugh_d': (20, '[cười] Ha ha ha!'),
    'laugh_e': (17, 'Hi hi hi! [cười] Ha ha.'),
}


def main():
    from . import tts
    jobs = [{'key': f'murmur_{i:02d}', 'speaker': '', 'vox': f'HC-VOX-{i:03d}', 'text': t} for i, t in MURMUR.items()]
    jobs += [{'key': k, 'speaker': '', 'vox': f'HC-VOX-{v:03d}', 'text': t} for k, (v, t) in LAUGH.items()]
    got = tts.synth(jobs, tts.CACHE.parent / 'babble', asr=False)
    FOLDER.mkdir(parents=True, exist_ok=True)
    for k, r in got.items():
        x, sr = sf.read(r['wav'])
        y = signal.resample_poly(x, 1, 3)
        y = (y / np.max(np.abs(y)) * .8).astype(np.float32)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR16), '-ac', '1', '-i', 'pipe:0',
                        '-c:a', 'libopus', '-b:a', '24k', '-map_metadata', '-1', '-fflags', '+bitexact',
                        str(FOLDER / f'{k}.ogg')], input=y.tobytes(), check=True)
        print(k, r['dur'])


@lru_cache(maxsize=2)
def load(prefix='murmur', sr=48000):
    """Các luồng tiếng người, RMS bằng nhau, đã đưa về 48 kHz."""
    out = []
    for p in sorted(FOLDER.glob(f'{prefix}_*.ogg')):
        x, got = sf.read(p)
        x = signal.resample_poly(x, sr, got)
        out.append(x / np.sqrt(np.mean(x ** 2)))
    if not out:
        raise FileNotFoundError(f'thiếu {FOLDER}, chạy: python -m historical.audio.babble')
    return out


if __name__ == '__main__':
    main()
