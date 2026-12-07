import sys
sys.dont_write_bytecode = True

def check(legs, m):
    """from the definition: labels = lengths = m+1..m+3k exactly once, L1>L2>L3>0"""
    k = len(legs); N = m + 3*k
    labs = []; lens = []
    for (a, b, c) in legs:
        L1, L2, L3 = a, abs(a-b), abs(b-c)
        if not (L1 > L2 > L3 > 0): return "order"
        labs += [a, b, c]; lens += [L1, L2, L3]
    tgt = list(range(m+1, N+1))
    if sorted(labs) != tgt: return "labels"
    if sorted(lens) != tgt: return "lengths"
    return None

def O(m, t):
    L = []
    for i in range(1, m+1):
        L.append((6*m+3+5*t-i, m+t+i, 4*m+2+3*t-i))
    for i in range(1, m+t):
        L.append((7*m+2+6*t-i, 2*m+2+2*t+i, 5*m+1+4*t-i))
    for j in range(1, t+1):
        L.append((5*m+4*t+1+j, 2*m+2*t+2-j, m+j))
    L.append((7*m+6*t+2, 2*m+2*t+2, 5*m+4*t+1))
    L.append((7*m+6*t+3, 2*m+t+1, 5*m+5*t+2))
    return L

def F1(m):
    # README/report: k=2m+1
    K = 2*m+1
    d = lambda x: -x-m if x <= 0 else m+1-x
    return [(4*m+2+x+K, 2*m+1+d(x), 4*m+2+x) for x in range(-m, m+1)]

def F2(m):
    L = [(6*m+8-i, m+i, 3*m+3+2*i) for i in range(1, m+1)]
    L += [(5*m+7, 2*m+1, 5*m+6), (3*m+4, 2*m+2, 3*m+3), (5*m+5, 3*m+2, 5*m+4)]
    L += [(7*m+7-j, 2*m+2+j, 3*m+4+2*j) for j in range(1, m)]
    return L

def L4(m):
    return ([(5*m+9+2*i, m+2+i, 4*m+7-i) for i in range(1, m+1)] +
            [(5*m+8+2*i, 2*m+4+i, 5*m+8-i) for i in range(1, m+1)] +
            [(7*m+11, 4*m+7, 3*m+6), (5*m+9, m+2, 5*m+8), (7*m+10, 3*m+5, 2*m+3), (7*m+12, 2*m+4, m+1)])

def L6(m):
    return ([(5*m+14+2*i, m+2+i, 4*m+8-i) for i in range(1, m+1)] +
            [(5*m+13+2*i, 2*m+4+i, 5*m+13-i) for i in range(1, m+2)] +
            [(4*m+11, 3*m+6, 2*m+3), (7*m+16, 4*m+10, 5*m+14), (5*m+13, m+1, 4*m+9),
             (7*m+17, 4*m+8, 3*m+7), (7*m+18, 2*m+4, m+2)])

def L8(m):
    return ([(5*m+19+2*i, 2*m+6+i, 5*m+15-i) for i in range(1, m+1)] +
            [(5*m+16+2*i, m+2+i, 4*m+10-i) for i in range(1, m+3)] +
            [(7*m+22, 4*m+12, 5*m+19), (7*m+23, 4*m+11, 5*m+16), (5*m+17, 2*m+6, 3*m+7),
             (7*m+21, 4*m+13, 5*m+15), (4*m+14, m+1, 4*m+10), (7*m+24, 2*m+5, m+2)])

def shift(legs):  # not needed; offsets handled by construction
    return legs

def stack(m, t):
    """F1(m) at offset m, then at offset M=7m+3: F1(M) if t==0 else O(M,t)"""
    M = m + 3*(2*m+1)
    assert M == 7*m+3
    top = F1(M) if t == 0 else O(M, t)
    return F1(m) + top

def rng(a, b, s=1):
    return list(range(a, b+1, s)) if b >= a else []

def claimed_O(m, t):
    """the written bookkeeping, as sets per piece/slot; returns list of (name, claimed, actual)"""
    P1 = [(6*m+3+5*t-i, m+t+i, 4*m+2+3*t-i) for i in range(1, m+1)]
    P2 = [(7*m+2+6*t-i, 2*m+2+2*t+i, 5*m+1+4*t-i) for i in range(1, m+t)]
    Q = [(5*m+4*t+1+j, 2*m+2*t+2-j, m+j) for j in range(1, t+1)]
    T1 = (7*m+6*t+2, 2*m+2*t+2, 5*m+4*t+1); T2 = (7*m+6*t+3, 2*m+t+1, 5*m+5*t+2)
    sg = lambda L, f: sorted(f(x) for x in L)
    out = []
    out.append(("Q x3", rng(m+1, m+t), sg(Q, lambda x: x[2])))
    out.append(("P1 x2", rng(m+t+1, 2*m+t), sg(P1, lambda x: x[1])))
    out.append(("Q x2", rng(2*m+t+2, 2*m+2*t+1), sg(Q, lambda x: x[1])))
    out.append(("P2 x2", rng(2*m+2*t+3, 3*m+3*t+1), sg(P2, lambda x: x[1])))
    out.append(("P1 x3", rng(3*m+3*t+2, 4*m+3*t+1), sg(P1, lambda x: x[2])))
    out.append(("P2 x3", rng(4*m+3*t+2, 5*m+4*t), sg(P2, lambda x: x[2])))
    out.append(("Q x1", rng(5*m+4*t+2, 5*m+5*t+1), sg(Q, lambda x: x[0])))
    out.append(("P1 x1", rng(5*m+5*t+3, 6*m+5*t+2), sg(P1, lambda x: x[0])))
    out.append(("P2 x1", rng(6*m+5*t+3, 7*m+6*t+1), sg(P2, lambda x: x[0])))
    L2 = lambda x: abs(x[0]-x[1]); L3 = lambda x: abs(x[1]-x[2])
    out.append(("P2 L3", rng(m+1, 3*m+2*t-3, 2), sg(P2, L3)))
    out.append(("Q L2", rng(3*m+2*t+1, 3*m+4*t-1, 2), sg(Q, L2)))
    out.append(("P1 L2", rng(3*m+4*t+3, 5*m+4*t+1, 2), sg(P1, L2)))
    out.append(("Q L3", rng(m+2, m+2*t, 2), sg(Q, L3)))
    out.append(("P1 L3", rng(m+2*t+2, 3*m+2*t, 2), sg(P1, L3)))
    out.append(("P2 L2", rng(3*m+2*t+2, 5*m+4*t-2, 2), sg(P2, L2)))
    out.append(("T1", [2*m+2*t+2, 5*m+4*t+1, 7*m+6*t+2, 5*m+4*t, 3*m+2*t-1],
                [T1[1], T1[2], T1[0], L2(T1), L3(T1)]))
    out.append(("T2", [2*m+t+1, 5*m+5*t+2, 7*m+6*t+3, 5*m+5*t+2, 3*m+4*t+1],
                [T2[1], T2[2], T2[0], L2(T2), L3(T2)]))
    # raw interval-formula count sanity: formula (b-a)//s+1 must be >=0 and equal actual size
    return out, P1, P2, Q, T1, T2

def check_claims(m, t):
    out, P1, P2, Q, T1, T2 = claimed_O(m, t)
    for name, c, a in out:
        if c != a: return "claim mismatch " + name
    # the diffs L2-L3 as written
    L2 = lambda x: abs(x[0]-x[1]); L3 = lambda x: abs(x[1]-x[2])
    for x in P1+P2:
        if L2(x)-L3(x) != 2*m+1+2*t: return "P diff"
    for j, x in enumerate(Q, 1):
        if L2(x)-L3(x) != 2*m-3+4*j: return "Q diff"
    if L2(T1)-L3(T1) != 2*m+1: return "T1 diff as in report (2m+1) wrong; actual %d" % (L2(T1)-L3(T1))
    if L2(T2)-L3(T2) != 2*m+t+1: return "T2 diff"
    return None

if __name__ == "__main__":
    which = sys.argv[1]
    if which == "O":
        M, T = int(sys.argv[2]), int(sys.argv[3])
        bad = 0; n = 0; t1bad = 0
        for m in range(0, M+1):
            for t in range(1, T+1):
                n += 1
                r = check(O(m, t), m)
                if r or len(O(m, t)) != 2*m+1+2*t: bad += 1; print("O FAIL", m, t, r)
                c = check_claims(m, t)
                if c:
                    if c.startswith("T1 diff"): t1bad += 1
                    else: print("CLAIM", m, t, c); bad += 1
        print("O: %d blocks m<=%d t<=%d; failures %d; T1-diff-as-written wrong in %d" % (n, M, T, bad, t1bad))
    elif which == "L":
        M = int(sys.argv[2]); bad = 0
        for m in range(0, M+1):
            for nm, f, k in (("L4", L4, 2*m+4), ("L6", L6, 2*m+6), ("L8", L8, 2*m+8)):
                r = check(f(m), m)
                if r or len(f(m)) != k: bad += 1; print(nm, "FAIL", m, r)
            if m >= 1 and check(F2(m), m): bad += 1; print("F2 FAIL", m)
            if check(F1(m), m): bad += 1; print("F1 FAIL", m)
        print("L4,L6,L8,F1,F2 m<=%d failures %d" % (M, bad))
    elif which == "S":
        M, T = int(sys.argv[2]), int(sys.argv[3]); bad = 0; n = 0; ks = {}
        for m in range(0, M+1):
            for t in range(0, T+1):
                B = stack(m, t); k = len(B); n += 1
                if k != 16*m+8+2*t: bad += 1; print("count", m, t, k)
                r = check(B, m)
                if r: bad += 1; print("STACK FAIL", m, t, r)
                ks.setdefault(m, set()).add(k)
            assert ks[m] == set(range(16*m+8, 16*m+8+2*T+1, 2))
        print("stack: %d blocks m<=%d, t=0..%d (k=16m+8..16m+8+2T, all even values hit); failures %d" % (n, M, T, bad))
    elif which == "neg":
        # negative controls: perturb a leg, must fail
        import random
        random.seed(1); caught = 0; tot = 0
        for _ in range(300):
            m = random.randint(0, 6); t = random.randint(1, 6)
            B = O(m, t); i = random.randrange(len(B)); a, b, c = B[i]
            B[i] = (a, b+1, c); tot += 1
            if check(B, m): caught += 1
        print("negative control: %d/%d perturbed blocks rejected" % (caught, tot))
        # 2-leg block at offset 0 does not exist -> check F2 at m=0 not claimed
