"""Figure for src/blurred/TIGHTER_CONSTANT.md.   python3 src/figs/tighter_constant.py   (needs matplotlib)"""
import os, sys, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, numpy as np
from matplotlib.patches import Arc
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."); sys.path.insert(0, R+"/src/blurred"); import tighter as T
def T_up(par, v):
    while v >= 0: yield v; v = par[v]
fig, ax = plt.subplots(1, 3, figsize=(17, 4.8), gridspec_kw=dict(width_ratios=[1.35, 1.1, 1])); BL, OR, G = "#1f6fb4", "#c8501e", "#777777"
par = [-1, 0, 1, 2, 2, 4, 5, 5, 0, 0, 0, 1, 1, 6, 13, 6, 6, 5, 2]; h = 5; num, e, _, sig, _ = T.number(par, h, 1); n = len(par); inS = T.B.cut(par, h)
assert sorted(num) == list(range(n)); a = ax[0]
top = next((v for v in range(1, n) if inS[v] and not inS[par[v]] and not any(inS[u] for u in T_up(par, par[v]))), None) if not inS[0] else None   # chosen edge of the piece at the root
for v in range(1, n):
    x, y = sorted((num[v], num[par[v]])); pc = v == top or (not inS[v] and inS[par[v]]); cut = inS[v] and not pc; left = globals().get('left', 0)+cut
    a.add_patch(Arc(((x+y)/2, 0), y-x, .8*(y-x), theta1=0, theta2=180, color=OR if cut else (BL if pc else G), lw=1.8))
assert left == sig-1
for v in range(n): a.plot(num[v], 0, "o", ms=12 if inS[v] else 7, color=OR if inS[v] else "#333", zorder=3); a.text(num[v], -.95, num[v], ha="center", fontsize=9)
a.set_xlim(-1, n); a.set_ylim(-2.2, .42*n); a.axis("off"); a.set_title(f"A tree of {n} nodes, cut nodes (orange) from both ends first.\nHere the k-th shortest edge has length within {e} of k", fontsize=11)
a.text(.0, -1.9, "orange arcs: leftover edges at cut nodes   blue: one edge per piece   grey: inside pieces", fontsize=9)
a = ax[1]; N = 20000; r = 141; p = [-1]+[i if i % 9 else max(0, i-9) for i in range(N-1)]
b, h, s = T.bound(N); num, err, _, sig, _ = T.number(p, h, s); inS = T.B.cut(p, h); K = np.arange(N)
par = np.array(p); X = np.array(num); parts = {"cut": [], "piece": [], "in": []}
for v in range(1, N): parts["cut" if inS[v] else ("piece" if inS[p[v]] else "in")].append(v)
cs = {}
for k, L in parts.items():
    if L: ln = np.abs(X[L]-X[par[L]]); cs[k] = np.bincount(N-1-ln, minlength=N).cumsum()
tot = sum(cs.values()); a.plot(K[1:], tot[:-1]-K[1:], color="#333", lw=1); a.axhline(b, color=G, ls="--"); a.axhline(-b, color=G, ls="--"); a.axhline(0, color=G, lw=.6)
a.text(N*.03, b*.86, f"bound {b:.0f}", color=G); a.set_xlabel("K = n − 1 − t"); a.set_ylabel("(edges longer than t) − (n − 1 − t)"); a.set_title(f"A real run: a tree on {N:,} nodes.\nThe leftover edges at cut nodes only pull down", fontsize=11); a.spines[["top", "right"]].set_visible(False)
a = ax[2]; ns = np.unique(np.logspace(3, 8, 60).astype(int)); a.semilogx(ns, 4*np.ones(len(ns)), color=G); a.semilogx(ns, (np.sqrt(10*ns)+3)/np.sqrt(ns), color=OR); a.semilogx(ns, [T.bound(int(n))[0]/n**.5 for n in ns], color=BL); a.axhline(1.7678, color=BL, ls=":")
a.text(1e8, 4.06, "4√n", ha="right", color=G); a.text(1e8, 3.22, "√(10n) + 3", ha="right", color=OR); a.text(1e8, 2.05, "new bound", ha="right", color=BL); a.text(1e3, 1.62, "limit 1.77", color=BL)
a.set_ylim(1.4, 4.4); a.set_xlabel("nodes n"); a.set_title("Proved bounds for every tree, divided by √n", fontsize=11); a.spines[["top", "right"]].set_visible(False)
plt.tight_layout(); plt.savefig(R+"/figures/tighter_constant.png", dpi=130); print(err, b, sig, e)
