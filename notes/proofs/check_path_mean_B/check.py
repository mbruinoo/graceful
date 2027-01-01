"""Checks for notes/proofs/path_mean_B.md.  Own code: nothing imported from src/ or tools/."""
import itertools, math, sys
from fractions import Fraction as F
from collections import defaultdict, Counter
import numpy as np

# ---------- trees and shifts ----------
def adj_of(n, E):
    a = [set() for _ in range(n)]
    for i, j in E: a[i].add(j); a[j].add(i)
    return a
def code(a, r, p=-1): return tuple(sorted(code(a, c, r) for c in a[r] if c != p))
def canon(n, E):
    a = adj_of(n, E); return max(code(a, r) for r in range(n))
def trees(n):
    cur = {canon(1, []): []}
    for k in range(1, n):
        nxt = {}
        for E in cur.values():
            for i in range(k):
                G = E + [(i, k)]; nxt.setdefault(canon(k + 1, G), G)
        cur = nxt
    return cur
def shifts(n, E):
    """(x, y, Q, U, V): Q the nodes from x to y, inner ones of degree 2, both bundles non-empty"""
    a = adj_of(n, E)
    for x in range(n):
        for first in a[x]:
            Q = [x, first]
            while True:
                y = Q[-1]
                if x < y and len(a[x]) > 1 and len(a[y]) > 1:
                    yield x, y, Q[:], a[x] - {Q[1]}, a[y] - {Q[-2]}
                if len(a[y]) != 2: break
                Q.append(next(z for z in a[y] if z != Q[-2]))
def moved(E, x, y, V): return [(x if i == y and j in V else i, x if j == y and i in V else j) for i, j in E]

def missed(n, E, P):
    """for each d, the number of numberings (rows of P) in which no edge has length d"""
    D = np.stack([np.abs(P[:, i] - P[:, j]) for i, j in E])
    return [int((~(D == d).any(0)).sum()) for d in range(1, n)]

def part1(nmax):
    for n in range(4, nmax + 1):
        P = np.array(list(itertools.permutations(range(n))), dtype=np.int8)
        T = trees(n); M = {c: missed(n, E, P) for c, E in T.items()}; cnt = 0
        for c, E in T.items():
            for x, y, Q, U, V in shifts(n, E):
                c2 = canon(n, moved(E, x, y, V)); cnt += 1
                diff = [s - t for s, t in zip(M[c], M[c2])]
                assert sum(diff) > 0 and min(diff) >= 0
                # formula (1)
                for d in range((n + 1) // 2, n):
                    m, tot = n - d, F(0)
                    if m >= 2:
                        for u in U:
                            for v in V:
                                rest = [z for z in range(n) if z not in (x, y, u, v)]
                                ed = [(i, j) for i, j in E if i in rest and j in rest]
                                good = all_ = 0
                                for p in itertools.permutations(range(n - 4)):
                                    at = dict(zip(rest, p)); all_ += 1
                                    good += not any(at[i] // 2 == at[j] // 2 < m - 2 for i, j in ed)
                                tot += F(good, all_)
                    assert diff[d - 1] == 4 * m * (m - 1) * tot * math.factorial(n - 4), (n, d)
        fact = math.factorial(n); mean = {c: F((n - 1) * fact - sum(m), fact) for c, m in M.items()}
        path = canon(n, [(i, i + 1) for i in range(n - 1)]); star = canon(n, [(0, i) for i in range(1, n)])
        o = sorted(mean.values())
        assert mean[path] == o[0] < o[1] and mean[star] == o[-1] > o[-2] if n > 4 else o[0] < o[1]
        print(f"n={n}: {len(T)} trees, {cnt} shifts: average strictly up, no length lost, (1) exact; path {mean[path]}, star {mean[star]}")

# ---------- the step, on every numbering ----------
def part2(n, every):
    """standard step: weights, disjoint classes, preimages, when a loss is possible, bound (2)"""
    moves = lossy = k = 0; N = n - 4
    for E in trees(n).values():
        a = adj_of(n, E)
        for x, y, Q, U, V in shifts(n, E):
            k += 1
            if k % every: continue
            sh = [set(s) for s in a]                       # edges not at x, y
            inner = [(i, j) for i, j in E if x not in (i, j) and y not in (i, j)]
            others = [z for z in range(n) if z not in (x, y)]
            xq, yq = Q[1], Q[-2]
            for d in range(1, (n + 1) // 2):
                st = [list(range(s, n, d)) for s in range(d)]
                side = {}
                for s in st:
                    for i, pl in enumerate(s): side[pl] = [t for t in (s[:i][::-1], s[i + 1:]) if t]
                where = {pl: i for i, s in enumerate(st) for pl in s}
                def good(at):
                    return not any(j in a[i] for s in st for i, j in zip([at[z] for z in s], [at[z] for z in s[1:]]) if i >= 0 and j >= 0)
                def nb(at, pl): return [at[t[0]] for t in side[pl]]
                def info(at, p, q):
                    A, B = nb(at, p), nb(at, q)
                    f = -(bool(U & set(A)) - bool(U & set(B))) * (bool(V & set(A)) - bool(V & set(B)))
                    adj = -1 in A                           # p and q side by side
                    w = sum(not (xq in s or yq in t or (adj and len(Q) == 2)) for s, t in ((A, B), (B, A)))
                    return f, w
                tot = 0; load = defaultdict(F); loss = F(0); W = {}
                for p, q in itertools.combinations(range(n), 2):
                    free = [z for z in range(n) if z not in (p, q)]
                    for perm in itertools.permutations(others):
                        at = [-1] * n
                        for z, o in zip(free, perm): at[z] = o
                        if not good(at): continue
                        f, w = info(at, p, q)
                        if not f: continue
                        W[p, q, tuple(at)] = (f, w); tot += f * w
                        if f > 0: continue
                        full, oth = (p, q) if (U & set(nb(at, p))) else (q, p)
                        if where[p] == where[q]:
                            s = st[where[p]]; i, j = sorted((s.index(p), s.index(q)))
                            b = at[:]
                            for z, o in zip(s[i + 1:j], [at[z] for z in s[i + 1:j]][::-1]): b[z] = o
                            im = [b]; cap = 1
                        else:
                            im = []; cap = len(side[oth]); ends = []
                            for X in side[full]:
                                for Y in side[oth]:
                                    row = X + Y[::-1]; b = at[:]
                                    for z, o in zip(row, [at[z] for z in row][::-1]): b[z] = o
                                    if at[Y[-1]] not in a[at[X[-1]]]: im.append(b)
                                    else: ends.append(at[Y[-1]])
                            if len(im) < cap / 2 or (cap == 1 and not im):
                                lossy += 1
                                assert d < n / 3 and max(Counter(ends).values()) == 2   # one end joined to both
                                loss += w * (1 - F(len(im), cap))
                        for b in im:
                            g, w2 = info(b, p, q); moves += 1
                            assert good(b) and g == 1 and w2 >= w
                            load[p, q, tuple(b)] += F(w, cap)
                for key, l in load.items(): assert l <= W[key][1]
                assert tot >= -loss and tot % 2 == 0
                # (2): loss/2 <= |U||V| * 2(n-3)(n-2d)/N * N!
                assert loss / 2 <= len(U) * len(V) * F(2 * (n - 3) * (n - 2 * d), N) * math.factorial(N)
    print(f"n={n}: every {every}. shift, all d < n/2: {moves} moves checked; {lossy} numberings with a possible loss, all with d < n/3 and within (2)")

# ---------- strands of 4 places: the eleven repairs ----------
def typed_forests(m):
    """typed forests on m nodes. 0 plain, 1 U, 2 V, 3 x', 4 y', 5 x'=y'; a component has at most one bundle node and then no 3, 4, 5"""
    tr = {}
    for k in range(1, m + 1):
        S = {}
        for par in itertools.product(*[range(i) for i in range(1, k)]):
            E = [(i, q) for i, q in enumerate(par, 1)]; a = adj_of(k, E)
            ts = [[0] * k]
            for i in range(k):
                for z in range(1, 6): t = [0] * k; t[i] = z; ts.append(t)
                for j in range(k):
                    if i != j: t = [0] * k; t[i] = 3; t[j] = 4; ts.append(t)
            for t in ts:
                def cd(r, p): return (t[r],) + tuple(sorted(cd(c, r) for c in a[r] if c != p))
                S.setdefault(min(cd(r, -1) for r in range(k)), (E, t))
        tr[k] = list(S.values())
    al = [(k, E, t) for k in tr for E, t in tr[k]]
    def go(left, start, E, t):
        if not left:
            if 1 in t and 2 in t: yield E, t
            return
        for i in range(start, len(al)):
            k, e, s = al[i]
            if k > left: break
            A, B = {z for z in t if z > 2}, {z for z in s if z > 2}
            if A and B and (5 in A | B or A & B): continue
            yield from go(left - k, i, E + [(x + len(t), y + len(t)) for x, y in e], t + s)
    yield from go(m, 0, [], [])

p_, q_ = -1, -2
def ends_(s, z):
    i = s.index(z); return [t for t in (s[:i][::-1], s[i + 1:]) if t]
def weigh(SA, SB, t):
    pq = [next(s for s in (SA, SB) if z in s) for z in (p_, q_)]
    A, B = [[t[s[0]] for s in ends_(S, z)] for S, z in zip(pq, (p_, q_))]
    f = -((1 in A) - (1 in B)) * ((2 in A) - (2 in B))
    return f, sum(not (3 in s or 5 in s or 4 in r or 5 in r) for s, r in ((A, B), (B, A)))

def repair(SA, SB, H):
    """SA = u p v e with u at the end; SB with q first or second place from the left"""
    u, _, v, e = SA; j = lambda a, b: b in H[a]
    if SB[0] == q_ and len(SB) == 3:
        _, s, f = SB
        return ("E3.1", [u, p_, s, e], [q_, v, f]) if not j(s, e) else ("E3.2", [v, p_, s, f], [q_, u, e])
    if SB[0] == q_:
        _, s, t, f = SB
        if not j(s, e): return ("E4.1", [u, p_, s, e], [q_, v, t, f]) if not j(v, t) else ("E4.2", [v, p_, s, e], [q_, u, t, f])
        if j(t, e): return "E4.5", [e, p_, v, t], [q_, u, s, f]
        return ("E4.3", [v, p_, s, f], [q_, u, t, e]) if not j(t, u) else ("E4.4", [u, p_, s, f], [q_, v, t, e])
    a, b = SB[0], SB[-1]
    f, g = (a, b) if j(a, u) and j(a, e) else (b, a)
    if len(SB) == 3: return ("I3.1", [p_, u, e, g], [q_, v, f]) if j(g, u) else ("I3.2", [p_, u, g, f], [q_, v, e])
    t = SB[2]
    if j(g, u): return ("I4.1", [p_, u, e, g], [q_, v, f, t]) if not j(t, f) else ("I4.2", [p_, u, e, t], [q_, v, g, f])
    return ("I4.3", [p_, u, g, f], [q_, v, e, t]) if not j(t, e) else ("I4.4", [e, p_, v, f], [q_, u, g, t])

def part3(b):
    m = b + 2; used = Counter(); nf = 0
    for E, t in typed_forests(m):
        nf += 1; H = adj_of(m, E); load = defaultdict(F)
        fine = lambda S: not any(j in H[i] for i, j in zip(S, S[1:]) if i >= 0 and j >= 0)
        for swap in ((0, 1) if b == 4 else (0,)):            # which strand holds the full place
            for u in range(m):
                for v in range(m):
                    if {t[u], t[v]} != {1, 2}: continue
                    rest = [z for z in range(m) if z not in (u, v)]
                    for perm in itertools.permutations(rest):
                        SA = [u, p_, v, perm[0]]
                        if not fine(SA): continue
                        for i in range(b):
                            SB = list(perm[1:]); SB.insert(i, q_)
                            if not fine(SB): continue
                            f, w = weigh(SA, SB, t)
                            if f != -1: continue
                            X, Y = ends_(SA, p_), ends_(SB, q_)
                            free = sum(y[-1] not in H[x[-1]] for x in X for y in Y)
                            need = 1 - F(free, len(Y))
                            if need <= 0: continue
                            mir = i > (b - 1) / 2            # q nearer the right end: mirror, repair, mirror back
                            name, TA, TB = repair(SA, SB[::-1] if mir else SB, H)
                            if mir: TB = TB[::-1]
                            g, w2 = weigh(TA, TB, t)
                            assert sorted(TA + TB) == sorted(SA + SB) and fine(TA) and fine(TB) and g == 1 and w2 >= w, name
                            # the new plus is not reached by the standard step
                            if 0 < TA.index(p_) < 3:
                                assert TB[0] == q_ or TB[-1] == q_
                                X = next(s for s in ends_(TA, p_) if t[s[0]] not in (1, 2)); Y = ends_(TB, q_)[0]
                                assert Y[-1] in H[X[-1]], name
                            else: assert p_ in (TA[0], TA[-1]) and q_ in (TB[0], TB[-1])
                            for mA in (0, 1):                # both directions of the strand of p
                                A = TA[::-1] if mA else TA
                                key = (tuple(TB), tuple(A)) if swap else (tuple(A), tuple(TB))
                                key = tuple(tuple(-1 if z < 0 else z for z in s) for s in key)
                                load[key] += need * w
                                if load[key] > w2: raise AssertionError(("too much", name))
                            used[name] += 1
    print(f"strands of 4 and {b}: {nf} typed forests, every possible loss repaired; cases", dict(sorted(used.items())))

# ---------- small things ----------
def part4():
    """(3) against (2), C, cherries, and the example"""
    for n in range(7, 400):
        N, M, D = n - 4, n // 2, (n - 1) // 3
        L = sum(F(2 * (n - 3) * (n - 2 * d), N) for d in range(2, D + 1))
        G = sum(4 * m * (m - 1) * (1 - F(2 * (m - 2), N)) for m in range(2, M + 1))
        assert L == F(2 * (n - 3) * (D - 1) * (n - D - 2), N) <= F(2 * (n - 3) * (2 * n - 3), 9)
        assert G >= F((n - 3) * (n * n - 1), 24) and L < G
        if n < 10: print(f"n={n}: losses at most {L}, gains at least {G}")
    for n in range(4, 9):
        low = []
        for E in trees(n).values():
            a = adj_of(n, E); dg = [len(s) for s in a]
            c = sum(1 for p in itertools.permutations(range(n)) if {(n - 1), (n - 2)} <= {abs(p[i] - p[j]) for i, j in E})
            p4 = sum((dg[i] - 1) * (dg[j] - 1) for i, j in E)
            assert c == 2 * math.factorial(n - 3) * sum(k * (k - 1) for k in dg) - 2 * math.factorial(n - 4) * p4
            S = sum((k - 1) * (k - 2) for k in dg); assert S == 0 or p4 < (n - 3) * (1 + S); low.append((c, S))
            assert sum(k * (k - 1) for k in dg) <= (n - 1) * (n - 2)
        low.sort(); assert low[0][1] == 0 and low[1][0] > low[0][0]
    print("C: formula and strict minimum right for all trees, n = 4..8")
    for nm, E in (("path", [(0, 1), (1, 2), (2, 3)]), ("star", [(0, 1), (0, 2), (0, 3)])):
        H = defaultdict(list)
        for p in itertools.permutations(range(4)): H[tuple(sorted({abs(p[i] - p[j]) for i, j in E}))].append("".join(map(str, p)))
        print(nm, {k: len(v) for k, v in H.items()}, "average", F(sum(len(k) * len(v) for k, v in H.items()), 24))
        if nm == "path": print("   ", {k: [s for s in v if s < s[::-1]] for k, v in H.items()})

part4(); part1(8); part2(6, 1); part2(7, 1); part3(3); part3(4)
