#!/usr/bin/env python3
"""triple.py: hooks (a, 1), L = 1, two spares: a line where A has its own clean single or pair and the two one-leaf dots are served by clean sets of at most 3 leaves that avoid A's leaves. Such a line clones to every larger a (step 1 or 2)."""
import subprocess, itertools, re, sys
sys.argv = ["x", "none"]; exec(open("bases.py").read().split("if sys.argv[1]")[0])
from names import tree
for a in range(1, 9):
    out = subprocess.run(["out/fam"], input="h %s\n" % tree("hook", 2, a, 1, 1), env={"SHOW": "1"}, capture_output=True, text=True).stdout; hit = {}
    for l in out.splitlines()[1:]:
        E = set()
        for p, q in re.findall(r"(\d+):\{([\d,]*)\}", l): E |= {tuple(sorted((int(p), int(z)))) for z in q.split(",")}
        E = tuple(sorted(E)); assert graceful(E); A = info(E); 
        lv = [y for y in A if len(A[y]) == 1 and y != 0]; h = [w for w in A if w and any(y in lv for y in A[w])]
        s = shape(A); me = [y for y in lv if s[3] in A[y]]; oth = [w for w in s[4:]]
        t = "s" if any(clean(E, [y], A) for y in me) else "p" if any(clean(E, D, A) for D in itertools.combinations(me, 2)) else None
        if not t: continue
        rest = [y for y in lv if y not in me]; sv = {}
        for k in (1, 2, 3):
            for D in itertools.combinations(rest, k):
                if clean(E, D, A):
                    for y in D: sv.setdefault(next(iter(A[y])), D)
        if all(w in sv for w in oth): hit.setdefault(t, []).append((" ".join("%d-%d" % e for e in E), [sv[w] for w in oth], l.strip()[0]))
    print("a=%d lines %d" % (a, len(out.splitlines())-1), {t: len(v) for t, v in hit.items()}, [v[0] for v in hit.values()])
