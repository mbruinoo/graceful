# figures/ladder.png. Left data: src/gracious/ladder/count.cpp (n = 11); right: lift.cpp with k = 2 (counts below).
# usage: cd src/gracious/ladder && ./count 11 2 21 < t11.txt > c11.txt && python3 ../../figs/ladder.py
import math, statistics, os
from PIL import Image, ImageDraw, ImageFont
root = os.path.dirname(os.path.abspath(__file__)) + '/../..'
R = [list(map(int, l.split())) for l in open(root + '/src/gracious/ladder/c11.txt')]
ks = list(range(2, 22))
lift = {3:(0,2),4:(0,8),5:(1,14),6:(20,64),7:(0,142),8:(80,614),9:(9,1800),10:(636,8250),11:(0,28543),
        12:(3166,133694),13:(77,525743),14:(29892,2548712),15:(0,10761566)}
def font(s):
    try: return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', s)
    except OSError: return ImageFont.load_default(s)
W, H = 1800, 760
im = Image.new('RGB', (W, H), 'white'); d = ImageDraw.Draw(im)
f, fb, fs = font(24), font(28), font(20)
BLUE, RED, GREY, INK = (40, 90, 180), (200, 60, 50), (170, 170, 170), (30, 30, 30)
# left panel
x0, x1, y0, y1 = 170, 900, 640, 170
X = lambda k: x0 + (k - 2) / 19 * (x1 - x0)
top = math.log10(max(max(r) for r in R))
Y = lambda v: y0 - math.log10(v) / math.ceil(top) * (y0 - y1)
d.text((x0, 30), 'Ways to label a tree, for each k', font=fb, fill=INK)
d.text((x0, 72), 'k-gracious labellings of each tree of 11 nodes (235 trees)', font=fs, fill=INK)
for e in range(0, math.ceil(top) + 1):
    d.line([(x0, Y(10**e)), (x1, Y(10**e))], fill=(230, 230, 230))
    d.text((x0 - 12, Y(10**e)), f'{10**e:,}', font=fs, fill=INK, anchor='rm')
for k in ks: d.text((X(k), y0 + 20), str(k), font=fs, fill=INK, anchor='mm')
d.text(((x0 + x1) / 2, y0 + 60), 'k', font=f, fill=INK, anchor='mm')
for k, t in ((11, 'k = nodes'), (21, 'k = 2 × edges + 1')):
    d.line([(X(k), y0), (X(k), y1)], fill=GREY, width=2)
    d.text((X(k), y1 - 6), t, font=fs, fill=INK, anchor='mb' if k == 11 else 'rb')
for fn, col, name in ((max, GREY, 'largest'), (statistics.median, BLUE, 'median tree'), (min, RED, 'fewest')):
    pts = [(X(k), Y(fn([r[i] for r in R]))) for i, k in enumerate(ks)]
    d.line(pts, fill=col, width=4)
    for p in pts: d.ellipse([p[0]-5, p[1]-5, p[0]+5, p[1]+5], fill=col)
for i, (col, name) in enumerate(((GREY, 'most'), (BLUE, 'median tree'), (RED, 'fewest'))):
    d.line([(x0 + 20 + 190*i, 112), (x0 + 60 + 190*i, 112)], fill=col, width=5)
    d.text((x0 + 68 + 190*i, 112), name, font=fs, fill=INK, anchor='lm')
# right panel
a0, a1 = 1040, 1770
ns = sorted(lift)
BX = lambda i: a0 + (i + 0.5) / len(ns) * (a1 - a0)
BY = lambda p: y0 - p / 35 * (y0 - y1)
d.text((a0 - 40, 30), 'Mod 2 to mod 4: one rung that has not broken', font=fb, fill=INK)
d.text((a0 - 40, 72), '% of mod-2 labellings with no mod-4 labelling above them (all trees)', font=fs, fill=INK)
for p in range(0, 36, 5):
    d.line([(a0, BY(p)), (a1, BY(p))], fill=(230, 230, 230))
    d.text((a0 - 12, BY(p)), f'{p}%', font=fs, fill=INK, anchor='rm')
for i, n in enumerate(ns):
    bad, tot = lift[n]; p = 100 * bad / tot
    good = n % 4 == 3
    if bad: d.rectangle([BX(i) - 18, BY(p), BX(i) + 18, y0], fill=RED)
    if good: d.ellipse([BX(i)-14, y0-14, BX(i)+14, y0+14], fill=BLUE)
    label = '0' if not bad else (f'{p:.1f}' if p >= 0.1 else f'{p:.2f}')
    d.text((BX(i), BY(p) - (30 if good else 14)), label, font=fs, fill=INK, anchor='mm')
    d.text((BX(i), y0 + 30), str(n), font=fs, fill=BLUE if good else INK, anchor='mm')
d.text(((a0 + a1) / 2, y0 + 70), 'number of nodes (blue: remainder 3 when divided by 4)', font=fs, fill=INK, anchor='mm')
im.save(root + '/figures/ladder.png')
