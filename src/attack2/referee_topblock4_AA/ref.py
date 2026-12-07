#!/usr/bin/env python3
"""Referee AA for topblock4: an independent re-implementation from the REPORT texts.

Nothing is imported from topblock4/ or topblock2/ or src/rules/len2.  The stored base blocks are read as
plain JSON data and each is checked here from the definition.

Definition used (topblock2 REPORT, README section 15).  A top block at offset m with k legs of length 2 is a
list of legs (u, v), u the inner label, v the outer label, such that
  * the labels {u, v} over all legs are exactly m+1 .. m+2k,
  * the numbers {u, |u-v|} over all legs are exactly m+1 .. m+2k,
  * 0 < |u-v| < u on every leg (the two numbers of a leg strictly decrease).
Equation of a leg (x = |u-v|): sum leg (v < u) v + x = u; difference leg (v > u) u + x = v.
T is a split if every equation a + b = c has [a>T] + [b>T] = [c>T].

Usage:  python3 ref.py all            (everything below, default bounds)
"""
import json, os, sys
sys.setrecursionlimit(10000)

HERE = os.path.dirname(os.path.abspath(__file__))
TB4 = os.path.join(HERE, '..', 'explore', 'topblock4')

# ------------------------------------------------------------------ definition
def valid(m, legs):
    k = len(legs)
    tgt = list(range(m + 1, m + 2 * k + 1))
    lab = sorted([a for l in legs for a in l])
    if lab != tgt: return "labels"
    num = sorted([u for u, v in legs] + [abs(u - v) for u, v in legs])
    if num != tgt: return "numbers"
    for u, v in legs:
        if not (0 < abs(u - v) < u): return "order"
    return True

def equations(legs):
    for u, v in legs:
        x = abs(u - v)
        yield (v, x, u) if v < u else (u, x, v)

def split_ok(legs, T):
    return all((a > T) + (b > T) == (c > T) for a, b, c in equations(legs))

def all_splits(m, legs):
    top = m + 2 * len(legs)
    return [T for T in range(m, top + 1) if split_ok(legs, T)]

def replay(m, legs):
    """second check: deal numbers m+2k down to m+1, one at a time, each to the leg owning it, in order."""
    N = 2 * len(legs)
    own = {}
    for i, (u, v) in enumerate(legs):
        for j, (num, sign) in enumerate([(u, 1), (abs(v - u), 1 if v > u else -1)]):
            if num in own: return "dup number"
            own[num] = (i, j, sign)
    if sorted(own) != list(range(m + 1, m + N + 1)): return "numbers"
    tip = [0] * len(legs); step = [0] * len(legs); used = set()
    for c in range(m + N, m, -1):
        i, j, sign = own[c]
        if step[i] != j: return "out of order"
        new = tip[i] + sign * c
        if not (m + 1 <= new <= m + N) or new in used: return "label"
        used.add(new); tip[i] = new; step[i] += 1
    return True

def shift(legs, T, d):
    f = lambda z: z + d if z > T else z
    return [(f(u), f(v)) for u, v in legs]

# ------------------------------------------------------------------ graph form -> legs
def graph_legs(edges):
    """edges: list of (a, b, kind); kind '+' : edge {a,b} with inner a+b;
    kind '-' : difference edge o* = a -> x* = b with inner a-b (must be oriented a -> b).
    Every vertex must have degree 2 (a loop (a,a) counts 2).  Orient each cycle; leg of o with out-neighbour x."""
    adj = {}
    for idx, (a, b, kd) in enumerate(edges):
        adj.setdefault(a, []).append(idx); adj.setdefault(b, []).append(idx)
    for v, l in adj.items():
        assert len(l) == 2, ("degree", v, len(l))
    usedE = [False] * len(edges); legs = []; out = {}
    order = sorted(range(len(edges)), key=lambda i: edges[i][2] != '-')   # start at the difference edge
    for i0 in order:
        if usedE[i0]: continue
        a, b, kd = edges[i0]
        cur, e = a, i0       # traverse starting by leaving a along e (so a -> b for the '-' edge)
        while not usedE[e]:
            usedE[e] = True
            x, y, kd = edges[e]
            nxt = y if x == cur else x
            if kd == '-':
                assert cur == x, "difference edge oriented the wrong way"
                legs.append((x - y, x))
            else:
                legs.append((cur + nxt, cur))
            assert cur not in out; out[cur] = nxt
            # next edge at nxt that is not e (for a loop or a double edge pick the other slot)
            l = adj[nxt]
            e2 = l[1] if l[0] == e else l[0]
            if l[0] == l[1]: e2 = e
            cur, e = nxt, e2
    return legs

# ------------------------------------------------------------------ families H_c(T), from the REPORT texts
def H2(T):
    """ladder (topblock2 B2) at offset T: X_j = T+j, Y_j = 2T+2+j (j = 1..T+1)."""
    X = lambda j: T + j; Y = lambda j: 2 * T + 2 + j
    # closing edge is an up move: leg (inner 2T+2, outer Y_{T+1}), x = Y_{T+1} - (2T+2) = T+1 = X_1
    legs = [(X(j) + Y(j), X(j)) for j in range(1, T + 2)] + [(Y(j) + X(j + 1), Y(j)) for j in range(1, T + 1)]
    legs.append((2 * T + 2, Y(T + 1)))
    return legs

def cap_edges(c, n):
    """cap_c(n) of src/rules/len2/REPORT.txt, built from the text of that report (v-coordinates)."""
    D = {
     3: dict(beta=0, g=1, J0=0, J1=0, small=[], cross=[(1, 2)], bottom=[], top=[]),
     6: dict(beta=0, g=3, J0=1, J1=2, small=[(1, 3)], cross=[(1, 5)], bottom=[(1, 2), (1, 4)],
             top=[(1, 1), (2, 2), (2, 3), (1, 5)]),
     9: dict(beta=-1, g=7, J0=5, J1=5, small=[(1, 4), (1, 6)], cross=[(3, 6)],
             bottom=[(1, 3), (1, 4), (4, 2), (5, 2), (3, 5), (2, 7), (2, 8), (3, 9), (4, 10), (5, 11)],
             top=[(1, -2), (1, 0), (4, -1), (2, 3), (5, 1), (5, 2), (4, 4), (3, 6), (2, 8), (3, 8)]),
     2: dict(beta=0, g=1, J0=0, J1=1, small=[], cross=[], bottom=[], top=[(1, 1)], diff=(4 * n + 3, n + 1)),
     5: dict(beta=0, g=3, J0=1, J1=2, small=[(1, 3)], cross=[], bottom=[(1, 2), (1, 4)],
             top=[(1, 1), (2, 2), (2, 3)], diff=(4 * n + 6, n + 1)),
     8: dict(beta=-2, g=7, J0=5, J1=5, small=[(1, 3)], cross=[(3, 5)],
             bottom=[(2, 2), (3, 2), (5, 1), (1, 6), (1, 7), (4, 5), (3, 8), (4, 9), (5, 10)],
             top=[(1, -3), (1, -1), (4, -2), (2, 2), (5, 0), (5, 1), (4, 3), (3, 5), (2, 7), (3, 7)],
             diff=(3 * n + 10, n + 4)),
    }[c]
    h = n + (c + 1) // 3
    lo = lambda v: n + v; hi = lambda j: 3 * n + c + j
    E = [(lo(a), lo(b), '+') for a, b in D['small']]
    E += [(lo(p), 2 * n + q, '+') for p, q in D['cross']]
    E += [(lo(v), hi(j), '+') for j, v in D['bottom']]
    E += [(lo(n + v), hi(h - D['J1'] + j), '+') for j, v in D['top']]
    for j in range(D['J0'] + 1, h - D['J1'] + 1):
        E.append((lo(j + D['beta']), hi(j), '+'))
        E.append((lo(j + D['beta'] + D['g']), hi(j), '+'))
    if 'diff' in D: E.append((D['diff'][0], D['diff'][1], '-'))
    return E

def H5(T):
    """cap_5(T) with its high part [3T+5, 6T+10] moved down by T to [2T+5, 5T+10]."""
    E = [(a - T if a > 2 * T + 4 else a, b - T if b > 2 * T + 4 else b, kd) for a, b, kd in cap_edges(5, T)]
    return graph_legs(E)

def H8(T):
    """H_8 exactly as written in topblock4/REPORT.md L3."""
    X = lambda v: T + v
    E = []
    for i in range(1, T):
        Y = 2 * T + 9 + i
        E += [(Y, X(i + 2), '+'), (Y, X(i + 7), '+')]
    E.append((2 * T + 3, T + 1, '-'))            # (2T+3) - (T+1) = T+2
    E.append((T + 1, T + 6, '+'))                # = 2T+7
    for a, b in [(T + 3, 2 * T + 8), (2 * T + 8, T + 4), (T + 5, 2 * T + 9), (2 * T + 9, T + 7),
                 (2 * T + 2, 3 * T + 9), (3 * T + 9, 2 * T + 4), (2 * T + 5, 3 * T + 10), (3 * T + 10, 2 * T + 6)]:
        E.append((a, b, '+'))
    return graph_legs(E)

HF = {2: H2, 5: H5, 8: H8}

def check_family(c, T):
    try: L = HF[c](T)
    except AssertionError as ex: return f"construction: {ex}"
    if len(L) != 2 * T + c: return "leg count"
    r = valid(T, L)
    if r is not True: return r
    if not split_ok(L, 2 * T + c - 1): return "split"
    if replay(T, L) is not True: return "replay"
    return True

# ------------------------------------------------------------------ merge (L2)
def merge(B, T, topB, Hl, S):
    tB = topB - T
    return shift(B, T, S - T) + shift(Hl, S, tB)

# ------------------------------------------------------------------ stored data
def load(name): return json.load(open(os.path.join(TB4, name)))

def check_stored():
    out = []
    U = load('bases_unified.json')
    for key, blocks in U.items():
        m, tag = key.split(':'); m = int(m)
        for t, L in blocks.items():
            L = [tuple(x) for x in L]; t = int(t)
            r = valid(m, L); rp = replay(m, L)
            if tag == 'direct':
                ok = (r is True and rp is True and len(L) == t)
                out.append((key, t, ok, f"k={len(L)}"))
            else:
                e = int(tag); top = m + 2 * len(L)
                ok = (r is True and rp is True and split_ok(L, t) and top - 2 * t == e)
                out.append((key, t, ok, f"k={len(L)} top={top} splits={all_splits(m, L)}"))
    Ev = load('bases_even.json')
    for mm, b in Ev.items():
        m = int(mm)
        for n, L in b['C'].items():
            L = [tuple(x) for x in L]; n = int(n)
            ok = valid(m, L) is True and replay(m, L) is True and split_ok(L, n) and m + 2 * len(L) == 2 * n
            out.append((f"even{m}:C", n, ok, f"k={len(L)} splits={all_splits(m, L)}"))
        for k, L in b['direct'].items():
            L = [tuple(x) for x in L]; k = int(k)
            ok = valid(m, L) is True and replay(m, L) is True and len(L) == k
            out.append((f"even{m}:direct", k, ok, ""))
    return out

# ------------------------------------------------------------------ m = 1 rule (L4), my own recursion
def m1_bases():
    U = load('bases_unified.json')
    B = {}
    for e in (1, -1, 3):
        B[e] = {int(t): [tuple(x) for x in L] for t, L in U[f"1:{e}"].items()}
    D = {int(k): [tuple(x) for x in L] for k, L in U["1:direct"].items()}
    return B, D

def m1_class_T(k):
    """the unique e in {1,-1,3} with T = k + (1-e)/2 = -e (mod 3)"""
    hits = [(e, k + (1 - e) // 2) for e in (1, -1, 3) if (k + (1 - e) // 2) % 3 == (-e) % 3]
    assert len(hits) == 1
    return hits[0]

def m1_block(e, T, B, memo):
    """block at offset 1 with split T and excess e"""
    if (e, T) in memo: return memo[(e, T)]
    if T in B[e]: return B[e][T]
    p = 2 - e
    srcs = [(s, (T - s - p) // 3) for s in (1, 4, 7) if (T - s - p) % 3 == 0 and ((T - s - p) // 3) % 3 == (-p) % 3]
    assert len(srcs) == 1, (e, T, srcs)
    s, Tp = srcs[0]
    Bp = m1_block(p, Tp, B, memo)
    Hl = HF[s + 1](Tp)
    R = merge(Bp, Tp, 1 + 2 * len(Bp), Hl, 2 * Tp + s)
    memo[(e, T)] = R
    return R

def m1_build(k, B, D, memo):
    if k in D: return D[k], None
    e, T = m1_class_T(k)
    return m1_block(e, T, B, memo), (e, T)

# ------------------------------------------------------------------ reachability (index arithmetic only)
def reach(bases, partner, cls_of, limit, Hmin=1):
    """bases: {e: set of T}; returns {e: set of T <= limit derivable}."""
    R = {e: set(t for t in bases[e] if t <= limit) for e in bases}
    for T in range(1, limit + 1):
        for e in bases:
            if T % 3 != (-e) % 3 or T in R[e]: continue
            p = partner(e)
            if p not in R: continue
            for s in (1, 4, 7):
                if (T - s - p) % 3: continue
                Tp = (T - s - p) // 3
                if Tp % 3 == (-p) % 3 and Tp >= Hmin and Tp in R[p] and Tp < T:
                    R[e].add(T)
    return R

# ------------------------------------------------------------------ m = 2 rule (even rule), my own
def m2_data():
    Ev = load('bases_even.json')['2']
    C = {int(n): [tuple(x) for x in L] for n, L in Ev['C'].items()}
    D = {int(k): [tuple(x) for x in L] for k, L in Ev['direct'].items()}
    return C, D

def m2_C(n, C, memo):
    """block at offset 2 with top 2n (k = n-1 legs) and split n; n = 0 mod 3"""
    if n in C: return C[n]
    if n in memo: return memo[n]
    assert n % 3 == 0
    c = {3: 3, 6: 6, 0: 9}[n % 9]; n0 = (n - c) // 3
    assert n0 % 3 == 0
    R = shift(m2_C(n0, C, memo), n0, n0 + c - 1) + graph_legs(cap_edges(c, n0))
    memo[n] = R
    return R

def m2_build(k, C, D, memo):
    if k in D: return D[k]
    n = k + 1
    if n % 3 == 0: return m2_C(n, C, memo)
    if n % 3 == 1: return shift(m2_C(n - 1, C, memo), n - 1, 1) + [(2 * n, n)]
    c = {2: 2, 5: 5, 8: 8}[n % 9]; n0 = (n - c) // 3
    return shift(m2_C(n0, C, memo), n0, n0 + c - 1) + graph_legs(cap_edges(c, n0))

# ------------------------------------------------------------------ main
def main():
    what = sys.argv[1] if len(sys.argv) > 1 else 'all'
    KMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 3000
    if what in ('stored', 'all'):
        res = check_stored()
        bad = [r for r in res if not r[2]]
        print(f"stored blocks: {len(res)} checked, {len(bad)} bad", bad)
        for r in res: print("  ", r)
    if what in ('families', 'all'):
        for c, lim in ((2, 300), (5, 300), (8, 1000)):
            bad = [(T, check_family(c, T)) for T in range(1, lim + 1) if check_family(c, T) is not True]
            print(f"H_{c}: T = 1..{lim}: failures {bad}")
        for c in (2, 3, 5, 6, 8, 9):
            bad = []
            for n in range(15, 400):
                L = graph_legs(cap_edges(c, n))
                lab = sorted(a for l in L for a in l)
                want = list(range(n + 1, 2 * n + c)) + list(range(3 * n + c, 6 * n + 2 * c + 1))
                num = sorted([u for u, v in L] + [abs(u - v) for u, v in L])
                if lab != want or num != want or not all(0 < abs(u - v) < u for u, v in L): bad.append(n); continue
                if c in (3, 6, 9) and not split_ok(L, 3 * n + c): bad.append(n)
            print(f"cap_{c}(n) alone, n = 15..399: failures {bad}")
    if what in ('m1', 'all'):
        B, D = m1_bases(); memo = {}; bad = []
        for k in range(3, KMAX + 1):
            L, cl = m1_build(k, B, D, memo)
            ok = len(L) == k and valid(1, L) is True and replay(1, L) is True
            if ok and cl is not None: ok = split_ok(L, cl[1]) and 1 + 2 * k - 2 * cl[1] == cl[0]
            if not ok: bad.append(k)
        print(f"m = 1: k = 3..{KMAX} built by my recursion, failures: {bad}")
    if what in ('m2', 'all'):
        C, D = m2_data(); memo = {}; bad = []
        for k in range(5, KMAX + 1):
            try: L = m2_build(k, C, D, memo)
            except (AssertionError, KeyError) as ex: bad.append((k, repr(ex))); continue
            if not (len(L) == k and valid(2, L) is True and replay(2, L) is True): bad.append(k)
        print(f"m = 2: k = 5..{KMAX} built by my even rule, failures: {bad}")
    if what in ('reach', 'all'):
        B, D = m1_bases()
        lim = 200000
        R = reach({e: set(B[e]) for e in B}, lambda e: 2 - e, None, lim)
        miss = []
        for k in range(3, lim // 3):
            if k in D: continue
            e, T = m1_class_T(k)
            if T not in R[e]: miss.append(k)
        print(f"m = 1 index reachability: k = 3..{lim//3 - 1} not reached: {miss[:30]} ({len(miss)})")
        for e in R:
            cl = sorted(t for t in range(1, 200) if t % 3 == (-e) % 3 and t not in R[e])
            print(f"   class e={e}: T < 200 in residue class but not derivable: {cl}")
        C, Dm2 = m2_data()
        cov = set(C)
        for n in range(1, lim):
            if n % 3 == 0 and n not in cov:
                c = {3: 3, 6: 6, 0: 9}[n % 9]; n0 = (n - c) // 3
                if n0 in cov: cov.add(n)
        miss = []
        for k in range(5, lim // 3):
            if k in Dm2: continue
            n = k + 1
            if n % 3 == 0: ok = n in cov
            elif n % 3 == 1: ok = (n - 1) in cov
            else: ok = (n - {2: 2, 5: 5, 8: 8}[n % 9]) // 3 in cov
            if not ok: miss.append(k)
        print(f"m = 2 index reachability: k = 5..{lim//3 - 1} not reached: {miss[:30]} ({len(miss)})")

if __name__ == '__main__':
    main()
