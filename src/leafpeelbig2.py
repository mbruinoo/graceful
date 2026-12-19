#!/usr/bin/env python3
"""Sampled peel test, direct search. Tree T on N dots (random, or SHAPE=path), sampled dots v; new leaf on v.
Looks for a graceful line of T+leaf that stays graceful when the leaf is lifted out (leafpeelsa), and re-checks it.
"none" is NOT a counterexample: the annealer gave up.
  python3 leafpeelbig2.py N SEED_FROM SEED_TO ITERS RESTARTS [DOTS] [JOBS]
"""
import sys, os, subprocess, random
from concurrent.futures import ThreadPoolExecutor
here = os.path.dirname(os.path.abspath(__file__))
N, A, B, IT, RS = (int(x) for x in sys.argv[1:6]); L = int(sys.argv[6]) if len(sys.argv) > 6 else 5; J = int(sys.argv[7]) if len(sys.argv) > 7 else 4
def job(a):
    seed, v, E = a
    E2 = E + [(v, N)]
    o = subprocess.run([os.path.join(here, "leafpeelsa"), str(IT), str(RS), str(seed * 1000 + v)], input="%d\n" % (N + 1) + "".join("%d %d\n" % e for e in E2), capture_output=True, text=True).stdout.split("\n")
    if o[0] != "ok": return seed, v, False
    lab = [int(x) for x in o[1].split()]; x = lab[N]; c = [y - (y > x) for y in lab]
    assert sorted(lab) == list(range(N + 1))
    assert len({abs(lab[a] - lab[b]) for a, b in E2}) == N and len({abs(c[a] - c[b]) for a, b in E}) == N - 1
    return seed, v, True
jobs = []
for seed in range(A, B + 1):
    r = random.Random(seed * 100003 + N); E = [(r.randrange(i), i) for i in range(1, N)]
    if os.environ.get("SHAPE", "") == "path": E = [(i - 1, i) for i in range(1, N)]
    for v in r.sample(range(N), min(L, N)): jobs.append((seed, v, E))
ok = 0; bad = []
with ThreadPoolExecutor(J) as ex:
    for seed, v, good in ex.map(job, jobs):
        ok += good
        if not good: bad.append((seed, v))
print("TALLY N=%d %s: peelable line found for %d of %d (tree, dot) pairs%s" % (N, os.environ.get("SHAPE", "random"), ok, len(jobs), "; search gave up on " + str(bad) if bad else ""), flush=True)
