# Referee TT: own certificate for a linear block family (all i >= 0), plus exact checks.
# Method: substitute i = 2*i' + p (p = 0, 1).  Then every displacement progression has a fixed
# parity, and each parity class of D_o, D_e is a union of intervals on the lattice of step 2.
# Each set (interval or class) is walked by IDENTITIES of linear functions of i' (start of next piece
# == one past end of previous), with every piece length >= 1 for all i' >= 0.  Such a chain is a
# partition for every i' >= 0.  Independent of prove.py / cert5.py / kinds.py.
import sys, json
from collections import Counter
from tt_sets import SETS, concrete

def lin(c, a): return (c, a)          # c + a*i'
def add(f, g): return (f[0] + g[0], f[1] + g[1])
def nonneg_all(f): return f[0] >= 0 and f[1] >= 0     # f(i') >= 0 for all i' >= 0 (sufficient)
def ge_all(f, g): d = (f[0]-g[0], f[1]-g[1]); return d[0] >= 0 and d[1] >= 0

def setfun(pt, K0, p):
    # (c, a) in K, K = K0 + 2i = K0 + 2p + 4i'
    c, a = pt
    return (c + a * (K0 + 2 * p), 4 * a)

def walk(intervals, pieces, step):
    """intervals: list of (lo, hi) linear; pieces: list of (start, n) linear; step 1 or 2."""
    used = [False] * len(pieces)
    for lo, hi in intervals:
        stop = add(hi, (step, 0))
        if lo == stop:            # identically empty
            continue
        if not ge_all(hi, lo):    # must be nonempty for all i' >= 0 (or identically empty)
            return False, f"interval {lo},{hi} not nonempty for all i'"
        cur = lo; guard = 0
        while cur != stop:
            cand = [j for j, (s, n) in enumerate(pieces) if not used[j] and s == cur]
            if len(cand) != 1:
                return False, f"at {cur}: {len(cand)} candidates (interval {lo},{hi})"
            j = cand[0]; used[j] = True
            s, n = pieces[j]
            cur = add(s, (step * n[0], step * n[1]))
            guard += 1
            if guard > 10000: return False, "loop"
    if not all(used): return False, f"unused pieces {[pieces[j] for j in range(len(pieces)) if not used[j]]}"
    return True, ""

def certify(fam, K0, D, kind):
    assert D == 2
    S = SETS[kind]
    out = []
    for p in (0, 1):
        src, tgt, dis = [], {"o": [], "e": []}, {"o": [], "e": []}
        for part, s, v, n, a_s, a_v, a_n in fam:
            S_ = (s + a_s * p, 2 * a_s); V_ = (v + a_v * p, 2 * a_v); N_ = (n + a_n * p, 2 * a_n)
            if not (N_[0] >= 1 and N_[1] >= 0):
                return False, f"block length can drop below 1: {part,s,v,n}"
            src.append((S_, N_)); tgt[part].append((V_, N_))
            d0 = (V_[0] - S_[0] - N_[0] + 1, V_[1] - S_[1] - N_[1])
            dis[part].append((d0, N_))
        ivs = lambda L: [(setfun(lo, K0, p), setfun(hi, K0, p)) for lo, hi in L]
        # interval sets must be disjoint and increasing for all i' >= 0
        for name in ("U", "Vo", "Ve"):
            I = ivs(S[name])
            for (l1, h1), (l2, h2) in zip(I, I[1:]):
                if not ge_all(l2, add(h1, (2, 0))):   # gap of at least one
                    return False, f"{name} intervals not separated"
        ok, why = walk(ivs(S["U"]), src, 1);            out.append(("U", p, ok, why))
        ok, why = walk(ivs(S["Vo"]), tgt["o"], 1);      out.append(("Vo", p, ok, why))
        ok, why = walk(ivs(S["Ve"]), tgt["e"], 1);      out.append(("Ve", p, ok, why))
        for name, part in (("Do", "o"), ("De", "e")):
            lo, hi, holes = S[name]
            lo, hi = setfun(lo, K0, p), setfun(hi, K0, p)
            hs = [setfun(h, K0, p) for h in holes]
            for r in (0, 1):
                pcs = [(d0, n) for d0, n in dis[part] if d0[0] % 2 == r]
                # every slope is even, so parity is the constant term's
                assert all(d0[1] % 2 == 0 for d0, n in dis[part])
                lr = lo if lo[0] % 2 == r else add(lo, (1, 0))
                hr = hi if hi[0] % 2 == r else add(hi, (-1, 0))
                hr_ = [h for h in hs if h[0] % 2 == r]
                # holes inside [lr, hr] and in a fixed order for all i' >= 0
                hr_.sort(key=lambda h: (h[1], h[0]))
                hr_.sort(key=lambda h: h[0])
                chain = [lr] + hr_ + [hr]
                # sort holes so that consecutive ones are ordered for all i' >= 0
                import itertools
                okorder = None
                for perm in itertools.permutations(hr_):
                    pts = [lr] + list(perm) + [hr]
                    good = all(ge_all(pts[t+1], pts[t]) for t in range(len(pts)-1)) and \
                           all(pts[t+1] != pts[t] for t in range(1, len(pts)-2))
                    # holes strictly inside: lr <= h <= hr, h distinct
                    if good: okorder = list(perm); break
                if okorder is None:
                    out.append((name + str(r), p, False, "hole order not fixed")); continue
                pts = okorder
                ivl = []
                a = lr
                for h in pts:
                    ivl.append((a, add(h, (-2, 0)))); a = add(h, (2, 0))
                ivl.append((a, hr))
                # allow identically empty intervals (b = a - 2); others must be >= 1 element for all i'
                ivl2 = []
                for a_, b_ in ivl:
                    if add(b_, (2, 0)) == a_: continue
                    ivl2.append((a_, b_))
                ok, why = walk(ivl2, pcs, 2); out.append((name + str(r), p, ok, why))
    return all(o[2] for o in out), out

def exact(fam, K0, D, i, kind):
    K = K0 + D * i
    S = concrete(kind, K)
    U, V, Dd = Counter(), {"o": Counter(), "e": Counter()}, {"o": Counter(), "e": Counter()}
    for part, s, v, n, a, b, c in fam:
        s, v, n = s + a * i, v + b * i, n + c * i
        if n < 1: return False
        for j in range(n):
            u, w = s + j, v + n - 1 - j
            U[u] += 1; V[part][w] += 1; Dd[part][w - u] += 1
    return (U == Counter(S["U"]) and V["o"] == Counter(S["Vo"]) and V["e"] == Counter(S["Ve"])
            and Dd["o"] == Counter(S["Do"]) and Dd["e"] == Counter(S["De"]))

if __name__ == "__main__":
    F = json.load(open(sys.argv[1])); fam = [tuple(b) for b in F["blocks"]]
    kind = F.get("kind", "J3"); K0, D = F["K0"], F["D"]
    N = int(sys.argv[2]) if len(sys.argv) > 2 else 400
    ok, detail = certify(fam, K0, D, kind)
    bad = [i for i in range(N + 1) if not exact(fam, K0, D, i, kind)]
    print(sys.argv[1].split('/')[-1], kind, f"K0={K0}", f"blocks={len(fam)}",
          "symbolic:", ok, f"exact i=0..{N} bad={bad[:10]}{'...' if len(bad)>10 else ''}")
    if not ok:
        for d in detail:
            if not d[2]: print("   ", d)
