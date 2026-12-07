"""Random compositions under C1 (hole insertion) and C2 (ladder cap); C3 anchor triominoes and additivity."""
import random, sys
from tb import *

random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 7)
LIMIT = 400  # max legs


def family(m):
    opts = [B1(m), B2(m), B4(m), B5(m)] + ([B3(m)] if m % 2 else [])
    return random.choice(opts)


def gen(m, depth):
    S = family(m)
    for _ in range(depth):
        sp = [T for T in splits(S, m)]
        T = random.choice(sp)
        if random.random() < 0.5:
            if 2 * T + 1 + len(S) > LIMIT: break
            H = gen(T, random.randrange(0, 2)) if 4 * T + len(S) < LIMIT else family(T)
            if len(S) + len(H) > LIMIT: break
            R = insert_hole(S, m, T, H)
            ok, why = check(R, m); assert ok, ("C1", m, T, why)
            assert is_split(R, T + 2 * len(H)), ("C1 split", m, T)
            stats['C1'] += 1
        else:
            if len(S) + 2 * T + 2 > LIMIT: break
            R = cap(S, m, T)
            ok, why = check(R, m); assert ok, ("C2", m, T, why)
            assert len(R) == len(S) + 2 * T + 2
            assert is_split(R, 2 * T + 1), ("C2 split", m, T)
            stats['C2'] += 1
        S = R
    return S

stats = {'C1': 0, 'C2': 0}
ks = set()
for t in range(3000):
    m = random.randrange(1, 8)
    S = gen(m, random.randrange(1, 4))
    ks.add((m, len(S)))
print("compositions verified:", stats, "distinct (m,k):", len(ks))

# ladder wrapper exactly as stated: (m,k) from (2m+1, k-2m-2), all k>=6m+5 small
cnt = 0
for m in range(1, 6):
    for H in [B1(2*m+1), B2(2*m+1), B4(2*m+1), B5(2*m+1), B3(2*m+1)]:
        R = insert_hole(B2(m), m, 2*m+1, H)
        assert check(R, m)[0] and len(R) == 2*m+2+len(H) and len(R) >= 6*m+5; cnt += 1
print("ladder wrappers ok:", cnt)

# negative controls: insert at a non-split, cap at a non-split
neg = 0; tot = 0
for m in range(1, 8):
    for S in [B1(m), B2(m), B4(m), B5(m)]:
        k = len(S)
        for T in range(m + 1, m + 2 * k):
            if is_split(S, T): continue
            tot += 1
            H = B1(T)
            if not check(insert_hole(S, m, T, H), m)[0]: neg += 1
            else: print("non-split insertion still valid", m, k, T)
print("NEG: non-split insertions rejected %d/%d" % (neg, tot))

# ---- C3 ----
def tilings(m, P, pi, limit=10**9, cap_nodes=2*10**6):
    lo, hi = m + P + 1, m + 4 * P
    used = set(); free = set(range(m + 1, m + P + 1)); asg = {}; out = []; nodes = [0]
    def rec():
        nodes[0] += 1
        if nodes[0] > cap_nodes or len(out) >= limit: return
        z = lo
        while z <= hi and z in used: z += 1
        if z > hi:
            out.append(dict(asg)); return
        for p in sorted(free):
            q = pi[p]
            for kind, y, cells in (('up', z, (z, z + p, z + q)), ('down', z + q, (z, z + q, z + q + p))):
                if kind == 'up' and q == p: continue
                if any(c > hi or c in used for c in cells): continue
                used.update(cells); free.discard(p); asg[p] = (y, kind)
                rec()
                used.difference_update(cells); free.add(p); del asg[p]
    rec()
    return out, nodes[0]

def triples_from_block(block, m, P):
    """Try to read a block as anchor form with anchors [m+1,m+P]."""
    A = set(range(m + 1, m + P + 1))
    byv = {v: u for u, v in block}
    pi = {}; tr = {}
    for p in A:
        if p not in byv: return None
        u = byv[p]; y = u - p
        if y not in byv: return None
        w = byv[y]
        q = abs(w - y)
        if q not in A: return None
        pi[p] = q; tr[p] = (y, 'up' if w > y else 'down')
    if sorted(pi.values()) != sorted(A): return None
    return pi, tr

for m in range(1, 41):
    for f, P in ((B2, m + 1), (B5, 2 * m + 1)):
        r = triples_from_block(f(m), m, P)
        assert r is not None, (f.__name__, m)
        pi, tr = r
        assert sorted(anchor_block(m, P, pi, tr)) == sorted(f(m))
print("ladder and B5 are anchor/triomino blocks for m<=40")

nblk = 0
store = {}
for m in range(1, 4):
    for P in range(m + 1, m + 7):
        A = list(range(m + 1, m + P + 1))
        for name, pi in (('cyc', {p: (A[(i + 1) % P]) for i, p in enumerate(A)}),
                         ('rand', dict(zip(A, random.sample(A, P))))):
            sols, nodes = tilings(m, P, pi, limit=200)
            for s in sols:
                b = anchor_block(m, P, pi, s); assert check(b, m)[0], (m, P); nblk += 1
            store[(m, P, name)] = (pi, sols)
            if name == 'cyc': print("cyclic pi m=%d P=%d tilings found (cap 200): %d" % (m, P, len(sols)))
print("anchor blocks verified:", nblk)
# additivity: (m,P1) tiling + (m+P1,P2) tiling -> (m,P1+P2)
add = 0
for m in range(1, 3):
    for P1 in range(m + 1, m + 5):
        for P2 in range(m + P1 + 1, m + P1 + 4):
            A1 = list(range(m + 1, m + P1 + 1)); A2 = list(range(m + P1 + 1, m + P1 + P2 + 1))
            pi1 = {p: A1[(i + 1) % P1] for i, p in enumerate(A1)}
            pi2 = {p: A2[(i + 1) % P2] for i, p in enumerate(A2)}
            s1, _ = tilings(m, P1, pi1, limit=3); s2, _ = tilings(m + P1, P2, pi2, limit=3)
            for a in s1:
                for b in s2:
                    P = P1 + P2
                    # tiling 1 covers [m+P1+1, m+4P1] -> move to [m+P+1, m+P+3P1];
                    # tiling 2 covers [m+P1+P2+1, m+P1+4P2] -> move to [m+P+3P1+1, m+4P]
                    s1shift = (m + P + 1) - (m + P1 + 1)
                    tr = {p: (y + s1shift, kd) for p, (y, kd) in a.items()}
                    s2shift = (m + P + 1 + 3 * P1) - (m + P1 + P2 + 1)
                    tr.update({p: (y + s2shift, kd) for p, (y, kd) in b.items()})
                    pi = dict(pi1); pi.update(pi2)
                    blk = anchor_block(m, P, pi, tr)
                    ok, why = check(blk, m); assert ok, (m, P1, P2, why); add += 1
print("additivity concatenations verified:", add)
