"""Debt profile <-> tape. At every time of every growth placement, forget the true labels: keep only the
condensed tree (used labels renumbered 0..t+1), the debts of its brackets and the number |S| of unused labels.
Recover the true labels: lambda(v) = number of unused labels left of v satisfies
lambda(b) - lambda(a) = |S| - debt(e) for every bracket e = {a<b}, and lambda(0) = 0; walk the tree.
Then true label = condensed position + lambda. Checks the recovery is always exact.
Usage: python3 -B recon.py 10
"""
import sys
from twod import placements

def main(n):
    m = n - 1; checks = 0; good = 0
    for P in placements(n):
        for t in range(m):
            S = set(range(1, m)) - {b[2] for b in P[1:t + 1]}
            used = sorted(set(range(m + 1)) - S)
            cx = {v: i for i, v in enumerate(used)}
            # data kept: condensed edges with debts, and |S|
            data = [(cx[a], cx[b], sum(1 for s in S if s < a or s > b)) for a, b, _ in P[:t + 1]]
            adj = {}
            for a, b, d in data:
                adj.setdefault(a, []).append((b, len(S) - d))
                adj.setdefault(b, []).append((a, -(len(S) - d)))
            lam = {0: 0}; stack = [0]
            while stack:
                u = stack.pop()
                for w, delta in adj.get(u, []):
                    if w not in lam:
                        lam[w] = lam[u] + delta; stack.append(w)
            rec = [c + lam[c] for c in range(len(used))]
            checks += 1; good += (rec == used)
    print(f"n={n}: (placement,time) pairs {checks}; true labels recovered from condensed tree + debts in {good}")

for a in sys.argv[1:]: main(int(a))
