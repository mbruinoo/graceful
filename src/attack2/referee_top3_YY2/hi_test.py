#!/usr/bin/env python3
"""Independent checker; F2 for m<=MMAX; N3 correspondence blocks from CP(m,0) pairs; hole insertion on
enumerated split blocks (files split_*.txt from enum3) and at the top split of F2/CP blocks."""
import sys, random, glob
sys.dont_write_bytecode = True

def ok(m, k, legs):
    if len(legs) != k: return False
    R = list(range(m+1, m+3*k+1)); labs=[]; lens=[]
    for (a, b, c) in legs:
        L = (abs(a), abs(a-b), abs(b-c))
        if not (L[0] > L[1] > L[2]): return False
        labs += [a, b, c]; lens += L
    return sorted(labs) == R and sorted(lens) == R

def F2(m):
    legs = [(6*m+8-i, m+i, 3*m+3+2*i) for i in range(1, m+1)]
    legs += [(5*m+7, 2*m+1, 5*m+6), (3*m+4, 2*m+2, 3*m+3)]
    legs += [(7*m+7-j, 2*m+2+j, 3*m+4+2*j) for j in range(1, m)]
    legs += [(5*m+5, 3*m+2, 5*m+4)]
    return 2*m+2, legs

def cp_solutions(m, limit=None, rnd=None):
    n = 2*m+1; out = []; sig = [0]*(n+1); usedv = set(); useds = set()
    order = list(range(1, n+1))
    def rec(i):
        if limit and len(out) >= limit: return
        if i > n: out.append(sig[1:]); return
        cand = list(range(1, n+1))
        if rnd: rnd.shuffle(cand)
        for v in cand:
            s = i+v
            if v in usedv or s in useds or not (m+2 <= s <= 3*m+2): continue
            usedv.add(v); useds.add(s); sig[i] = v; rec(i+1); usedv.discard(v); useds.discard(s)
    rec(1); return out

def cpx(m):
    return [2*m+2-2*i for i in range(1, m+1)] + [2*m+1-2*t for t in range(m+1)]

def from_pair(m, s, t):   # N3 correspondence: b=m+i, c=2m+i+s(i), a=4m+1+i+t(i)
    return [(4*m+1+i+t[i-1], m+i, 2*m+i+s[i-1]) for i in range(1, 2*m+2)]

def is_split(legs, T):
    for leg in legs:
        for u, v in ((leg[0], leg[1]), (leg[1], leg[2])):
            big, sm = max(u, v), min(u, v); L = big-sm
            if (sm > T) + (L > T) != (big > T): return False
    return True

def insert(legs, T, ins):
    j = len(ins); f = lambda v: v+3*j if v > T else v
    return [tuple(f(x) for x in leg) for leg in legs] + list(ins)

if __name__ == "__main__":
    MMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 500
    bad = [m for m in range(1, MMAX+1) if not ok(m, *F2(m))]
    print("F2 m=1..%d:" % MMAX, "all valid" if not bad else bad[:10])
    # N3 correspondence, both directions on full CP sets for m<=4, random pairs for m<=25
    rnd = random.Random(1)
    for m in range(1, 5):
        S = cp_solutions(m)
        good = sum(ok(m, 2*m+1, from_pair(m, s, t)) for s in S for t in S)
        print("m=%d #CP=%d  pairs giving valid blocks: %d of %d" % (m, len(S), good, len(S)**2))
    for m in range(5, 10):
        S = cp_solutions(m, limit=3, rnd=rnd)
        assert all(ok(m, 2*m+1, from_pair(m, s, t)) for s in S for t in S), m
    for m in range(1, 301):
        s = [2*m+2-2*i for i in range(1, m+1)] + [2*m+1-2*t for t in range(m+1)]
        assert ok(m, 2*m+1, from_pair(m, s, s)), m
    print("random CP pairs m=5..9 and explicit CP solution m<=300: all valid blocks")
    # hole insertion on enumerated split blocks
    cpcache = {}
    ntest = 0; nfail = 0
    for fn in sorted(glob.glob("split_*.txt")):
        for line in open(fn):
            a, b = line.split('|'); v = list(map(int, a.split())); m, k = v[:2]
            legs = [tuple(v[2+3*i:5+3*i]) for i in range(k)]
            assert ok(m, k, legs)
            for T in map(int, b.split()):
                assert is_split(legs, T) and 2*k <= 3*(T-m)
                if T not in cpcache: cpcache[T] = cp_solutions(T, limit=2)
                S = cpcache[T]
                inserts = [F2(T)[1], from_pair(T, S[0], S[-1])]
                for ins in inserts:
                    new = insert(legs, T, ins); ntest += 1
                    if not ok(m, k+len(ins), new): nfail += 1; print("FAIL", m, k, T, legs)
    # top split (plain stacking): F2 and CP blocks at offset m, insert at T = m+3k
    for m in range(1, 8):
        for (k, legs) in [F2(m), (2*m+1, from_pair(m, cpx(m), cpx(m)))]:
            T = m+3*k; assert is_split(legs, T)
            for ins in [F2(T)[1], from_pair(T, cpx(T), cpx(T))]:
                ntest += 1
                if not ok(m, k+len(ins), insert(legs, T, ins)): nfail += 1; print("FAIL top", m, k)
    print("hole insertions tested: %d, failures: %d" % (ntest, nfail))
    # negative control: a non-split T must break something
    line = open("split_m1k6.txt").readline(); a, b = line.split('|'); v = list(map(int, a.split()))
    legs = [tuple(v[2+3*i:5+3*i]) for i in range(6)]
    nons = [T for T in range(2, 19) if not is_split(legs, T)]
    broke = sum(not ok(1, 6+len(F2(T)[1]), insert(legs, T, F2(T)[1])) for T in nons)
    print("negative control: %d non-split T, insertion broke %d" % (len(nons), broke))
