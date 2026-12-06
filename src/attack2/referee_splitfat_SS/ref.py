# Independent referee check of split fattening (Theorem A). Written from the statement only.
import itertools, random, sys
from collections import defaultdict
random.seed(12345)

def partitions(n, mx=None):
    if mx is None: mx = n
    if n == 0: yield (); return
    for k in range(min(n, mx), 0, -1):
        for r in partitions(n-k, k): yield (k,)+r

def valid_deal(legs, M):
    """legs: list of label sequences (excluding the centre 0). Definition check."""
    labs = [0]; nums = []
    for leg in legs:
        prev = 0; pn = None
        for idx, x in enumerate(leg):
            if not (0 <= x <= M): return False
            labs.append(x); d = abs(x-prev)
            if idx == 0 and x <= 0: return False   # first move up
            if pn is not None and not d < pn: return False  # strictly decreasing outward
            nums.append(d); pn = d; prev = x
    return sorted(labs) == list(range(M+1)) and sorted(nums) == list(range(1, M+1))

def all_deals(M):
    """All valid deals on M edges, over all spiders (legs of length>=1), up to leg order. brute force."""
    res = set()
    for lens in partitions(M):
        L = len(lens)
        # DFS: assign numbers M..1 to legs; each leg walk is determined by its numbers and direction
        tips = [0]*L; cnt = [0]*L; used = set([0]); legs = [[] for _ in range(L)]
        def rec(num):
            if num == 0:
                res.add(tuple(sorted(tuple(l) for l in legs))); return
            for i in range(L):
                if cnt[i] == lens[i]: continue
                # symmetry: among identical-length untouched legs, only first
                for sgn in (1, -1):
                    if cnt[i] == 0 and sgn == -1: continue
                    y = tips[i] + sgn*num
                    if y < 0 or y > M or y in used: continue
                    old = tips[i]; tips[i] = y; cnt[i] += 1; used.add(y); legs[i].append(y)
                    rec(num-1)
                    legs[i].pop(); used.discard(y); cnt[i] -= 1; tips[i] = old
        rec(M)
    return [list(map(list, d)) for d in res]

def psis_for_set(B, cap=60):
    """All (up to cap) permutations psi of B (list) with jump set == B, each element once."""
    B = sorted(B); Bs = set(B); out = []
    psi = {}; usedimg = set(); usedjump = set()
    def rec(idx):
        if len(out) >= cap: return
        if idx == len(B): out.append(dict(psi)); return
        x = B[idx]
        for y in B:
            j = y-x
            if y in usedimg or j not in Bs or j in usedjump: continue
            psi[x] = y; usedimg.add(y); usedjump.add(j)
            rec(idx+1)
            usedimg.discard(y); usedjump.discard(j); del psi[x]
    rec(0)
    return out

def sym_subsets(m):
    pairs = list(range(1, m+1))
    for mask in range(1 << (m+1)):
        S = []
        if mask & 1: S.append(0)
        for a in range(1, m+1):
            if mask >> a & 1: S += [a, -a]
        if S: yield tuple(sorted(S))

def ss_blocks(m, cap=60):
    d = {}
    for B in sym_subsets(m):
        p = psis_for_set(B, cap)
        if p: d[B] = p
    return d

def partitions_into(m, blocks):
    W = list(range(-m, m+1)); keys = list(blocks.keys())
    out = []
    def rec(rem, chosen):
        if not rem: out.append(list(chosen)); return
        x = min(rem)
        for B in keys:
            if B[0] == x and set(B) <= rem:
                chosen.append(B); rec(rem - set(B), chosen); chosen.pop()
    rec(set(W), [])
    return out

def glue(S, m, parts, Tlist, n):
    """parts: list of (block, psi); Tlist: deal of T_t (list of legs) on n edges for each part."""
    k = 2*m+1; legs = [list(l) for l in S]
    for (B, psi), T in zip(parts, Tlist):
        for i in B:
            for leg in T:
                cur = i; new = []
                for j, l in enumerate(leg):
                    new.append(k*l + cur); cur = psi[cur]
                legs.append(new)
    return legs

if __name__ == "__main__":
    dealsCache = {}
    def deals(n):
        if n not in dealsCache: dealsCache[n] = all_deals(n)
        return dealsCache[n]
    tot = 0
    for M in range(1, 8):
        ds = deals(M); tot += len(ds)
        assert all(valid_deal(d, M) for d in ds)
        print("edges", M, "valid deals (up to leg order, all spiders):", len(ds))
    print("total deals on 1..7 edges:", tot)
    nglued = 0; nfail = 0; nparts_total = 0
    for m in range(3, 8):
        blocks = ss_blocks(m)
        P = partitions_into(m, blocks)
        sizes = sorted(tuple(sorted(len(B) for B in p)) for p in P)
        print("m=%d: self-similar symmetric subsets: %d ; block partitions: %d" % (m, len(blocks), len(P)))
        print("   size patterns:", sorted(set(sizes)))
        nparts_total += len(P)
        for p in P:
            trials = 12 if m <= 6 else 6
            for _ in range(trials):
                n = random.choice([1, 2, 3, 4, 5])
                S = random.choice(deals(m))
                parts = [(B, random.choice(blocks[B])) for B in p]
                Ts = [random.choice(deals(n)) for _ in p]
                G = glue(S, m, parts, Ts, n)
                M = m + (2*m+1)*n
                nglued += 1
                if not valid_deal(G, M):
                    nfail += 1; print("FAIL", m, p, n)
    print("partitions total:", nparts_total, " glued deals built:", nglued, " failures:", nfail)
