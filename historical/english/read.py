"""Print the spoken text of a film, scene by scene, for proof-reading.   python -m historical.english.read WW2-01"""
import sys

from ..pipeline import film as F


def main(name):
    film = F.load('EN-' + name)
    print(film.title)
    for s in film.scenes:
        d = s if isinstance(s, dict) else s.d
        print(f"[{d['id']} {d.get('title', '')}] " + ' / '.join(f"{ln['who']}: {ln['text']}" for sh in d['shots'] for ln in sh['lines']))


if __name__ == '__main__':
    [main(n) for n in sys.argv[1:]]
