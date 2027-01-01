"""Delivery files next to the MP4: cover JPG, SEO JSON, technical QA. Usage: python pack.py zg01"""
import sys, os, json, subprocess, hashlib, re
from director import *
sys.path.insert(0, os.path.join(HERE, 'ep'))
def main(mod):
    import importlib; m = importlib.import_module(mod); ep = m.EP; d = os.path.join(WORK, ep.id); f = os.path.join(d, ep.id + '.mp4'); S = skia.Surface(W, H); m.cover(S.getCanvas(), ep); S.makeImageSnapshot().save(os.path.join(d, ep.id + '.jpg'), skia.kJPEG, 92)
    json.dump(dict(episode=ep.id, language='en-US', seconds=round(ep.dur, 1), ai_voice=True, **m.SEO), open(os.path.join(d, ep.id + '.json'), 'w'), indent=2, ensure_ascii=False)
    p = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-of', 'json', f], capture_output=True, text=True).stdout)['streams']; e = subprocess.run(['ffmpeg', '-hide_banner', '-i', f, '-vf', 'blackdetect=d=0.1:pix_th=0.05,freezedetect=n=0.0005:d=0.8', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    q = dict(file=ep.id + '.mp4', sha256=hashlib.sha256(open(f, 'rb').read()).hexdigest(), size=[p[0]['width'], p[0]['height']], fps=p[0]['r_frame_rate'], seconds=float(p[0]['duration']), lufs=float(re.findall(r'I:\s+(-[\d.]+) LUFS', e)[-1]), true_peak=float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', e)[-1]), black=len(re.findall('black_start', e)), freeze=len(re.findall('freeze_start', e)), shots=len(ep.shots), human_review=None); json.dump(q, open(os.path.join(d, ep.id + '-qa.json'), 'w'), indent=1); print(q)
def file_it(mod):
    import shutil; e = mod.upper(); d = os.path.join(HERE, 'delivered', e); os.makedirs(d, exist_ok=True); f = os.path.join(d, e + '.json'); old = json.load(open(f)).get('youtube') if os.path.exists(f) else None
    for x in ('.srt', '.jpg', '.json', '-qa.json'): shutil.copy(os.path.join(WORK, e, e + x), d)
    if old: j = json.load(open(f)); j['youtube'] = old; json.dump(j, open(f, 'w'), indent=2, ensure_ascii=False)
if __name__ == '__main__': [(main(m), file_it(m)) for m in sys.argv[1:]]
