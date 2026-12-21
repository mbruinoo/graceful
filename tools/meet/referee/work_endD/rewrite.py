"""Referee end_D. (1) The proof run as a program: take a random chain of a class, rewrite it exactly as the argument says,
and test every step of the result from the bare definitions. (2) The sorted-gap and near-miss generators of eg.cpp,
transcribed, against the bare definitions. A line is a tuple of dots, left to right; PAR[c] = dot that c hangs on.
usage: python3 rewrite.py CHAINS NMAX SEED"""
import random, sys
from collections import Counter
def brs(L, E): p = {d: i for i, d in enumerate(L)}; return [tuple(sorted((p[a], p[b]))) for a, b in E if a in p and b in p]
def lens(L, E): return Counter(b - a for a, b in brs(L, E))
def graceful(L, E): c = lens(L, E); return len(L) >= 2 and all(c[d] == 1 for d in range(1, len(L))) and sum(c.values()) == len(L) - 1
def minus(L, *x): return tuple(d for d in L if d not in x)
def flags(L, E, c, w):                      # pair {c, w} last in L: set of 'g','b','n' over the two orders
    out = set(); m = len(L) - 2
    for x, y in ((c, w), (w, c)):
        H = minus(L, y); n = lens(H, E)
        two = [d for d in range(1, m + 1) if n[d] == 2]; no = [d for d in range(1, m + 1) if n[d] == 0]
        if n[m + 1] or any(n[d] > 2 for d in n): continue
        if not two and not no: out.add('g')
        if len(two) == 1 and len(no) == 1:
            out.add('b'); ln = lambda K, z: next(b - a for a, b in brs(K, [e for e in E if z in e]))
            if no[0] == two[0] + 1 and ln(H, x) == two[0] and ln(L, y) == two[0] + 2: out.add('n')
    return out
def legal(K, L, E, X):                      # bare definition of one move
    new = [d for d in L if d not in K]
    if minus(L, *new) != K or not graceful(K, E) or not graceful(L, E) or len(new) not in (1, 2): return False
    for c in new:
        nb = [a if b == c else b for a, b in E if c in (a, b) and a in L and b in L]
        if len(nb) != 1 or nb[0] in new: return False
    if len(new) == 1: return True
    if X == 'T': return False
    return X == 'A' or {'B': 'b', 'N': 'n'}[X] in flags(L, E, *new)
def ins(L, g, x): return L[:g] + (x,) + L[g:]
def singles(K, E, c):                       # all graceful ways to hang one leaf c anywhere
    m = len(K)
    for g in range(m + 1):
        L = ins(K, g, c); have = lens(L, E); mis = [d for d in range(1, m + 1) if have[d] != 1]
        if len(mis) != 1 or have[mis[0]]: continue
        for q in (g - mis[0], g + mis[0]):
            if 0 <= q <= m: yield L, [(L[q], c)]
def pairs(K, E, c, w):
    m = len(K)
    for g in range(m + 1):
        for h in range(g + 1, m + 2):
            L = ins(ins(K, g, c), h, w); have = lens(L, E)
            mis = [d for d in range(1, m + 2) if not have[d]]
            if len(mis) != 2 or max(have.values()) > 1: continue
            for d, e in (mis, mis[::-1]):
                for q in (g - d, g + d):
                    for r in (h - e, h + e):
                        if 0 <= q <= m + 1 and 0 <= r <= m + 1 and q != h and r != g: yield L, [(L[q], c), (L[r], w)]
def randchain(X, N, rng):
    E = [(0, 1)]; ch = [(0, 1)]; k = 2
    while len(ch[-1]) < N:
        K = ch[-1]; opt = []
        if X != 'T' and rng.random() < .6:
            opt = [(L, e) for L, e in pairs(K, E, k, k + 1) if X == 'A' or {'B': 'b', 'N': 'n'}[X] in flags(L, E + e, k, k + 1)]
            if rng.random() < .3: opt = [o for o in opt if k in (o[0][0], o[0][-1]) or k + 1 in (o[0][0], o[0][-1])] or opt
        if not opt:
            opt = list(singles(K, E, k))
            if rng.random() < .15: opt = [o for o in opt if o[0][0] == k or o[0][-1] == k]
        L, e = rng.choice(opt); ch.append(L); E += e; k += len(e)
    return ch, E
def cap(ch, v):                             # rewrite so that v (an end dot of ch[-1]) is there from the start edge
    if v in ch[0]: return ch
    i = next(j for j, L in enumerate(ch) if v in L); L1 = ch[i]
    left = L1[0] == v; assert left or L1[-1] == v; u = L1[-1] if left else L1[0]
    put = (lambda L: (v,) + L) if left else (lambda L: L + (v,))
    small = cap(ch[:i], u)
    new = [(v, u) if left else (u, v)] + [put(L) for L in small]
    return new + ([] if new[-1] == L1 else [L1]) + ch[i + 1:]
def twoend(ch):
    a, b = ch[-1][0], ch[-1][-1]; first = lambda d: next(j for j, L in enumerate(ch) if d in L)
    assert first(a) != first(b) or first(a) == 0
    return cap(ch, a if first(a) >= first(b) else b)
def literalN(K, E, c, w):                   # eg.cpp genForward, class 1
    m = len(K); B = brs(K, E); out = set()
    for g in range(m + 1):
        sh = sorted(b - a for a, b in B if a < g <= b); k = len(sh)
        if sh != list(range(m - k, m)): continue
        D = m - 1 - k
        if D < 1: continue
        for p in (g - D, g + D - 1):
            if not 0 <= p < m or (g - p if p < g else p + 1 - g) != D: continue
            E1 = E + [(K[p], c)]; t = ins(K, g, c); B1 = brs(t, E1); big = sorted(b - a for a, b in B1 if b - a >= D + 2)
            for h in range(m + 2):
                s = sorted(b - a for a, b in B1 if a < h <= b)
                if s != [D] + big: continue
                for q in (h - D - 2, h + D + 1):
                    if 0 <= q <= m and (h - q if q < h else q + 1 - h) == D + 2 and t[q] != c:
                        out.add((ins(t, h, w), K[p], t[q]))
    return out
def literalT(K, E, c):
    m = len(K); out = set()
    for g in range(m + 1):
        sh = sorted(b - a for a, b in brs(K, E) if a < g <= b); d = m - len(sh)
        if sh == list(range(d, m)): out |= {(ins(K, g, c), K[p]) for p in (g - d, g + d - 1) if 0 <= p < m and (g - p if p < g else p + 1 - g) == d}
    return out
if __name__ == '__main__':
    R, N, seed = map(int, sys.argv[1:]); rng = random.Random(seed)
    for X in 'TNBA':
        st = Counter()
        for _ in range(R):
            ch, E = randchain(X, rng.randint(4, N), rng)
            assert all(legal(a, b, E, X) for a, b in zip(ch, ch[1:]))
            new = twoend(ch); a, b = ch[-1][0], ch[-1][-1]
            assert new[-1] == ch[-1] and new[0] == (a, b) and ((a, b) in E or (b, a) in E)
            for K, L in zip(new, new[1:]):
                assert legal(K, L, E, X), (X, ch, E, K, L)
                assert L[0] == a and L[-1] == b
                nw = [d for d in L if d not in K]
                if len(nw) == 2:
                    for d in nw: H = minus(L, d); assert H[0] == a and H[-1] == b and lens(H, E)[len(H) - 1] == 1
            two = lambda c: [frozenset(set(q) - set(p)) for p, q in zip(c, c[1:]) if len(q) == len(p) + 2]
            st['chains'] += 1; st['changed'] += new != ch; st['pairs before'] += len(two(ch)); st['pairs after'] += len(two(new))
            if X in 'NB': assert set(two(ch)) == set(two(new))
            st['ends arrive in pair'] += sum(1 for p in two(ch) if p & {a, b})
            st['last move differs'] += (set(ch[-1]) - set(ch[-2])) != (set(new[-1]) - set(new[-2]))
            if (set(ch[-1]) - set(ch[-2])) != (set(new[-1]) - set(new[-2])): assert (set(ch[-1]) - set(ch[-2])) & {a, b}
        print(X, dict(st), flush=True)
    st = Counter()
    for _ in range(R // 4 + 1):
        ch, E = randchain('A', rng.randint(4, 12), rng)
        for K in ch:
            e = [x for x in E if x[0] in K and x[1] in K]
            bare = {(L, x[0][0]) for L, x in singles(K, e, 'c')}; assert bare == literalT(K, e, 'c'); st['T moves'] += len(bare)
            b2 = set()
            for c, w in (('c', 'w'), ('w', 'c')):
                for L, x in pairs(K, e, c, w):
                    ex = e + x; m = len(K); H = minus(L, 'w'); n = lens(H, ex)
                    pc = next(p for p, q in x if q == 'c'); pw = next(p for p, q in x if q == 'w')
                    two = [d for d in range(1, m + 1) if n[d] == 2]; no = [d for d in range(1, m + 1) if n[d] == 0]
                    if len(two) == 1 and no == [two[0] + 1] and abs(H.index(pc) - H.index('c')) == two[0] and abs(L.index(pw) - L.index('w')) == two[0] + 2: b2.add((L, pc, pw))
            lit = literalN(K, e, 'c', 'w'); assert b2 == lit, (K, e, b2 ^ lit); st['N moves'] += len(lit); st['lines'] += 1
    print('eg.cpp rules = bare definitions:', dict(st))
