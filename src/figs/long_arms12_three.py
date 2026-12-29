# LONG_ARMS_12.md section 1: an end stretch in three pieces, root on top at the middle (the lemma with t = s/2).
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyArrowPatch
s, a = 100, 8; t = 50
fig, ax = plt.subplots(figsize=(10, 3.6)); ax.axis('off'); ax.set_xlim(-6, 106); ax.set_ylim(-16, 17)
for x0, x1, name, col in ((0, t-a, 'p2  (length t - a)', '#f4c27a'), (t-a, t, 'p0 (a)', '#e8705f'), (t, s, 'p1  (length s - t)', '#8fb8de')):
    ax.add_patch(Rectangle((x0, -1.6), x1-x0, 3.2, color=col)); ax.text((x0+x1)/2, -3.8, name, ha='center', fontsize=10)
def edge(pin, free, mid, h, col):
    ax.add_patch(FancyArrowPatch((pin, 1.6), (free, 1.6), connectionstyle='arc3,rad=%s' % (-h if free > pin else h), arrowstyle='-', color=col, lw=1.8))
    ax.plot([pin], [1.6], 's', color=col, ms=7); ax.plot([free], [1.6], 'o', color=col, ms=7, mfc='white')
    ax.plot([mid, mid], [-1.6, 1.6], color=col, lw=2.5)
edge(t-a, t+a, t, .75, '#1b5e20')            # p0 - p1, centred on the top of p0
edge(t, t-2*a, t-a, .55, '#4a148c')          # p1 - p2, centred on the top of p2
ax.annotate('root, at t = s/2', (t, -1.6), (t+9, -10), arrowprops=dict(arrowstyle='->'), fontsize=10)
ax.text(-4, 13, 'square: end pinned at a rim of its piece.  circle: free end, at least a inside.  Each thick tick is the boundary an edge is centred on.', fontsize=9)
ax.text(0, -13.5, 'the line of places: 0', fontsize=9); ax.text(s, -13.5, 's', fontsize=9)
plt.savefig('figures/long_arms12_three.png', dpi=160, bbox_inches='tight')
