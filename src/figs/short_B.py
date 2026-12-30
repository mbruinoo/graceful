"""The two steps of notes/proofs/short_B_30dec.md, k = 5.  python3 src/figs/short_B.py  (writes figures/short_B.png)"""
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
k = 5; z, h, y = 1, 1, 4; fig, ax = plt.subplots(1, 3, figsize=(16, 5), dpi=130, gridspec_kw=dict(width_ratios=[1.15, 1.15, 1]))
O, G, B = '#F0A93B', '#DADADA', '#5B9BD5'
def dot(a, x, q, t, c): a.scatter([x], [q], s=900, color=c, edgecolor='#444', zorder=2); a.text(x, q-.01, t, ha='center', va='center', fontsize=13, zorder=3)
a = ax[0]
a.plot([0, 1, 2, 3, 4], [0, 0, 1, 0, 0], color='#777', lw=2, zorder=1)
for x, q, t, c in ((0, 0, '3', G), (1, 0, 'z', G), (2, 1, '?', O), (3, 0, 'z+h', G), (4, 0, '0', G)): dot(a, x, q, t, c)
a.annotate('', (2, -.75), (2, -.35), arrowprops=dict(arrowstyle='->', lw=2)); a.plot([1, 2, 3], [-1.2]*3, color='#777', lw=2, zorder=1)
for x, t in ((1, '3'), (2, 'z'), (3, '0')): dot(a, x, -1.2, t, G)
a.set_title('1. A free node (orange) with two neighbours.\nTake it out and merge its neighbours: again a tree.\nNumber that tree at random; h is 0 or 1, fixed before.', fontsize=11.5)
a = ax[1]; N = [9, 7, 8, 10, 7]; s = min(N)-2
for i, v in enumerate(N): a.bar(i, s, width=1, color=B, edgecolor=B); a.bar(i, v-s, width=1, bottom=s, color=O, edgecolor=O)
a.text(2, s/2, 'flat part: blocks of 5 free nodes', ha='center', va='center', fontsize=12, color='white', weight='bold'); a.text(2, s+.9, 'excess: placed one by one', ha='center', va='center', fontsize=11)
a.set_xlabel('number, mod 5'); a.set_ylabel('how often it is still wanted'); a.spines[['top', 'right']].set_visible(False); a.set_title('2. The numbers still wanted from the free nodes\nare nearly flat.', fontsize=11.5)
a = ax[2]; Z = [0, 1, 1, 4, 4]; Y = next(p for p in __import__('itertools').permutations(range(k)) if len({(u-v) % k for u, v in zip(p, Z)}) == k)
assert sum(Z) % k == 0 and len({(u-v-1) % k for u, v in zip(Y, Z)}) == k
T = [['z']+Z, ['number y']+list(Y), ['length y − z']+[(u-v) % k for u, v in zip(Y, Z)], ['length y − z − 1']+[(u-v-1) % k for u, v in zip(Y, Z)]]
t = a.table(cellText=T, loc='center', cellLoc='center', colWidths=[.42]+[.115]*5); t.scale(1, 2.4); t.auto_set_font_size(False); t.set_fontsize(12); a.axis('off')
for (r, c), e in t.get_celld().items(): e.set_facecolor(G if r == 0 and c else O if r == 1 and c else 'white')
a.set_title('3. One block: 5 free nodes whose z add to 0 mod 5.\nEvery row below the first has each of 0..4 once\n(Hall 1952).', fontsize=11.5)
ax[0].set_xlim(-.5, 4.5); ax[0].set_ylim(-1.7, 1.5); ax[0].axis('off'); fig.tight_layout(); fig.savefig('figures/short_B.png')
