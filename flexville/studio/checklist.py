"""Shopping list for the 50 scripts: everything a narration line names, and the drawing that answers it.
need(ep) -> [(kind, name)]; tests check that every name exists. Kinds: P prop of that episode, X extras.XP, R role, B odd body, C creature, T trick, S set piece."""
import json, os
from core import HERE
NEED = '''
01 R:Cleaner P:0 P:1 P:2 P:3
02 P:0 P:1 P:2 P:3 X:space movie tv X:ceiling fan R:Pianist C:bean_sit
03 P:0 P:1 P:2 P:3 X:elbow billing machine X:gravity boots X:magnet gloves C:pigeon
04 P:0 P:1 P:2 P:3 X:agility hurdle X:stopwatch R:Judge R:Zara C:bean C:bean_run
05 P:0 P:1 P:2 P:3 X:chores only switch X:sparkling dish stack S:lawn mower C:bean
06 P:0 P:1 P:2 P:3 R:Old Zippy R:Old Dad X:walk or tomorrow dial X:seasons window X:time toaster T:timetunnel
07 P:0 P:1 P:2 P:3 X:pull-up bar X:marching drum X:tuba X:fan sign: believe X:fan sign: parking R:Bandleader C:horse
08 P:0 P:1 P:2 P:3 X:dollhouse spa X:tiny robes line X:absolute privacy sign B:ab, sunglasses B:ab, silk robe B:ab, massage C:mini
09 P:0 P:1 P:2 P:3 X:ceiling footprints R:Dance Teacher C:boo
10 P:0 P:1 P:2 P:3 X:orange-striped fridge X:courtyard of doors
11 P:0 P:1 P:2 P:3 X:gym backpack
12 P:0 P:1 P:2 P:3 X:sweat street lamp X:festival tree X:microphone stand X:sleepy cow X:airport runway R:Farmer R:Engineer S:spin bike
13 P:0 P:1 P:2 P:3 T:shadow X:stopwatch S:park bench S:street lamp R:Judge C:boo
14 P:0 P:1 P:2 P:3 B:long neck Zippy X:hole in the ceiling
15 P:0 P:1 P:2 P:3 X:robot closet C:pigeon
16 P:0 P:1 P:2 P:3 X:arm wrestling table X:recipe card R:Judge
17 P:0 P:1 P:2 P:3 C:chick C:chick_buff C:bean
18 P:0 P:1 P:2 P:3 B:Monday runner X:week of flying Sundays X:courtyard of doors
19 P:0 P:1 P:2 P:3 X:sock commercial X:nature documentary
20 P:0 P:1 P:2 P:3 X:biceps-only lift X:sprint chart C:hamster
21 P:0 P:1 P:2 P:3 X:delivery van X:house on a pinky X:crack in the street R:Driver S:orange stall
22 P:0 P:1 P:2 P:3 X:shop window R:Cashier
23 P:0 P:1 P:2 P:3 X:hopping bus X:crosswalk X:microphone stand C:bean_run
24 P:0 P:1 P:2 P:3 X:garage as a backpack X:ceiling fan S:lawn mower
25 P:0 P:1 P:2 P:3 X:muscle group chat
26 P:0 P:1 P:2 P:3 X:flying Bolt Gym X:surprised airplane C:bean
27 P:0 P:1 P:2 P:3 C:lava R:Steel Mask R:Multi Man R:Madame Volt X:mountain on a trolley X:conquest city map
28 P:0 P:1 P:2 P:3 C:boo
29 P:0 P:1 P:2 P:3 X:agility hurdle X:stopwatch R:Judge C:bean
30 P:0 P:1 P:2 P:3 R:Crown Zip
31 P:0 P:1 P:2 P:3 R:Cashier X:grape on a plate
32 P:0 P:1 P:2 P:3 R:Hero Zippy R:Boss Pip X:health bar X:health bar leaving X:yoga mat river S:climbing wall C:bean_sit
33 P:0 P:1 P:2 P:3 B:excuse: blanket B:excuse: alarm B:excuse: asleep B:excuse: umbrella X:tiny traffic jam X:pancake pan
34 P:0 P:1 P:2 P:3 X:runaway treadmill X:city river S:duck pond
35 P:0 P:1 P:2 P:3 T:frosted
36 P:0 P:1 P:2 P:3 B:mile-long arm X:courtyard windows C:cat S:lift doors
37 P:0 P:1 P:2 P:3 T:ice X:hot dog in mid-air X:clock stuck at 12:15 C:boo C:pigeon
38 P:0 P:1 P:2 P:3 R:Stripe Giant R:Duck Giant X:show curtain X:soft measuring tape R:Judge
39 P:0 P:1 P:2 P:3 X:snail race scoreboard C:snail
40 P:0 P:1 P:2 P:3 T:blackhole X:ten years of socks
41 P:0 P:1 P:2 P:3 R:Sculptor X:nosy security camera X:square statue plaque T:clay
42 P:0 P:1 P:2 P:3 B:four in one family X:lap of toast table R:Judge C:bean
43 P:0 P:1 P:2 P:3 X:giant sneaker R:Giant Champion X:hiding fridge S:floor lamp C:boo
44 P:0 P:1 P:2 P:3 X:shrinking machine X:daisy over the ant gym X:lunchbox gym C:ant
45 P:0 P:1 P:2 P:3 C:moon C:planet X:band on a reel X:surprised airplane X:city river S:water tower
46 P:0 P:1 P:2 P:3 X:mail truck X:squirrel on a skateboard R:Judge C:bean C:squirrel
47 P:0 P:1 P:2 P:3 X:undo history screen X:sprint chart T:holo
48 P:0 P:1 P:2 P:3 X:suitcase of shorts X:elbow billing machine X:pancake pan
49 P:0 P:1 P:2 P:3 X:little crane X:Founders Day stage X:sideways fountain X:crack in the street C:bean
50 P:0 P:1 P:2 P:3 X:pocket flashlight X:narrow latch slot T:torch
'''
def table():
    out = {}
    for ln in NEED.strip().split('\n'):
        import re
        n, rest = ln.split(' ', 1); out['ZG' + n] = [(m[1], m[2].strip()) for m in re.finditer(r'([PXRBCTS]):(.*?)(?= [PXRBCTS]:|$)', rest)]
    return out
def missing():
    """names on the list that no drawing answers"""
    import props, extras, special, beasts, sets, cast
    have = dict(X=extras.XP, R=cast.CAST, B=special.BODIES, C=beasts.ALL, T=special.TRICKS, S={n for p in sets.POOL.values() for n, _ in p})
    return [(e, k, n) for e, L in table().items() for k, n in L if not (int(n) < len(props.PR[e]) if k == 'P' else n in have[k])]
if __name__ == '__main__':
    t = table(); print(len(t), 'episodes,', sum(map(len, t.values())), 'needs, missing:', missing() or 'none')
    import extras, special; used = {n for L in t.values() for k, n in L}; print('drawn but unused:', [n for n in [*extras.XP, *special.ROLES, *special.BODIES] if n not in used])
