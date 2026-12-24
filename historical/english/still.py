"""Find shots where nothing moves for 2.5 s or longer, before rendering. The technical check on the MP4 rejects those.

    python -m historical.english.still WW1-01 [...]
"""
import sys

import numpy as np
import skia

from ..core.stage import Renderer
from ..pipeline import film as F
from ..pipeline.build import OUT
from ..pipeline.rehearse import voices
from .alive import PUSHED

LIMIT = .0004                                               # như freezedetect trong qa.technical


def look(name):
    film = F.load('EN-' + name)
    tl, bad = F.Timeline(film, voices(film, OUT / film.id)[0]), []
    for c in tl.comps:
        r = Renderer(c, (480, 270))
        for n, s in enumerate(c.shots):
            if s['t1'] - s['t0'] < 2.45 or not (r.still(s) or n in PUSHED.get(name, {}).get(c.d['id'], ())):
                continue
            a, *rest = (r.frame(t).toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3].astype(np.int16) for t in (s['t0'] + .5, s['t0'] + 1.3, s['t1'] - .25))
            if max(np.abs(a - b).mean() for b in rest) / 255 < LIMIT:
                bad.append(f"{c.d['id']} shot {n} ({s['t1'] - s['t0']:.1f} s)")
    return bad


if __name__ == '__main__':
    for name in sys.argv[1:]:
        print(name, look(name) or 'ok', flush=True)
