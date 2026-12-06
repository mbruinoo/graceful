# Coordinator: computer-found cores for J = 2k, k = 10 mod 12 (the class without a pairing formula).
# usage: python3 -B store_k10.py k1 k2 ...   appends to certs_k10.jsonl after checking with coord_core.ok
import sys, json, time
sys.path.insert(0, '../stems3')
from coord_core import ok
import resP, construct
for k in map(int, sys.argv[1:]):
    t = time.time(); P = resP.solve(k, secs=900)
    if not P: print(k, 'no solution in time', flush=True); continue
    c = construct.core(2*k, P)
    C = {"J": 2*k, "A": 4, "q": 2, "core": [[[u1, b2, u3, b4], [[True, x] for x in lv], d] for u1, b2, u3, b4, lv, d in c]}
    good = all(ok(C, M) for M in (2, 3, 4, 7))
    print(k, 'ok' if good else 'BAD', round(time.time()-t, 1), flush=True)
    if good: open('certs_k10.jsonl', 'a').write(json.dumps(C) + '\n')
