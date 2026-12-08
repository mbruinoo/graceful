# Try to break the band criterion (PROOF.txt §1) on random graceful band placements.
# Usage: python3 bandbreak.py [trials] [seed]
import sys, random
from core import ranks, is_graceful, removable_slow, peel_greedy

def random_band(rng, maxN=14):
    """c=0, bottom block 1..p, top block m-q+1..m, band p+1..m-q, each band point joined to a block vertex,
    band lengths exactly p+1..m-q.  Random DFS with restarts.  Returns (lab, E, p, q) or None."""
    for _ in range(200):
        N = rng.randint(2, maxN); p = rng.randint(0, 6); q = rng.randint(0, 6)
        if p + q == 0: continue
        m = p + q + N
        blocks = list(range(1, p + 1)) + list(range(m - q + 1, m + 1))
        band = list(range(p + 1, m - q + 1)); need = set(range(p + 1, m - q + 1))
        att = {}
        pts = band[:]; rng.shuffle(pts)
        steps = [0]
        def dfs(i, used):
            steps[0] += 1
            if steps[0] > 20000: return False
            if i == len(pts): return True
            x = pts[i]; cand = blocks[:]; rng.shuffle(cand)
            for y in cand:
                L = abs(x - y)
                if L in need and L not in used:
                    att[x] = y; used.add(L)
                    if dfs(i + 1, used): return True
                    used.discard(L); del att[x]
            return False
        if dfs(0, set()):
            lab = {('v', x): x for x in range(m + 1)}
            E = [(('v', 0), ('v', y)) for y in blocks] + [(('v', att[x]), ('v', x)) for x in band]
            return lab, E, p, q
    return None

def analyse(lab, E, p, q):
    m = len(E); pos = {v: lab[v] for v in lab}
    assert is_graceful(pos, E)
    band = [('v', x) for x in range(p + 1, m - q + 1)]
    arm = {}; r = {}
    for a, b in E:
        if b in band: arm[b] = a; r[b] = abs(lab[a] - lab[b])
    typ = {v: ('B' if lab[arm[v]] <= p else 'T') for v in band}
    def over(w, v):   # w's bracket passes strictly over v
        lo, hi = sorted((lab[arm[w]], lab[w])); return lo < lab[v] < hi
    def P(v, w): return over(w, v) == (r[w] > r[v])
    # (c): LR removable iff P(v|w) for all other band leaves
    for v in band:
        lr = removable_slow(pos, E, v)
        pc = all(P(v, w) for w in band if w != v)
        assert lr == pc, ('(c) fails', v)
    # (e)
    for v in band:
        for w in band:
            if v == w: continue
            if typ[v] == typ[w] == 'B': assert P(v, w) == P(w, v) == ((lab[v] < lab[w]) == (r[v] < r[w]))
            if typ[v] == typ[w] == 'T': assert P(v, w) == P(w, v) == ((lab[v] < lab[w]) == (r[v] > r[w]))
            if typ[v] == 'B' and typ[w] == 'T': assert P(v, w) != P(w, v)
    Bs = [v for v in band if typ[v] == 'B']; Ts = [v for v in band if typ[v] == 'T']
    c1 = all(r[a] < r[b] for a, b in zip(Bs, Bs[1:]))
    c2 = all(r[a] > r[b] for a, b in zip(Ts, Ts[1:]))
    res = {'i': c1, 'ii': c2}
    if not c2: return res
    # interval formula (uses (ii) only)
    idx = {t: i + 1 for i, t in enumerate(Ts)}
    I = {}
    for v in Bs:
        direct = {idx[t] for t in Ts if not P(v, t)}
        A = sum(1 for t in Ts if lab[t] < lab[v]); L = sum(1 for t in Ts if r[t] > r[v])
        formula = set(range(min(A, L) + 1, max(A, L) + 1))
        assert direct == formula, ('interval formula', direct, formula)
        I[v] = formula
    sets = sorted(I.values(), key=len)
    chain = all(a <= b for a, b in zip(sets, sets[1:]))
    res['chain'] = chain
    ok, _, _ = peel_greedy(lab, E)
    res['buildable'] = ok
    if c1 and chain:
        assert ok, 'CRITERION BROKEN'
        # replay the proof's explicit order, checking LR on the actual shrinking placement
        Bord = sorted(Bs, key=lambda v: len(I[v])); gone = set(); order = []
        for v in Bord:
            for i in sorted(I[v] - gone): order.append(Ts[i - 1]); gone.add(i)
            order.append(v)
        order += [t for t in Ts if idx[t] not in gone]
        Ec = list(E)
        for v in order:
            verts = {x for e in Ec for x in e}; ps = ranks(lab, verts)
            assert removable_slow(ps, Ec, v), 'explicit order fails'
            Ec = [e for e in Ec if v not in e]
        # remaining: star with centre at 0, nested
        verts = {x for e in Ec for x in e}; ps = ranks(lab, verts)
        assert ps[('v', 0)] == 0 and all(('v', 0) in e for e in Ec)
    return res

if __name__ == '__main__':
    T = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
    rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
    stats = {}
    for _ in range(T):
        g = random_band(rng)
        if g is None: continue
        res = analyse(*g)
        key = (res['i'], res['ii'], res.get('chain'), res.get('buildable'))
        stats[key] = stats.get(key, 0) + 1
    print('(i, ii, chain, buildable): count   [all asserts of (c),(e),interval formula, criterion, explicit order passed]')
    for kk in sorted(stats, key=str): print(kk, stats[kk])
