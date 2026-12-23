"""Dựng tiếng động từ mã HC-SFX-*.

    render('HC-SFX-001', 48000, seed=0, dur=None) -> float32 (n,) hoặc (n, 2)

Âm nền (loop=True) sinh thẳng ra đủ `dur` giây nên không lặp lại nghe thấy được; quá LONG giây mới nối vòng.
`trim(id)` là số dB đưa mã về mức `level` của nó khi gain = 0 trong cue sheet.
"""
import hashlib
import inspect
import json
import os
from functools import lru_cache
from pathlib import Path

import numpy as np

from historical.core import registry
from . import dsp

SR = dsp.SR
CACHE = Path(os.environ.get('HC_CACHE', registry.ROOT.parent / 'out/hc_cache')) / 'sfx'
LONG = 90.
TOOLS = ('sfx.py', 'foley.py', 'dsp.py', 'babble.py')


@lru_cache(maxsize=None)
def _code(id):
    h = hashlib.sha256(Path(registry.get(id).file).read_bytes())
    for t in TOOLS:
        h.update(Path(__file__).with_name(t).read_bytes())
    return h.hexdigest()[:16]


def render(id, sr=SR, seed=0, dur=None):
    a = registry.get(id)
    loop = bool(a.meta.get('loop'))
    ask = min(dur, LONG) if loop and dur else None
    key = hashlib.sha256(json.dumps([id, sr, seed, ask, _code(id)]).encode()).hexdigest()[:20]
    path = CACHE / f'{id}-{key}.npy'
    if path.exists():
        x = np.load(path)
    else:
        rng = np.random.default_rng([int(id[-3:]), seed])
        x = a.fn(rng, sr, dur=ask) if ask and 'dur' in inspect.signature(a.fn).parameters else a.fn(rng, sr)
        x = np.asarray(x, np.float64)
        x = (x - x.mean(axis=0))
        top = np.max(np.abs(x))
        x = (x * min(1., .89 / top) if top > .89 else x).astype(np.float32)
        CACHE.mkdir(parents=True, exist_ok=True)
        tmp = path.with_name(f'.{os.getpid()}-{path.name}')
        np.save(tmp, x)
        os.replace(tmp, path)
    if loop and dur and len(x) < dur * sr:
        n = int(np.ceil(dur * sr / len(x)))
        x = np.concatenate([x] * n)
    return x[:int(dur * sr)] if loop and dur else x


@lru_cache(maxsize=None)
def trim(id):
    """dB để mã đạt mức `level`: LUFS cả đoạn với âm nền, LUFS lúc to nhất (400 ms) với tiếng rời."""
    a = registry.get(id)
    x = render(id)
    now = dsp.lufs(x) if a.meta.get('loop') else float(np.max(dsp.block_loudness(x)))
    return a.meta.get('level', -36. if a.meta.get('loop') else -27.) - now
