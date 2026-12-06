# Build placements from the constructions of Theorems F, G, M, A3 and Prop. 5 exactly as stated,
# and check each against the tree definition (own checker).  Also probes outside the hypotheses.
import sys, json
from cc import *
random.seed(2026)

def profile(sizes):
    vs = sorted(set(sizes), reverse=True)
    n = [sizes.count(v) for v in vs]
    N = list(itertools.accumulate(n))
    return vs, n, N

def seam_of(st, J):
    sm = [(p, t) for p, t in seams(st) if p - t == J and all(mid > p for mid, _, _ in st)]
    return sm[0]

def build(st, J, rows):
    rho = concat(*rows) if rows else []
    return insert(st, seam_of(st, J), rho)

# ---------------- Theorem F
def Y(N):
    y = [2, 4, 3, 1]
    n = 4
    while n < N: y = sandwich(y); n += 2
    assert n == N
    return y
def thmF_case(J, sizes):
    k = J // 2
    vs, n, N = profile(sizes); r = len(vs)
    if min(sizes) < 2: return None
    Nn = N[:-1]
    odd_ok = set(range(1, k + 1, 2)); ev_ok = {1} | set(range(4, k, 2))
    if all(x in odd_ok for x in Nn): return 'a'
    if all(x in ev_ok for x in Nn): return 'b'
    if Nn and Nn[0] == 2 and (vs[0] - vs[1]) % 2 == 0 and all(x in set(range(3, k + 1, 2)) for x in Nn[1:]): return 'c'
    return None
def thmF_rows(J, sizes, case, force=False):
    vs, n, N = profile(sizes); r = len(vs); rows = []
    for j in range(r - 1):
        cnt = vs[j] - vs[j + 1]; Nj = N[j]
        if case == 'c' and j == 0:
            rows += [[3, 4, 1, 2]] * (cnt // 2); continue
        if Nj % 2 == 1: U = reversal(Nj)
        else: U = Y(Nj)
        rows += [U] * cnt
    return rows
def thmF(J, sizes, case=None):
    case = case or thmF_case(J, sizes)
    st = base_stems(J, min(sizes))
    return check_tree(stems_edges(build(st, J, thmF_rows(J, sizes, case))), J, 2, sizes)

# ---------------- Theorem G
def window(N):
    return window_punct(N // 2) if N % 2 == 0 else window_full((N - 1) // 2)
def thmG_ok(J, sizes):
    vs, n, N = profile(sizes)
    if vs[-1] != 1: return False
    Nn = N[:-1]
    seen_odd = False
    for x in Nn:
        if x % 2: seen_odd = True
        elif seen_odd: return False
    return (not Nn) or Nn[-1] <= J - 4
def thmG(J, sizes):
    vs, n, N = profile(sizes); rows = []
    for j in range(len(vs) - 1):
        rows += [window(N[j])] * (vs[j] - vs[j + 1])
    st = base_stems(J, 1)
    return check_tree(stems_edges(build(st, J, rows)), J, 2, sizes)

# ---------------- Theorem M
def min_zero_sub(E):
    """smallest nonempty zero-sum sub-multiset of E (list), via DP on sums; returns list"""
    best = {0: []}
    # BFS by cardinality
    items = sorted(E)
    from collections import deque
    # dp: sum -> minimal index-set; do layered search over counts
    vals = Counter(items)
    keys = sorted(vals)
    # layered: states (sum, used-count-vector) is big; use simple DP over items with min-card per sum
    dp = {0: ()}
    for idx, v in enumerate(items):
        nd = dict(dp)
        for s, sub in dp.items():
            ns = s + v; cand = sub + (idx,)
            if ns == 0:
                if len(cand) > 0 and (0 not in nd or len(nd[0]) == 0 or len(cand) < len(nd[0])):
                    nd[0] = cand
                continue
            if ns not in nd or len(cand) < len(nd[ns]): nd[ns] = cand
        dp = nd
    sub = dp.get(0, ())
    return [items[i] for i in sub], [i for i in range(len(items)) if i not in sub], items
def quick_sub(E):
    C = Counter(E)
    for a in C:
        if a > 0 and C[-a]: return [a, -a]
    keys = sorted(C)
    for i, a in enumerate(keys):
        for b in keys[i:]:
            if b == a and C[a] < 2: continue
            c = -(a + b)
            if c < b: continue
            need = Counter([a, b, c])
            if all(C[x] >= n for x, n in need.items()): return [a, b, c]
    return None
def atoms(E):
    out = []; E = list(E)
    while E:
        A = quick_sub(E)
        if A:
            out.append(A); C = Counter(E); C.subtract(A); E = list(C.elements()); continue
        A, rest_idx, items = min_zero_sub(E)
        assert A, E
        out.append(A); E = [items[i] for i in rest_idx]
    return out
def thmM(J, Mt, extra=0):
    """Mt: dict shift t != 0 -> size; base full shifts [-k,k]."""
    k = (J - 1) // 2
    b0 = 1 if (J % 4 == 1 or J == 3) else 2
    E = sum(([t] * (Mt[t] - b0) for t in Mt), [])
    As = atoms(E)
    for A in As:  # minimality check
        for rr in range(1, len(A)):
            for sub in itertools.combinations(A, rr):
                assert sum(sub) != 0
    z = sum(max(A) - min(A) - len(A) for A in As)
    assert z <= (k - 1) * len(E), (z, k, len(E))
    M0 = b0 + z + extra
    rows = [lemmaZ(A) for A in As] + [[1]] * extra
    sizes = [Mt[t] for t in Mt] + [M0]
    st = base_stems(J, b0)
    return check_tree(stems_edges(build(st, J, rows)), J, 2, sizes), z, len(E)

# ---------------- A3 (Lemma 22.17 on stored q=2 cores)
CORES = {}
for l in open(os.path.join(ROOT, 'src/attack2/explore/stems3/certs_A3.jsonl')):
    d = json.loads(l); CORES[d['J']] = d
def core_info(J):
    d = CORES[J]; A = d['A']; q = d['q']; core = d['core']
    top = []; bot = []; s = 0
    for path, leaves, delta in core:
        for i, c in enumerate(path, start=1):
            (top if i % 2 == 1 else bot).append(c)
        hubtop = (A % 2 == 1)
        for same, c in leaves:
            if same: s += 1
            ((top if hubtop else bot) if same else (bot if hubtop else top)).append(c)
    T = len(top); B = len(bot)
    assert sorted(top) == list(range(T)) and sorted(bot) == list(range(1, B + 1))
    beta = T - 1 if A % 2 else B
    shifts = [path[-1] - (beta - s) for path, _, _ in core]
    return dict(A=A, q=q, T=T, B=B, s=s, beta=beta, shifts=shifts, core=core)
def deal22_17(J, rho):
    ci = core_info(J); A = ci['A']; q = ci['q']; D = len(rho)
    m = J * (A + q) + D
    hubtop = A % 2 == 1
    lab = lambda c, top: m - c if top else c
    bysh = {t: i for i, t in enumerate(ci['shifts'])}
    E = []; sizes = [q] * J
    for i, (path, leaves, delta) in enumerate(ci['core']):
        prev = 0
        for j, c in enumerate(path, start=1):
            x = lab(c, j % 2 == 1); E.append((prev, x)); prev = x
        hub = prev
        for same, c in leaves:
            E.append((hub, lab(c, hubtop if same else not hubtop)))
    for x in range(1, D + 1):
        t = rho[x - 1] - x; i = bysh[t]
        hub = lab(ci['core'][i][0][-1], hubtop)
        E.append((hub, lab(ci['beta'] + rho[x - 1], hubtop))); sizes[i] += 1
    return check_tree(E, J, A, sizes), sizes

def a3_ok(J, sizes):
    vs, n, N = profile(sizes)
    if min(sizes) < 2: return False
    odd = [x % 2 for x in n]
    if J in (4, 6): return not any(odd)
    if J == 5: return sum(odd) == 1
    if J == 7: return odd[0] == 1 and not any(odd[1:])
def a3_rows(J, sizes):
    vs, n, N = profile(sizes); rows = []
    for j in range(len(vs) - 1):
        rows += [(reversal(N[j]) if J == 7 else window(N[j]))] * (vs[j] - vs[j + 1])
    return rows
def a3(J, sizes):
    full = find_perm(core_info(J)['shifts'])   # (P): all shifts once form a jump multiset
    assert full is not None
    rows = a3_rows(J, sizes) + [full] * (min(sizes) - 2)
    r, got = deal22_17(J, concat(*rows) if rows else [])
    if r: return r
    # deal22_17 assigns sizes by shift; compare multisets
    return None if sorted(got) == sorted(sizes) else 'size multiset'

# ======================================================== runs
def vectors(J, lo, hi):
    for v in itertools.combinations_with_replacement(range(lo, hi + 1), J):
        yield list(v[::-1])

if __name__ == '__main__' and 'a3only' not in sys.argv:
    out = []
    def P(*a):
        print(*a, flush=True)
    # ---- Prop 2: seam of the Thm 20.11 J=3 mod 4 base
    bad = []
    for J in range(7, 404, 4):
        st = base_stems(J, 1)
        assert check_tree(stems_edges(st), J, 2, [1] * J) is None
        sm = [(p, t) for p, t in seams(st) if p < 3 * J]
        if sm != [(2 * J - 1, J - 1)]: bad.append((J, sm))
    P('Prop 2: J=7..403 (J=3 mod 4): nontrivial seams == [(2J-1,J-1)] ; failures', bad)

    # ---- Prop 5
    c = f = 0
    for v in vectors(3, 1, 10):
        a, b, cc_ = sorted(v)
        if len(set(v)) == 3: continue
        x = a if a == b else c_ if False else None
        # put the repeated size on shifts +-1
        rep = a if a == b else b
        other = cc_ if a == b else a
        if b == cc_ and a != b: rep, other = b, a
        st = base_stems(3, 1)
        rows = [[2, 1]] * (rep - 1) + [[1]] * (other - 1)
        r = check_tree(stems_edges(build(st, 3, rows)), 3, 2, v); c += 1; f += bool(r)
    P('Prop 5 sufficiency, J=3 sizes<=10 with a repeated size: built', c, 'failures', f)

    # ---- Theorem F exhaustive
    tot = 0; fails = []; bycase = Counter()
    for J, hi in ((10, 7), (14, 5), (18, 4), (22, 3), (26, 3)):
        cntJ = 0
        for v in vectors(J, 2, hi):
            cs = thmF_case(J, v)
            if not cs: continue
            r = thmF(J, v, cs); cntJ += 1; bycase[cs] += 1
            if r: fails.append((J, v, cs, r))
        tot += cntJ; P('Theorem F J=%d sizes 2..%d: eligible %d' % (J, hi, cntJ))
    P('Theorem F exhaustive total', tot, 'by case', dict(bycase), 'failures', fails[:5], len(fails))
    # random large J
    fails = []; cnt = 0
    for _ in range(200):
        J = random.choice([x for x in range(10, 203) if x % 4 == 2]); k = J // 2
        case = random.choice('abc')
        if case == 'a': pool = list(range(1, k + 1, 2))
        elif case == 'b': pool = [1] + list(range(4, k, 2))
        else: pool = list(range(3, k + 1, 2))
        Ns = sorted(random.sample(pool, random.randint(0, min(4, len(pool)))))
        if case == 'c': Ns = [2] + Ns
        sizes_desc = []
        v = random.randint(2, 5) + 12; prevN = 0
        for i, Nn in enumerate(Ns):
            sizes_desc += [v] * (Nn - prevN); prevN = Nn
            step = random.randint(1, 4)
            if case == 'c' and i == 0: step = 2 * random.randint(1, 2)
            v -= step
        v = max(v, 2)
        sizes_desc += [2] * (J - prevN)
        # ensure strictly decreasing distinct sizes kept the N pattern
        if thmF_case(J, sizes_desc) is None: continue
        r = thmF(J, sizes_desc); cnt += 1
        if r: fails.append((J, sizes_desc, r))
    P('Theorem F random J<=202:', cnt, 'failures', fails[:3])

    # ---- Theorem G exhaustive
    tot = 0; fails = []
    for J, hi in ((7, 7), (11, 5), (15, 4), (19, 3), (23, 3)):
        cntJ = 0
        for v in vectors(J, 1, hi):
            if not thmG_ok(J, v): continue
            r = thmG(J, v); cntJ += 1
            if r: fails.append((J, v, r))
        tot += cntJ; P('Theorem G J=%d sizes 1..%d: eligible %d' % (J, hi, cntJ))
    P('Theorem G exhaustive total', tot, 'failures', fails[:5], len(fails))
    fails = []; cnt = 0
    for _ in range(200):
        J = random.choice([x for x in range(7, 204) if x % 4 == 3])
        Ns = sorted(random.sample(range(1, J - 3), random.randint(0, 4)))
        # enforce: evens then odds
        ev = [x for x in Ns if x % 2 == 0]; od = [x for x in Ns if x % 2]
        Ns = sorted(set(ev + [x for x in od if not ev or x > max(ev)]))
        v = 1 + sum(random.randint(1, 3) for _ in Ns); sizes = []; prevN = 0
        for Nn in Ns:
            sizes += [v] * (Nn - prevN); prevN = Nn; v -= random.randint(1, 3); v = max(v, 2)
        sizes += [1] * (J - prevN)
        if not thmG_ok(J, sizes): continue
        r = thmG(J, sizes); cnt += 1
        if r: fails.append((J, sizes, r))
    P('Theorem G random J<=203:', cnt, 'failures', fails[:3])

    # ---- Theorem M random
    fails = []; cnt = 0; tight = 0
    for _ in range(150):
        J = random.choice([3] + [x for x in range(5, 152, 2)])
        k = (J - 1) // 2; b0 = 1 if (J % 4 == 1 or J == 3) else 2
        d = {t: random.randint(0, 3) for t in range(-k, k + 1) if t}
        S = sum(t * x for t, x in d.items())
        while S != 0:
            t = -min(k, abs(S)) if S > 0 else min(k, abs(S))
            d[t] += 1; S += t
        Mt = {t: b0 + x for t, x in d.items()}
        r, z, nE = thmM(J, Mt, extra=random.randint(0, 2)); cnt += 1
        if r: fails.append((J, Mt, r))
    P('Theorem M random J<=151:', cnt, 'failures', fails[:3])

    # ---- A3
    for J in (4, 5, 6, 7):
        ci = core_info(J)
        P('A3 core J=%d: T=%d B=%d s=%d beta=%d shifts=%s' % (J, ci['T'], ci['B'], ci['s'], ci['beta'], sorted(ci['shifts'])))
    tot = 0; fails = []
    for J, hi in ((4, 8), (5, 7), (6, 6), (7, 6)):
        cntJ = 0
        for v in vectors(J, 2, hi):
            if not a3_ok(J, v): continue
            r = a3(J, v); cntJ += 1
            if r: fails.append((J, v, r))
        tot += cntJ; P('Theorem A3 J=%d sizes 2..%d: eligible %d' % (J, hi, cntJ))
    P('Theorem A3 exhaustive total', tot, 'failures', fails[:5], len(fails))
    fails = []; cnt = 0
    for _ in range(300):
        J = random.choice((4, 5, 6, 7))
        v = [random.randint(2, 60) for _ in range(J)]
        if not a3_ok(J, v): continue
        r = a3(J, v); cnt += 1
        if r: fails.append((J, v, r))
    P('Theorem A3 random sizes<=60:', cnt, 'failures', fails[:3])

if __name__ == '__main__' and 'a3only' in sys.argv:
    tot = 0; fails = []
    for J, hi in ((4, 8), (5, 7), (6, 6), (7, 6)):
        cntJ = 0
        for v in vectors(J, 2, hi):
            if not a3_ok(J, v): continue
            r = a3(J, v); cntJ += 1
            if r: fails.append((J, v, r))
        tot += cntJ; print('Theorem A3 J=%d sizes 2..%d: eligible %d' % (J, hi, cntJ))
    print('Theorem A3 exhaustive total', tot, 'failures', fails[:5], len(fails))
    fails = []; cnt = 0
    for _ in range(400):
        J = random.choice((4, 5, 6, 7))
        v = [random.randint(2, 60) for _ in range(J)]
        if J == 7 and random.random() < 0.7:
            a = random.randint(10, 60); b = random.randint(2, a - 1); c = random.randint(2, 60)
            v = [a, b, b, c, c, c, c] if random.random() < 0.5 else [a, a, a, b, b, c, c]
        if not a3_ok(J, v): continue
        r = a3(J, v); cnt += 1
        if r: fails.append((J, v, r))
    print('Theorem A3 random sizes<=60:', cnt, 'failures', fails[:3])
