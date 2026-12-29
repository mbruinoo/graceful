# figures/long_arms14.png: which row builds which root place of N (schematic lengths), and which next-junction
# partners leave no gap (LONG_ARMS_14.md).
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
fig, (a, b) = plt.subplots(2, 1, figsize=(11, 4.6), gridspec_kw={'height_ratios': [1.3, 1]})
B, S = 100.0, 30.0
def bar(ax, l, r, y, c, t=''):
    ax.add_patch(plt.Rectangle((l, y), r - l, .6, color=c))
    if t: ax.text((l + r)/2, y + .3, t, ha='center', va='center', fontsize=10, color='white')
bar(a, 1, B - S - 2.5, 0, '#1f6fb2', 'S put inside B (new)')
bar(a, B - S + 1.5, B - 3, 0, '#3a8f5c', 'B first, S above')
bar(a, B + 3, B + S, 0, '#8a5fb0', 'S first, B below')
for x, t in ((B - S - .5, 'gap near |B| − S\n12 w at most'), (B, 'gap near |B|\n24 w at most')):
    a.annotate(t, (x, .65), (x, 1.5), ha='center', fontsize=9, arrowprops={'arrowstyle': '->'})
for x, t in ((0, '0'), (B - S, '|B| − |S|'), (B, '|B|'), (B + S, '|N|')): a.text(x, -.35, t, ha='center', fontsize=9)
a.set_xlim(-3, B + S + 4); a.set_ylim(-.6, 2.4); a.axis('off')
a.set_title('where the root of N = (S, B) can be (not to scale: w is tiny against S)', fontsize=11)
for l, r in ((-6, -2.05), (-.45, -.05), (.05, .95)): bar(b, l, r, 0, '#3a8f5c')
b.plot([-6.3, 4], [0, 0], color='black', lw=.8)
for x in (-6, -4, -2, 0, 1, 2, 4): b.text(x, -.4, {0: '0', 1: 'S'}.get(x, '%dS' % x), ha='center', fontsize=9)
b.text(-4, .9, 'partner up to about |B|/2 shorter than N', ha='center', fontsize=9)
b.text(.5, .9, 'or within S', ha='center', fontsize=9)
b.set_xlim(-6.4, 4.2); b.set_ylim(-.6, 1.3); b.axis('off')
b.set_title('under one more junction: |partner| − |N| that left no gap (green; drawn for |B| = 13 S; Observation)', fontsize=11)
plt.tight_layout(); plt.savefig('figures/long_arms14.png', dpi=150)
