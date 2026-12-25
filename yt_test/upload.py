"""One-off YouTube upload test: a single PRIVATE clip, standard library only.

Step 1 (no YT_CODE): print the Google consent link.
Step 2 (YT_CODE set): swap the code for a token, check the channel, upload.
Never prints the client secret, the code or a token. Nothing is stored.
"""
import base64, hashlib, hmac, json, os, sys, urllib.error, urllib.parse, urllib.request
from pathlib import Path

CHANNEL = '@oddstickgym'
CLIP = Path(__file__).with_name('clip.mp4')
REDIRECT = 'http://127.0.0.1:8765'
SCOPES = ('https://www.googleapis.com/auth/youtube.upload '
          'https://www.googleapis.com/auth/youtube.readonly')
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


def client():
    raw = os.environ.get('YT_CLIENT_JSON', '').strip()
    if not raw:
        stop('Chưa có secret YT_CLIENT_JSON (hoặc đặt sai tên).')
    try:
        data = json.loads(raw)
    except ValueError:
        stop('YT_CLIENT_JSON không phải JSON hợp lệ. Mở lại file, chọn tất cả rồi dán lại.')
    app = data.get('installed') if isinstance(data, dict) else None
    if not app:
        stop('JSON không phải loại Desktop app.')
    if not app.get('client_id') or not app.get('client_secret'):
        stop('JSON thiếu client_id hoặc client_secret.')
    return app


def derive(app, label):
    """PKCE verifier and state, rebuilt in each run without storing anything."""
    mac = hmac.new(app['client_secret'].encode(), label.encode(), hashlib.sha256).digest()
    return base64.urlsafe_b64encode(mac).rstrip(b'=').decode()


def consent_link(app):
    verifier = derive(app, 'yt-test-verifier')
    challenge = base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).rstrip(b'=').decode()
    return AUTH + '?' + urllib.parse.urlencode({
        'client_id': app['client_id'], 'redirect_uri': REDIRECT, 'response_type': 'code',
        'scope': SCOPES, 'state': derive(app, 'yt-test-state'), 'prompt': 'consent select_account',
        'code_challenge': challenge, 'code_challenge_method': 'S256'})


def read_code(app, pasted):
    """Accept the whole 127.0.0.1 address, and only one made by our own link."""
    query = urllib.parse.parse_qs(urllib.parse.urlparse(pasted.strip()).query)
    if 'error' in query:
        stop('Google báo từ chối cấp quyền: ' + query['error'][0][:80])
    if not query.get('code'):
        stop('YT_CODE phải là cả địa chỉ bắt đầu bằng http://127.0.0.1:8765/')
    if not hmac.compare_digest(query.get('state', [''])[0], derive(app, 'yt-test-state')):
        stop('Địa chỉ này không khớp link cấp quyền của lần thử này.')
    return query['code'][0]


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
        hint = ' (mã đã dùng hoặc hết hạn, bấm link cấp quyền lại)' if detail == 'invalid_grant' else ''
        stop(f'{what}: HTTP {e.code} {str(detail)[:300]}{hint}')


def main():
    app = client()
    say('✅ YT_CLIENT_JSON đúng định dạng Desktop app.')
    pasted = os.environ.get('YT_CODE', '').strip()
    if not pasted:
        say(f'👉 [BẤM VÀO ĐÂY ĐỂ CẤP QUYỀN KÊNH]({consent_link(app)})')
        return
    form = urllib.parse.urlencode({
        'client_id': app['client_id'], 'client_secret': app['client_secret'],
        'code': read_code(app, pasted), 'code_verifier': derive(app, 'yt-test-verifier'),
        'grant_type': 'authorization_code', 'redirect_uri': REDIRECT}).encode()
    _, token = call(urllib.request.Request(TOKEN, form), 'Đổi mã lấy quyền')
    access = token['access_token']
    print(f'::add-mask::{access}', flush=True)
    if token.get('refresh_token'):
        print(f"::add-mask::{token['refresh_token']}", flush=True)
    if not set(SCOPES.split()) <= set(token.get('scope', '').split()):
        stop('Chưa tích đủ các ô quyền trên màn hình Google. Bấm link cấp quyền lại và tích hết.')
    auth = {'Authorization': 'Bearer ' + access}

    _, mine = call(urllib.request.Request(API + '/youtube/v3/channels?part=snippet&mine=true', headers=auth), 'Đọc kênh')
    handles = [c['snippet'].get('customUrl', '').lower() for c in mine.get('items', [])]
    if CHANNEL not in handles:
        stop(f'Đang chọn kênh {handles or "không có kênh"}, không phải {CHANNEL}. Chưa đăng gì. Cấp quyền lại, chọn đúng Oddstick Gym.')
    say(f'✅ Đúng kênh {CHANNEL}.')

    video = CLIP.read_bytes()
    meta = json.dumps({
        'snippet': {'title': 'API upload test', 'description': 'Private upload test.', 'categoryId': '23'},
        'status': {'privacyStatus': 'private', 'selfDeclaredMadeForKids': False}}).encode()
    head, _ = call(urllib.request.Request(
        API + '/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status', meta,
        {**auth, 'Content-Type': 'application/json; charset=UTF-8',
         'X-Upload-Content-Type': 'video/mp4', 'X-Upload-Content-Length': str(len(video))}), 'Mở phiên đăng')
    _, done = call(urllib.request.Request(head['Location'], video,
                   {**auth, 'Content-Type': 'video/mp4'}, method='PUT'), 'Tải video')
    say(f"🎉 Đã đăng, chế độ {done['status']['privacyStatus']}: https://studio.youtube.com/video/{done['id']}/edit")


if __name__ == '__main__':
    main()
