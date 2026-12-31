"""Figure for notes/proofs/every_depth_B_31dec.md: round numbers and places on a small tree, before and after one node is raised."""
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
par = [None, None, None, 0, 0, 1, 1, 2, 2, 2, 2]                      # three hubs 0,1,2; kids
def places(r): return [(r[v],) if par[v] is None else (r[par[v]], r[v]) for v in range(len(par))]
r0 = [1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 1]; r1 = r0[:]; r1[2] = 2                # raise hub 2 ...
for v in range(len(par)):
    if par[v] == 2: r1[v] = 1                                          # ... and everything below it gets the number 1 again
col = {(1,): "#3b6fb6", (2,): "#d9822b", (1, 1): "#3a9a5b", (1, 2): "#b0457b", (2, 1): "#7a6cc4"}
fig, ax = plt.subplots(1, 2, figsize=(11, 3.9)); X = {0: 1, 1: 3.5, 2: 7.5, 3: .5, 4: 1.5, 5: 3, 6: 4, 7: 6, 8: 7, 9: 8, 10: 9}
for a, r, t in zip(ax, (r0, r1), ("before: one hub holds too much", "after: it is raised, all below it start again at 1")):
    P = places(r)
    for v in range(len(par)):
        y = 1.2 if par[v] is None else 0; q = (4.5, 2.3) if par[v] is None else (X[par[v]], 1.2); a.plot([X[v], q[0]], [y, q[1]], color="#999", lw=1.2, zorder=1)
        a.scatter([X[v]], [y], s=520, color=col[P[v]], zorder=2); a.text(X[v], y, str(r[v]), color="w", ha="center", va="center", fontsize=12, zorder=3)
    a.scatter([4.5], [2.3], s=300, color="k", zorder=2); a.set_title(t, fontsize=12)
    for i, p in enumerate(sorted(set(P))): a.scatter([.4+2.3*i], [-1], s=120, color=col[p]); a.text(.7+2.3*i, -1, "place "+"("+", ".join(map(str, p))+")", va="center", fontsize=9.5)
    a.set_xlim(-.3, 10.2); a.set_ylim(-1.4, 2.7); a.axis("off")
plt.tight_layout(); plt.savefig("figures/every_depth_B.png", dpi=150, facecolor="w")
