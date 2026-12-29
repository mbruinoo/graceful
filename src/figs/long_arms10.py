# long_arms10.py: figures/long_arms10_rows.png: the four orders at one junction of two end stretches, and which root
# positions each gives.  Lengths differ (every hole filled) against equal lengths (holes stay).
import sys; sys.path.insert(0, '../lobster/longarms10')
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pos import *
U = 10**6
def rows(S, B, w, m):
    P = {n: pos(Leaf(n), m, m, {}, False) for n in (S, B)}; fr = lambda n: [(m, n-m)]
    out = []
    for name, p, f, above in (('short branch first, long one above', S, B, True), ('long first, short one below', B, S, False),
                              ('long first, short one above', B, S, True), ('short first, long one below', S, B, False)):
        d = w if above else f + w
        a = inter(P[p], refl(fr(f), p + w if above else f))
        out.append((name, shift(a, d)))
    return out
fig, axes = plt.subplots(2, 1, figsize=(9, 5.4), sharex=False)
for ax, (S, B, title) in zip(axes, ((U, int(1.25*U), 'end stretches 100 and 125 nodes, parent stretch 4: only the two ends are lost'),
                                    (U, U, 'two end stretches of 100 nodes (equal): holes stay'))):
    w, m = int(.04*U), int(.042*U); R = rows(S, B, w, m); total = S+B+w
    R.append(('all four together', norm([i for _, a in R for i in a])))
    for k, (name, a) in enumerate(R):
        y = -k - (.3 if k == 4 else 0)
        ax.barh(y, total/U*100, height=.62, color='#eeeeee')
        for l, r in a: ax.barh(y, (r-l)/U*100, left=l/U*100, height=.62, color='#1b7f5b' if k == 4 else '#4a78b5')
    ax.set_yticks([0, -1, -2, -3, -4.3], [n for n, _ in R], fontsize=8)
    ax.set_title(title, fontsize=10); ax.set_xlim(0, total/U*100)
    for s in ax.spines.values(): s.set_visible(False)
axes[1].set_xlabel('position of the root on the number line (coloured = this order builds it)', fontsize=9)
plt.tight_layout(); plt.savefig('../../figures/long_arms10_rows.png', dpi=170)
