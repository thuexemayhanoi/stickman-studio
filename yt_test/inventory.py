"""Read-only inventory of one channel: every video, playlist and the channel page, encrypted for whoever asked.

The repository and its artifacts are public, so the result is sealed to the X25519
public key in the request ("to", base64). Nothing on the channel changes.
"""
import base64, gzip, hashlib, json, os, urllib.parse, urllib.request
from pathlib import Path

from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey, X25519PublicKey
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

OUT = Path(__file__).resolve().parent / 'inventory.enc'
VIDEO = 'snippet,status,contentDetails,statistics,localizations,fileDetails,processingDetails'


def seal(data, to):
    mine = X25519PrivateKey.generate()
    public = mine.public_key().public_bytes_raw()
    key = hashlib.sha256(mine.exchange(X25519PublicKey.from_public_bytes(base64.b64decode(to))) + public).digest()
    nonce = os.urandom(12)
    return public + nonce + AESGCM(key).encrypt(nonce, data, b'inventory')


def every(call, api, auth, path, **query):
    rows, page = [], {}
    while True:
        url = f'{api}/youtube/v3/{path}?' + urllib.parse.urlencode({**query, 'maxResults': 50, **page})
        got = call(urllib.request.Request(url, headers=auth), f'Đọc {path}')[1]
        rows += got.get('items', [])
        if not got.get('nextPageToken'):
            return rows
        page = {'pageToken': got['nextPageToken']}


def run(call, api, auth, to, more=()):
    channel = every(call, api, auth, 'channels', part='id,snippet,brandingSettings,contentDetails,statistics,status,topicDetails', mine='true')[0]
    uploads = channel['contentDetails']['relatedPlaylists']['uploads']
    ids = list(dict.fromkeys(i['contentDetails']['videoId'] for i in every(call, api, auth, 'playlistItems', part='contentDetails', playlistId=uploads)))
    ids += [i for i in more if i not in ids]  # the uploads list leaves out some scheduled videos
    videos = []
    for k in range(0, len(ids), 50):
        url = f'{api}/youtube/v3/videos?' + urllib.parse.urlencode({'part': VIDEO, 'id': ','.join(ids[k:k + 50])})
        videos += call(urllib.request.Request(url, headers=auth), 'Đọc videos')[1].get('items', [])
    lists = every(call, api, auth, 'playlists', part='id,snippet,status,contentDetails,localizations', mine='true')
    for one in lists:
        one['items'] = [[i['id'], i['contentDetails']['videoId']] for i in every(call, api, auth, 'playlistItems', part='id,contentDetails', playlistId=one['id'])]
    url = f'{api}/youtube/v3/channelSections?' + urllib.parse.urlencode({'part': 'id,snippet,contentDetails', 'mine': 'true'})
    sections = call(urllib.request.Request(url, headers=auth), 'Đọc channelSections')[1].get('items', [])
    data = json.dumps({'channel': channel, 'videos': videos, 'playlists': lists, 'sections': sections}, ensure_ascii=False).encode()
    OUT.write_bytes(seal(gzip.compress(data), to))
    return len(ids), len(videos), len(lists)
