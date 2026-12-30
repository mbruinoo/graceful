# figures/each_once.png: the double star on 6 nodes, numbered by all but one of 0..6, lengths mod 7.
# The program finds the labellings itself and checks them. usage: python3 src/figs/each_once.py
import itertools, os
from PIL import Image, ImageDraw, ImageFont
N = 7
root = os.path.dirname(os.path.abspath(__file__)) + '/../..'
# node 0 = p (lower), 1 = q (upper), 2,3 = leaves at p (upper), 4,5 = leaves at q (lower)
edges = [(0, 1), (0, 2), (0, 3), (4, 1), (5, 1)]          # written (lower, upper)
pos = {0: (250, 120), 1: (520, 120), 2: (110, 50), 3: (110, 190), 4: (660, 50), 5: (660, 190)}
found = {}; spare = set()
for rest in itertools.permutations(range(1, N), 5):
    f = (0,) + rest
    d = [(f[u] - f[l]) % N for l, u in edges]
    if 0 in d or len(set(d)) < 5: continue
    a = (set(range(N)) - set(f)).pop(); l = (set(range(1, N)) - set(d)).pop(); t = f[1]
    assert l in (a, (t - a) % N) and l != (-a) % N
    kind = 'a' if l == a else 'other'
    if f[2] < f[3] and f[4] < f[5]: found.setdefault(kind, (f, d, a, l, t))
font = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', s)
INK, BLUE, RED, GREY = (30, 30, 30), (40, 90, 180), (200, 60, 50), (150, 150, 150)
W, H = 1560, 760
im = Image.new('RGB', (W, H), 'white'); D = ImageDraw.Draw(im)
D.text((30, 24), 'A double star numbered with all of 0..6 but one number, a. Lengths are upper minus lower, mod 7.', font=font(28), fill=INK)
def node(x, y, text, up, r=26):
    D.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255) if up else BLUE, outline=BLUE, width=4)
    D.text((x, y), str(text), font=font(26), fill=BLUE if up else 'white', anchor='mm')
for row, kind in enumerate(('a', 'other')):
    f, d, a, l, t = found[kind]; oy = 120 + 310 * row
    head = (f'spare length {l} = a = {a}: a new leaf numbered {a} fits at p' if kind == 'a'
            else f'spare length {l} = t − a = {t} − {a} (mod 7): no leaf at p with {a}')
    D.text((30, oy - 30), head, font=font(24), fill=RED)
    def P(i): return (pos[i][0] - 40, pos[i][1] + oy)
    for (lo, up), length in zip(edges, d):
        (x1, y1), (x2, y2) = P(lo), P(up); D.line([x1, y1, x2, y2], fill=GREY, width=4)
        D.text(((x1 + x2) / 2, (y1 + y2) / 2 - 18), str(length), font=font(24), fill=INK, anchor='mm')
    if kind == 'a':
        x1, y1 = P(0); x2, y2 = x1, y1 + 120
        for s in range(0, 100, 20): D.line([x1, y1 + 26 + s * 0.7, x1, y1 + 36 + s * 0.7], fill=RED, width=4)
        node(x2, y2, a, True); D.text((x1 + 18, y1 + 66), str(l), font=font(24), fill=RED, anchor='lm')
    for i in range(6): node(*P(i), f[i], i in (1, 2, 3))
    D.text((P(0)[0], P(0)[1] - 44), 'p', font=font(24), fill=INK, anchor='mm')
    D.text((P(1)[0], P(1)[1] - 44), f't = {t}', font=font(24), fill=INK, anchor='mm')
    # linear diagram: nodes on the line at their numbers
    X = lambda v: 800 + 110 * v; base = oy + 150
    D.line([X(0) - 30, base, X(6) + 30, base], fill=GREY, width=2)
    pairs = [(f[lo], f[up], length) for (lo, up), length in zip(edges, d)]
    if kind == 'a': pairs.append((0, a, l))
    for u, v, length in pairs:
        x1, x2 = sorted((X(u), X(v))); h = (x2 - x1) * 0.23
        col = RED if kind == 'a' and (u, v) == (0, a) else INK
        D.arc([x1, base - h, x2, base + h], 180, 360, fill=col, width=3)
        D.text(((x1 + x2) / 2, base - h - 14), str(length), font=font(22), fill=col, anchor='mm')
    for v in range(N):
        if v in f: node(X(v), base, v, f.index(v) in (1, 2, 3), 22)
        else:
            D.ellipse([X(v) - 22, base - 22, X(v) + 22, base + 22], outline=RED, width=3, fill='white')
            D.text((X(v), base), str(v), font=font(22), fill=RED, anchor='mm')
        if v == a: D.text((X(v), base + 40), 'a', font=font(24), fill=RED, anchor='mm')
D.text((30, H - 50), 'Filled: lower colour. Ring: upper colour. In every labelling of this tree the spare length is a or t − a, and never −a.', font=font(24), fill=INK)
im.save(root + '/figures/each_once.png')
print({k: v[:4] for k, v in found.items()})
