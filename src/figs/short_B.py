"""The trade of notes/proofs/short_B_30dec.md, step 4, in a cycle of 4 lengths.  python3 src/figs/short_B.py  (writes figures/short_B.png)"""
import math
from collections import Counter
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
d = 4; full = [(t, (t-1) % d) for t in range(d)]; half = [(t, (t-1) % d) for t in (1, 3)]*2; dbl = [(t, t) for t in range(d)]
use = lambda P: Counter(x for p in P for x in p); assert use(full) == use(half) == use(dbl) and (sum(t for t, _ in half)-sum(t for t, _ in full)) % d == d//2
fig, ax = plt.subplots(1, 3, figsize=(13.5, 5), dpi=130); pos = [(math.cos(math.pi/2-math.pi*i/2), math.sin(math.pi/2-math.pi*i/2)) for i in range(d)]
for a, P, ttl in ((ax[0], dbl, 'Four pairs of type 0:\n{0,0}, {1,1}, {2,2}, {3,3}'), (ax[1], full, 'Full cycle, four pairs of type 1:\n{1,0}, {2,1}, {3,2}, {0,3}\ntops 1 + 2 + 3 + 0 = 2 (mod 4)'), (ax[2], half, 'Every second one twice, four pairs of type 1:\n{1,0}, {1,0}, {3,2}, {3,2}\ntops 1 + 1 + 3 + 3 = 0 (mod 4)')):
    c = Counter(P)
    for (t, s), n in c.items():
        (x, y), (u, v) = pos[t], pos[s]
        if t == s: a.add_patch(plt.Circle((1.32*x, 1.32*y), .22, fill=False, lw=3, ec='#5B9BD5', zorder=1))
        else:
            for o in ([0] if n == 1 else [-.07, .07]): a.plot([x+o*(x+u), u+o*(x+u)], [y+o*(y+v), v+o*(y+v)], lw=3.5, color='#F0A93B', zorder=1)
    for i, (x, y) in enumerate(pos): a.scatter([x], [y], s=900, color='#DADADA', edgecolor='#444', zorder=2); a.text(x, y-.02, str(i), ha='center', va='center', fontsize=14, zorder=3)
    a.set_title(ttl, fontsize=12); a.set_xlim(-1.75, 1.75); a.set_ylim(-1.75, 1.75); a.set_aspect('equal'); a.axis('off')
fig.suptitle('Each of the three uses every length 0, 1, 2, 3 exactly twice', y=.04, fontsize=12.5); fig.tight_layout(rect=(0, .05, 1, 1)); fig.savefig('figures/short_B.png')
