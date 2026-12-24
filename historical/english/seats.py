"""Things to sit on or lean against, shared by the English films. `cao` is the height of the seat; `deep` how far a rock stands out of the snow."""
from ..assets.prp._kit import contact, plank, shade
from ..core.registry import asset

STOOL, STUMP, ROCK = 'HC-PRP-906', 'HC-PRP-907', 'HC-PRP-908'


@asset(STOOL, 'Plain wooden stool', era='ALL', basis='generic four-legged stool', w=130, h=110)
def stool(g, cao=76, w=96, c='#8a6646'):
    contact(g, 0, 0, w * .56, 8, .5)
    for x, k in ((-w * .30, .10), (w * .30, -.10)):                      # far legs, darker
        g.limb([(x, -cao + 8), (x - w * k * .5, -5)], 9, 8, shade(c, -.38))
    g.limb([(-w * .36, -cao * .36), (w * .36, -cao * .36)], 7, 7, shade(c, -.25))
    for x, k in ((-w * .40, .14), (w * .40, -.14)):
        g.limb([(x, -cao + 8), (x - w * k, 0)], 11, 9, shade(c, -.08))
    plank(g, -w / 2, -cao, w, 13, shade(c, .10))
    g.line([(-w / 2 + 6, -cao + 2), (w / 2 - 6, -cao + 2)], 2, '#e0c294', .5)


@asset(STUMP, 'Sawn tree stump', era='ALL', basis='generic stump used as a seat', w=150, h=110)
def stump(g, cao=70, w=104):
    contact(g, 0, 0, w * .62, 10, .55)
    g.poly([(-w * .47, -cao + 6), (w * .47, -cao + 6), (w * .50, -cao * .4), (w * .60, -3), (w * .2, 2), (-w * .15, 0), (-w * .62, -2), (-w * .50, -cao * .4)], '#6b4d35')
    for x in (-.32, -.12, .10, .30):
        g.line([(w * x, -cao + 16), (w * x * 1.12, -8)], 3, '#3f2c1e', .55)
    g.ellipse(0, -cao + 5, w * .48, 11, '#c09a6c')
    for k in (.32, .17):
        g.curve([(-w * k, -cao + 5), (0, -cao + 5 + 11 * k * 1.6), (w * k, -cao + 5)], 1.8, '#8a6641', .7)


@asset(ROCK, 'Snow-capped boulder to lean against', era='ALL', basis='generic mountain rock', w=760, h=330)
def rock(g, w=700, cao=290):
    contact(g, 0, 0, w * .52, 16, .45)
    a, r = w / 2, g.rng('boulder')
    top = [(-a, 6), (-a * 1.02, -cao * .30), (-a * .90, -cao * .62), (-a * .68, -cao * .74), (-a * .50, -cao * .93), (-a * .20, -cao * .97), (0, -cao * .88), (a * .22, -cao * .98), (a * .46, -cao * .92), (a * .62, -cao * .70), (a * .86, -cao * .60), (a * .98, -cao * .28), (a, 6)]
    g.poly(top, '#5a5d72', smooth=True)
    for k in range(26):                                                  # weathered patches
        x, y = r.uniform(-.86, .86) * a, -cao * r.uniform(.08, .62)
        g.ellipse(x, y, r.uniform(26, 74), r.uniform(12, 30), shade('#5a5d72', r.uniform(-.16, .14)), outline=False, rot=r.uniform(-24, 10), shade_k=0, alpha=.45)
    for x, u, v in ((-.62, .66, .05), (-.16, .84, .30), (.30, .86, .10), (.74, .54, .06)):
        g.curve([(a * x, -cao * u), (a * (x - .05), -cao * (u + v) / 2), (a * (x + .03), -cao * v)], 5, '#3c3f52', .6)
    for x, y, u, v in ((-.62, .80, .20, 17), (-.33, .97, .24, 20), (.04, .92, .16, 14), (.33, .985, .22, 20), (.74, .67, .19, 15), (-.92, .60, .10, 11)):      # snow lying on the ledges
        g.ellipse(a * x, -cao * y, a * u, v, '#eef4fb', outline=False)
