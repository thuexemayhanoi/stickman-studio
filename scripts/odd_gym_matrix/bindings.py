"""Conservative shot matching. Exact aliases and editorial suggestions retain provenance."""
from collections import defaultdict
import re
import unicodedata

MOTIONS = {
    'đi bộ|đi qua|bước lên|bước tới|đi vòng|rón rén': 'walk-cycle',
    'chạy theo|chạy nhanh': 'run-cycle', 'đuổi theo|rượt': 'chase',
    'nhảy qua|nhảy lên|bật lên': 'jump', 'ngã|tiếp đất|vấp': 'fall-land',
    'ném|tung': 'throw', 'đỡ lấy|bắt lấy|hứng': 'catch',
    'quay lại|quay lưng|xoay người': 'turn-around', 'thở dốc|ngồi thở': 'tired-pant',
    'nhìn quanh|ngoái': 'look-around', 'cười': 'laugh', 'buồn': 'sad',
    'đẩy nặng|đẩy mạnh': 'push-heavy', 'đẩy': 'push', 'kéo': 'pull',
    'nâng|nhấc|bê lên': 'lift', 'đặt|chạm|ấn|đưa|với tay|cầm': 'reach',
    'vỗ tay': 'clap', 'chạm tay|high five': 'high-five', 'vẫy|chào': 'wave',
    'cúi': 'bow', 'ngồi': 'sit', 'chỉ': 'point', 'giật mình': 'surprise',
    'giữ|thăng bằng': 'balance', 'xoay|nghiêng': 'twist', 'thử|đợi|nhìn|quan sát': 'think',
}
EFFECTS = {
    'vòng sóng|ripple|vòng tròn': 'ripple', 'chấm sáng|đốm|glow|ánh sáng|vùng sáng': 'glow',
    'bụi|particle|hạt|confetti': 'particle-burst', 'vũng nước|puddle': 'liquid-puddle',
    'splash|bắn nước|tóe': 'splash', 'nước|droplet|giọt': 'drip', 'sóng|wave': 'wave',
    'dây|spline': 'rope-spline', 'xoáy|spiral|swirl': 'swirl', 'gió|airflow|air flow|vùng không khí': 'air-flow',
    'vệt|đường đi|path|quỹ đạo|trace|cảnh trượt': 'trail', 'dừng|freeze|vùng câm': 'freeze',
    'lóe|spark|tia': 'spark', 'spawn|hiện ra|pop': 'pop', 'bóng người|bóng tay|bóng đổ|shadow': 'shadow',
    'ký hiệu|viền|silhouette': 'focus', 'chớp nhẹ|pulse': 'pulse', 'vệt sạch|wipe': 'wipe',
}
SOUNDS = {
    'lăn kim loại': 'mirror-metal-roll', 'thảm phập': 'mat-soft-fold',
    'bật góc': 'corner-boing', 'chuông cân bằng': 'scale-balance-chime',
    'quét nhịp': 'broom-brush', 'soạt gấp': 'paper-fold', 'click mở': 'box-latch',
    'khớp bánh': 'toy-wheel-snap', 'gõ trống': 'drum-deform-tap', 'lá nhẹ': 'water-leaf-tap',
    'motor|rè': 'motor-hum', 'róc rách|nước chảy': 'running-water',
    'gió': 'wind-draft', 'quạt': 'fan-whirr', 'bánh răng': 'gear-train',
    'vải|khăn|lá|phất': 'fabric-rustle', 'bút|quẹt|giấy|soạt|sột': 'paper-rustle',
    'vút|whoosh|swoosh|vù|xoẹt|gió lướt': 'whoosh', 'trượt|lướt|ma sát|dịch khung': 'slide',
    'lách cách|lục cục|lạo xạo|clink|tạch': 'clack', 'tick': 'tick', 'glug|plop|bì bõm': 'bubble',
    'kẽo kẹt|cót cửa': 'creak', 'thở phào|hít nhẹ|tiếng hít': 'air',
    'mưa nhẹ|mưa nhỏ': 'running-water', 'belt rì': 'treadmill-belt', 'gear hum': 'gear-train',
    'servo|ù|rền nhẹ': 'motor-hum', 'chord ngắn|accent cuối': 'drum-answer',
    'dây kéo|kéo dây|kéo dãn|kéo giãn': 'spring', 'thụp': 'thud-heavy',
    'phạch|rustle|gấp|vuốt': 'paper-rustle', 'hush|tan|dừng': 'settle',
    'phấp phới|rèm mềm': 'fabric-rustle',
    'tách|click|mở': 'click', 'bật|boing|nảy': 'boing',
    'ting|chime|chuông': 'chime', 'ping': 'ping', 'plink': 'plink', 'ding': 'ding',
    'cạch|cộc|cộp|clack|chạm|khớp': 'clack', 'lăn|roll': 'roll',
    'vỗ|clap': 'clap', 'rẹt|zip': 'zip', 'pop|phập': 'pop',
    'giọt|nhỏ nước': 'water-drop', 'tóe|nước|splash': 'water-splash',
    'bọt|bong bóng': 'bubble', 'squeak|rít': 'squeak', 'két|cót két|cọ': 'creak',
    'bụp mềm|thud|bụp|bịch': 'thud-soft', 'kim loại|xu': 'tap-metal',
    'thủy tinh|lọ': 'tap-glass', 'gõ|tap|nhịp': 'tap-wood',
    'bước|đáp|lọt': 'footstep', 'hụt|im|lặng|fade': 'settle',
}
ENGINE = {
    'SQUASH_STRETCH':'squash|deform|đàn hồi|bóp|nén|kéo giãn',
    'ROPE_SPLINE':'dây|tether|spline dây|tháo nút|nơ',
    'LIQUID_MASK':'nước|liquid|chất lỏng|puddle|giọt|dòng',
    'REFLECTION':'phản chiếu|gương|reflection',
    'OCCLUSION_HIDE':'mask|che khuất|ẩn|bóng đổ|bóng của|sau cột|keyhole|occlusion',
    'PROP_RIG':'pivot|quỹ đạo|rotate|rig|path|xoay|cuộn|trượt|scale|lăn|giữ',
    'SPAWN_SNAP':'spawn|snap|duplicate|nhân bản|khớp|gắn|fit',
    'MESH_MORPH':'mesh|morph|gấp|fold|warp|growth|drape|mọc',
}
CAMERAS = ('MEDIUM_WIDE / eye-level prop', 'MEDIUM_3Q / feet + prop', 'CLOSE_REVEAL / pull back')

# These labels describe scene composition or unspecified groups, so a known
# related prop is only a suggestion for the art director.
PROP_SUGGESTIONS = {'đồ nhỏ':'OG-PROP-011','mẫu':'OG-PROP-011','ba đồ':'OG-PROP-056',
                    'đồ trên ghế':'OG-PROP-006','hai đạo cụ':'OG-PROP-056',
                    'hai vật':'OG-PROP-056','đồ làm khán giả':'OG-PROP-011'}


def norm(value):
    value = unicodedata.normalize('NFC',str(value)).casefold()
    return ' '.join(re.findall(r'\w+',value))


def terms(mapping,text):
    haystack=' '+norm(text)+' '
    for pattern,value in mapping.items():
        for label in pattern.split('|'):
            if f' {norm(label)} ' in haystack:
                yield label,value


class CatalogMatcher:
    def __init__(self,assets):
        self.assets={asset['id']:asset for asset in assets}
        self.names={(a['kind'],norm(a['name'])):a['id'] for a in assets}
        self.aliases=defaultdict(dict)
        for a in assets:
            for term in (*a['aliases'],a['name']):
                self.aliases[a['kind']].setdefault(norm(term),[]).append(a['id'])

    def exact(self,kind,label):
        matches=self.aliases[kind].get(norm(label),[])
        # Prefer the specifically drawn tile over the old generic puzzle piece.
        if kind=='prop' and norm(label)=='vuông khuyết' and 'OG-PROP-178' in matches:
            return 'OG-PROP-178'
        # Exact canonical spelling takes precedence over a shared alias.
        name=self.names.get((kind,norm(label)))
        return name or (matches[0] if len(set(matches))==1 else None)

    def props(self,labels):
        ids, visual, notes, missing=[],[],[],[]
        for label in map(str.strip,labels.split(',')):
            id=self.exact('prop',label)
            if id:
                ids.append(id)
                continue
            if self.exact('character',label):
                continue
            candidate=PROP_SUGGESTIONS.get(norm(label))
            if candidate in self.assets:
                ids.append(candidate)
                notes.append(f'{label} → {candidate} (chọn lại biến thể)')
                continue
            fx,_=self.suggest('vfx',label,EFFECTS)
            if fx:
                visual.extend(fx)
                notes.append(f'{label} → VFX (không có sprite prop riêng)')
            else:
                missing.append(label)
        return list(dict.fromkeys(ids)),visual,notes,missing

    def suggest(self,kind,text,rules):
        if not text:
            return [],False
        id=self.exact(kind,text)
        if id:
            return [id],True
        ids = []
        for _, name in terms(rules,text):
            id=self.names.get((kind,norm(name)))
            if id and id not in ids:
                ids.append(id)
        return ids,False

    def shot(self,film,scene):
        _,shot,_,number,_,_,_,_,_,action,_,detail,sound,*_=scene
        _,_,_,_,_,_,_,room,props,intent,*_=film
        p,visual,notes,missing=self.props(props)
        missing=[f'PROP: {label}' for label in missing]
        bg=self.exact('background',room)
        layered=next((a['id'] for a in self.assets.values()
                      if a['kind']=='background' and a['params'].get('parent_id')==bg),None)
        m,m_exact=self.suggest('motion',action,MOTIONS)
        if not m:
            m=[self.names[key] for key in [('motion','idle breathe')] if key in self.names]
            if m:
                notes.append('MOTION: idle-breathe để giữ phản ứng, cần đạo diễn chọn pose')
        action_fx,action_exact=self.suggest('vfx',action,EFFECTS)
        intent_fx,intent_exact=self.suggest('vfx',intent,EFFECTS)
        v=list(dict.fromkeys(action_fx+intent_fx+visual))
        v_exact=action_exact and intent_exact
        # A simple pivot or hand contact is accounted for by animation / engine
        # notes. This exemption is limited to recognizable mechanisms.
        if not v and any(terms({'pivot|rig|mesh|snap|fold|deform|swap|constraint|translate|'
                                'scale|keyhole|mask|occlusion|reflection|footprint':'engine'},intent)):
            v_exact=True
        s,s_exact=self.suggest('sfx',sound,SOUNDS)
        if not s and norm(sound) in {'im','im lặng','khoảng lặng','ngắt âm'}:
            s_exact=True
        for kind,ids,exact,label in [('BG',bg,True,room),('MOTION',m,m_exact,action),
                                      ('VFX',v,v_exact,intent),('SFX',s,s_exact,sound)]:
            if not ids and not exact:
                missing.append(f'{kind}: {label}')
            elif not exact:
                notes.append(f'{kind}: gợi ý theo chữ, kiểm lại với hành động')
        status='MISSING' if missing else ('APPROX' if notes else 'EXACT')
        features=['PARALLAX'] if layered else []
        features+=list(dict.fromkeys(value for _,value in terms(
            {pattern:code for code,pattern in ENGINE.items()},f'{action}; {intent}')))
        if any(id in m for id in ('OG-MOT-026','OG-MOT-027','OG-MOT-038')):
            features.append('FOOT_LOCK')
        return dict(shot=shot,bg=layered or bg,prop=p,motion=m,vfx=v,sfx=s,
                    camera=CAMERAS[number-1],engine=features,status=status,
                    notes=notes,missing=missing)
