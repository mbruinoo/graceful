# goal2.py -- several odd multiplicities (Theorem C of the REPORT).  For an arrangement e (hub with half-shift h
# gets e_h = size - 2 extra leaves) write g_a = min(e_a, e_-a), surplus s_a = e_a - e_-a.
# Theorem C: reached if (i) g_1 >= g_2 >= ... >= g_k, (ii) the surplus multiset U = sum |s_a| x {sign(s_a) a}
# is a union of rotation rows Rot(u, v) = {u^v, (-v)^u}, and (iii) the pieces balance (see is_C).
# Builds the placement from pieces and checks it; compares with the exact decision (cover.py).
import sys
from collections import Counter
from itertools import product
from cover import arrangements, reached, vectors, odd_mults
from assemble import deal_perm, excluded, load_gadgets, concat, interleave
from check import check
from core import placement

def rot(u, v):                    # jumps: v times +u, u times -v, on [1, u+v]
    return {x: (x + u if x <= v else x - v) for x in range(1, u + v + 1)}

def rot_decomp(pos, neg):
    """pos/neg: Counter value -> count (values > 0).  Decompose {+u}^pos[u}, {-v}^neg[v} into rotations."""
    pos = +pos; neg = +neg
    if not pos and not neg: return []
    if not pos or not neg: return None
    u = max(pos)
    for v in sorted(neg, reverse=True):
        if pos[u] >= v and neg[v] >= u:
            p2 = pos.copy(); n2 = neg.copy(); p2[u] -= v; n2[v] -= u
            r = rot_decomp(p2, n2)
            if r is not None: return [(u, v)] + r
    return None

def layers(J, e):
    k = (J - 1) // 2; g = [min(e[k + a], e[k - a]) for a in range(1, k + 1)] + [0]
    if any(g[i] < g[i + 1] for i in range(k)): return None
    O = [b for b in range(1, k + 1) for _ in range(g[b - 1] - g[b])]
    pos = Counter(); neg = Counter()
    for a in range(1, k + 1):
        d = e[k + a] - e[k - a]
        if d > 0: pos[a] += d
        if d < 0: neg[a] += -d
    return e[k], O, pos, neg

def is_C(J, e):
    L = layers(J, e)
    if L is None: return None
    z, O, pos, neg = L
    R = rot_decomp(pos, neg)
    if R is None: return None
    sizes = [u + v for u, v in R]
    if excluded(z, O): sizes += [2 * b for b in O]; base = 0; sym = None
    else: base = (2 * sum(O) + z) % 2; sym = True
    for sg in product((1, -1), repeat=len(sizes)):
        if abs(base + sum(a * b for a, b in zip(sg, sizes))) <= 1:
            return z, O, R, sizes, sg, sym
    return None

def build_C(J, e, G):
    z, O, R, sizes, sg, sym = is_C(J, e); k = (J - 1) // 2
    A, B = [], []                                   # halves, as lists of permutations (JMs)
    if sym:
        rho = deal_perm(z, O, G)                    # 2X_sym; split into odd/even positions
        D = len(rho)
        A.append({(x + 1) // 2: (rho[x] + 1) // 2 for x in range(1, D + 1, 2)})
        B.append({x // 2: rho[x] // 2 for x in range(2, D + 1, 2)})
        pieces = [rot(u, v) for u, v in R]
    else:
        from assemble import shuffle
        pieces = [rot(u, v) for u, v in R] + [shuffle(b) for b in O]
    for p, s in zip(pieces, sg): (A if s > 0 else B).append(p)
    a, b = concat(A), concat(B)
    if len(a) < len(b): a, b = b, a
    rho = interleave(a, b)
    pool = {}
    for i in range(J): pool.setdefault(i - k, []).extend([i] * e[i])
    items = [(pool[(rho[x] - x) // 2].pop(), x, rho[x]) for x in sorted(rho)]
    return placement(J, items)

if __name__ == "__main__":
    G = load_gadgets(sys.argv[1])
    for J, H in [(5, 8), (7, 5), (9, 4), (11, 3)]:
        k = (J - 1) // 2; st = Counter()
        for v in vectors(J, 2, H):
            if odd_mults(v) < 3: continue
            hit = None
            for arr in arrangements(v):
                e = [x - 2 for x in arr]
                if sum((i - k) * e[i] for i in range(J)): continue
                if is_C(J, e): hit = e; break
            ex = reached(J, v) is not None
            if hit:
                m, ed, s = build_C(J, hit, G); assert check(J, 4, list(v), m, ed) is True, v
                assert ex
            st[("C" if hit else "-") + ("/reached" if ex else "/not")] += 1
        print("J=%d sizes 2..%d, >=3 odd multiplicities: %s" % (J, H, dict(st)))
