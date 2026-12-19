#!/usr/bin/env python3
"""Sampled peel test on larger trees. For a tree T on N dots and sampled dots v: look for a graceful line of T
into which a new leaf on v slips by a gap insert with no repair. Tries up to R graceful lines of T (annealing,
different seeds). An unserved pair is NOT a counterexample: only R lines were tried.
  python3 leafpeelbig.py N SEED_FROM SEED_TO R [DOTS] [JOBS]      SHAPE=path as in leafsweep.py
"""
import sys, os, subprocess, random
from concurrent.futures import ThreadPoolExecutor
here = os.path.dirname(os.path.abspath(__file__))
N, A, B, R = (int(x) for x in sys.argv[1:5]); L = int(sys.argv[5]) if len(sys.argv) > 5 else 10; J = int(sys.argv[6]) if len(sys.argv) > 6 else 4
def inst(E, s): return "%d\n" % len(s) + "".join("%d %d\n" % e for e in E) + " ".join(map(str, s)) + "\n"
def fits(E, line, v):
    for g in range(N + 1):
        c = [x + 1 if x >= g else x for x in line]
        ds = {abs(c[a] - c[b]) for a, b in E}; ds.add(abs(c[v] - g))
        if len(ds) == N: return True
    return False
def one(seed):
    r = random.Random(seed * 100003 + N); E = [(r.randrange(i), i) for i in range(1, N)]
    if os.environ.get("SHAPE", "") == "path": E = [(i - 1, i) for i in range(1, N)]
    todo = set(r.sample(range(N), min(L, N))); need = len(todo); used = 0; found = 0
    for t in range(R * 3):
        if not todo or found == R: break
        s = list(range(N)); r.shuffle(s)
        o = subprocess.run([os.path.join(here, "leafnear"), str(4000000 * max(1, N // 40)), "4", str(seed * 1000 + t)], input=inst(E, s), capture_output=True, text=True).stdout.strip().split("\n")
        if o[0] == "none": continue
        line = [int(x) for x in o[1].split()]; found += 1
        for v in list(todo):
            if fits(E, line, v): todo.discard(v); used = found
    return seed, need, need - len(todo), found, used, sorted(todo)
tot = ok = 0
with ThreadPoolExecutor(J) as ex:
    for seed, need, got, found, used, left in ex.map(one, range(A, B + 1)):
        tot += need; ok += got
        print("N=%d seed %d: served %d of %d dots, lines tried %d, last useful line %d%s" % (N, seed, got, need, found, used, "  unserved " + str(left) if left else ""), flush=True)
print("TALLY N=%d %s: served %d of %d (tree, dot) pairs with at most %d lines each" % (N, os.environ.get("SHAPE", "random"), ok, tot, R))
