# Seams of the M = 1 bases of Theorem 20.11 (Lemma 20.10).
from lib23 import m1_base, seams, check
bad = []
for J in range(7, 404):
    if J % 4 not in (2, 3) or J < 7 or J == 6: continue
    if J % 4 == 2 and J < 10: continue
    st = m1_base(J); assert check(st) is None
    ss = seams(st)
    if J % 4 == 3:
        k = (J - 1) // 2
        want = sorted(t for t in range(-(k+1), k+1) if t != -(k-1))
        ok = len(ss) == 1 and ss[0][0] == 2*J-1 and ss[0][1] == J-1 and len(ss[0][2]) == J \
             and sorted(s[1] - J for s in st) == want
    else:
        ok = ss == []
    if not ok: bad.append(J)
print("J = 7..403 (2,3 mod 4): mismatches", bad)
