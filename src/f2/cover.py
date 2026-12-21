#!/usr/bin/env python3
"""cover.py KIND J LMAX NMAX: for each stem length L, the (a, b) of the star / hook shape covered for ALL larger sizes by cloning (clone lemma) from buildable self-served base lines on at most NMAX dots.
A base (a0, b0) with types (ta, tb) covers a0 + ta*N, b0 + tb*N (s: step 1, p: step 2, c: step 0). Prints the uncovered (a, b) with a, b <= 40, summarised."""
import sys, subprocess
from names import tree
K, J, LM, NM = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]); X = 40; CH = {1: 's', 2: 'p', 99: 'c'}; ST = {'s': 1, 'p': 2, 'c': 99}
LO = int(sys.argv[5]) if len(sys.argv) > 5 else 1
rows = []
for L in range(LO, LM+1):
    e = 3 if K == "star" else 5
    for a in range(1, 9):
        for b in range(a if K == "star" else 1, 15):
            if J+L+e-1+1+a+b-0 <= NM: rows.append((L, a, b, tree(K, J, a, b, L)))
inp = "".join("%d,%d,%d %s\n" % r for r in rows)
out = subprocess.run(["out/ssc"], input=inp, capture_output=True, text=True).stdout
cov = {L: set() for L in range(LO, LM+1)}; base = {L: [] for L in cov}; seen = {L: set() for L in cov}; prof = {}
for l in out.splitlines():
    L, a, b = map(int, l.split()[0].split(",")); seen[L].add((a, b))
    if "CAPPED" in l: continue
    for p in l.split(" | ")[1:]: prof.setdefault((L, a, b), []).append([q.split(".") for q in p.split(",")])
for (L, a, b) in sorted(prof, key=lambda k: (k[0], k[1]+k[2], k)):
    for p in prof[L, a, b]:
        opts = []
        if K == "star":
            c = [(int(q[1]), ST[q[2]]) for q in p]; ways = [c, c[::-1]]; opts = [w for w in ways if (w[0][0], w[1][0]) == (a, b)]
        else:
            top = min(int(q[0]) for q in p); hi = [q for q in p if int(q[0]) == top]; lo = [q for q in p if int(q[0]) == top+1]
            if len(lo) != 1 or len(hi) != 2: continue
            for A, d in ([hi, hi[::-1]] if a != 1 else []):  # a = 1: A and d cannot be told apart here; use bases.py
               
                if int(A[1]) == a and int(d[1]) == 1 and int(lo[0][1]) == b : opts.append([(a, ST[A[2]]), (b, ST[lo[0][2]])])
        for (a0, ta), (b0, tb) in opts:
            new = {(u, w) for u in range(a0, X+1, ta) for w in range(b0, X+1, tb)}
            if K == "star": new |= {(w, u) for u, w in new}
            if not new <= cov[L]: base[L].append("(%d%s,%d%s)" % (a0, CH[ta], b0, CH[tb])); cov[L] |= new
for L in cov:
    un = sorted((a, b) for a in range(1, X+1) for b in range(a if K == "star" else 1, X+1) if (a, b) not in cov[L])
    big = [u for u in un if max(u) > 20]; rs = {}
    for a, b in big: rs.setdefault(a, []).append(b)
    print("%s j=%d L=%d: bases %s\n     uncovered small: %s\n     uncovered beyond 20: %s" % (K, J, L, " ".join(base[L]), [u for u in un if max(u) <= 20][:40], {a: (v[:3], len(v)) for a, v in list(rs.items())[:8]}))
