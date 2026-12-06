# g3b.py -- Goal 3: vectors containing a hub of size 1, deal lemma with the stored q = 1 core (exact).
import sys
from g3 import *
from cover import vectors
J, H = int(sys.argv[1]), int(sys.argv[2])
C = [C for C in load(E + "stems3/certs_A4.jsonl") if C["J"] == J][0]
tot = ok = 0; miss = []
for v in vectors(J, 1, H):
    if 1 not in v: continue
    tot += 1; a = reach(C, v)
    if a:
        assert build_and_check(C, a) is True; ok += 1
    else: miss.append(v)
print("J=%d sizes 1..%d with a 1: %d vectors, reached %d; not reached: %s" % (J, H, tot, ok, miss))
