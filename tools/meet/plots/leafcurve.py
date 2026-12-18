#!/usr/bin/env python3
"""Plot: fewest dots that must move to absorb one new leaf, by tree size. Data pasted from the exact runs
(src/leafsweep.py, src/leafexact.py, src/leafchase.cpp) as reported on 18 Dec 2026."""
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
D = {12: [0, 5, 5, 5, 6], 24: [3, 7, 8, 8, 9], 40: [3, 4, 5, 5, 6, 7, 7]}
H = {16: {0: 62, 2: 31, 3: 37, 4: 144, 5: 263, 6: 334, 7: 118, 8: 11},
     22: {0: 21, 2: 11, 3: 13, 4: 54, 5: 137, 6: 174, 7: 120, 8: 67, 9: 3},
     30: {0: 13, 2: 5, 3: 3, 4: 15, 5: 47, 6: 75, 7: 85, 8: 53, 9: 32, 10: 2},
     50: {0: 2, 2: 1, 3: 1, 4: 1, 5: 5, 6: 9, 7: 10, 8: 12, 9: 8, 10: 1},
     80: {3: 1, 4: 2, 5: 1, 6: 8, 7: 11, 8: 7}}
for n, h in H.items(): D[n] = sorted(sum(([k] * c for k, c in h.items()), []))
fig, ax = plt.subplots(figsize=(9, 5.2), dpi=160)
for n in sorted(D):
    v = sorted(D[n]); med = v[len(v) // 2]; big = len(v) >= 30
    ax.plot([n, n], [v[0], v[-1]], color="#9aa7b4", lw=2, zorder=1)
    lo, hi = v[len(v) // 4], v[(3 * len(v)) // 4]
    ax.plot([n, n], [lo, hi], color="#3b82c4", lw=7, alpha=.55, solid_capstyle="round", zorder=2)
    ax.scatter([n], [med], s=70, color="#1f4e79" if big else "white", edgecolor="#1f4e79", lw=2, zorder=3)
    ax.scatter([n], [v[-1]], s=28, color="#c0392b", zorder=3)
    ax.annotate("%d game%s" % (len(v), "s" if len(v) > 1 else ""), (n, v[-1]), textcoords="offset points", xytext=(0, 20 if n == 24 else 8), ha="center", fontsize=8, color="#555")
P = {12: {0: 6, 2: 4, 3: 1, 4: 8, 5: 25, 6: 28, 7: 8}, 16: {0: 6, 2: 4, 3: 2, 4: 2, 5: 3, 6: 13, 7: 21, 8: 22, 9: 5, 10: 2}, 19: {0: 2, 4: 1, 5: 2, 6: 4, 7: 9, 8: 13, 9: 9}}
px, pm, pw = [], [], []
for n in sorted(P):
    v = sorted(sum(([k] * c for k, c in P[n].items()), [])); px.append(n + 0.6); pm.append(v[len(v) // 2]); pw.append(v[-1])
ax.plot(px, pm, "-s", color="#c98a00", ms=7, lw=1.5, zorder=4, label="paths only: typical")
ax.plot(px, pw, ":^", color="#c98a00", ms=6, lw=1.2, zorder=4, label="paths only: worst")
ax.legend(loc="lower right", fontsize=8.5, frameon=False)
ax.set_xlabel("dots in the tree before the new leaf"); ax.set_ylabel("fewest dots that must change slot")
ax.set_ylim(-0.5, 12.5); ax.set_xlim(8, 86); ax.set_yticks(range(0, 13, 2)); ax.grid(axis="y", color="#e6e6e6"); ax.set_axisbelow(True)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_title("Absorbing one new leaf: how many dots must move? (exact)", loc="left", fontsize=12, weight="bold")
ax.text(0.01, 0.97, "dark dot: typical (median)    blue bar: middle half    grey line: least to most    red dot: worst seen\n"
        "hollow dot = small sample (5 to 7 games on one tree); solid = 30 to 1,000 games on random trees",
        transform=ax.transAxes, va="top", fontsize=8.5, color="#444")
fig.text(0.99, 0.012, "Observation, not a theorem. Every game resolved exactly. Nothing measured yet beyond 80 dots.", ha="right", fontsize=8.5, color="#a33")
fig.tight_layout(); fig.savefig("leafcurve.png")
