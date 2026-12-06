# ee_thmB.py -- referee EE: build the placements of Theorem B (unequal4b/REPORT.md) from the README
# Theorem 22.8 core with own code, using only the (separately verified) gadget permutations.
import gzip, json, sys, random
from collections import Counter
from itertools import combinations_with_replacement
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from ee_lib import *

CERT = '/home/user/graceful/src/attack2/explore/unequal4b/gadgets_16.jsonl.gz'
G = {}
for line in gzip.open(CERT, 'rt'):
    d = json.loads(line); G[tuple(sorted(d['O']))] = {i + 1: v for i, v in enumerate(d['rho'])}

def profile(J, sizes):
    k = (J - 1) // 2; cnt = Counter(sizes)
    odd = [v for v, n in cnt.items() if n % 2]
    assert len(odd) == 1
    c = odd[0]; rest = list(sizes); rest.remove(c); rest.sort(reverse=True)
    p = rest[0::2]; assert rest[0::2] == rest[1::2]
    f = [x - 2 for x in p] + [0]          # f[a-1] = f_a, f[k] = f_{k+1} = 0
    Delta = {b: f[b - 1] - f[b] for b in range(1, k + 1)}
    return c, p, c - 2, Delta

def excluded(z, Delta):
    O = [b for b, d in Delta.items() for _ in range(d)]
    return z == 0 and (len(O) == 1 or (len(O) % 2 == 1 and set(O) == {1}))

def build_rho(J, z, Delta):
    """Theorem B pieces; returns permutation rho with jumps 2X(O,z), and log of gadgets used."""
    pieces = []; used = []
    pairs = {b: d // 2 for b, d in Delta.items()}
    Op = sorted(b for b, d in Delta.items() if d % 2)
    zeros = z
    if len(Op) >= 2:
        blocks = []
        L = list(Op)
        if len(L) % 2 == 1: blocks.append(tuple(L[:3])); L = L[3:]
        while L: blocks.append(tuple(L[:2])); L = L[2:]
        for bl in blocks: pieces.append(G[bl]); used.append(bl)
    elif len(Op) == 1:
        b = Op[0]
        if zeros >= 1:
            pieces.append(reversal(2 * b + 1)); zeros -= 1; used.append(('R', 2 * b + 1))
        else:
            cands = [c for c in pairs if pairs[c] > 0 and (b, c) != (1, 1)]
            assert cands, "excluded case reached build"
            c = random.choice(cands); pairs[c] -= 1
            key = tuple(sorted((b, c, c))); pieces.append(G[key]); used.append(key)
    for b, n in pairs.items():
        for _ in range(n):
            sh = shuffle(b); pieces.append(interleave(sh, sh))
    for _ in range(zeros): pieces.append({1: 1})
    return concat(pieces), used

def build(J, sizes, stems):
    k = (J - 1) // 2
    c, p, z, Delta = profile(J, sizes)
    if excluded(z, Delta): return None, None
    rho, used = build_rho(J, z, Delta)
    assert is_perm(rho)
    e = Counter({0: z});
    for a in range(1, k + 1): e[a] = e[-a] = p[a - 1] - 2
    got = Counter((rho[y] - y) for y in rho)
    assert all(v % 2 == 0 for v in got), "odd jump"
    assert +Counter({v // 2: n for v, n in got.items()}) == +e, (sizes, got, e)
    assert max([0] + [max(u) for u in used if u[0] != 'R']) <= k
    edges, hs = deal_A4(J, stems, rho, lambda t, y: k + t // 2)
    return edges, used

def vectors(J, H):
    for v in combinations_with_replacement(range(2, H + 1), J):
        if sum(1 for n in Counter(v).values() if n % 2) == 1: yield v

if __name__ == '__main__':
    random.seed(1)
    tot = Counter()
    stems_cache = {}
    def stems(J):
        if J not in stems_cache:
            st = core_A4(J); assert core_hyp_A4(J, st) is True, J; stems_cache[J] = st
        return stems_cache[J]
    ranges = [(5, 10), (7, 7), (9, 5), (11, 5), (13, 4), (15, 4), (17, 3), (19, 3), (21, 3), (23, 3)]
    for J, H in ranges:
        nb = nx = 0
        for v in vectors(J, H):
            edges, used = build(J, list(v), stems(J))
            if edges is None: nx += 1; continue
            r = check_tree(J, 4, list(v), edges); assert r is True, (J, v, r)
            nb += 1
        print("J=%d sizes 2..%d: built+checked %d, excluded %d" % (J, H, nb, nx)); sys.stdout.flush()
        tot['built'] += nb; tot['excl'] += nx
    # random odd J <= 33, including deep profiles (drops at every a up to k)
    nr = 0; gad = Counter()
    for it in range(3000):
        J = random.choice(range(5, 34, 2)); k = (J - 1) // 2
        mode = random.random()
        if mode < 0.5:
            p = sorted([random.randint(2, 40) for _ in range(k)], reverse=True)
        else:   # every Delta in {0,1,2,3} -> many distinct odd entries, entries near k
            p = []; cur = 2
            for a in range(k, 0, -1): cur += random.choice([0, 1, 1, 2, 3]); p.append(cur)
            p.sort(reverse=True)
        c = random.choice([2, 2, 3, random.randint(2, 40)])
        sizes = [c] + [x for x in p for _ in (0, 1)]
        if sum(1 for n in Counter(sizes).values() if n % 2) != 1: continue
        edges, used = build(J, sizes, stems(J))
        if edges is None: tot['rand_excl'] += 1; continue
        r = check_tree(J, 4, sizes, edges); assert r is True, (J, sizes, r)
        nr += 1
        for u in used: gad[u[0] if u[0] == 'R' else ('T' if len(u) == 2 else ('W' if len(set(u)) == 3 else 'L'))] += 1
    print("random odd J<=33: built+checked", nr, "excluded", tot['rand_excl'], "pieces used", dict(gad))
    print("totals", dict(tot))
