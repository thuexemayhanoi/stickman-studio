"""Per-film staging recipes for the 20 Lot A shorts.

The authored beat files (beats/OG-xxx.json) place props and actors but keep
most props static; the action is in the beat summary. A recipe turns that
summary into readable on-screen behaviour: for each prop slot, which
behaviour plays when the slot is a beat's focus prop, by beat purpose.

Behaviour names are implemented in engine/lot_a.py (BEHAVIOURS). Every value
is an editorial interpretation, recorded in LOT_A_CHANGES.md.
"""

# purpose keys used in beats: hook, thử, leo thang, lật, kết
ALL = ('hook', 'thử', 'leo thang', 'lật', 'kết')


def by_stage(**kw):
    """Map stage groups to behaviours; keys: hook, mid (thử/leo thang), turn (lật), end (kết)."""
    out = {}
    for stage, name in kw.items():
        for purpose in {'hook': ('hook',), 'mid': ('thử', 'leo thang'),
                        'turn': ('lật',), 'end': ('kết',), 'all': ALL}[stage]:
            out[purpose] = name
    return out


RECIPES = {
    'OG-001': dict(  # The Shy Dumbbell
        props={'p1': by_stage(hook='hide', mid='roll', turn='hop', end='hop'),
               'p3': by_stage(all='tilt'), 'p4': by_stage(all='slide')},
        hide_target={'p1': 'p2'}, depth={'p1': -30},
        mirror=('p3', ('p1',)), music='OG-SFX-074'),
    'OG-002': dict(  # The Treadmill Has Plans
        props={'p1': by_stage(all='ripple'), 'p2': by_stage(all='ripple'),
               'p3': by_stage(mid='ripple', turn='fold', end='fold')},
        music='OG-SFX-076'),
    'OG-021': dict(  # corner bounce ball
        props={'p1': by_stage(all='bounce'), 'p2': by_stage(all='press'),
               'p3': by_stage(all='wobble')},
        depth={'p3': -40}, music='OG-SFX-075'),
    'OG-022': dict(  # feather balance
        props={'p1': by_stage(all='float'), 'p2': by_stage(all='tip'),
               'p3': by_stage(all='wobble'), 'p4': by_stage(all='hop')},
        cast_shadow=('p1', 'p3'), music='OG-SFX-077'),
    'OG-041': dict(  # bowing broom
        props={'p1': by_stage(hook='bow', mid='sway', turn='sway', end='bow')},
        dust='p1', music='OG-SFX-079'),
    'OG-042': dict(  # hopping hat
        props={'p1': by_stage(all='hop'), 'p3': by_stage(all='sway'),
               'p4': by_stage(all='wobble')},
        music='OG-SFX-074'),
    'OG-061': dict(  # high five
        props={'p1': by_stage(all='wobble'), 'p2': by_stage(all='ripple')},
        approach=('kết', 92), hands_meet='kết', music='OG-SFX-078'),
    'OG-062': dict(  # crooked frame
        props={'p1': by_stage(all='tilt'), 'p2': by_stage(all='wobble')},
        approach=('kết', 120), music='OG-SFX-081'),
    'OG-081': dict(  # shrinking door
        props={'p1': by_stage(all='shrink'), 'p2': by_stage(all='hop'),
               'p4': by_stage(all='hop'), 'p3': by_stage(all='press'),
               'p5': by_stage(all='press')},
        approach=('kết', 110), music='OG-SFX-076'),
    'OG-082': dict(  # swapping planks
        props={k: by_stage(all='hop') for k in ('p1', 'p3', 'p4')},
        snap=True, music='OG-SFX-080'),
    'OG-101': dict(  # spawning buttons
        props={'p1': by_stage(all='press'), 'p4': by_stage(all='press'),
               'p5': by_stage(all='press'), 'p6': by_stage(all='press'),
               'p3': by_stage(all='glow'), 'p2': by_stage(all='wobble')},
        snap=True, music='OG-SFX-080'),
    'OG-102': dict(  # shrinking copier
        props={'p1': by_stage(all='slide'), 'p2': by_stage(all='ripple'),
               'p3': by_stage(all='hop')},
        snap=True, music='OG-SFX-080'),
    'OG-121': dict(  # missing corner tile
        props={'p1': by_stage(all='wobble'), 'p2': by_stage(all='spin'),
               'p3': by_stage(all='hop'), 'p4': by_stage(all='hop')},
        snap=True, music='OG-SFX-077'),
    'OG-122': dict(  # shadow key
        props={'p1': by_stage(all='spin'), 'p3': by_stage(all='glow'),
               'p4': by_stage(mid='wobble', turn='hop', end='hop'),
               'p2': by_stage(all='press')},
        cast_shadow=('p1', 'p4'), snap=True, music='OG-SFX-081'),
    'OG-141': dict(  # answering drum
        props={'p1': by_stage(all='hit')}, music='OG-SFX-075'),
    'OG-142': dict(  # musical chair
        props={'p1': by_stage(all='slide'),
               **{k: by_stage(all='press') for k in ('p2', 'p3', 'p4', 'p5')}},
        music='OG-SFX-078'),
    'OG-161': dict(  # paper hat to boat
        props={'p1': by_stage(all='fold'), 'p2': by_stage(all='hop'),
               'p4': by_stage(all='hop'), 'p5': by_stage(all='float'),
               'p6': by_stage(all='float')},
        music='OG-SFX-079'),
    'OG-162': dict(  # sprout that grows sideways
        props={'p1': by_stage(all='grow'), 'p2': by_stage(all='tilt'),
               'p3': by_stage(all='ripple'), 'p4': by_stage(all='bounce')},
        music='OG-SFX-081'),
    'OG-181': dict(  # leaning flag
        props={'p1': by_stage(all='tip'), 'p4': by_stage(all='tip'),
               'p3': by_stage(all='press'), 'p2': by_stage(all='wobble')},
        music='OG-SFX-074'),
    'OG-182': dict(  # lost wheel
        props={'p1': by_stage(all='wobble'), 'p2': by_stage(all='roll'),
               'p4': by_stage(all='roll'), 'p3': by_stage(all='spin')},
        snap=True, music='OG-SFX-076'),
}
