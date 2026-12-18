#!/usr/bin/env python3
"""Leaf repair counted in bracket slides (the notebook's home notation). Start from a graceful line of T, written as
the vector "where each bracket starts"; append 0 for the new wall-to-wall bracket (that is T plus a leaf on the dot at
slot 0); then find the fewest brackets that must slide to get T plus a leaf on dot v instead. The mirrored line is
tried too and the smaller answer kept. Exact up to J (leafslide.cpp).
  python3 leafslide.py N SEED_FROM SEED_TO J [LEAVES] [JOBS]   random trees as in leafsweep.py; needs ./leafnear ./leafslide
"""
import sys, os, subprocess, random
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
here = os.path.dirname(os.path.abspath(__file__))
N, A, B, J = (int(x) for x in sys.argv[1:5]); L = int(sys.argv[5]) if len(sys.argv) > 5 else 10; JOBS = int(sys.argv[6]) if len(sys.argv) > 6 else 4
def run(prog, args, inp): return subprocess.run([os.path.join(here, prog)] + args, input=inp, capture_output=True, text=True).stdout.strip().split("\n")
def vec(E, s):
    q = {abs(s[a] - s[b]): min(s[a], s[b]) for a, b in E}; assert len(q) == len(E); return [q[k] for k in range(1, len(E) + 1)]
def one(seed):
    r = random.Random(seed * 100003 + N); E = [(r.randrange(i), i) for i in range(1, N)]; s = list(range(N)); r.shuffle(s)
    line = None
    for t in range(6):
        o = run("leafnear", [str(4000000 * (t + 1) * max(1, N // 40)), "4", str(seed + t)], "%d\n" % N + "".join("%d %d\n" % e for e in E) + " ".join(map(str, s)) + "\n")
        if o[0] != "none": line = [int(x) for x in o[1].split()]; break
    if line is None: return ["N=%d seed %d: no graceful line found, skipped" % (N, seed)], []
    rows, res = [], []
    for v in r.sample(range(N), min(L, N)):
        best = None
        for ln in (line, [N - 1 - x for x in line]):
            q = vec(E, ln) + [0]
            o = run("leafslide", [str(J)], "%d\n" % (N + 1) + "".join("%d %d\n" % e for e in E + [(v, N)]) + " ".join(map(str, q)) + "\n")[0]
            if not o.startswith("more") and (best is None or int(o.split()[0]) < int(best.split()[0])): best = o
        res.append(best.split()[0] if best else ">%d" % J)
        rows.append("N=%d seed %d leaf on %d (degree %d before): %s" % (N, seed, v, sum(v in e for e in E), best or "more than %d" % J))
    return rows, res
tally = Counter()
with ThreadPoolExecutor(JOBS) as ex:
    for rows, res in ex.map(one, range(A, B + 1)):
        print("\n".join(rows), flush=True); tally.update(res)
tot = sum(tally.values())
print("TALLY slides N=%d seeds %d..%d J=%d games %d: %s" % (N, A, B, J, tot, "  ".join("%s:%d" % (k, tally[k]) for k in sorted(tally, key=lambda x: (x[0] == ">", int(x.strip(">")))))))
