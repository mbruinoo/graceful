# verify_consec.py -- Theorem 21.5 argument with the consecutive-shift cores (consec_cores.jsonl), exhaustive.
import json
from itertools import combinations_with_replacement as cwr
from collections import Counter
from lib import *
from rules import consec_rows
st = Counter()
for l in open("consec_cores.jsonl"):
    C = json.loads(l); J = C["J"]; q = C["q"]; hi = {4: 10, 5: 9, 6: 7}.get(J, 5)
    for sz in cwr(range(hi, q - 1, -1), J):
        sz = list(sz); rows = consec_rows(C, sz)
        if rows is None: continue
        m, E, _ = deal(C, assign=concat(rows)); r = check(J, 4, sz, m, E)
        st[(J, q, hi, r is True)] += 1
        if r is not True: print("FAIL", J, sz, r)
for k, v in sorted(st.items()): print("J=%d q=%d sizes %d..%d ok=%s: %d" % (k[0], k[1], k[1], k[2], k[3], v))
