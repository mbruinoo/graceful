# figures/long_arms7_ends.png : LONG_ARMS_7.md section 3. The two block orders with the blue stretch s lowest: the far
# end of s (star) may sit anywhere in its block.  Run from the repository root (after src/lobster/longarms7/bottom.py).
import json, numpy as np, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
import sys
src = open('src/lobster/longarms7/make.py').read()
env = {'np': np}; exec("from scipy.optimize import linprog\n" + src[src.index('def solve'):src.index('flip = f')], env)
D = json.load(open('src/lobster/longarms7/bottom.json'))
col = {'s': '#1f6fd0', 'a': '#e8801a', 'b': '#3a9d4a'}
fig, axs = plt.subplots(2, 1, figsize=(11, 5.6))
for ax, (cuts, order, assign, pin, edges), (a, s) in zip(axs, D['types'], [(0.25, 0.3), (0.34, 0.32)]):
    order = ['s0'] + order; edges = [tuple(map(tuple, e)) for e in edges]
    tot = {'s': s, 'a': a, 'b': 1-a-s}; lengths = {('u',): 0}; who = {}
    for nm, cut, two, one in (('s', cuts[0], ('s0','s2'), 's0'), ('a', cuts[1], ('a1','a2'), 'a'), ('b', cuts[2], ('b1','b2'), 'b')):
        lengths[two if cut else (one,)] = tot[nm]
        for bl in (two if cut else (one,)): who[bl] = nm
    pins = {b: (tuple(pin[b]) if b in pin else None) for b in order}; pins['s0'] = (1, 1)
    ln, m = env['solve'](order, edges, lengths, assign, pins, atleast={'s0': 0.06})
    lo, x = {}, 0
    for b in order: lo[b] = x; x += ln[b]
    for b in order:
        if b == 'u': ax.plot(lo[b], 0, 's', ms=9, color='black', zorder=4); continue
        ax.add_patch(plt.Rectangle((lo[b], -.035), ln[b], .07, fc=col[who[b]], alpha=.85, ec='white'))
        ax.text(lo[b] + ln[b]/2, -.09, b, ha='center', fontsize=9, color=col[who[b]])
    for n, (e1, e2) in enumerate(edges):
        bd = lo[order[assign[n]]] + ln[order[assign[n]]]
        low, high = (e1, e2) if order.index(e1[0]) < order.index(e2[0]) else (e2, e1)
        def fixed(b, end):
            if b == 'u': return lo[b]
            if pins[b] is not None and pins[b][0] == end: return lo[b] + (ln[b] if pins[b][1] else 0)
            return None
        p, q = fixed(*low), fixed(*high)
        if p is None and q is None:
            p = (max(lo[low[0]], 2*bd - lo[high[0]] - ln[high[0]]) + min(lo[low[0]] + ln[low[0]], 2*bd - lo[high[0]]))/2
        p, q = (p, 2*bd - p) if p is not None else (2*bd - q, q)
        h = max(.02, min(.3, .28*abs(q-p)))
        ax.add_patch(Arc(((p+q)/2, .035), max(abs(q-p), .004), 2*h, theta1=0, theta2=180, lw=1.4, color='#555'))
        ax.plot([p, q], [.035, .035], 'o', ms=5, color='#555')
    ax.plot(lo['s0'] + .45*ln['s0'], 0, '*', ms=17, color='gold', mec='black', zorder=5)
    ax.set_xlim(-.02, 1.02); ax.set_ylim(-.13, .36); ax.axis('off')
axs[0].set_title('the far end of s (star) anywhere in the lowest block: order 1 (no cut), when a is clearly shorter than b', fontsize=11)
axs[1].set_title('order 2 (s and b cut in two), also when a and b are equal', fontsize=11)
plt.tight_layout(); plt.savefig('figures/long_arms7_ends.png', dpi=150)
