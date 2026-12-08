# Independent referee check of Theorem CH (transfer2/PROOF.txt).  Does not import chain.py or tlib.py.
import random, sys
from fractions import Fraction as F

def s_of(t, n):
    return n - t//2 if t % 2 == 0 else (t+1)//2

def make_chain(n, p, k, strat, rng):
    """Chain from the definition in PROOF.txt §0. Returns edges, kept dict z->(tau, r)."""
    d = 2*p+1
    assert 1 <= k <= d and n - p - 1 >= p + 1 - 1
    P = set(range(p+1, n-p))           # W = [p+1, n-p-1]
    edges = [(0, s_of(t, n)) for t in range(d)]
    kept = {}
    prob = rng.random()
    for t in range(k):
        st = s_of(t, n)
        if t == k-1:
            K = set(P)
        else:
            S = st + s_of(t+1, n)
            K = {x for x in P if (S - x) not in P}          # forced
            free = sorted(x for x in P if (S - x) in P and x <= S - x)
            for x in free:
                if strat == 'none': take = False
                elif strat == 'all': take = True
                elif strat == 'half': take = rng.random() < 0.5
                else: take = rng.random() < prob
                if take: K |= {x, S - x}
        for z in K:
            edges.append((st, z)); kept[z] = (t, abs(z - st))
        P -= K
        if t < k-1:
            S = st + s_of(t+1, n)
            assert all((S - x) in P for x in P), "pool not symmetric"
    assert not P
    return edges, kept

def graceful(edges, m):
    labs = set()
    for a, b in edges: labs |= {a, b}
    L = sorted(abs(a-b) for a, b in edges)
    return labs == set(range(m+1)) and L == list(range(1, m+1)) and len(edges) == m

def run(n, p, k, strat, rng, pairs_check=True):
    d = 2*p+1
    edges, kept = make_chain(n, p, k, strat, rng)
    assert graceful(edges, n), "chain not graceful"
    Kval = {z: abs(F(r) - F(n - tau, 2)) for z, (tau, r) in kept.items()}
    # tie check: ties only within one type
    byK = {}
    for z, kv in Kval.items(): byK.setdefault(kv, set()).add(kept[z][0] % 2)
    assert all(len(v) == 1 for v in byK.values()), "tie across types"
    # pair check: B-T pairs, required order from definition vs K
    if pairs_check:
        zs = list(kept)
        rng.shuffle(zs)
        for v in zs[:60]:
            for w in zs[:60]:
                if kept[v][0] % 2 == 1 and kept[w][0] % 2 == 0:
                    rv, rw = kept[v][1], kept[w][1]
                    sv, sw = s_of(kept[v][0], n), s_of(kept[w][0], n)
                    # does w's bracket pass strictly over v ?  P(v|w) = (over <=> rw > rv)
                    over = min(sw, w) < v < max(sw, w)
                    Pvw = (over == (rw > rv))
                    over2 = min(sv, v) < w < max(sv, v)
                    Pwv = (over2 == (rv > rw))
                    assert Pvw != Pwv, "not exactly one"
                    # w must go before v iff not Pvw ; claim: iff K(w)<K(v)
                    assert (not Pvw) == (Kval[w] < Kval[v]), ("pivot", n, v, w)
    order = sorted(kept, key=lambda z: (Kval[z], rng.random()))
    cur = [list(e) for e in edges]
    m = n
    lab = {x: x for x in range(n+1)}  # original -> current
    for z in order:
        x = lab[z]
        inc = [e for e in cur if x in e]
        assert len(inc) == 1, "not a leaf"
        cur.remove(inc[0])
        cur = [[a - (a > x), b - (b > x)] for a, b in cur]
        for y in lab:
            if lab[y] is not None and lab[y] > x: lab[y] -= 1
        lab[z] = None
        m -= 1
        if not graceful([tuple(e) for e in cur], m):
            return False, (n, p, k, strat, z)
    # remaining: star at 0 with leaves 1..d
    assert m == d and sorted(tuple(sorted(e)) for e in cur) == [(0, i) for i in range(1, d+1)]
    return True, None

def random_order_fails(n, p, k, rng):
    edges, kept = make_chain(n, p, k, 'half', rng)
    order = list(kept); rng.shuffle(order)
    return order

if __name__ == '__main__':
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    N = int(sys.argv[2]) if len(sys.argv) > 2 else 300
    tot = 0; fails = 0
    for it in range(N):
        n = rng.randint(19, 299)            # n edges -> n+1 vertices in 20..300
        p = rng.choice([0, 0, 1, 2, rng.randint(0, 10), rng.randint(0, (n-2)//2)])
        p = min(p, (n-1)//2 - 0)
        if n - p - 1 < p + 1 - 1: continue
        d = 2*p+1
        k = rng.choice([1, d, rng.randint(1, d)])
        strat = rng.choice(['none', 'all', 'half', 'prob'])
        ok, info = run(n, p, k, strat, rng, pairs_check=(n <= 200))
        tot += 1
        if not ok: fails += 1; print("FAIL", info)
    print("instances", tot, "fails", fails)
