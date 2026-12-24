"""figures/inner_candidate.png: candidate V' (src/catpos/INNER.md): near end on 0 or 1, an INNER spine node on any place from a threshold on."""
import os
HERE = os.path.dirname(os.path.abspath(__file__)); src = open(os.path.join(HERE, "aprime_cuts.py")).read().split("fig, ax =")[0]; exec(src)
V = 4; fig, ax = plt.subplots(3, 1, figsize=(11, 12), gridspec_kw=dict(height_ratios=[.55, 1, 1])); T = ax[0]
pos = lambda v: (v, 0) if v < L else (owner(v), -1); col = lambda v: GREEN if v == 0 else RED if v == V else "#6b7280"
for a, b in E: T.plot(*zip(pos(a), pos(b)), color=GREY, lw=2, zorder=1)
for v in range(n): T.plot(*pos(v), "o", ms=16, color=col(v), zorder=3)
T.text(0, .45, "near end", ha="center", color=GREEN, fontsize=12); T.text(V, .45, "v, inside the spine", ha="center", color=RED, fontsize=12); T.set_xlim(-1, L); T.set_ylim(-1.6, 1.2); T.set_aspect("equal"); T.axis("off")
for D, t in zip(ax[1:], (4, 7)):
    pl = next(r for r in (solve(W, {0: p, V: t}) for p in (1, 0)) if r); num = [pl[v] if side[v] == 0 else n - 1 - pl[v] for v in range(n)]
    assert sorted(num) == list(range(n)) and sorted(abs(num[a] - num[b]) for a, b in E) == list(range(1, n)) and num[V] == t and num[0] < 2
    for a, b in E: x, y = sorted((num[a], num[b])); D.add_patch(Arc(((x + y) / 2, 0), y - x, (y - x) * .6, theta1=0, theta2=180, color=GREY, lw=1.6))
    for v in range(n): D.plot(num[v], 0, "o", ms=18, color=col(v), zorder=3); D.text(num[v], 0, num[v], color="white", ha="center", va="center", fontsize=10, zorder=4)
    D.set_xlim(-.8, n - .2); D.set_ylim(-1, n * .31); D.set_aspect("equal"); D.axis("off"); D.set_title(f"Near end on {num[0]}, v on {t}", loc="left", fontsize=12)
fig.tight_layout(); fig.savefig(os.path.join(HERE, "../../figures/inner_candidate.png"), dpi=110); print("ok")
