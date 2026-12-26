"""Read-only: list a connected channel's own videos (public, scheduled, private).

Uploads, edits and deletes nothing. The log shows counts only; the list itself is
encrypted for the holder of the private key that matches list_pub.pem.
"""
import base64, json, os, sys, urllib.parse, urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import upload as U
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


_deep = Path(__file__).resolve().parent / 'list_deep.txt'
DEEP = set(_deep.read_text().split()) if _deep.exists() else set()


def get(auth, path, **query):
    url = f'{U.API}/youtube/v3/{path}?' + urllib.parse.urlencode(query)
    return U.call(urllib.request.Request(url, headers=auth), 'Đọc ' + path)[1]


def videos(auth):
    mine = get(auth, 'channels', part='contentDetails', mine='true')['items']
    out = []
    for channel in mine:
        uploads = channel['contentDetails']['relatedPlaylists']['uploads']
        ids, page = [], ''
        while True:
            query = {'part': 'contentDetails', 'playlistId': uploads, 'maxResults': 50}
            if page:
                query['pageToken'] = page
            got = get(auth, 'playlistItems', **query)
            ids += [i['contentDetails']['videoId'] for i in got.get('items', [])]
            page = got.get('nextPageToken')
            if not page:
                break
        # The uploads playlist can repeat and skip items between pages, so ask search too.
        listed, page, pages = len(set(ids)), '', 0
        while pages < 12:
            query = {'part': 'id', 'forMine': 'true', 'type': 'video', 'maxResults': 50, 'order': 'date'}
            if page:
                query['pageToken'] = page
            got = get(auth, 'search', **query)
            ids += [i['id']['videoId'] for i in got.get('items', [])]
            page, pages = got.get('nextPageToken'), pages + 1
            if not page:
                break
        extra = Path(__file__).resolve().parent / 'list_extra.txt'
        if extra.exists():
            ids += extra.read_text().split()
        ids = list(dict.fromkeys(ids))
        for i in range(0, len(ids), 50):
            got = get(auth, 'videos', part='snippet,status,contentDetails', id=','.join(ids[i:i + 50]))
            for v in got.get('items', []):
                s, t = v['snippet'], v['status']
                out.append({'id': v['id'], 'title': s['title'], 'added': s.get('publishedAt'),
                            'privacy': t.get('privacyStatus'), 'publishAt': t.get('publishAt'),
                            'upload': t.get('uploadStatus'), 'kids': t.get('selfDeclaredMadeForKids'),
                            'duration': v['contentDetails'].get('duration'), 'tags': len(s.get('tags', []))})
                if v['id'] in DEEP:
                    out[-1].update(desc=s.get('description'), tagList=s.get('tags', []), cat=s.get('categoryId'),
                                   lang=s.get('defaultLanguage'), audio=s.get('defaultAudioLanguage'),
                                   caption=v['contentDetails'].get('caption'), thumbs=sorted(s.get('thumbnails', {})))
        page = ''
        while DEEP:
            query = {'part': 'snippet,status,contentDetails', 'mine': 'true', 'maxResults': 50}
            if page:
                query['pageToken'] = page
            got = get(auth, 'playlists', **query)
            for pl in got.get('items', []):
                items, token = [], ''
                while True:
                    ask = {'part': 'contentDetails', 'playlistId': pl['id'], 'maxResults': 50}
                    if token:
                        ask['pageToken'] = token
                    part = get(auth, 'playlistItems', **ask)
                    items += [i['contentDetails']['videoId'] for i in part.get('items', [])]
                    token = part.get('nextPageToken')
                    if not token:
                        break
                out.append({'plid': pl['id'], 'title': pl['snippet']['title'], 'desc': pl['snippet'].get('description'),
                            'privacy': pl['status']['privacyStatus'], 'items': items})
            page = got.get('nextPageToken')
            if not page:
                break
        out.append({'playlist': listed, 'asked': len(ids), 'search_pages': pages})
    return out


def seal(text, pem):
    key, nonce = AESGCM.generate_key(256), os.urandom(12)
    wrapped = serialization.load_pem_public_key(pem).encrypt(
        key, padding.OAEP(padding.MGF1(hashes.SHA256()), hashes.SHA256(), None))
    return base64.b64encode(wrapped + nonce + AESGCM(key).encrypt(nonce, text.encode(), None)).decode()


def main(channel):
    known = json.loads((U.HERE / 'channels.json').read_text(encoding='utf-8'))
    app = U.client()
    auth = U.open_channel(app, channel, known[channel], U.kept(app, channel))
    found = videos(auth)
    rows = [v for v in found if 'id' in v]
    print('TONG', len(rows), 'cong-khai', sum(v['privacy'] == 'public' for v in rows),
          'hen-gio', sum(bool(v['publishAt']) for v in rows), flush=True)
    sealed = seal(json.dumps(found, ensure_ascii=False), (U.HERE / 'list_pub.pem').read_bytes())
    for i in range(0, len(sealed), 4000):
        print('SEALED', i // 4000, sealed[i:i + 4000], flush=True)


if __name__ == '__main__':
    main(sys.argv[1])
