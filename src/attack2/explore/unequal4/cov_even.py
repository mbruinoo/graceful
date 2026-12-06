# cov_even.py -- exact Deal-Lemma coverage for the even-J skeleton (Thm 22.13-22.15 cores): sizes >= 2.
import sys
from itertools import combinations_with_replacement as cwr
from coverage import is_dm, distinct_perms
def skel_shifts(J):
    S = [v for v in range(-(J - 1), J, 2) if v not in (-1, 3)] + [0, 2]
    return sorted(S)
def windows_ok(sz):
    vs = sorted(set(sz), reverse=True); N = 0
    for v in vs:
        N += sz.count(v)
        if not (N == 1 or (N % 2 == 0 and N >= 4)): return False
    return True
J, hi = int(sys.argv[1]), int(sys.argv[2]); t = skel_shifts(J)
tot = cov = win = 0; miss = []
for sz in cwr(range(hi, 1, -1), J):
    sz = list(sz); tot += 1; inc = [x - 2 for x in sz]; found = False
    for d in distinct_perms(inc):
        if sum(a * b for a, b in zip(d, t)) != 0: continue
        if is_dm(tuple(sorted(t[i] for i in range(J) for _ in range(d[i])))): found = True; break
    cov += found; w = windows_ok(sz); win += w
    assert found or not w
    if not found: miss.append(sz)
print("J=%d skeleton shifts %s; sizes 2..%d: %d vectors, Deal Lemma covers %d, windows rule covers %d" % (J, t, hi, tot, cov, win))
print("covered but not by windows:", [sz for sz in cwr(range(hi,1,-1),J) if list(sz) not in miss and not windows_ok(list(sz))][:30])
