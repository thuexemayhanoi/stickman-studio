"""Render every film handed over in out/english/ready until the folder holds a file named STOP and nothing is waiting.

    python -m historical.english.queue [--jobs 3] [--voices 2]

Three lines work side by side: voices (two films at a time), sound mix and technical check (one at a time, they need the memory), pictures (one film at a time).
Finished films keep their stems as .m4a; the large .wav files go.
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


MIX, CHECK = threading.Lock(), threading.Lock()             # one mix (5,6 GB) and one technical check at a time


def finish(name, code, began):
    """Technical check on the finished MP4, then the folder is slimmed down. Runs beside the next film."""
    qa = 0
    if not code:
        with CHECK:
            qa = run(name, 'historical.qa.technical', f'EN-{name}', tag='.qa').wait()
        if not qa:                                          # còn mục hỏng thì giữ stem để sửa rồi kiểm lại
            shrink(name)
    (BASE / 'work' / name).replace(BASE / ('failed' if code else 'done') / name)
    print(f'{name} FAILED' if code else f'{name} done, technical check {"PASS" if qa == 0 else "HAS FINDINGS"}, {(time.time() - began) / 60:.1f} min', flush=True)


def waiting():
    return [p.name for p in sorted((BASE / 'ready').iterdir(), key=lambda p: p.stat().st_mtime) if p.name != 'STOP']


def sound(taken, heard, gate):
    while True:
        with gate:
            name = next((n for n in waiting() if n not in taken), None)
            if name:
                taken.add(name)
        if not name:
            time.sleep(10)
            continue
        while len(heard) > 3:                               # đủ phim chờ dựng hình rồi, nhường máy
            time.sleep(10)
        if run(name, 'historical.english.check', name, '--voice', tag='.voice').wait():
            (BASE / 'ready' / name).replace(BASE / 'failed' / name)
            taken.discard(name)
            print(f'{name} FAILED the check with real voices, see {name}.voice.log', flush=True)
            continue
        with MIX:
            run(name, 'historical.pipeline.build', f'EN-{name}', '--stage', 'audio', tag='.sound').wait()
        heard.append(name)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--jobs', default='3')
    ap.add_argument('--voices', type=int, default=2)
    o = ap.parse_args()
    for d in FOLDERS:
        (BASE / d).mkdir(parents=True, exist_ok=True)
    for p in (BASE / 'work').iterdir():                     # lần chạy trước dừng giữa chừng
        p.replace(BASE / 'ready' / p.name)
    taken, heard, gate = set(), [], threading.Lock()
    for _ in range(o.voices):
        threading.Thread(target=sound, args=(taken, heard, gate), daemon=True).start()
    while True:
        if not heard:
            if (BASE / 'ready/STOP').exists() and not waiting():
                return
            time.sleep(5)
            continue
        name, t = heard.pop(0), time.time()
        code = run(name, 'historical.english.make', name, '--jobs', o.jobs).wait()
        (BASE / 'ready' / name).replace(BASE / 'work' / name)
        taken.discard(name)
        threading.Thread(target=finish, args=(name, code, t)).start()


if __name__ == '__main__':
    main()
