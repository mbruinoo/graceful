from itertools import combinations_with_replacement as cwr
from cons import *
certs = load_even_certs("../explore/a4even/certs_A4even.jsonl")
built = bad = 0
for J in range(14, 81, 2):
    for H in (3, 4) if J <= 30 else (3,):
        for sz in cwr(range(H, 1, -1), J):
            r = build_U7(J, list(sz), certs[J])
            if r is None: continue
            built += 1
            if full_check(J, list(sz), *r): bad += 1; print("FAIL", J, sz)
print("U.7 on every stored even core J=14..80: built", built, "bad", bad)
