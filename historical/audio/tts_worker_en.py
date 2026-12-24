"""Tiến trình phụ chạy trong venv Kokoro (~/.kokoro/venv): đọc tiếng Anh offline, mỗi dòng stdin một việc JSON.

{"op":"tts","text","voice","speed","lang","out"} -> wav float 24 kHz, âm vị từng chữ {"phones": [[chữ, âm vị]]}
và thời điểm từng âm vị do chính model báo {"timing": [[âm vị, t0, t1]]}.
Kokoro-82M v1.0 (Apache 2.0), giọng tổng hợp có sẵn, không nhân bản giọng ai.
"""
import json
import os
import re
import sys
from pathlib import Path

out = os.fdopen(os.dup(1), 'w', encoding='utf-8')
os.dup2(2, 1)
import soundfile as sf                      # noqa: E402
from kokoro_onnx import Kokoro              # noqa: E402

HOME = Path(os.environ.get('KOKORO_MODELS', Path.home() / '.cache/kokoro'))


def timed():
    """Bản model gốc chỉ trả tiếng. Thời lượng từng âm vị đã có sẵn ở nút /encoder/Clip: nối thêm nó thành đầu ra "duration", trọng số giữ nguyên."""
    dst = HOME / 'kokoro-v1.0-dur.onnx'
    if not dst.exists():
        import onnx
        m = onnx.load(str(HOME / 'kokoro-v1.0.onnx'))
        i = next(i for i, n in enumerate(m.graph.node) if n.name == '/encoder/Clip')
        m.graph.node.insert(i + 1, onnx.helper.make_node('Cast', [m.graph.node[i].output[0]], ['duration'], to=onnx.TensorProto.INT64, name='expose_duration'))
        m.graph.output.append(onnx.helper.make_tensor_value_info('duration', onnx.TensorProto.INT64, None))
        tmp = dst.with_name(f'.{os.getpid()}.onnx')
        onnx.save(m, str(tmp))
        os.replace(tmp, dst)
    return str(dst)


k = Kokoro(timed(), str(HOME / 'voices-v1.0.bin'))
memo = {}


def phones(word, lang):
    if (word, lang) not in memo:
        memo[word, lang] = k.tokenizer.phonemize(word, lang).strip(' .')
    return memo[word, lang]


for line in sys.stdin:
    job = json.loads(line)
    try:
        x, sr, when = k.create_timed(job['text'], voice=job['voice'], speed=job['speed'], lang=job['lang'], sentence_pause=.32, clause_pause=.12)
        sf.write(job['out'], x, sr, subtype='FLOAT')
        res = dict(ok=True, dur=len(x) / sr, timing=[[q.phoneme, round(q.start, 4), round(q.end, 4)] for q in when], phones=[[w, phones(w, job['lang'])] for w in re.findall(r"[A-Za-z0-9][A-Za-z0-9'’]*", job['text'])])
    except Exception as e:                  # báo lại cho bên gọi, tiến trình sống tiếp
        res = dict(ok=False, error=f'{type(e).__name__}: {e}')
    out.write(json.dumps(res, ensure_ascii=False) + '\n')
    out.flush()
