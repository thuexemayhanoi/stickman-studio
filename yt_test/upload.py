"""Connect YouTube channels once each, then upload to them without asking again.

request.json picks one action for channels listed in channels.json:
  connect  for each of "channels" not connected yet: print its Google consent
           link, or, if YT_CODE holds the address that link led to, check the
           channel and keep its permission, encrypted, in keys/. YT_CODE may
           hold several addresses, one per line; YT_CODE_BONGDA is a second
           place for one, for @stickmangoals. Uploads nothing.
  check    confirm that the kept permission still works. Uploads nothing.
  status   read "ids" back: privacy, scheduled time, number of tags. Changes nothing.
  upload   upload "clip" with "title" and "description". Always PRIVATE, unless
           "publishAt" (a future time such as 2026-12-27T22:00:00+07:00) asks
           YouTube to make it public then. Optional: "tags", "language",
           "thumbnail" (JPG in yt_test). "items" holds several videos for one
           run. A title that the channel already has is refused, so running
           the same request twice uploads once.
  thumbnail  set the picture of videos that are already up: "items" of {"id", "thumbnail"}. Changes nothing else.
  inventory  read every video, playlist and the channel page, sealed to the public key in "to".
  seal     like check, and print the public half of the key that opens "package" items.

A long film never lies in this public repository. Its item has "package" instead
of "clip": the address of an encrypted package that the render machine already
published, the file to take out of it, and the key of that one package, sealed so
that only a run holding the client secret can open it.

The encryption key comes from the client secret, which exists only in GitHub
Secrets. The secret, the code and the tokens are never printed.
"""
import base64, hashlib, hmac, json, os, re, shutil, subprocess, sys, tempfile, time, urllib.error, urllib.parse, urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey, X25519PublicKey
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

HERE = Path(__file__).resolve().parent
KEYS = Path(os.environ.get('YT_KEYS_DIR', HERE / 'keys'))
REDIRECT = 'http://127.0.0.1:8765'
SCOPES = ('https://www.googleapis.com/auth/youtube.upload '
          'https://www.googleapis.com/auth/youtube.readonly')
MORE = {'@stickmangoals': ' https://www.googleapis.com/auth/youtube.force-ssl'}  # subtitles and playlists too
AUTH = 'https://accounts.google.com/o/oauth2/v2/auth'
TOKEN = os.environ.get('YT_TOKEN_URL', 'https://oauth2.googleapis.com/token')
API = os.environ.get('YT_API_BASE', 'https://www.googleapis.com')


def say(text):
    print(text, flush=True)
    summary = os.environ.get('GITHUB_STEP_SUMMARY')
    if summary:
        with open(summary, 'a', encoding='utf-8') as f:
            f.write(text + '\n\n')


def stop(text):
    say('❌ ' + text)
    sys.exit(1)


def mask(value):
    print(f'::add-mask::{value}', flush=True)


def client():
    raw = os.environ.get('YT_CLIENT_JSON', '').strip()
    if not raw:
        stop('Chưa có secret YT_CLIENT_JSON (hoặc đặt sai tên).')
    try:
        data = json.loads(raw)
    except ValueError:
        stop('YT_CLIENT_JSON không phải JSON hợp lệ. Mở lại file, chọn tất cả rồi dán lại.')
    app = data.get('installed') if isinstance(data, dict) else None
    if not app or not app.get('client_id') or not app.get('client_secret'):
        stop('JSON không phải loại Desktop app hoặc thiếu client_id, client_secret.')
    return app


def derive(app, label):
    return hmac.new(app['client_secret'].encode(), label.encode(), hashlib.sha256).digest()


def text64(data):
    return base64.urlsafe_b64encode(data).rstrip(b'=').decode()


def verifier(app, channel):
    """PKCE verifier, rebuilt in each run so that nothing has to be stored."""
    return text64(derive(app, 'verifier ' + channel))


def state(app, channel):
    return text64(derive(app, 'state ' + channel))


def consent_link(app, channel):
    challenge = text64(hashlib.sha256(verifier(app, channel).encode()).digest())
    return AUTH + '?' + urllib.parse.urlencode({
        'client_id': app['client_id'], 'redirect_uri': REDIRECT, 'response_type': 'code',
        'scope': SCOPES + MORE.get(channel, ''), 'state': state(app, channel), 'access_type': 'offline',
        'prompt': 'consent select_account', 'code_challenge': challenge, 'code_challenge_method': 'S256'})


def read_code(app, channel, pasted):
    """The code in the pasted 127.0.0.1 address that our link for this channel made."""
    for address in reversed(pasted.split()):
        query = urllib.parse.parse_qs(urllib.parse.urlparse(address).query)
        if not hmac.compare_digest(query.get('state', [''])[0].encode(), state(app, channel).encode()):
            continue
        if 'error' in query:
            stop(f'Google báo từ chối cấp quyền {channel}: ' + query['error'][0][:80])
        return query.get('code', [None])[0]
    return None


def key_file(channel):
    return KEYS / (channel.lstrip('@') + '.enc')


def keep(app, channel, refresh):
    nonce = os.urandom(12)
    sealed = nonce + AESGCM(derive(app, 'keys')).encrypt(nonce, refresh.encode(), channel.encode())
    KEYS.mkdir(parents=True, exist_ok=True)
    key_file(channel).write_text(base64.b64encode(sealed).decode() + '\n')


def kept(app, channel):
    if not key_file(channel).exists():
        stop(f'{channel} chưa được cấp quyền.')
    sealed = base64.b64decode(key_file(channel).read_text())
    try:
        refresh = AESGCM(derive(app, 'keys')).decrypt(sealed[:12], sealed[12:], channel.encode()).decode()
    except InvalidTag:
        stop(f'Không mở được quyền đã lưu của {channel}. Cần cấp quyền lại.')
    mask(refresh)
    return refresh


def call(request, what):
    try:
        with urllib.request.urlopen(request, timeout=300) as r:
            body = r.read()
            return r.headers, json.loads(body) if body else {}
    except urllib.error.HTTPError as e:
        try:
            err = json.loads(e.read())
        except ValueError:
            err = {}
        detail = err.get('error')
        if isinstance(detail, dict):
            reason = (detail.get('errors') or [{}])[0].get('reason', '')
            detail = f"{reason} {detail.get('message', '')}".strip()
        hint = ' (hết hạn hoặc đã bị gỡ quyền, cần cấp quyền lại)' if detail == 'invalid_grant' else ''
        stop(f'{what}: HTTP {e.code} {str(detail)[:300]}{hint}')


def token(app, what, **grant):
    form = {'client_id': app['client_id'], 'client_secret': app['client_secret'], **grant}
    _, got = call(urllib.request.Request(TOKEN, urllib.parse.urlencode(form).encode()), what)
    for name in ('access_token', 'refresh_token'):
        if got.get(name):
            mask(got[name])
    return got


def open_channel(app, channel, name, refresh):
    """Headers for the channel, only after Google says that it is the right one."""
    got = token(app, 'Mở quyền kênh', grant_type='refresh_token', refresh_token=refresh)
    auth = {'Authorization': 'Bearer ' + got['access_token']}
    _, mine = call(urllib.request.Request(API + '/youtube/v3/channels?part=snippet&mine=true', headers=auth), 'Đọc kênh')
    handles = [c['snippet'].get('customUrl', '').lower() for c in mine.get('items', [])]
    if channel not in handles:
        stop(f'Đang chọn {", ".join(handles) or "tài khoản không có kênh"}, không phải {name} ({channel}). Không lưu, không đăng gì. Cấp quyền lại và chọn đúng kênh.')
    return auth


def connect(app, channel, name):
    if key_file(channel).exists():
        open_channel(app, channel, name, kept(app, channel))
        say(f'✅ {name} đã nối từ trước, quyền còn dùng được.')
        return
    code = read_code(app, channel, os.environ.get('YT_CODE', '') + '\n' + os.environ.get('YT_CODE_BONGDA', '') + '\n' + os.environ.get('YOUTUBE_CODE', ''))
    if not code:
        say(f'👉 [CẤP QUYỀN KÊNH {name}]({consent_link(app, channel)})')
        return
    say(f"Mã đang dán có dấu {derive(app, 'mark ' + code).hex()[:6]} (dấu đổi nghĩa là mã mới).")
    got = token(app, 'Đổi mã lấy quyền', grant_type='authorization_code', code=code,
                code_verifier=verifier(app, channel), redirect_uri=REDIRECT)
    if not set((SCOPES + MORE.get(channel, '')).split()) <= set(got.get('scope', '').split()):
        stop('Chưa tích đủ các ô quyền trên màn hình Google. Cấp quyền lại và tích hết.')
    if not got.get('refresh_token'):
        stop('Google không trả quyền lâu dài. Cấp quyền lại.')
    open_channel(app, channel, name, got['refresh_token'])
    keep(app, channel, got['refresh_token'])
    say(f'🎉 Đã nối kênh {name} ({channel}). Chưa đăng gì.')


def inside(name):
    path = (HERE / name).resolve()
    if HERE not in path.parents or not path.is_file():
        stop(f'{name} phải là file nằm trong thư mục yt_test.')
    return path


def read(auth, path, **query):
    url = f'{API}/youtube/v3/{path}?' + urllib.parse.urlencode(query)
    return call(urllib.request.Request(url, headers=auth), 'Đọc ' + path)[1].get('items', [])


def refuse_double(auth, title):
    uploads = read(auth, 'channels', part='contentDetails', mine='true')[0]['contentDetails']['relatedPlaylists']['uploads']
    page = {}
    for _ in range(40):
        url = f'{API}/youtube/v3/playlistItems?' + urllib.parse.urlencode(
            {'part': 'snippet', 'playlistId': uploads, 'maxResults': 50, **page})
        got = call(urllib.request.Request(url, headers=auth), 'Đọc playlistItems')[1]
        for item in got.get('items', []):
            if item['snippet']['title'].strip() == title.strip():
                stop(f"Kênh đã có video cùng tiêu đề ({item['snippet']['resourceId']['videoId']}). Không đăng lại.")
        if not got.get('nextPageToken'):
            return
        page = {'pageToken': got['nextPageToken']}


PACKAGES = tuple(f'https://github.com/thuexemayhanoi/{repo}/releases/download/' for repo in ('video-youtube', 'cotuong-clip'))


def package_key(app):
    return X25519PrivateKey.from_private_bytes(derive(app, 'packages'))


def open_sealed(app, sealed, url):
    raw = base64.b64decode(sealed)
    shared = package_key(app).exchange(X25519PublicKey.from_public_bytes(raw[:32]))
    try:
        return AESGCM(hashlib.sha256(shared + raw[:32]).digest()).decrypt(raw[32:44], raw[44:], url.encode())
    except InvalidTag:
        stop('Khoá của gói phim không khớp. Không đăng gì.')


def fetch(app, package, folder):
    """Download one encrypted package, check it, take the film out and, if asked, lower its audio peak."""
    parts = [inside(p) for p in package.get('parts', ())]  # pieces of one package on the temporary files branch
    if not (parts or package['url'].startswith(PACKAGES)) or not re.fullmatch(r'[A-Za-z0-9_-]+\.mp4', package['file']):
        stop('Gói phim không hợp lệ.')
    secret = open_sealed(app, package['sealed'], 'parts:' + package['file'] if parts else package['url'])
    mask(secret[:32].hex()); mask(secret[32:48].hex())
    packed, seen = folder / 'p.enc', hashlib.sha256()
    with open(packed, 'wb') as f:
        for source in parts or [None]:
            with open(source, 'rb') if source else urllib.request.urlopen(package['url'], timeout=300) as r:
                while part := r.read(1 << 20):
                    seen.update(part); f.write(part)
    if seen.hexdigest() != package['sha256']:
        stop('Gói phim tải về không đúng bản đã duyệt. Không đăng gì.')
    with open(packed, 'rb') as f:
        f.seek(16)  # "Salted__" and the salt; the key and iv were derived from it beforehand
        unlock = subprocess.Popen(['openssl', 'enc', '-d', '-aes-256-cbc', '-K', secret[:32].hex(), '-iv', secret[32:48].hex()],
                                  stdin=f, stdout=subprocess.PIPE)
        done = subprocess.run(['tar', '-xf', '-', '-C', str(folder), './' + package['file']], stdin=unlock.stdout)
        unlock.stdout.close()
        if unlock.wait() or done.returncode:
            stop('Không mở được gói phim. Không đăng gì.')
    packed.unlink()
    film = folder / package['file']
    if package.get('limit'):
        lower = folder / 'lower.mp4'
        subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', str(film), '-map', '0:v', '-map', '0:a', '-c:v', 'copy', '-af',
                        f"aresample=192000,alimiter=limit={float(package['limit'])}:attack=2:release=60:level=disabled,aresample=48000",
                        '-c:a', 'aac', '-b:a', '192k', '-aac_pns', '0', '-aac_tns', '0', '-movflags', '+faststart', str(lower)], check=True)
        film.unlink(); film = lower
    return film


def set_thumbnail(auth, video_id, picture):
    """YouTube takes a Short's own thumbnail only after it has processed the video."""
    for _ in range(int(os.environ.get('YT_WAIT_ROUNDS', 40))):
        found = read(auth, 'videos', part='processingDetails', id=video_id)
        if found and found[0].get('processingDetails', {}).get('processingStatus') == 'succeeded':
            break
        time.sleep(float(os.environ.get('YT_WAIT_SECONDS', 15)))
    try:
        call(urllib.request.Request(f'{API}/upload/youtube/v3/thumbnails/set?uploadType=media&videoId={video_id}', picture,
                                    {**auth, 'Content-Type': 'image/jpeg'}), 'Đặt ảnh bìa')
        say('🖼️ Đã đặt ảnh bìa.')
    except SystemExit:
        say('⚠️ Video đã lên, nhưng ảnh bìa chưa đặt được. Đừng đăng lại; đặt bìa trong YouTube Studio.')


def plan(request):
    """Check everything about one video before anything is sent."""
    clip = request['package'] if request.get('package') else inside(request['clip'])
    picture = inside(request['thumbnail']).read_bytes() if request.get('thumbnail') else None
    status = {'privacyStatus': 'private', 'selfDeclaredMadeForKids': False}
    if request.get('publishAt'):
        when = datetime.fromisoformat(request['publishAt'])
        if when.tzinfo is None or when < datetime.now(timezone.utc) + timedelta(minutes=15):
            stop('publishAt phải có múi giờ và còn cách bây giờ ít nhất 15 phút. Không đăng gì.')
        status['publishAt'] = when.astimezone(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    snippet = {'title': request['title'], 'description': request.get('description', ''),
               'categoryId': request.get('category', '1')}
    if request.get('tags'):
        snippet['tags'] = request['tags']
    if request.get('language'):
        snippet['defaultLanguage'] = snippet['defaultAudioLanguage'] = request['language']
    return clip, picture, snippet, status


def send(app, auth, name, clip, snippet, status):
    refuse_double(auth, snippet['title'])
    if isinstance(clip, dict):
        folder = Path(tempfile.mkdtemp())
        try:
            video = fetch(app, clip, folder).read_bytes()
        finally:
            shutil.rmtree(folder, ignore_errors=True)
    else:
        video = clip.read_bytes()
    meta = json.dumps({'snippet': snippet, 'status': status}).encode()
    head, _ = call(urllib.request.Request(
        API + '/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status', meta,
        {**auth, 'Content-Type': 'application/json; charset=UTF-8',
         'X-Upload-Content-Type': 'video/mp4', 'X-Upload-Content-Length': str(len(video))}), 'Mở phiên đăng')
    _, done = call(urllib.request.Request(head['Location'], video,
                   {**auth, 'Content-Type': 'video/mp4'}, method='PUT'), 'Tải video')
    say(f"🎉 {clip['file'] if isinstance(clip, dict) else clip.name}: đã đăng lên {name}, chế độ {done['status']['privacyStatus']}: https://studio.youtube.com/video/{done['id']}/edit")
    if status.get('publishAt'):
        say(f"⏰ Giờ công khai YouTube ghi nhận: {done['status'].get('publishAt', 'CHƯA CÓ')} (yêu cầu {status['publishAt']})")
    return done['id']


def tell(auth, video_id):
    for v in read(auth, 'videos', part='status,snippet', id=video_id):
        t = v['status']
        say(f"🔎 {video_id}: {t.get('uploadStatus')}, {t.get('privacyStatus')}, công khai lúc {t.get('publishAt', 'không hẹn')}, {len(v['snippet'].get('tags', []))} thẻ.")


def upload(app, channel, name, request):
    plans = [plan(item) for item in request.get('items') or [request]]
    auth = open_channel(app, channel, name, kept(app, channel))
    sent, failed = [], False
    for clip, picture, snippet, status in plans:
        try:
            auth = open_channel(app, channel, name, kept(app, channel))  # an hour-long run needs fresh permission
            sent.append((send(app, auth, name, clip, snippet, status), picture))
        except SystemExit:
            failed = True
    auth = open_channel(app, channel, name, kept(app, channel))
    for video_id, picture in sent:
        if picture:
            set_thumbnail(auth, video_id, picture)
        tell(auth, video_id)
    sys.exit(failed)


def main():
    request = json.loads(Path(os.environ.get('YT_REQUEST', HERE / 'request.json')).read_text(encoding='utf-8'))
    known = json.loads((HERE / 'channels.json').read_text(encoding='utf-8'))
    wanted = [c.lower() for c in request.get('channels') or [request['channel']]]
    for channel in wanted:
        if channel not in known:
            stop(f'{channel} chưa có trong channels.json.')
    app = client()
    if request['action'] == 'connect':
        failed = False
        for channel in wanted:
            try:
                connect(app, channel, known[channel])
            except SystemExit:
                failed = True
        sys.exit(failed)
    if len(wanted) != 1:
        stop('Lệnh này chỉ nhận một kênh mỗi lần.')
    channel, name = wanted[0], known[wanted[0]]
    if request['action'] == 'check':
        open_channel(app, channel, name, kept(app, channel))
        say(f'✅ Quyền của {name} còn dùng được.')
    elif request['action'] == 'seal':
        open_channel(app, channel, name, kept(app, channel))
        say(f'✅ Quyền của {name} còn dùng được.')
        say('🔐 ' + base64.b64encode(package_key(app).public_key().public_bytes_raw()).decode())
    elif request['action'] == 'status':
        auth = open_channel(app, channel, name, kept(app, channel))
        for video_id in request['ids']:
            tell(auth, video_id)
    elif request['action'] == 'thumbnail':
        auth = open_channel(app, channel, name, kept(app, channel))
        for item in request['items']:
            say(f"🎞 {item['id']}")
            set_thumbnail(auth, item['id'], inside(item['thumbnail']).read_bytes())
            tell(auth, item['id'])
    elif request['action'] == 'inventory':
        import inventory
        auth = open_channel(app, channel, name, kept(app, channel))
        found = inventory.run(call, API, auth, request['to'], request.get('ids', ()))
        say(f'📋 {name}: {found[0]} video trong danh sách tải lên, đọc được {found[1]}, {found[2]} danh sách phát. Đã mã hóa.')
    elif request['action'] == 'upload':
        upload(app, channel, name, request)
    else:
        stop('Lệnh không hợp lệ.')


if __name__ == '__main__':
    main()
