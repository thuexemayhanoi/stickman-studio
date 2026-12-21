"""Generate the deterministic catalog. Run from any directory."""
from __future__ import annotations

import json
from pathlib import Path

try:
    from .upgrade import upgrade_catalog
except ImportError:
    from upgrade import upgrade_catalog

OUT = Path(__file__).with_name("catalog.json")
SCHEMA_VERSION = 1
JOINTS = ("root_x", "root_y", "lean", "arm_l", "arm_r", "leg_l", "leg_r")
ASSETS = []


def add(prefix, number, kind, name, tags, params):
    row = {
        "id": f"{prefix}-{number:02}",
        "kind": kind,
        "name": name,
        "tags": tags,
        "source": "Stickman Studio original procedural definition",
        "license": "LicenseRef-StudioOriginal",
        "params": params,
    }
    ASSETS.append(row)
    return row


def make_track(points, scale=1, lateral=1):
    return [
        {"t": round(i / (len(points) - 1), 5),
         **{name: round(value * scale * (lateral if j == 0 else 1), 5)
            for j, (name, value) in enumerate(zip(JOINTS, pose))}}
        for i, pose in enumerate(points)
    ]


# Each sequence is measured in stylized pose offsets, not human body measurements.
REST = (0, 0, 0, 0, 0, 0, 0)
BANK = [
    ("Breathing arc", "idle", 1.40, [REST, (0,-.04,3,-6,7,3,-3), REST]),
    ("Stage sway", "idle", 1.10, [REST, (.08,0,7,4,8,-5,4), (-.08,0,-7,-8,-4,4,-5), REST]),
    ("Soft pulse", "bounce", .85, [REST, (0,.12,-3,8,-9,11,-12), (0,-.04,5,-4,6,-5,5), REST]),
    ("Spring return", "bounce", .70, [REST, (0,.13,0,10,10,13,13), (0,-.15,-4,-11,-8,0,0), (0,.06,2,6,7,7,6), REST]),
    ("Drift", "step", 1.20, [REST, (.12,-.02,-8,14,-11,-22,9), (.24,0,-4,-3,7,-3,16), REST]),
    ("Scissor walk", "step", 1.05, [REST, (.11,-.05,6,-15,15,24,-15), (.21,-.05,-5,15,-15,-15,24), REST]),
    ("Lantern reach", "reach", .90, [REST, (.03,-.05,-8,7,62,0,5), (.05,-.03,-4,4,76,1,7), REST]),
    ("Ribbon sweep", "reach", 1.25, [REST, (-.06,.04,9,26,-39,5,8), (.08,-.08,-14,-32,73,8,-6), REST]),
    ("Abstract leg fan", "kick", .95, [REST, (0,.06,9,17,-9,0,35), (.04,-.03,-10,-15,18,0,65), REST]),
    ("Air arc", "kick", 1.15, [REST, (-.05,.08,13,-19,20,38,0), (.02,-.09,6,32,-11,62,8), REST]),
    ("Low silhouette", "duck", .89, [REST, (.04,.20,14,18,17,19,11), (.09,.11,-7,-8,13,11,7), REST]),
    ("Arch passage", "duck", 1.10, [REST, (-.07,.19,18,21,-10,23,10), (.11,.19,-17,-11,29,10,24), REST]),
    ("Floating beat", "hop", 1.05, [REST, (0,.10,4,-8,8,12,12), (.04,-.21,-4,16,-12,23,-10), (.06,.06,2,4,10,9,7), REST]),
    ("Diagonal float", "hop", 1.15, [REST, (-.10,.06,11,12,-7,11,11), (.16,-.24,-11,-9,23,-5,29), (.23,.08,5,7,4,11,10), REST]),
    ("Stage pivot", "turn", 1.25, [REST, (0,.02,-15,-17,24,-6,8), (0,0,18,25,-18,9,-7), REST]),
    ("Open spiral", "turn", 1.43, [REST, (.03,-.02,18,33,-27,13,-3), (-.05,.04,-22,-26,36,-4,14), (.03,0,6,5,6,0,0), REST]),
    ("Picture-frame stance", "guard", 1.06, [REST, (0,.08,5,33,45,8,7), (0,.08,-4,43,31,9,8), REST]),
    ("Counterweight", "guard", 1.30, [REST, (-.08,.1,-14,-37,34,14,12), (.08,.09,15,34,-38,11,13), REST]),
    ("Ribbon salute", "celebrate", 1.50, [REST, (0,-.04,-5,63,66,0,0), (0,-.11,7,69,52,11,-10), REST]),
    ("Curtain bow", "celebrate", 1.45, [REST, (0,.14,30,24,20,8,8), (0,.07,17,34,-12,5,5), REST]),
]


def motions():
    basic = []
    sport = []
    variations = [
        ("Amber syncopation", .78, 1, .81, "smooth"),
        ("Mirror beat", .93, -1, 1.09, "sine"),
        ("Soft-focus reprise", 1.13, 1, 1.18, "smooth"),
        ("Late echo", .68, -1, 1.33, "cubic"),
    ]
    for i, (label, action, duration, points) in enumerate(BANK):
        for j, (suffix, scale, side, tempo, ease) in enumerate(variations[:2]):
            row = add("BASIC", 2*i+j+1, "basic_motion", f"{label}: {suffix}",
                      [action, "general animation"], dict(action=action, duration=round(duration*tempo, 4),
                                                        ease=ease, tracks=make_track(points,scale,side)))
            basic.append(row)
        for j, (suffix, scale, side, tempo, ease) in enumerate(variations):
            # Deliberately wider arcs and timing differences, not striking instruction.
            accented = list(points)
            p = accented[1]
            accented[1] = tuple(.72*v + (.04 if k==1 else 0) for k,v in enumerate(p))
            row = add("SPORT", 4*i+j+1, "sport_motion", f"{label}: {suffix}",
                      [action, "sports theatre", "fictional non-instructional staging"],
                      dict(action=action, duration=round(duration*(tempo+.18),4), ease=ease,
                           tracks=make_track(accented,scale*1.19,side)))
            sport.append(row)
    for i in range(30):
        first = basic[(i*7)%len(basic)]
        middle = sport[(i*11+6)%len(sport)]
        last = basic[(i*3+19)%len(basic)]
        ids = [first["id"],middle["id"],last["id"]]
        weights = [.25+.02*(i%5), .38+.01*(i%3)]
        weights.append(1-sum(weights))
        elapsed = 0
        tracks = []
        for clip, weight in zip((first,middle,last),weights):
            for key in clip["params"]["tracks"][:-1]:
                tracks.append(dict(key, t=round(elapsed+key["t"]*weight,5)))
            elapsed += weight
        tracks.append({"t":1, **dict(zip(JOINTS,REST))})
        a = ["Echo", "Orbit", "Rally", "Parade", "Kite", "Prism"]
        b = ["Rising", "Crossing", "Quiet", "Reversed", "Afterglow"]
        add("COMBO",i+1,"combo",f"{a[i%6]}: {b[i//6]}",
            ["sequence", "reusable", "synthetic stage choreography"],
            dict(action=middle["params"]["action"],duration=round(sum(x["params"]["duration"] for x in (first,middle,last)),4),
                 ease="smooth",clips=ids,weights=[round(w,4) for w in weights],tracks=tracks))


def visual_assets():
    chars = [
        ("Copper", "#ffb352", "#fff0bc",5,1.00,"round","dot"),
        ("Glacier", "#62deff", "#b8edff",5,1.03,"round","band"),
        ("Jade", "#69e7a0", "#deffd2",6,1.02,"oval","dot"),
        ("Orchid", "#e8a0ff", "#f9ddff",5, .95,"oval","stripe"),
        ("Scarlet", "#ff636f", "#ffc7c9",6,1.05,"round","band"),
        ("Lemon", "#fff17a", "#c2fbff",5, .98,"rounded_square","stripe"),
        ("Lilac", "#aa9cff", "#eee0ff",5,1.07,"oval","dot"),
        ("Snow", "#edf9ff", "#96bfff",6,1.04,"round","stripe"),
        ("Mango", "#ff995b", "#f9de83",5, .93,"oval","band"),
        ("Mint", "#adffd8", "#79d8ff",5,1.10,"rounded_square","dot"),
        ("Petal", "#ffaae1", "#b8cdfb",5, .92,"round","stripe"),
        ("Indigo", "#83a4ff", "#dce6ff",6,1.08,"rounded_square","band"),
    ]
    for i,(name,c,a,w,s,h,m) in enumerate(chars,1):
        add("CHAR",i,"character",name,["rigged","color contrast"],
            dict(color=c,accent=a,stroke=w,scale=s,head=h,marker=m,
                 rig={"units":"head radius","neck":1.1,"torso":2+s*.62,"upper_arm":1.22+s*.25,
                      "forearm":1.08+s*.31,"thigh":1.42+s*.21,"shank":1.39+s*.21}))
    bgs = [
        ("Copper gym","#142031","#23283c","#54475c","#ffb352","grid"),
        ("Mint aircourt","#123441","#17695d","#204c54","#a4ffdd","arches"),
        ("Night ring","#172342","#1c1d34","#2c3659","#b5a3ff","ring"),
        ("Paper stage","#314c67","#737282","#3d4b5f","#fbdb99","lines"),
        ("Violet hall","#251837","#472a56","#433d62","#ff99cc","arches"),
        ("Hall of lamps","#34232d","#805049","#614e59","#f0c894","lamps"),
        ("Harbor boards","#112e46","#24667f","#264559","#79d8ff","lines"),
        ("Circuit park","#182422","#254948","#34534b","#44e78b","grid"),
        ("Indigo arena","#142048","#35497e","#344661","#95b3ff","ring"),
        ("Terracotta deck","#4f2d40","#97534f","#5a4c54","#ffa46e","arches"),
        ("Blue gallery","#162e57","#304c81","#364260","#76f0fa","lamps"),
        ("Aurora dome","#25304a","#596087","#414660","#f4cbff","lines"),
    ]
    for i,(name,t,b,g,a,p) in enumerate(bgs,1):
        add("BG",i,"background",name,["portrait safe area"],dict(top=t,bottom=b,ground=g,accent=a,pattern=p))
    cams = [
        ("Establish","wide",1,0,0,"smooth"), ("Follow left","track",1.06,-.06,0,"smooth"),
        ("Follow right","track",1.08,.06,.02,"smooth"), ("Duo frame","wide",1.02,0,.04,"sine"),
        ("Intimate","close",1.18,0,-.05,"cubic"), ("Close left","close",1.16,-.055,-.02,"smooth"),
        ("Close right","close",1.19,.055,-.02,"sine"), ("Lift","track",1.04,0,-.07,"sine"),
        ("Settle","wide",1.01,0,.055,"cubic"), ("Portrait safety","wide",1.00,0,-.025,"linear"),
    ]
    for i,(name,mode,z,x,y,ease) in enumerate(cams,1):
        add("CAM",i,"camera",name,["portrait safe area"],dict(mode=mode,zoom=z,pan_x=x,pan_y=y,ease=ease))
    modes = [("trail","Contrail"),("spark","Accent"),("ring","Pulse"),("flash","Blink"),("dust","Confetti")]
    palettes = [("#ffe08c","Gold"),("#91fbff","Ice"),("#f9adff","Orchid"),("#aaffbd","Mint"),("#ebeeff","Moon")]
    for i,(mode,label) in enumerate(modes):
        for j,(color,tint) in enumerate(palettes):
            add("VFX",i*5+j+1,"vfx",f"{tint} {label}",[mode,"synthetic"],
                dict(mode=mode,color=color,duration=round(.14+i*.053+j*.019,3),
                     size=round(.12+i*.035+j*.03,3),opacity=round(.4+j*.09,3),particles=3+i*2+j))
    props = [
        ("Floor marker","square",.34,.34),("Bouncing foam cube","square",.47,.46),
        ("Gym marker","cone",.3,.41),("Step platform","rect",.8,.18),("Foam rail","rect",.93,.1),
        ("Practice arch","arch",.75,1.35),("Circle mat","circle",1.55,.24),("Practice ribbon","line",.88,.08),
        ("Starting gate","arch",1.0,1.2),("Soft landing pad","rect",1.06,.22),("Clock token","circle",.4,.4),
        ("Foam hoop","ring",.55,.55),("Distance marker","triangle",.39,.24),("Match lantern","oval",.34,.53),
        ("Spotlight puck","circle",.47,.11),("Practice screen","rect",.56,.85),("Foam balance marker","oval",.44,.19),
        ("Floor chevron","triangle",.56,.15),("Score flag","flag",.50,.71),("Podium","rect",.7,.49),
    ]
    for i,(name,shape,w,h) in enumerate(props,1):
        add("PROP",i,"prop",name,["non-contact", "training decor"],
            dict(shape=shape,width=w,height=h,color=palettes[(i-1)%5][0],static=i not in (2,8,14,19)))


def sounds():
    families = [
        ("tap","triangle",550,205,.08,.17), ("whoosh","noise",160,420,.22,.13),
        ("bell","sine",815,790,.34,.12), ("chime","sine",1140,1050,.29,.11),
        ("pulse","triangle",280,131,.18,.12), ("brush","noise",730,125,.13,.11),
        ("tock","square",330,190,.062,.09), ("step","triangle",183,81,.10,.13),
    ]
    for i,(action,w,f,ef,d,g) in enumerate(families):
        for j,label in enumerate(("Amber","Sea glass","Rose","Midnight","Pearl")):
            add("SFX",i*5+j+1,"sfx",f"{label} {action}", [action,"synthesized","no voice"],
                dict(wave=w,frequency=round(f*(.81+j*.095)),end_frequency=round(ef*(.94+j*.075)),
                     duration=round(d*(.85+j*.086),4),gain=round(g*(.94+j*.021),4),
                     decay=round(1.6+j*.45,3),seed=9479+i*137+j*41))


def main():
    ASSETS.clear()
    visual_assets()
    motions()
    sounds()
    upgrade_catalog(ASSETS)
    assert len(ASSETS) == 269 == len({a["id"] for a in ASSETS})
    OUT.write_text(json.dumps({"schema_version": SCHEMA_VERSION, "assets": ASSETS},
                              ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
