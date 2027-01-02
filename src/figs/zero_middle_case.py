#!/usr/bin/env python3
"""Two real trees: one where v can not carry 0 (two stars on the end of a path), one where it does,
with the longest lengths placed by the start of notes/zero_middle_case.md. Both facts are re-checked here."""
import os, sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc

def solve(E, fixed, first=True):
    """A graceful labelling with the given numbers, longest length first; None if there is none."""
    n = len(E) + 1; N = n - 1
    adj = {x: set() for x in range(n)}
    for a, b in E: adj[a].add(b); adj[b].add(a)
    num = dict(fixed); at = {v: k for k, v in num.items()}
    def rec(l):
        if l == 0: return dict(num) if len(num) == n else None
        c = [1 for a, b in E if a in num and b in num and abs(num[a] - num[b]) == l]
        if len(c) > 1: return None
        if c: return rec(l - 1)
        for lo in range(N - l + 1):
            hi = lo + l; a, b = at.get(lo), at.get(hi)
            if a is not None and b is not None: continue
            if a is not None: cs = [(a, x) for x in adj[a] if x not in num]
            elif b is not None: cs = [(x, b) for x in adj[b] if x not in num]
            else: cs = [(x, y) for p in E for x, y in (p, p[::-1]) if x not in num and y not in num]
            for x, y in cs:
                new = [(z, k) for z, k in ((x, lo), (y, hi)) if z not in num]
                for z, k in new: num[z] = k; at[k] = z
                ok = all(abs(num[z] - num[w]) <= l for z, _ in new for w in adj[z] if w in num) and \
                    len({abs(num[z] - num[w]) for z, w in E if z in num and w in num}) == \
                    sum(1 for z, w in E if z in num and w in num)
                r = rec(l - 1) if ok else None
                if r: return r
                for z, k in new: del num[z]; del at[k]
        return None
    return rec(N)

# tree 1: middle node 0 with star middles 1 (two leaves) and 2 (one leaf); path 0-6-7-8; v = 8
E1 = [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (0, 6), (6, 7), (7, 8)]
assert solve(E1, {8: 0}) is None and solve(E1, {}) is not None
P1 = {8: (0, 0), 7: (1, 0), 6: (2, 0), 0: (3, 0), 1: (4, .8), 2: (4, -.8), 3: (5, 1.2), 4: (5, .4), 5: (5, -.8)}

# tree 2: v=0, w=1, t=2, u=3, f=4, ...
names = {0: 'v', 1: 'w', 2: 't', 3: 'u', 4: 'f'}
E2 = [(0, 1), (0, 2), (1, 3), (2, 5), (3, 6), (6, 4)] + [(4, x) for x in (7, 8, 9, 10)] + [(6, 11), (3, 12), (12, 13)]
N = len(E2)
fixed = {0: 0, 1: N, 2: N - 1, 3: 2, 4: 1, 7: N - 2, 8: N - 3}
sol = solve(E2, fixed)
assert sol and sorted(sol.values()) == list(range(N + 1)) and sorted(abs(sol[a] - sol[b]) for a, b in E2) == list(range(1, N + 1))
P2 = {5: (-.2, 0), 2: (.8, 0), 0: (1.8, 0), 1: (2.8, 0), 3: (3.8, 0), 6: (4.8, 0), 4: (5.9, 0), 11: (4.8, 1), 12: (3.8, -1), 13: (4.8, -1),
      7: (6.9, .95), 8: (7.1, .32), 9: (7.1, -.32), 10: (6.9, -.95)}
BL, OR, GR = '#2a6fbb', '#d9731a', '#9a9a9a'
def col(a, b):
    s = {a, b}
    if s in ({0, 1}, {0, 2}, {1, 3}): return BL
    if s in ({4, 7}, {4, 8}): return OR
    return GR

fig = plt.figure(figsize=(13, 8.6))
ax = fig.add_axes([.02, .56, .38, .36]); ax.axis('off'); ax.set_aspect('equal')
for a, b in E1: ax.plot(*zip(P1[a], P1[b]), color=GR, lw=2, zorder=1)
for x, (a, b) in P1.items():
    ax.scatter([a], [b], s=330, color='#c33' if x == 8 else 'white', edgecolor='k', zorder=2)
ax.text(0, -.02, 'v', color='white', ha='center', va='center', fontsize=12, zorder=3)
ax.set_title('v can not carry 0 here (9 nodes).\nThe same for any longer path, and for stars\nwith a and b leaves whenever a + b + 2 is prime', fontsize=11)
ax.set_xlim(-.5, 5.5); ax.set_ylim(-1.6, 1.8)
ax = fig.add_axes([.42, .56, .56, .36]); ax.axis('off'); ax.set_aspect('equal')
for a, b in E2: ax.plot(*zip(P2[a], P2[b]), color=col(a, b), lw=3 if col(a, b) != GR else 2, zorder=1)
for x, (a, b) in P2.items():
    ax.scatter([a], [b], s=430, color='white', edgecolor='k', zorder=2)
    ax.text(a, b - .02, str(sol[x]), ha='center', va='center', fontsize=11, zorder=3)
    if x in names: ax.text(a, b + .38, names[x], ha='center', fontsize=12, style='italic')
ax.set_xlim(-.7, 7.6); ax.set_ylim(-1.5, 1.6)
ax.set_title('v is no leaf: v on 0, neighbour w on %d, one more neighbour of each (blue).\nThen f, a node with many leaves, on 1 fills the right end (orange)' % N, fontsize=11)
ax = fig.add_axes([.04, .03, .92, .47]); ax.axis('off'); ax.set_aspect('equal')
for a, b in E2:
    p, q = sorted((sol[a], sol[b])); c = col(a, b)
    ax.add_patch(Arc(((p + q) / 2, 0), q - p, (q - p) * .78, theta1=0, theta2=180, color=c, lw=2.6 if c != GR else 1.3))
inv = {v: k for k, v in sol.items()}
for k in range(N + 1):
    ax.scatter([k], [0], s=60, color='k', zorder=3); ax.text(k, -.5, str(k), ha='center', fontsize=11)
    if inv[k] in names: ax.text(k, -.98, names[inv[k]], ha='center', fontsize=12, style='italic')
ax.text(N / 2, N * .39 + .25, 'the same tree: the lengths %d, %d, %d (blue), then %d, %d (orange), then the rest' % (N, N-1, N-2, N-3, N-4), ha='center', fontsize=11)
ax.set_xlim(-.6, N + .6); ax.set_ylim(-1.3, N * .39 + .8)
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'figures', 'zero_middle_case.png')
fig.savefig(out, dpi=110); print('labelling', sol)
