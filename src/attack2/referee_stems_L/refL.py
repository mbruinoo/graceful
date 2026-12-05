"""Referee L: independent checker + construction for REPORT sections 2-3 (unequal bananas).
Stem = [mid, hub, [leaves]] ; centre label 0.  Run:  python3 -B refL.py"""
import itertools, random, sys

# ---------- independent checker (generic tree, BFS from label 0) ----------
def edges_of(stems):
    E = []
    for mid, hub, lv in stems:
        E.append((0, mid)); E.append((mid, hub))
        for x in lv: E.append((hub, x))
    return E

def is_growth(stems):
    E = edges_of(stems); m = len(E)
    labs = [0] + [s[0] for s in stems] + [s[1] for s in stems] + [x for s in stems for x in s[2]]
    if sorted(labs) != list(range(m + 1)): return False
    L = sorted(abs(a - b) for a, b in E)
    if L != list(range(1, m + 1)): return False
    adj = {}
    for a, b in E:
        adj.setdefault(a, []).append(b); adj.setdefault(b, []).append(a)
    # strictly decreasing along every path away from label 0
    stack = [(0, -1, 10**9)]
    seen = 0
    while stack:
        v, par, last = stack.pop(); seen += 1
        for w in adj[v]:
            if w == par: continue
            l = abs(v - w)
            if l >= last: return False
            stack.append((w, v, l))
    return seen == m + 1

def seam_ok(stems, p, tau):
    E = edges_of(stems)
    return max(s[1] for s in stems) <= p and all((max(a, b) > p) == (abs(a - b) > tau) for a, b in E)

def seams(stems):
    """all (p,tau): every hub <= p, edge upper>p iff length>tau"""
    E = edges_of(stems); m = len(E)
    hubmax = max(s[1] for s in stems)
    out = []
    for p in range(hubmax, m + 1):
        tau = sum(1 for a, b in E if max(a, b) <= p)
        if all((max(a, b) > p) == (abs(a - b) > tau) for a, b in E):
            out.append((p, tau))
    return out

# ---------- bases from README 20.3 / 20.6 / 20.7 / 20.8 ----------
def rng(a, b): return list(range(a, b + 1))

def pair_block(hubs, leaves):
    """hub ascending <-> leaf descending ("hub up one as leaf down one")"""
    assert len(hubs) == len(leaves), (hubs, leaves)
    return list(zip(hubs, reversed(leaves)))

def family(J):
    """returns H -> (e, [first leaves]) per README 20.8 families 1-3"""
    if J % 4 == 1 and J >= 5:
        k = J // 2; s = k // 2
        e = {}
        for i in range(1, k + 2): e[2*k + i] = 2*k + 2*i
        for i in range(k + 2, 2*k + 2): e[i - 1] = 2*i - 1
        blocks = [(rng(k+1, k+s), rng(s+1, 2*s)), ([k+s+1], [3*k+2+s]), (rng(k+s+2, 2*k+1), rng(1, s)),
                  ([2*k+2], [3*k+2]), (rng(2*k+3, 2*k+2+s), rng(3*k+3+s, 4*k+2)), (rng(2*k+s+3, 3*k+1), rng(3*k+3, 3*k+1+s))]
        hooked = False
    elif J % 4 == 0 and J >= 4:
        k = J // 2; s = k // 2
        e = {}
        for h in rng(k, 2*k - 1): e[h] = 4*k - h
        for h in rng(2*k + 1, 3*k): e[h] = 6*k + 1 - h
        blocks = [(rng(k, k+s-1), rng(s, 2*s-1)), ([k+s], [3*k+s]), (rng(k+s+1, 2*k-1), rng(1, s-1)),
                  (rng(2*k+1, 2*k+s), rng(3*k+s+1, 4*k)), (rng(2*k+s+1, 3*k-1), rng(3*k+1, 3*k+s-1)), ([3*k], [2*k])]
        hooked = False
    elif J % 4 == 3 and J >= 7:
        k = J // 2; s = (k - 1) // 2
        e = {}
        for h in rng(k + 1, 2*k + 1): e[h] = 4*k + 3 - h
        for h in rng(2*k + 2, 3*k + 1): e[h] = 6*k + 4 - h
        blocks = [(rng(k+1, k+s+1), rng(s, 2*s)), ([k+s+2], [3*k+s+3]), (rng(k+s+3, 2*k), rng(1, s-1)),
                  (rng(2*k+3, 2*k+s+1), rng(3*k+s+4, 4*k+1)), ([2*k+s+2], [3*k+s+2]), (rng(2*k+s+3, 3*k+1), rng(3*k+2, 3*k+s+1))]
        hooked = True
    else:
        raise ValueError
    first = {}
    for hs, ls in blocks:
        for h, l in pair_block(hs, ls): first.setdefault(h, []).append(l)
    if hooked:
        first[2*k + 2] = [k, 4*k + 2]
    return e, first, hooked

def base(J, M):
    if J == 3:
        m = 3*M + 6
        return [[m, 2, [7 + 3*t for t in range(M)]], [m-1, 4, [5 + 3*t for t in range(M)]],
                [m-3, 3, [1] + [6 + 3*t for t in range(M-1)]]]
    if J == 6:
        m = 6*M + 12; R = lambda a, lo, hi: [a + 6*t for t in range(lo, hi + 1)]
        return [[m, 5, [1] + R(9, 1, M-1)], [m-1, 7, R(7, 1, M)], [m-2, 8, R(4, 1, M)], [m-3, 4, R(5, 1, M)],
                [m-4, 9, [6] + R(8, 1, M-1)], [m-6, 3, [2] + R(6, 1, M-1)]]
    e, first, hooked = family(J)
    stems = []
    if not hooked:
        for h in sorted(e):
            stems.append([J*M + e[h], h, first[h] + [e[h] + J*t for t in range(1, M)]])
    else:
        assert M >= 2
        for h in sorted(e):
            if h == J: stems.append([J*M + J + 2, h, [J + 1 + J*t for t in range(1, M + 1)]])
            elif h == J + 1: stems.append([J*M + J, h, first[h] + [2*J + J*t for t in range(1, M - 1)]])
            else: stems.append([J*M + e[h] + 1, h, first[h] + [e[h] + J*t for t in range(1, M)]])
    return stems

# ---------- U1 and U3 ----------
def insert_block(stems, p, bs, sigma, pi):
    """bs: list of hub labels, sigma/pi: lists (values in 1..k) for index i"""
    k = len(bs)
    sh = lambda x: x + k if x > p else x
    new = [[sh(a), sh(b), [sh(x) for x in lv]] for a, b, lv in stems]
    byhub = {s[1]: s for s in new}
    for i, b in enumerate(bs): byhub[b][2].append(p + pi[i])
    return new

def U3(shifts):
    """returns (sigma, pi) lists aligned with shifts, for a full or punctured centred interval"""
    S = sorted(shifts); k = len(S)
    if k % 2 == 1:
        r = (k - 1) // 2; assert S == rng(-r, r)
        sg = [t + 1 if t >= 0 else t + 2*r + 2 for t in shifts]; pp = [2*t + 1 if t >= 0 else 2*t + 2*r + 2 for t in shifts]
    else:
        r = k // 2; assert S == rng(-r, -1) + rng(1, r)
        sg = [t if t > 0 else t + 2*r + 1 for t in shifts]; pp = [2*t if t > 0 else 2*t + 2*r + 1 for t in shifts]
    return sg, pp

def interval(N):
    if N % 2 == 0: return rng(-N//2, -1) + rng(1, N//2)
    return rng(-(N-1)//2, (N-1)//2)

def base_shifts(J):
    return interval(J)   # claimed: full if J odd (J=3 incl.), punctured if J even

def theorem_A(J, sizes):
    """sizes: list of length J (any order). returns stems or None if out of claimed range / nesting fails"""
    vals = sorted(set(sizes), reverse=True)
    n = [sizes.count(v) for v in vals]
    N = list(itertools.accumulate(n))
    U = [set(interval(x)) for x in N]
    if any(not (U[i] <= U[i+1]) for i in range(len(U) - 1)): return None
    if not (J == 3 or (J % 4 in (0, 1) and J >= 4) or J == 6 or (J % 4 == 3 and J >= 7)): return None
    if vals[-1] < (2 if (J % 4 == 3 and J >= 7) else 1): return None
    stems = base(J, vals[-1])
    p = {3: 5, 6: 10}.get(J, 2*J); c = J
    assert seam_ok(stems, p, p - J)
    for j in range(len(vals) - 1):
        for _ in range(vals[j] - vals[j+1]):
            sh = sorted(U[j]); sg, pp = U3(sh)
            stems = insert_block(stems, p, [J + t for t in sh], sg, pp)
    # check per-hub sizes
    want = {}
    for t in interval(J):
        j = min(i for i in range(len(U)) if t in U[i]); want[J + t] = vals[j]
    got = {s[1]: len(s[2]) for s in stems}
    assert got == want, (got, want)
    return stems

if __name__ == "__main__":
    pass
