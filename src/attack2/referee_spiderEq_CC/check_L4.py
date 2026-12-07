"""Referee CC: re-implementation of the L = 4 deal formulas from the text of
src/attack2/explore/spiderEq/REPORT.md, checked from the definition of a valid
deal (centre 0; labels 1..m once; lengths 1..m once; lengths strictly
decreasing outward along every leg).  Usage: python3 check_L4.py [AMAX]"""
import sys

def even(a):
    m = 8*a + 16
    legs = []
    for u in range(1, a+1):
        legs.append(([4*a+9+u, 4*a+7-u, 3*a+5-u, 2*u+1],
                     [4*a+9+u, 2*u+2, 3*a+7+u, 3*a+6-u]))
    for v in range(1, a+2):
        legs.append(([7*a+14+v, 7*a+13-v, 6*a+11-v, 2*v],
                     [7*a+14+v, 2*v+1, 6*a+12+v, 6*a+12-v]))
    legs.append(([4*a+9, 4*a+7, 3*a+5, 2*a+3], [4*a+9, 2, 3*a+7, 5*a+10]))
    legs.append(([7*a+14, 7*a+13, 6*a+11, 3*a+6], [7*a+14, 1, 6*a+12, 3*a+6]))
    legs.append(([m, m//2, m//4, 1], [m, m//2, m//4, m//4+1]))
    return 2*a+4, m, legs

def odd(a):
    m = 8*a + 20
    legs = []
    for u in range(1, a+1):
        legs.append(([7*a+19+u, 7*a+16-u, 6*a+13-u, 2*u+1],
                     [7*a+19+u, 2*u+3, 6*a+16+u, 6*a+15-u]))
    for v in range(1, a+2):
        legs.append(([4*a+11+v, 4*a+9-v, 3*a+7-v, 2*v],
                     [4*a+11+v, 2*v+2, 3*a+9+v, 3*a+9-v]))
    legs.append(([7*a+17, 7*a+16, 6*a+14, 6*a+13], [7*a+17, 1, 6*a+15, 2]))
    legs.append(([7*a+18, 3*a+7, 2*a+5, 2*a+3], [7*a+18, 4*a+11, 2*a+6, 3]))
    legs.append(([7*a+19, 4*a+10, 2*a+4, 1], [7*a+19, 3*a+9, 5*a+13, 5*a+14]))
    legs.append(([8*a+20, 6*a+15, 4*a+11, 4*a+9], [8*a+20, 2*a+5, 6*a+16, 2*a+7]))
    return 2*a+5, m, legs

def small(K):
    if K == 1:   # labels not given in the report; derived: 0,4,1,3,2
        return 1, 4, [([4, 3, 2, 1], [4, 1, 3, 2])]
    if K == 2:
        return 2, 8, [([7, 6, 5, 4], [7, 1, 6, 2]), ([8, 3, 2, 1], [8, 5, 3, 4])]
    if K == 3:
        return 3, 12, [([10, 9, 8, 6], [10, 1, 9, 3]), ([11, 5, 4, 2], [11, 6, 2, 4]),
                       ([12, 7, 3, 1], [12, 5, 8, 7])]

def check(K, m, legs):
    """Check from the definition, using the labels only; then check that the
    report's numbers are the lengths the labels produce."""
    if len(legs) != K or any(len(l) != 4 or len(n) != 4 for n, l in legs):
        return "shape"
    if m != 4*K:
        return "m"
    seenL = bytearray(m+1); seenN = bytearray(m+1)
    for nums, labs in legs:
        prev, prevlen = 0, None
        for n, x in zip(nums, labs):
            if not (1 <= x <= m) or seenL[x]: return "label %d" % x
            seenL[x] = 1
            ln = abs(x - prev)
            if ln != n: return "number/label mismatch"
            if seenN[ln]: return "length %d twice" % ln
            seenN[ln] = 1
            if prevlen is not None and not ln < prevlen: return "not decreasing"
            prev, prevlen = x, ln
    return None   # m labels and m lengths, all distinct and in [1,m] => each once

if __name__ == "__main__":
    AMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
    for K in (1, 2, 3):
        r = check(*small(K)); assert r is None, (K, r)
    for a in range(AMAX+1):
        for f in (even, odd):
            r = check(*f(a))
            assert r is None, (f.__name__, a, r)
    print("ok: K=1,2,3 and every a in 0..%d (K = 4..%d)" % (AMAX, 2*AMAX+5))
