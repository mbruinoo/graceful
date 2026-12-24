"""The insertion rule on the linear diagram (src/catpos/TAIL.md). Output: figures/catpos_tail.png"""
import sys; sys.path.insert(0, "src/catpos")
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import Arc
from tailinsert import insert, ok
W = sys.argv[1] if len(sys.argv) > 1 else "010100000"
w = W; L = len(w); E = [(i, i + 1) for i in range(L - 1)] + [(i, L + k) for k, i in enumerate(i for i in range(L) if w[i] == "1")]; S = [i % 2 for i in range(L)] + [1 - i % 2 for i in range(L) if w[i] == "1"]; n = len(S); v = L - 1
P, x, y = [2, 1, 0, 0, 6, 3, 5, 2, 3, 1, 4], 3, 4; assert ok(E, S, P) and P[v] * 2 == S.count(S[v]) - 1  # found by src/catpos/request.cpp
E2, S2, P2 = insert(E, S, P, x, y, 1); assert ok(E2, S2, P2)
fig, ax = plt.subplots(2, 1, figsize=(11, 8.2), gridspec_kw=dict(height_ratios=[n, n + 4]))
def draw(a, E, S, P, hot, new, title):
    m = len(S); pos = [P[i] if S[i] == S[x] else m - 1 - P[i] for i in range(m)]; k = S.count(S[x])
    for e in E:
        p, q = sorted(pos[i] for i in e); c = "#c0392b" if set(e) == set(hot) else "#2b6cb0" if (e[0] in new or e[1] in new) else "#888"
        a.add_patch(Arc(((p + q) / 2, 0), q - p, (q - p) * .9, theta1=0, theta2=180, color=c, lw=2.6 if c != "#888" else 1.6))
    for i in range(m):
        a.scatter([pos[i]], [0], s=430, color="#f6c344" if i == v else "#2b6cb0" if i in new else "white", edgecolor="k", zorder=3); a.text(pos[i], 0, str(pos[i]), ha="center", va="center", fontsize=10, zorder=4, color="white" if i in new else "k")
        t = "v" if i == v else "x" if i == x else "y" if i == y else ""; a.text(pos[i], -.95, t, ha="center", va="center", fontsize=13)
    a.axvline(k - .5, ymin=0, ymax=.98, color="#2e8b57", ls="--", lw=1.4); a.set_title(title, fontsize=12); a.set_xlim(-1, n + 4); a.set_ylim(-1.4, m * .45 + .2); a.set_aspect("equal"); a.axis("off")
draw(ax[0], E, S, P, (x, y), set(), "Before: %d nodes. Red: the edge x–y of the bare tail. Its length %d is the number of nodes left of the gap (green)" % (n, abs((P[x]) - (n - 1 - P[y]))))
new = set(range(n, n + 4)); mid = [e for e in E2 if e[0] in new and e[1] in new][1]
draw(ax[1], E2, S2, P2, mid, new, "After: 4 new nodes (blue), one at each end and one on each side of the gap. The tail is 4 nodes longer; v is still in the middle of its side")
plt.tight_layout(); plt.savefig("figures/catpos_tail.png", dpi=150, facecolor="white"); print(w, P, x, y, S.count(S[v]), n - S.count(S[v]))
