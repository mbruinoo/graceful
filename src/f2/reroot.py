#!/usr/bin/env python3
"""reroot.py EDGES...: for each tree (v first, edges 0-1 ..) and each root up to symmetry: buildable lines with the root on slot 0 (class A, out/lfam), universal lines, leaf kinds ever last. At most 24 dots."""
import sys, subprocess
def adj(t):
    A = {}
    for e in t.split(): a, b = map(int, e.split("-")); A.setdefault(a, []).append(b); A.setdefault(b, []).append(a)
    return A
def enc(A, r, p=-1): return "(" + "".join(sorted(enc(A, y, r) for y in A[r] if y != p)) + ")"
def spider(j, *legs):
    E = []; n = 1
    for l in [1]*j+list(legs):
        p = 0
        for _ in range(l): E.append("%d-%d" % (p, n)); p = n; n += 1
    return " ".join(E)
def D(j, a, b, L):
    E = ["0-%d" % (i+1) for i in range(j)]; n = j+1; p = 0
    for _ in range(L): E.append("%d-%d" % (p, n)); p = n; n += 1
    for k in (a, b):
        h = n; E.append("%d-%d" % (p, h)); n += 1
        for _ in range(k): E.append("%d-%d" % (h, n)); n += 1
    return " ".join(E)
T = {"legs415": spider(2, 4, 15), "legs515": spider(2, 5, 15), "D5_1_11": D(2, 1, 11, 5)}[sys.argv[1]]
A = adj(T); k, m = int(sys.argv[2]), int(sys.argv[3]); R = {}
for r in A: R.setdefault(enc(A, r), r)
items = sorted(R.items(), key=lambda z: z[1])[k::m]
def dist(r):
    q = [r]; d = {r: 0}
    for x in q:
        for y in A[x]:
            if y not in d: d[y] = d[x]+1; q.append(y)
    return d[0]
name = {t: (r, dist(r), len(A[r])) for t, r in items}
p = subprocess.Popen(["out/lfam"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True); p.stdin.write("\n".join(name)); p.stdin.close()
for l in p.stdout:
    w = l.split(); r, d, g = name[w[0]]
    print(sys.argv[1], "root dot", r, "distance from v", d, "degree", g, "|", "CAPPED" if "CAPPED" in l else "lines %s universal %s kinds %s last %s (root's own leaves not counted as last)" % (w[4], w[6], l.split(" LASTorbits ")[0].split()[-1], l.split("LASTorbits ")[1].split()[0]), flush=True)
