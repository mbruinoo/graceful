"""Negative control for direct_check: random label transpositions of valid
constructions must be rejected unless they swap two leaves of one hub."""
import json, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lemma import construct, direct_check
D = "/home/user/graceful/src/attack2/explore/stems3/"
random.seed(1); tried = rej = 0
for fn in ["certs_A3.jsonl", "certs_A4.jsonl", "certs_A3q1.jsonl"]:
    for line in open(D + fn):
        d = json.loads(line)
        J, A, q, tau, beta = d["J"], d["A"], d["q"], d["tau"], d["beta"]
        core = [(p, [(bool(s), c) for s, c in lv], de) for p, lv, de in d["core"]]
        for M in (q, q + 1, q + 3):
            m, e, stems = construct(J, A, q, tau, beta, core, M)
            sib = {}
            for labs, lv in stems:
                for x in lv: sib[x] = labs[-1]
            for _ in range(30):
                a, b = random.sample(range(m + 1), 2)
                if a in sib and b in sib and sib[a] == sib[b]: continue
                f = lambda x: b if x == a else a if x == b else x
                e2 = [(f(x), f(y)) for x, y in e]
                tried += 1; rej += direct_check(J, A, M, m, e2) is not None
print("swaps tried", tried, "rejected", rej)
