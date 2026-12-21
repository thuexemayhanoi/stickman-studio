"""Additive Odd Gym asset catalog. The v1 pack remains independently usable."""
from collections import Counter

from PIL import Image, ImageDraw
from assets import odd_gym_250 as v1
from . import art, audio, motion

KINDS = {'character':'CHAR', 'background':'BG', 'prop':'PROP',
         'motion':'MOT', 'vfx':'VFX', 'sfx':'SFX'}


def catalog():
    base = v1.catalog()
    serial = Counter(item['kind'] for item in base)
    result = []

    def add(kind, name, params, aliases=()):
        serial[kind] += 1
        result.append(dict(id=f'OG-{KINDS[kind]}-{serial[kind]:03}', kind=kind,
                           name=name, params=params, aliases=list(aliases),
                           license='LicenseRef-StudioOriginal',
                           source='Odd Gym Matrix v2 original procedural asset pack'))

    for rig, name in (('A', 'Copper'), ('B', 'Slate')):
        for view, expressions in (('front', art.EXPRESSIONS), ('side', ('neutral',)),
                                  ('back', ('neutral',))):
            for expression in expressions:
                add('character', f'{name} / {view} / {expression}',
                    dict(rig=rig, view=view, expression=expression))
    for item in base:
        if item['kind'] == 'background':
            add('background', item['name']+' / parallax',
                {**item['params'], 'layers':dict(zip(art.LAYERS, (.18,.44,.75,1))),
                 'parent_id':item['id']}, (item['name'],))
    for shape in art.DRESSING:
        for variant in (0, 1):
            add('prop', f'{shape} {variant+1}', dict(shape=shape, variant=variant, dressing=True))
    for shape, aliases in art.PLOT_PROPS.items():
        add('prop', shape, dict(shape=shape, variant=0, dressing=False), aliases)
    for name, params, aliases in motion.specs():
        add('motion', name, params, aliases)
    for name, aliases in (('particle-burst', ('bụi','bụi hạt','particle burst')),
                          ('liquid-puddle', ('vũng nước','puddle')),
                          ('rope-spline', ('spline dây','rope spline'))):
        add('vfx', name, dict(effect=name, duration=.60), aliases)
    for name, params, aliases in audio.specs():
        add('sfx', name, params, aliases)
    return result


pose = motion.pose
write_wav = audio.write_wav
character = art.character
layers = art.layers


def render(asset, t=.53, size=256):
    kind = asset['kind']
    if kind == 'character':
        return character(asset, size=size)
    if kind == 'background':
        parts = layers(asset, size)
        im = parts['back'].copy()
        for name in art.LAYERS[1:]:
            im.alpha_composite(parts[name])
        return im.convert('RGB')
    if kind == 'prop':
        return art.prop(asset, size)
    if kind == 'vfx':
        return art.fx(asset, t, size)
    if kind == 'motion':
        copper = {'params': {'rig':'A', 'view':motion.view_at(asset,t),
                  'expression':{'laugh':'laugh','sad':'sad','tired-pant':'tired'}.get(
                      asset['name'],'neutral')}}
        return character(copper, pose(asset,t), size)
    if kind == 'sfx':
        samples = audio.synth(asset, 12000)
        im = Image.new('RGB',(size,size),v1.CREAM)
        d = ImageDraw.Draw(im)
        d.line((10,size/2,size-10,size/2),fill=v1.TAN,width=2)
        # Min/max per column displays short transients even for two-second beds.
        for x in range(10,size-10):
            a,b = ((x+delta-10)*len(samples)//(size-20) for delta in (0,1))
            values=samples[a:b] or [samples[a]]
            peak=max(values)*size/45000
            low=min(values)*size/45000
            d.line((x,size/2-peak,x,size/2-low),fill=v1.INK)
        return im
    raise ValueError(kind)
