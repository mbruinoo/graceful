"""Independent brute force for 'top blocks of k legs of length 2 at offset m' and splits.
usage: python3 splitcheck.py MMAX KMAX   (enumerates all blocks for 1<=m<=MMAX, 1<=k<=KMAX)
Direct from the definition: pick the inner set I (k labels of m+1..m+2k); outer set O is the
complement; inner+diff must also partition the labels, so diff set = O; so a block is a
bijection o -> i(o) from O to I with |i-o| in O, all diffs distinct, |i-o| < i."""
import sys, itertools

def blocks(m, k):
    L = list(range(m+1, m+2*k+1)); Ls = set(L)
    res = []
    for I in itertools.combinations(L, k):
        Is = set(I); O = [x for x in L if x not in Is]; Os = set(O)
        # quick necessary: smallest label m+1 is never inner? (diff<inner) -- just let search decide
        legs = []
        usedI = set(); usedD = set()
        def rec(idx):
            if idx == k:
                res.append(tuple(legs)); return
            o = O[idx]
            for i in I:
                if i in usedI: continue
                d = abs(i-o)
                if d >= i or d not in Os or d in usedD: continue
                usedI.add(i); usedD.add(d); legs.append((i, o))
                rec(idx+1)
                legs.pop(); usedI.discard(i); usedD.discard(d)
        rec(0)
    return res

def is_block(legs, m):
    k = len(legs); Ls = set(range(m+1, m+2*k+1))
    ins = [i for i, o in legs]; outs = [o for i, o in legs]; ds = [abs(i-o) for i, o in legs]
    return (set(ins)|set(outs) == Ls and len(set(ins)|set(outs)) == 2*k and
            set(ins)|set(ds) == Ls and len(set(ins)|set(ds)) == 2*k and
            all(abs(i-o) < i for i, o in legs))

def eq(i, o):
    d = abs(i-o)
    return (i, d, o) if o > i else (o, d, i)   # a+b=c

def is_split(legs, T):
    for i, o in legs:
        a, b, c = eq(i, o)
        if (a > T) + (b > T) != (c > T): return False
    return True

def splits(legs, m):
    k = len(legs)
    return [T for T in range(m+1, m+2*k) if is_split(legs, T)]

def insert(S, m, T, H):
    j = len(H)
    sh = lambda x: x + 2*j if x > T else x
    return tuple((sh(i), sh(o)) for i, o in S) + tuple(H)

if __name__ == "__main__":
    MM, KM = int(sys.argv[1]), int(sys.argv[2]); KMIN = int(sys.argv[3]) if len(sys.argv)>3 else 1
    for m in range(1, MM+1):
        for k in range(KMIN, KM+1):
            B = blocks(m, k)
            assert all(is_block(b, m) for b in B)
            nsp = 0; minslack = None; viol = 0; tight = 0
            for b in B:
                sp = splits(b, m)
                nsp += len(sp)
                for T in sp:
                    if 2*(T-m) < k: viol += 1
                    s = 2*(T-m) - k
                    if minslack is None or s < minslack: minslack = s
            print(f"m={m} k={k} 2m+1<=k:{k>=2*m+1} blocks={len(B)} (block,split) pairs={nsp} violations_of_T>=m+k/2={viol} min(2(T-m)-k)={minslack}", flush=True)
