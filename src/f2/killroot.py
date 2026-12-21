#!/usr/bin/env python3
"""killroot.py NMAX: the trees of src/mine/universal.py with at most NMAX (<= 24) dots and H(5;1,4), H(5;1,8) with two spares, rooted at each leaf: a buildable line with every other leaf last (up to symmetry)?"""
import sys, subprocess
from names import tree
from anyroot_lib import enc, adjs, adjt
T = [l.split("\t") for l in subprocess.run(["python3", "../mine/universal.py", "70"], capture_output=True, text=True).stdout.splitlines()]
Q = [(k, adjs(t)) for k, n, t in T if int(n) <= int(sys.argv[1])] + [("H(5;1,4)", adjt(tree("hook", 2, 1, 4, 5))), ("H(5;1,8)", adjt(tree("hook", 2, 1, 8, 5)))]
W = {}
for k, A in Q:
    for r in A:
        if len(A[r]) == 1: W.setdefault(enc(A, r), k)
p = subprocess.Popen(["out/lfam"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True); p.stdin.write("\n".join(W)); p.stdin.close(); res = {k: [0, 0, 0] for k, _ in Q}
for k in W.values(): res[k][0] += 1
for l in p.stdout:
    k = W[l.split()[0]]; res[k][1] += 1; res[k][2] += "CAPPED" not in l and " orb 0 " not in l
print("trees", len(res), "| some leaf root works:", sum(v[2] > 0 for v in res.values()), "| others (leaf roots, finished, working):", {k: v for k, v in res.items() if not v[2]})
