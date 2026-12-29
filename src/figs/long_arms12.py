# LONG_ARMS_12.md part A: the four orders at one junction, as sets of root places (computed with page ten's pos.py).
import sys, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
sys.path.insert(0, 'src/lobster/longarms10')
from pos import *
W = 1000; U = 1000
def rows(S, B, w, mu=50):
    m = mu + w
    out = []
    for name, P, F, below in (('R1  short first,\nlong above', S, B, False), ('R3  long first,\nshort above', B, S, False),
                              ('R2  long first,\nshort below', B, S, True), ('R4  short first,\nlong below', S, B, True)):
        tP = pos(P, m, mu, {}, False); fr = free(F, m, mu, {}, False)
        d = F.size + w if below else w
        out.append((name, shift(inter(tP, refl(fr, F.size if below else P.size + w)), d)))
    return out
def panel(ax, S, B, w, title):
    rr = rows(S, B, w); tot = S.size + B.size + w
    allz = norm([i for _, a in rr for i in a])
    for k, (name, a) in enumerate(rr + [('all four', allz)]):
        for l, r in a:
            ax.broken_barh([(l/tot, (r-l)/tot)], (-k-.35, .7), color='#333' if name == 'all four' else '#4a7ab5')
    ax.set_yticks(range(-4, 1)); ax.set_yticklabels(['all four'] + [n for n, _ in rr][::-1], fontsize=8)
    ax.set_xlim(0, 1); ax.set_title(title, fontsize=10); ax.set_xlabel('place of the root, as a share of the junction\'s length', fontsize=8)
w = 2*U                                           # top parent stretch; end stretches are about 1,000 units
big = J(Leaf(1000*U), Leaf(1210*U), 4*w)          # differs by 210 >= 50 x 8: a branch with no hole of its own
fig, ax = plt.subplots(2, 1, figsize=(9, 5.4))
panel(ax[0], Leaf(1000*U), Leaf(1210*U), 4*w, 'branches that differ (end stretches 1000 and 1210, parent 8): every hole is filled')
panel(ax[1], big, Leaf(big.size), w, 'equal branches, one with no hole of its own (2218 and 2218, parent 2): one hole, at the middle')
plt.tight_layout(); plt.savefig('figures/long_arms12_cover.png', dpi=160)
