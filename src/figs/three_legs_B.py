"""Picture for notes/proofs/three_legs_B_30dec.md: the rule on legs of 12, 13 and 19 nodes."""
import os
from functools import lru_cache
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc

def inside_out(p):
    n = len(p); return [((n//2) if i % 2 else (n+1)//2) - 1 - v for i, v in enumerate(p)]

@lru_cache(None)
def path(n, s):                      # section 3 of the write-up
    zig = [i//2 for i in range(n)]
    if s == 0: return tuple(zig)
    if n in (2*s+1, 2*s+2): return tuple(zig[::-1])
    if n <= 4*s: return tuple(inside_out(path(n, (n-1)//2 - s)))
    if n == 4*s+2: m = 2*s+1
    else: m = 2*s+2 if n - (2*s+1) == 4*s+1 else 2*s+1
    A, B = path(m, s), path(n-m, s)
    return A + tuple(v + ((m//2) if (m+j) % 2 else (m+1)//2) for j, v in enumerate(B))

a, b, c = 12, 13, 19
al, be, bp, ga = a//2, b//2, (b+1)//2, (c+1)//2
Q, k = al+be+1-ga, ga-1
p, q = 2*k, 2*Q
y = ga+2*Q-1-al-be
blocks = [("A_c", 2, 1, p, y), ("A_b", 1, 1, q, bp+ga-1-al-k), ("E_c", 2, p+1, c-p, y-Q),
          ("E_b", 1, q+1, b-q, bp-1-al), ("W = leg a", 0, 1, a, (a+1)//2-1), ("centre", None, 0, 1, 0)]
off, pos, blk = [0, 0], {}, {}
for i, (name, leg, first, m, s) in enumerate(blocks):
    cnt = [0, 0]
    for j, v in enumerate(path(m, s)):
        node = (leg, first+j) if leg is not None else (None, 0)
        col = node[1] % 2
        pos[node] = off[col] + v; blk[node] = i; cnt[col] += 1
    off = [off[0]+cnt[0], off[1]+cnt[1]]
n = a+b+c+1
lab = {v: (n-1-s if v[1] % 2 else s) for v, s in pos.items()}
edges = [((g, j) if j else (None, 0), (g, j+1)) for g, m in enumerate((a, b, c)) for j in range(m)]
assert sorted(lab.values()) == list(range(n))
assert sorted(abs(lab[u]-lab[v]) for u, v in edges) == list(range(1, n))
cols = ["#1f77b4", "#ff7f0e", "#2ca02c", "#d62728", "#9467bd", "#000000"]
fig, ax = plt.subplots(figsize=(13, 7.2))
for u, v in edges:
    x0, x1 = sorted((lab[u], lab[v])); cut = blk[u] != blk[v]
    ax.add_patch(Arc(((x0+x1)/2, 0), x1-x0, x1-x0, theta1=0, theta2=180,
                     color="#000000" if cut else cols[blk[u]], lw=2.6 if cut else 1.0, ls="--" if cut else "-"))
for v, x in lab.items():
    ax.plot(x, 0, "o", color=cols[blk[v]], ms=7)
    ax.text(x, -1.3, str(x), ha="center", va="top", fontsize=6.5)
for i, bl in enumerate(blocks):
    ax.plot([], [], "o-", color=cols[i], label=f"{bl[0]} ({bl[3]} node{'s' if bl[3] > 1 else ''})")
ax.plot([], [], "k--", lw=2.6, label="the five cut edges")
lam = lab[(None, 0)]
ax.axvline(lam+0.5, color="#888888", lw=0.8, ls=":")
ax.set_xlim(-1.5, n+0.5); ax.set_ylim(-3.5, (n-1)/2+1); ax.set_aspect("equal"); ax.axis("off")
ax.legend(loc="upper left", fontsize=9, frameon=False)
ax.set_title(f"Legs of 12, 13, 19 nodes: an α-labelling with the centre on {lam}, the last number before the dotted line", fontsize=11)
fig.savefig(os.path.join(os.path.dirname(__file__), "..", "..", "figures", "three_legs_B.png"), dpi=170, bbox_inches="tight")
