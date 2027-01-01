"""Hand finished films to the channel through the repo's YouTube connection (branch yt-test), then file their SEO.
python publish.py zg02 zg03 ...   uploads PRIVATE with the New York time from seo.calendar(); YouTube makes each public at that minute.
One temporary branch carries the MP4 and JPG, deleted after a successful run where the session may delete branches (it prints the name when it may not). No token is read or printed here."""
import sys, os, json, re, shutil, subprocess, time, tempfile, datetime as dt
import seo
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.normpath(os.path.join(HERE, '..', '..')); WORK = os.environ['FLEX_WORK']; R = 'thuexemayhanoi/stickman-studio'; ID = ['-c', 'user.name=Claude', '-c', 'user.email=noreply@anthropic.com']
def sh(*a, cwd=REPO, ok=False):
    r = subprocess.run(a, cwd=cwd, capture_output=True, text=True)
    if r.returncode and not ok: raise SystemExit(f'{" ".join(a[:4])}: {(r.stderr or r.stdout)[-400:]}')
    return r.stdout.strip()
def busy(): return sum(int(sh('gh', 'api', f'repos/{R}/actions/runs?branch=yt-test&status={s}', '--jq', '.total_count') or 0) for s in ('in_progress', 'queued', 'pending'))
def wait_free():
    for _ in range(80):
        if not busy(): return
        time.sleep(15)
    raise SystemExit('the connection stayed busy for 20 minutes')
def run(req, note, add=()):
    """push one request (with the small files it needs in yt_test/), wait for its run, return the log lines"""
    d = tempfile.mkdtemp(); wait_free(); sh('git', 'fetch', '-q', '--depth=1', 'origin', 'yt-test'); sh('git', 'worktree', 'add', '-q', '--detach', d + '/w', 'FETCH_HEAD')
    try:
        w = d + '/w'; json.dump(req, open(w + '/yt_test/request.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1); [(os.makedirs(os.path.dirname(f'{w}/yt_test/{q}'), exist_ok=True), shutil.copy(p, f'{w}/yt_test/{q}')) for p, q in add]; sh('git', 'add', 'yt_test/request.json', *[f'yt_test/{q}' for _, q in add], cwd=w); sh('git', *ID, 'commit', '-qm', note, cwd=w); sh('git', 'push', '-q', 'origin', 'HEAD:refs/heads/yt-test', cwd=w); head = sh('git', 'rev-parse', 'HEAD', cwd=w)
    finally: sh('git', 'worktree', 'remove', '--force', d + '/w', ok=True)
    for _ in range(360):
        time.sleep(10); q = sh('gh', 'api', f'repos/{R}/actions/runs?head_sha={head}', '--jq', '.workflow_runs[0]|[.id,.status,.conclusion]|@tsv', ok=True).split('\t')
        if len(q) == 3 and q[1] == 'completed': break
    log = sh('gh', 'run', 'view', q[0], '-R', R, '--log', ok=True); return q[2], [z.split('\t')[-1][29:] for z in log.split('\n') if re.search('🎉|⏰|🖼|⚠️|🔎|❌|🛑|✅|Không đăng|tiêu đề|quota|HTTP', z)]
def main(eps):
    N = [int(e[2:]) for e in eps]; items, d = [], tempfile.mkdtemp(); branch = f'zg-{min(N):02d}-{max(N):02d}-{int(time.time()) % 100000}'
    for n in N:
        e = f'ZG{n:02d}'; m = seo.meta(n); q = json.load(open(f'{WORK}/{e}/{e}-qa.json'))
        if q['size'] != [1080, 1920] or q['black'] or abs(q['lufs'] + 14) > .6 or q['true_peak'] > -.9: raise SystemExit(f'{e} did not pass its own check: {q}')
        if os.path.getsize(f'{WORK}/{e}/{e}.mp4') > 99e6: raise SystemExit(e + ' is over 99 MB')
        [shutil.copy(f'{WORK}/{e}/{e}.{x}', d) for x in ('mp4', 'jpg')]
        items.append(dict(clip=e + '.mp4', thumbnail=e + '.jpg', title=m['title'], description=m['description'], tags=m['tags'], language='en', category='1', publishAt=m['publish_at']))
    sh('git', 'init', '-q', cwd=d); sh('git', 'add', '-A', cwd=d); sh('git', *ID, 'commit', '-qm', f'Temporary files {branch}', cwd=d); sh('git', 'push', '-q', sh('git', 'remote', 'get-url', 'origin'), f'HEAD:refs/heads/{branch}', cwd=d); shutil.rmtree(d)
    res, L = run(dict(action='upload', channel='@oddstickgym', files_branch=branch, items=items), f'Oddstick Gym: đăng và hẹn giờ {", ".join(e.upper() for e in eps)} (chủ kênh yêu cầu 01/01/2027)'); print(res); [print(' ', z) for z in L]
    for n in N:
        e = f'ZG{n:02d}'; v = next((re.search(r'video/([\w-]+)/edit', z)[1] for z in L if e + '.mp4' in z and '/edit' in z), None); f = f'{HERE}/delivered/{e}/{e}.json'
        if v: j = json.load(open(f)); j['youtube'] = dict(id=v, url=f'https://youtube.com/shorts/{v}', publish_at=j['publish_at'], uploaded=dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds')); json.dump(j, open(f, 'w'), indent=2, ensure_ascii=False)
        print(e, v or 'NOT UPLOADED')
    if res == 'success' and subprocess.run(['git', 'push', '-q', 'origin', '--delete', f'refs/heads/{branch}'], cwd=REPO, capture_output=True).returncode: print('could not delete the temporary branch', branch)
def vid(e): return json.load(open(f'{HERE}/delivered/{e}/{e}.json'))['youtube']['id']
def cover(eps):
    """python publish.py --cover zg36 : a new picture for a film that is already up; changes nothing else"""
    E = [e.upper() for e in eps]; res, L = run(dict(action='thumbnail', channel='@oddstickgym', items=[dict(id=vid(e), thumbnail=f'zg/{e}.jpg') for e in E]), f'Oddstick Gym: đặt lại ảnh bìa {", ".join(E)}', [(f'{HERE}/delivered/{e}/{e}.jpg', f'zg/{e}.jpg') for e in E]); print(res); print('\n'.join(L))
def status():
    """python publish.py --status : ask YouTube about all films (read only) and compare with data/schedule.json"""
    E = [f'ZG{n:02d}' for n in range(1, 51) if os.path.exists(f'{HERE}/delivered/ZG{n:02d}/ZG{n:02d}.json')]; E = [e for e in E if 'youtube' in json.load(open(f'{HERE}/delivered/{e}/{e}.json'))]; res, L = run(dict(action='status', channel='@oddstickgym', ids=[vid(e) for e in E]), f'Oddstick Gym: xem lại {len(E)} video (chỉ đọc)'); bad = 0
    for e in E:
        z = next((z for z in L if vid(e) in z), ''); want = seo.calendar()[int(e[2:])].astimezone(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'); good = want in z or 'public' in z; bad += not good; print('ok ' if good else 'BAD', e, want, z)
    print(res, len(E), 'films,', bad, 'to look at')
if __name__ == '__main__': a = [a.lower() for a in sys.argv[1:]]; status() if a == ['--status'] else cover(a[1:]) if a[:1] == ['--cover'] else main(a)
