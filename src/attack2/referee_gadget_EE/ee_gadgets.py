# ee_gadgets.py -- verify every certificate in gadgets_16.jsonl.gz and completeness of the list.
import gzip, json, sys
from collections import Counter
from itertools import combinations
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from ee_lib import Q, dbl

path = sys.argv[1] if len(sys.argv) > 1 else '/home/user/graceful/src/attack2/explore/unequal4b/gadgets_16.jsonl.gz'
N = 16
want = set()
for a, b in combinations(range(1, N + 1), 2): want.add(('T', (a, b)))
for a, b, c in combinations(range(1, N + 1), 3): want.add(('W', (a, b, c)))
for b in range(1, N + 1):
    for c in range(1, N + 1):
        if (b, c) != (1, 1): want.add(('L', tuple(sorted((b, c, c)))))
print("wanted gadgets:", len(want))
got = {}; bad = 0; nline = 0
for line in gzip.open(path, 'rt'):
    nline += 1
    d = json.loads(line); O = tuple(sorted(d['O'])); rho = d['rho']; D = len(rho)
    ok = sorted(rho) == list(range(1, D + 1))
    jm = Counter(rho[i] - (i + 1) for i in range(D))
    ok = ok and jm == dbl(Q(O)) and D == 2 * sum(O)
    # kind consistent with O
    kd = d['kind']
    if kd == 'T': ok = ok and len(O) == 2 and O[0] < O[1]
    if kd == 'W': ok = ok and len(O) == 3 and len(set(O)) == 3
    if kd == 'L': ok = ok and len(O) == 3 and len(set(O)) <= 2 and O != (1, 1, 1)
    if not ok: bad += 1; print("BAD", d)
    got[(kd, O)] = got.get((kd, O), 0) + 1
# an L key (b,c,c) with b<c sorted is (b,c,c); with b>c it is (c,c,b): both sorted tuples are what `want` holds
print("lines", nline, "bad", bad, "distinct", len(got), "dups", sum(v - 1 for v in got.values()))
print("missing", sorted(want - set(got))[:20], len(want - set(got)))
print("extra", sorted(set(got) - want)[:20], len(set(got) - want))
