"""Titles of 3 to 5 words, descriptions, tags and the publishing calendar for the 50 Shorts (audience: adults, not made for kids)."""
import json, os, re, datetime as dt
from zoneinfo import ZoneInfo
HERE = os.path.dirname(os.path.abspath(__file__))
T_ = '''01|My Reflection Walked Out|My mirror double stole my tiny pink dumbbell and challenged me to a lift-off.|Team Zippy or Team Mirror Zip?|gym mirror, mirror double, evil twin
02|Grandma Benched My Family|Movie night was normal until the sofa left the floor. Gran was under it.|How many people can your grandma lift?|strong grandma, bench press, family comedy
03|Paying Rent Per Push-Up|My elbows crossed the property line. Now the neighbor bills me by the rep.|What would your push-up bill be?|push ups, bad neighbor, rent joke
04|My Dog Trains Me|He has a whistle, a stopwatch and a bag of cheese. I have no days off.|Who really trains who at your house?|dog trainer, corgi, funny dog
05|Mom Paused My Workout|She pointed the TV remote at me mid-curl. My left eyebrow is the only thing that still works.|What would you fast-forward?|pause button, mom jokes, magic remote
06|I Met Old Me|Dad built a treadmill with two settings: walk and tomorrow. Somebody familiar was waiting.|What would you ask your future self?|time travel, future self, treadmill fail
07|She Sold My Pull-Up|I said I would try one pull-up. My sister sold out the arena.|Would you buy a ticket?|first pull up, sister prank, gym fail
08|My Abs Moved Out|Six little bumps, six suitcases, one note: we need space.|Where did your abs go?|six pack abs, abs workout joke, bad neighbor
09|My Gym Buddy's Dead|He never sweats and never hogs a machine. He also cannot hold the bar.|Would you train with a ghost?|ghost comedy, gym buddy, funny ghost
10|Everyone Copied My Squat|One tiny green band linked the whole building to my knees.|What would you make your neighbors do?|squat, leg day, neighbors
11|My Dumbbells Lifted Me|They watched me train for a year. Now they want a turn.|Are you heavy enough for your weights?|dumbbells, living weights, home gym
12|My Sweat Powers Downtown|One drop lit the avenue. Then came opening night and I was dry as a cracker.|What makes you sweat instantly?|sweat, cardio joke, city lights
13|My Shadow Skipped Leg Day|I squat. My shadow reads the paper on a bench.|Did your shadow train today?|leg day, skipped leg day, shadow
14|Every Squat Made Me Taller|One inch per rep sounded great until my head arrived upstairs.|How tall would you go?|squats, get taller, neighbor
15|My Trainer's Battery Died|She has been saying one more since Tuesday.|How many more is one more?|personal trainer, robot, one more rep
16|Never Arm Wrestle Grandma|She brought soup to a strength contest. I brought a speech.|Could you beat your grandma?|arm wrestling, strong grandma, market
17|My Shaker Hatched|It chirped, cracked its knuckles and flexed back at me.|What is living in your shaker?|protein shake, shaker bottle, buff chick
18|He Stole My Rest Day|I woke up on Monday. Twice. My neighbor was snoring in three keys.|Who stole your Sunday?|rest day, monday, sunday
19|Strong Only During Ads|Thirty seconds of incredible strength, brought to you by frozen peas.|Which ad makes you strongest?|commercials, super strength, subscription
20|My Gym's Secret Basement|Something under my treadmill keeps sneezing.|Who is running under yours?|treadmill, hamster, secret basement
21|I Lifted A House|The van was easy. The house was easy. My gym bag will not move.|What is the heaviest thing in your bag?|super strength, gym bag, mom jokes
22|My Reflection Got Hired|He works nine to five now. I only get my reflection after dinner.|What job would your reflection take?|mirror double, day job, market
23|I Made A Bus Jump|City Hall gave me a gold jump rope. It also runs the traffic lights.|What would you make jump?|jump rope, traffic, city bus
24|Dad Packed The Garage|He was tired of forgetting things, so he put a strap on the building. I was inside.|What does your dad overpack?|dad jokes, gym bag, garage gym
25|My Biceps Blocked Me|Forty-six unread messages. The chat is called We Need a Break.|What would your muscles say?|biceps, group chat, arm day
26|Our Gym Flew Away|We all jumped at once. The building liked it.|Would you stay for leg day?|leg day, flying building, rooftop
27|Grandma's Supervillain Gym|The receptionist is a lava monster. Everybody re-racks.|Which villain never re-racks?|supervillain, rerack your weights, lava monster
28|He Hears Every Rep|I blinked. He knocked.|What does your neighbor hear?|loud neighbor, home workout, apartment
29|My Dog Took My Body|I can smell Tuesday. He is running my race.|What would your dog do as you?|body swap, funny dog, agility race
30|The Mirror Showed Tomorrow|Tomorrow's me has a gold medal and one shoe.|Would you look?|future, gym mirror, gold medal
31|Push-Ups Are Money Now|My sandwich costs twelve. I have six.|How rich would you be?|push ups, money, economy joke
32|My Sister, Final Boss|She gave me a health bar. It drops every time I complain.|Could you fold a fitted sheet?|video game, final boss, fitted sheet
33|My Watch Counts Excuses|Three points before I even sat up.|What is your best excuse?|fitness tracker, gym excuses, smartwatch
34|Our Treadmill Ran Away|Twelve thousand miles and the same crack in the wall. It left a note.|Where would your treadmill go?|treadmill, runaway, postcard
35|I Lost To Myself|A huge stranger behind the glass stole my victory pose.|How many points for the eyebrow?|pose off, bodybuilding joke, mirror
36|My Arms Won't Stop|I stretched. My hand rang the doorbell next door.|What would you deliver?|stretching, long arms, delivery
37|I Froze The Whole City|I tapped my rest timer and a hot dog stopped in mid-air.|What would you do first?|time stop, rest timer, pigeon
38|Grandma Won Bodybuilding|She came backstage with a tape measure and a question: how do you feel about stripes?|Stripes or ducks?|bodybuilding, knitting, strong grandma
39|I Lost To A Snail|He has a sweatband, a fan club and a better finish than me.|Who was your money on?|snail race, treadmill race, funny race
40|Dad Vacuumed The Gym|He turned the dial to deep clean. A black hole opened in the toolbox.|Where do lost socks go?|black hole, lost socks, dad jokes
41|Nobody Saw My Gains|My arms are enormous. But only when nobody is looking.|Did you see it?|gains, gym progress, statue
42|Four People, Two Legs|We ordered family running shoes. The store made a tiny mistake.|Who would steer in your family?|family race, relay, shared legs
43|A Foot In My Locker|On the other side, being skinny makes me the champion.|What is the thinnest thing you can hide behind?|parallel universe, gym locker, skinny
44|Too Weak For Ants|They invited me to demonstrate a lift. It was a breadcrumb.|Could you lift the crumb?|ants, shrinking, tiny gym
45|The Moon Trained Me|He has excellent references, mostly from surfers.|Which planet skips leg day?|moon, gravity, space comedy
46|My Dog Beat Everyone|The city games open at nine. He won at eight fifty.|What record does your dog hold?|corgi, dog olympics, squirrel
47|Undo My Workout|Dad installed an undo button. I leaned on it.|What would you undo?|undo button, rewind, time loop
48|My Reflection Moved In|He brought a mirror, a toothbrush and all my shorts.|Would you share the last pancake?|mirror double, roommate, lease
49|Nobody Can Lift This|Two cranes, one pink dumbbell, one little girl with a wrench.|Did you spot the bolt?|strongman, crane, pink dumbbell
50|He's Trapped In There|Three quick taps. A pause. Three more. For once my skinny arms are the plan.|Should they train together?|season finale, mirror double, rescue'''
ROW = {int(q.split('|')[0]): q.split('|')[1:] for q in T_.split('\n')}
NY = ZoneInfo('America/New_York'); START = dt.date(2027, 1, 1)
def calendar():
    """Mon-Thu 19:00; Fri-Sun 10:00 and 19:00, New York time"""
    out, d, n = {}, START, 1
    while n <= 50:
        for h in ((10, 19) if d.weekday() >= 4 else (19,)):
            if n <= 50: out[n] = dt.datetime(d.year, d.month, d.day, h, tzinfo=NY); n += 1
        d += dt.timedelta(1)
    return out
def meta(n):
    t, hook, ask, tags = ROW[n]; full = json.load(open(os.path.join(HERE, 'data/episodes.json')))[f'ZG{n:02d}']['title']; tg = [q.strip() for q in tags.split(',')]
    base = ['gym comedy', 'gym humor', 'funny cartoon', 'what if', 'stickman animation', 'animated comedy', 'sci fi comedy', 'adult animation', 'cartoon for adults', 'shorts', 'zippy', 'flexville', 'oddstick gym']; hs = ['#shorts', '#gymhumor', '#whatif', '#animation', '#comedy']
    d = f"{full}\n\n{hook}\n{ask} Tell us in the comments.\n\n👉 Subscribe for a new weird day at the gym: https://www.youtube.com/@oddstickgym?sub_confirmation=1\n\nOriginal animated comedy for grown-ups who skip leg day. Narration voice made with AI.\n\n{' '.join(hs)}"
    return dict(title=t, full_title=full, description=d, tags=tg + base, hashtags=hs, pinned_comment=f'{ask} 👇', made_for_kids=False, category='1', channel='@oddstickgym', publish_at=calendar()[n].isoformat())
if __name__ == '__main__':
    c = calendar(); bad = [(n, v[0]) for n, v in ROW.items() if not 3 <= len(re.sub(r"[^\w' -]", '', v[0]).split()) <= 5]; print(len(ROW), 'titles, outside 3-5 words:', bad, '| same title twice:', len(ROW) - len({v[0] for v in ROW.values()})); print('first', c[1], '| last', c[50])
    json.dump([dict(episode=f'ZG{n:02d}', title=ROW[n][0], new_york=c[n].strftime('%a %Y-%m-%d %H:%M'), hanoi=c[n].astimezone(ZoneInfo('Asia/Ho_Chi_Minh')).strftime('%a %Y-%m-%d %H:%M')) for n in ROW], open(os.path.join(HERE, 'data/schedule.json'), 'w'), indent=1)
