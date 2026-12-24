"""1917 -> nineteen seventeen, 49000 -> forty-nine thousand: Kokoro reads words better than digits."""
import re

ONES = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
TENS = 'x x twenty thirty forty fifty sixty seventy eighty ninety'.split()


def words(n):
    if n < 20:
        return ONES[n]
    if n < 100:
        return TENS[n // 10] + ('-' + ONES[n % 10] if n % 10 else '')
    if n < 1000:
        return ONES[n // 100] + ' hundred' + (' and ' + words(n % 100) if n % 100 else '')
    for size, name in ((10 ** 6, 'million'), (1000, 'thousand')):
        if n >= size:
            return words(n // size) + ' ' + name + ((' ' if n % size >= 100 else ' and ') + words(n % size) if n % size else '')


def year(n):
    hi, lo = divmod(n, 100)
    return words(n) if n % 1000 < 10 else words(hi) + (' hundred' if not lo else ' oh ' + ONES[lo] if lo < 10 else ' ' + words(lo))


ORD = {'one': 'first', 'two': 'second', 'three': 'third', 'five': 'fifth', 'eight': 'eighth', 'nine': 'ninth', 'twelve': 'twelfth'}


def ordinal(n):
    head, sep, tail = re.fullmatch(r'(.*?)([- ]?)([a-z]+)', words(n)).groups()
    return head + sep + (ORD.get(tail) or (tail[:-1] + 'ieth' if tail.endswith('y') else tail + 'th'))


def spell(text):
    text = re.sub(r'\b\d{1,3}(?:,\d{3})+\b', lambda m: words(int(m[0].replace(',', ''))), text)
    text = re.sub(r'\b(\d+)(?:st|nd|rd|th)\b', lambda m: ordinal(int(m[1])), text)
    return re.sub(r'\d+', lambda m: year(int(m[0])) if len(m[0]) == 4 and 1000 <= int(m[0]) < 2100 else words(int(m[0])), text)
