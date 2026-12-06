# verify_rules.py -- Theorems U.5-U.7 built row by row (no search) and checked against the tree definition
# with lib.check.  Usage: python3 verify_rules.py [seed]
import sys, random
from itertools import combinations_with_replacement as cwr
from collections import Counter
from lib import *
from rules import *
rnd = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
stats = Counter()
def run(C, sizes, rows, tag):
    a = concat(rows)
    m, E, got = deal(C, assign=a)
    res = check(C["J"], 4, sizes, m, E)
    stats[(tag, res is True)] += 1
    if res is not True: print("FAIL", tag, C["J"], sizes, res)

q1 = stored("stems3/certs_A4.jsonl")
# --- odd J: exhaustive small, then random large ---
def odd_core(J): return q1[3] if J == 3 else core_odd(J)
for J, hi in ((3, 12), (5, 9), (7, 6), (9, 5), (11, 4), (13, 4)):
    C = odd_core(J); q = C["q"]; k = (J - 1) // 2
    for sz in cwr(range(hi, q - 1, -1), J):
        sz = list(sz); r = odd_rule(sz, q, k)
        if r is None: continue
        run(C, sz, odd_rows(C, r[2]), "U6-exh")
        if odd_window_rule(sz): stats[("U5-subset", True)] += 1
for _ in range(400):
    J = rnd.choice(range(5, 302, 2)); k = (J - 1) // 2; C = core_odd(J)
    vals = rnd.sample(range(2, 40), rnd.randint(1, min(6, k + 1)))
    pairs = [rnd.choice(vals) for _ in range(k)]
    c = rnd.choice(vals) + rnd.randint(0, 12)
    sz = [c] + pairs + pairs
    r = odd_rule(sz, 2, k)
    if r is None: stats["U6-rand-not-eligible"] += 1; continue
    run(C, sz, odd_rows(C, r[2]), "U6-rand")
# --- U.6* (half-space groups) ---
for J, hi in ((3, 12), (5, 9), (7, 6), (9, 5), (11, 4)):
    C = odd_core(J); q = C["q"]; k = (J - 1) // 2
    for sz in cwr(range(hi, q - 1, -1), J):
        sz = list(sz); r = star_rule(sz, q, k)
        if r: run(C, sz, [interleave(C, *r)], "U6*-exh")
for _ in range(400):
    J = rnd.choice(range(5, 202, 2)); k = (J - 1) // 2; C = core_odd(J)
    vals = rnd.sample(range(2, 40), rnd.randint(1, min(6, k + 1)))
    pairs = [rnd.choice(vals) for _ in range(k)]
    sz = [rnd.choice(range(2, 12))] + pairs + pairs
    r = star_rule(sz, 2, k)
    if r is None: stats["U6*-rand-not-eligible"] += 1; continue
    run(C, sz, [interleave(C, *r)], "U6*-rand")
# --- even J skeleton cores: windows rule ---
ev = stored("a4even/certs_A4even.jsonl")
evc = {}
for J in range(8, 401, 2):
    C = ev.get(J) or core_even(J)
    if C: evc[J] = C
print("even cores available:", len(evc), "J in", min(evc), "..", max(evc))
for J in (8, 14, 16):
    C = evc[J]
    for sz in cwr(range(4, 1, -1), J):
        sz = list(sz)
        if even_window_rule(sz): run(C, sz, even_rows(C, sz), "U7-exh")
for _ in range(300):
    J = rnd.choice(sorted(evc)); C = evc[J]
    # random chain of window sizes
    Ns = sorted(set([J] + [rnd.choice([1] + list(range(4, J + 1, 2))) for _ in range(rnd.randint(0, 4))]))
    vals = sorted(rnd.sample(range(2, 30), len(Ns)), reverse=True)
    sz = []; prev = 0
    for N, v in zip(Ns, vals): sz += [v] * (N - prev); prev = N
    assert even_window_rule(sz)
    run(C, sz, even_rows(C, sz), "U7-rand")
for k_, v in sorted(stats.items(), key=str): print(k_, v)
