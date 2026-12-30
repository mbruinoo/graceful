# figures/long_arms16.png and long_arms16b.png (LONG_ARMS_16.md)
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
C = {'S': '#d9822b', 'E': '#1f6fb2', 'p': '#888'}
def draw(ax, t, x, y, dx):
    ax.plot(x, y, 'o', color='black', ms=5, zorder=3)
    for i, k in enumerate(t):
        leaf = isinstance(k, str); side = (-1, 1)[i]
        nx, ny = x + side*dx*(.6 if k == 's' else 1), y - (.6 if k == 's' else 1)
        ax.plot([x, nx], [y, ny], color=C['S'] if k == 's' else C['E'] if leaf else C['p'], lw=4 if k != 's' else 5, solid_capstyle='round')
        if not leaf: draw(ax, k, nx, ny, dx/2)
pair = ('e', 'e')
fig, ax = plt.subplots(1, 3, figsize=(12.5, 4.4))
for a, t, title in ((ax[0], ('s', ('s', ('s', pair))), 'covered: a stack\n(small stretches grow downward)'),
                    (ax[1], ('s', (pair, pair)), 'covered: a balanced big side,\nseen upside down where needed'),
                    (ax[2], ('s', ((pair, pair), (pair, pair))), 'not covered: three levels of\nbalanced junctions (8 end stretches)')):
    draw(a, t, 0, 0, 2.0); a.set_title(title, fontsize=11); a.axis('off'); a.set_xlim(-4.2, 4.2); a.set_ylim(-4.3, .5)
fig.text(.5, .02, 'orange: the small stretch S of a lopsided junction;  blue: an end stretch;  grey: parent stretches', ha='center', fontsize=10)
plt.tight_layout(rect=(0, .05, 1, 1)); plt.savefig('figures/long_arms16.png', dpi=140)

fig, a = plt.subplots(figsize=(11, 3.4))
Q1, Q2 = 6.0, 4.0; B = Q1 + Q2
def bar(y, l, r, c): a.add_patch(plt.Rectangle((l, y), r - l, .6, color=c))
for l, r in ((Q2, 2*Q2), (Q1, B)): bar(1.2, l, r, '#3a8f5c')
for l, r in ((Q2, 2*Q2), (Q1, B)): bar(0, B - r, B - l, '#8a5fb0')
a.text(-.3, 1.5, 'right way up, R', ha='right', va='center'); a.text(-.3, .3, 'upside down, |B| − R', ha='right', va='center')
for x, t in ((0, '0'), (Q2, 'Q₂'), (Q1, 'Q₁'), (2*Q2, '2Q₂'), (B, '|B|')): a.text(x, -.4, t, ha='center'); a.plot([x, x], [-.1, 1.9], color='#bbb', lw=.8, ls=':', zorder=0)
a.set_xlim(-3.2, B + .4); a.set_ylim(-.7, 2.2); a.axis('off')
a.set_title('B = two stacks, Q₁ = 6, Q₂ = 4: each row of places has a gap; together they have none', fontsize=11)
plt.tight_layout(); plt.savefig('figures/long_arms16b.png', dpi=140)
