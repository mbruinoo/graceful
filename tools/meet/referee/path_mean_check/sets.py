"""D, sets of lengths, shortest-first and the ratio remark, all trees of n nodes (first line of input = path)."""
import sys, subprocess
from common import *
exe = sys.argv[1]
for n in map(int, sys.argv[2:]):
    path = tuple((i, i+1) for i in range(n-1))
    ts = [path] + [t for t in trees(n) if canon(n, t) != canon(n, path)]
    inp = ""
    for t in ts:
        p = [0]*n
        for u, v in t: p[max(u, v)] = min(u, v)
        inp += f"{n} " + " ".join(map(str, p[1:])) + "\n"
    out = subprocess.run([exe], input=inp, capture_output=True, text=True, check=True).stdout.split("\n")
    full = 1 << (n-1)
    occ, miss = [], []
    for line in out[:len(ts)]:
        h = list(map(int, line.split()))
        sup = h[:]; sub = h[:]
        for b in range(n-1):
            for m in range(full):
                if not m >> b & 1: sup[m] += sup[m | 1 << b]
                else: sub[m] += sub[m ^ 1 << b]
        occ.append(sup)                                   # all of S occur
        miss.append([sub[(full-1) ^ S] for S in range(full)])  # none of S occur
    name = lambda S: [i+1 for i in range(n-1) if S >> i & 1]
    bad = [S for S in range(full) if any(o[S] < occ[0][S] for o in occ[1:])]
    notmax = [S for S in range(full) if any(o[S] > miss[0][S] for o in miss[1:])]
    longest = {j: sum(o[((1 << j)-1) << (n-1-j)] < occ[0][((1 << j)-1) << (n-1-j)] for o in occ[1:]) for j in range(1, n)}
    short = {j: sum(o[(1 << j)-1] < occ[0][(1 << j)-1] for o in occ[1:]) for j in range(1, n)}
    ends = sum(o[1 | 1 << (n-2)] < occ[0][1 | 1 << (n-2)] for o in occ[1:])
    L = lambda o, j: o[((1 << j)-1) << (n-1-j)]
    ratio = {j: sum(L(o, j+1)*L(occ[0], j) < L(occ[0], j+1)*L(o, j) for o in occ[1:]) for j in range(1, n-1)}
    print(f"n={n} trees={len(ts)}\n  sets where the path is not lowest: {len(bad)} of {full}", [name(S) for S in bad][:8],
          f"\n  trees below path on {{1,n-1}}: {ends}\n  sets where path is not highest for 'misses all': {len(notmax)}",
          f"\n  D by j: {longest}\n  shortest first by j: {short}\n  trees with ratio below path's, by j: {ratio}", flush=True)
