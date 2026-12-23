"""Render every film handed over in out/english/ready, one after the other, until the folder holds a file named STOP and nothing is waiting.

    python -m historical.english.queue [--jobs 3]

While one film renders, the voices and the sound mix of the next one are made. Finished films keep their stems as .m4a; the large .wav files go.
"""
import argparse
import subprocess
import sys
import threading
import time

from ..core.registry import ROOT

BASE, WORK = ROOT.parent / 'out/english', ROOT.parent / 'out/historical'
FOLDERS = ('ready', 'work', 'done', 'failed')


def run(name, *args, tag=''):
    return subprocess.Popen([sys.executable, '-m', *args], stdout=open(BASE / f'{name}{tag}.log', 'w'), stderr=subprocess.STDOUT)


def shrink(name):
    for f in (WORK / f'EN-{name}/stems').glob('*.wav'):
        if subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(f), '-c:a', 'aac', '-b:a', '192k', str(f.with_suffix('.m4a'))]).returncode == 0:
            f.unlink()


def finish(name, code, began):
    """Technical check on the finished MP4, then the folder is slimmed down. Runs beside the next film."""
    if not code:
        qa = run(name, 'historical.qa.technical', f'EN-{name}', tag='.qa').wait()
        shrink(name)
    (BASE / 'work' / name).replace(BASE / ('failed' if code else 'done') / name)
    print(f'{name} FAILED' if code else f'{name} done, technical check {"PASS" if qa == 0 else "HAS FINDINGS"}, {(time.time() - began) / 60:.1f} min', flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--jobs', default='3')
    o = ap.parse_args()
    for d in FOLDERS:
        (BASE / d).mkdir(parents=True, exist_ok=True)
    ahead = {}                                              # film -> process making its sound

    def waiting():
        return [p.name for p in sorted((BASE / 'ready').iterdir(), key=lambda p: p.stat().st_mtime) if p.name != 'STOP']
    while True:
        wait = waiting()
        if not wait:
            if (BASE / 'ready/STOP').exists():
                return
            time.sleep(15)
            continue
        name, t = wait[0], time.time()
        if name in ahead:
            ahead.pop(name).wait()
        film = run(name, 'historical.english.make', name, '--jobs', o.jobs)
        while film.poll() is None:
            if all(p.poll() is not None for p in ahead.values()):
                for q in waiting()[1:3]:
                    if q not in ahead:
                        ahead[q] = run(q, 'historical.pipeline.build', f'EN-{q}', '--stage', 'audio', tag='.sound')
                        break
            time.sleep(5)
        (BASE / 'ready' / name).replace(BASE / 'work' / name)
        threading.Thread(target=finish, args=(name, film.returncode, t)).start()


if __name__ == '__main__':
    main()
