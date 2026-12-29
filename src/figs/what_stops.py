"""Figures for src/lobster/WHAT_STOPS.md."""
import os, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Arc
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../figures/')

# 1. the top junction: smallest branch split by u, one branch below, one above
def top():
    P, F2, F3, t = 10.0, 26.0, 15.0, 6.0
    fig, ax = plt.subplots(figsize=(11, 3.6))
    blocks = [(0, F3, '#cfe0f3', f'third branch ({F3:.0f})'), (F3, t, '#f6d7a7', 'smallest,\nlower part'),
              (F3+t, P-t, '#f6d7a7', 'upper\npart'), (F3+P, F2, '#d5ecd4', f'second branch ({F2:.0f})')]
    for x, w, c, s in blocks:
        ax.add_patch(Rectangle((x, -0.6), w, 0.6, fc=c, ec='k', lw=.8)); ax.text(x+w/2, -0.3, s, ha='center', va='center', fontsize=9)
    u = F3 + t
    def arc(a, b, col):
        c = (a+b)/2; ax.add_patch(Arc((c, 0), abs(b-a), abs(b-a)*.45, theta1=0, theta2=180, color=col, lw=1.8))
        ax.plot([c, c], [-0.75, .15], ':', color=col, lw=1)
        ax.plot(b if b != u else a, 0, 'o', color=col, ms=6)
    arc(u, F3-t, '#1f5fa8'); arc(u, F3+P+(P-t), '#2e7d32'); ax.plot(u, 0, 'ko', ms=9)
    ax.text(u, .35, 'u', ha='center', fontsize=12)
    ax.text(F3-t, .2, f'root {t:.0f} below the gap', ha='center', fontsize=8)
    ax.text(F3+P+(P-t), .2, f'root {P-t:.0f} above the gap', ha='center', fontsize=8)
    ax.set_xlim(-.5, F3+P+F2+.5); ax.set_ylim(-.8, 2.9); ax.axis('off')
    ax.set_title('The top junction: no stretch is inserted, so nothing has to move. Each dotted gap is halfway along its arc.', fontsize=10)
    fig.savefig(OUT+'what_stops_top.png', dpi=200, bbox_inches='tight')

# 2. whole-branch joining gives boundedly many root places
def bounded():
    ks = [0, 1, 2, 3]
    rows = {0: [.671,.585,.524,.480,.439,.410,.388,.372,.357,.342], 1: [.884,.706,.581,.534,.499,.474,.450,.434,.417,.401],
            2: [1,.773,.624,.543,.558,.531,.530,.520,.513,.502], 3: [1,.905,.745,.617,.565,.567,.547,.546,.533,.526]}
    fig, ax = plt.subplots(figsize=(7.5, 3.8))
    for k, c in zip(ks, ['#1f5fa8', '#d97706', '#2e7d32', '#8e44ad']):
        ax.plot(range(8, 18), rows[k], 'o-', color=c, label=f'{k} plain nodes above u')
    ax.axhline(1, color='k', lw=1); ax.text(8, 1.03, 'what the junction really has: almost every place', fontsize=9)
    ax.set_ylim(0, 1.12); ax.set_xlabel('nodes of the junction'); ax.set_ylabel('share of its root places reached')
    ax.legend(fontsize=8, frameon=False); ax.spines[['top', 'right']].set_visible(False)
    ax.set_title('Two small branches joined as whole blocks', fontsize=10)
    fig.savefig(OUT+'what_stops_small.png', dpi=200, bbox_inches='tight')

# 3. the 0-2 pattern is needed: subdivided cubic trees with no alpha-labelling
def parity():
    fig, axs = plt.subplots(1, 2, figsize=(10, 3.4))
    def draw(ax, C, pos, title):
        for a, b in C:
            (x, y), (z, w) = pos[a], pos[b]; ax.plot([x, z], [y, w], 'k', lw=1, zorder=1)
            ax.plot((x+z)/2, (y+w)/2, 'o', ms=8, mfc='white', mec='k', zorder=2)
        for x, y in pos.values(): ax.plot(x, y, 'ko', ms=10, zorder=3, clip_on=False)
        ax.set_title(title, fontsize=9); ax.axis('off'); ax.set_aspect('equal'); ax.margins(.08)
    draw(axs[0], [(0,1),(0,2),(0,3)], {0:(0,0),1:(0,1),2:(-.9,-.6),3:(.9,-.6)}, '7 nodes: 4 black, 3 white')
    pos = {'s1':(0,0),'s2':(1,0),'s3':(2,0),'l':(-1,0),'r':(3,0),'a':(0,1),'b':(1,1),'c':(2,1)}
    draw(axs[1], [('l','s1'),('s1','s2'),('s2','s3'),('s3','r'),('s1','a'),('s2','b'),('s3','c')], pos,
         '15 nodes: 8 black, 7 white (and so on, at every size 8m − 1)')
    fig.suptitle('Every black node has 1 or 3 edges, every white one 2: no α-labelling', fontsize=10)
    fig.savefig(OUT+'what_stops_parity.png', dpi=200, bbox_inches='tight')
top(); bounded(); parity()
