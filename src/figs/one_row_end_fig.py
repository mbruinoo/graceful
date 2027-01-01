"""Picture for Theorem 15 (notes/proofs/unequal_B.md, section 6): the shortest edges stay inside one block of numbers.
A tree with two branch nodes close together and four long legs; all edges of length > q join a low to a high number,
the q shortest ones lie inside the block of 2q+1 numbers in the middle. Found by a solver (ortools), re-checked below."""
import sys, os
from ortools.sat.python import cp_model
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
Q = 4; LEG, MID, SEED = (int(t) for t in (sys.argv[1:4] or (6, 2, 1)))
E, node, legs = [], 0, []
mid = list(range(MID+1)); E += [(i, i+1) for i in range(MID)]; node = MID+1
for root in (0, 0, MID, MID):
    L = [root]
    for _ in range(LEG): E.append((L[-1], node)); L.append(node); node += 1
    legs.append(L)
n, N = node, node-1
m = cp_model.CpModel()
x = [m.NewIntVar(0, N, f"x{v}") for v in range(n)]; m.AddAllDifferent(x)
A = m.NewIntVar(4, n-2*Q-5, "A"); B = A+2*Q            # block A..B; below: low; above: high
hi = []
for v in range(n):
    h = m.NewBoolVar(""); m.Add(x[v] > B).OnlyEnforceIf(h); m.Add(x[v] <= B).OnlyEnforceIf(h.Not()); hi.append(h)
D, short = [], []
for a, b in E:
    d = m.NewIntVar(1, N, ""); m.AddAbsEquality(d, x[a]-x[b]); D.append(d)
    s = m.NewBoolVar(""); short.append(s)
    m.Add(d <= Q).OnlyEnforceIf(s); m.Add(d > Q).OnlyEnforceIf(s.Not())
    for v in (a, b): m.Add(x[v] >= A).OnlyEnforceIf(s); m.Add(x[v] <= B).OnlyEnforceIf(s)
    m.Add(hi[a]+hi[b] == 1).OnlyEnforceIf(s.Not())
m.AddAllDifferent(D)
# one short edge at most at a node, and some on different legs, so that the picture is like the theorem
for v in range(n): m.Add(sum(s for (a, b), s in zip(E, short) if v in (a, b)) <= 1)
for i, L in enumerate(legs): m.Add(sum(short[MID+i*LEG+1:MID+(i+1)*LEG]) >= 1 if i < Q else 0 >= 0)
S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = 50; S.parameters.num_workers = 1; S.parameters.random_seed = SEED
r = S.Solve(m); print(S.StatusName(r), S.WallTime())
if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): sys.exit(1)
X = [S.Value(t) for t in x]
A = S.Value(A); B = A+2*Q
assert sorted(X) == list(range(n)) and sorted(abs(X[a]-X[b]) for a, b in E) == list(range(1, n))
for a, b in E:
    if abs(X[a]-X[b]) <= Q: assert A <= min(X[a], X[b]) and max(X[a], X[b]) <= B
    else: assert (X[a] > B) != (X[b] > B)
blue, grey, red, gold = "#2b6cb0", "#8a8f98", "#c0392b", "#fdf0c4"
fig, ax = plt.subplots(2, 1, figsize=(11, 10.5), gridspec_kw={"height_ratios": [1, 1.15]})
pos = {}
for i, v in enumerate(mid): pos[v] = ((i-MID/2)*1.1, 0)
for L, (sx, sy) in zip(legs, ((-1, 1), (-1, -1), (1, 1), (1, -1))):
    bx = pos[L[0]][0]
    for j, v in enumerate(L[1:], 1): pos[v] = (bx+sx*(0.35+j*1.0), sy*0.95)
for a, b in E:
    s = abs(X[a]-X[b]) <= Q
    ax[0].plot(*zip(pos[a], pos[b]), color=red if s else grey, lw=4 if s else 1.6, zorder=1)
    if s: ax[0].text((pos[a][0]+pos[b][0])/2, pos[a][1]+(.32 if pos[a][1] >= 0 else -.42), str(abs(X[a]-X[b])), color=red, ha="center", va="center", fontsize=13)
for v in range(n):
    c = gold if A <= X[v] <= B else "white"
    ax[0].scatter(*pos[v], s=430, color=c, edgecolors="black" if v in (0, MID) else grey, linewidths=2.4 if v in (0, MID) else 1, zorder=2)
    ax[0].text(*pos[v], str(X[v]), ha="center", va="center", fontsize=10.5, zorder=3)
ax[0].set_ylim(-1.7, 1.7); ax[0].axis("off")
ax[0].set_title(f"1. A small core with four long legs: the {Q} shortest edges (red, with their lengths)", fontsize=13.5)
import numpy as np
T = np.linspace(0, np.pi, 80)
ax[1].axvspan(A-.5, B+.5, color=gold, zorder=0)
for a, b in E:
    p, q = X[a], X[b]; s = abs(p-q) <= Q
    ax[1].plot((p+q)/2+(q-p)/2*np.cos(T), abs(q-p)/2*np.sin(T), color=red if s else blue, lw=2.8 if s else 1, alpha=1 if s else .65)
ax[1].scatter(range(n), [0]*n, s=18, color="black", zorder=3)
for t in range(0, n, 5): ax[1].text(t, -1.3, str(t), ha="center", fontsize=10)
ax[1].text((A+B)/2, -2.9, f"one row: the numbers {A} to {B}", ha="center", fontsize=12)
ax[1].set_xlim(-1, n); ax[1].set_ylim(-3.6, N/2+.6); ax[1].axis("off")
ax[1].set_title(f"2. Its linear diagram: the edges of length 1 to {Q} stay inside one row, all others lead from a low to a high number", fontsize=13.5)
plt.tight_layout(); plt.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../figures/one_row_end.png"), dpi=130)
