# Independent referee test of Theorem CH (transfer2/PROOF.txt). Written from the definition only.
import random, sys, itertools
from fractions import Fraction as F

def s_of(t, n):  # s_t
    return n - t//2 if t % 2 == 0 else (t+1)//2

def build(n, p, k, choose):
    """Chain labelling. d=2p+1. Returns dict or None. choose(t,P,eligible_orbits) -> set of elements to pass."""
    d = 2*p+1
    W = set(range(p+1, n-p))
    P = [None]*(k+1)
    P[0] = W
    K = []
    for t in range(k):
        if t == k-1:
            K.append(set(P[t])); P[t+1] = set(); break
        st, st1 = s_of(t, n), s_of(t+1, n)
        m2 = st+st1
        orbits = []
        seen = set()
        for x in sorted(P[t]):
            y = m2-x
            if x in seen: continue
            if y in P[t]:
                orbits.append(tuple(sorted({x, y}))); seen.add(x); seen.add(y)
        pas = choose(t, P[t], orbits)
        P[t+1] = set(pas)
        K.append(P[t]-P[t+1])
    return dict(n=n, p=p, k=k, K=K, P=P)

def edges_of(ch):
    n, p, k, K = ch['n'], ch['p'], ch['k'], ch['K']
    d = 2*p+1
    E = []  # (child_or_leaf, parent)
    for t in range(d):
        E.append((s_of(t, n), 0))
    for t in range(k):
        for z in K[t]:
            E.append((z, s_of(t, n)))
    return E

def graceful(E, m):
    L = sorted(abs(a-b) for a, b in E)
    return L == list(range(1, m+1))

def leaves_info(ch):
    n = ch['n']; out = []
    for t, Kt in enumerate(ch['K']):
        for z in Kt:
            out.append(dict(z=z, tau=t, r=abs(z-s_of(t, n)), par=s_of(t, n)))
    return out

def remove_seq(ch, order):
    """remove leaves (by original label) in given order, compact labels, check graceful each time"""
    E = {a: b for a, b in edges_of(ch)}  # vertex label -> parent label (all non-root)
    cur = {z: z for z in range(ch['n']+1)}
    # use explicit current-label tracking of vertices by original label
    par = {a: b for a, b in edges_of(ch)}
    lab = {v: v for v in range(ch['n']+1)}
    alive = set(range(ch['n']+1))
    for z in order:
        lz = lab[z]
        alive.discard(z)
        for v in alive:
            if lab[v] > lz: lab[v] -= 1
        m = len(alive)-1
        Ecur = [(lab[v], lab[par[v]]) for v in alive if v in par]
        if not graceful(Ecur, m): return False
    # remaining must be star c at 0 with leaves 1..d
    d = 2*ch['p']+1
    return sorted(lab[v] for v in alive) == list(range(d+1))

def twoK(l):  # 2K exact
    return abs(2*l['r'] - (ch_n[0]-l['tau']))
ch_n = [0]

def rand_chain(rng, nverts, strat):
    n = nverts-1
    while True:
        p = rng.randint(0, (n-1)//2)
        d = 2*p+1
        if n < d: continue
        k = rng.randint(1, d) if n > d else 0
        if n > d and k == 0: continue
        q = rng.random()
        def choose(t, Pt, orbits):
            if strat == 'min': return set()
            if strat == 'max': return {x for o in orbits for x in o}
            if strat == 'half':
                return {x for o in orbits if rng.random() < q for x in o}
            if strat == 'pass1':  # prefer few orbits
                return {x for o in orbits[:1] for x in o} if orbits else set()
            if strat == 'big':    # keep outer, pass inner
                os_ = sorted(orbits, key=lambda o: abs(o[0]-o[-1]))
                return {x for o in os_[:len(os_)*3//4] for x in o}
            return {x for o in orbits if rng.random() < q for x in o}
        ch = build(n, p, k, choose)
        if ch is None: continue
        return ch

def check_chain(ch, rng, ntie=3, stats=None):
    n, p, k = ch['n'], ch['p'], ch['k']
    ch_n[0] = n
    E = edges_of(ch)
    assert graceful(E, n), "chain not graceful"
    L = leaves_info(ch)
    # Lemma Z
    Rs = []
    for t in range(k+1):
        R = {abs(x-s_of(t, n)) for x in ch['P'][t]} if t < k else set()
        Rs.append(R)
        if t < k and len(R) != len(ch['P'][t]): raise AssertionError("lengths not distinct")
    for t in range(k):
        Zt = F(n-t, 2)
        if t < k-1 or True:
            assert all(2*Zt-y in Rs[t] for y in Rs[t]), ("Z(b)", t)
        gone = {abs(z-s_of(t, n)) for z in ch['K'][t]}
        assert Rs[t+1] == Rs[t]-gone, ("Z(a)", t)
        if 1 <= t+1 <= k-1:
            assert all(y+1 in Rs[t] for y in Rs[t+1]), ("S", t)
    for a_ in L:
        for b_ in L:
            if b_['tau'] > a_['tau'] and b_['r'] < a_['r']:
                assert a_['r']-b_['r'] >= b_['tau']-a_['tau'], "R"
    # band-placement hypotheses
    nb = [s_of(t, n) for t in range(2*p+1)]
    assert sorted(nb) == list(range(1, p+1))+list(range(n-p, n+1))
    for l in L: assert p+1 <= l['z'] <= n-p-1
    # P(v|w) from definition, pairwise claims
    for v in L:
        for w in L:
            if v is w: continue
            typ = lambda l: 'T' if l['tau'] % 2 == 0 else 'B'
            def covers(w, v):  # w's bracket passes strictly over point v
                a, b = sorted((w['z'], w['par'])); return a < v['z'] < b
            Pvw = (covers(w, v) == (w['r'] > v['r']))
            if typ(v) == typ(w):
                assert Pvw, "same type blocks"
            else:
                Kv = F(abs(2*v['r']-(n-v['tau'])), 2); Kw = F(abs(2*w['r']-(n-w['tau'])), 2)
                assert Kv != Kw, "tie across types"
                assert (not Pvw) == (Kw < Kv), ("pair claim", v, w)
                if typ(v) == 'B':   # (P), pivot
                    mu = (v['tau']+w['tau']+1)//2
                    Z = F(n-mu, 2)
                    assert v['z']-w['z'] == (v['r']-Z)+(w['r']-Z)
                    assert ((w['z']-v['z'])*(w['r']-v['r']) > 0) == ((v['r']-Z)**2 > (w['r']-Z)**2)
                    assert ((w['z']-v['z'])*(w['r']-v['r']) > 0) == (not Pvw)
    # removal in K order, random tie-breaks
    for _ in range(ntie):
        o = sorted(L, key=lambda l: (twoK(l), rng.random()))
        assert remove_seq(ch, [l['z'] for l in o]), ("K-order removal FAILED", ch)
    if stats is not None and len(L) > 3:
        # power check: wrong orders
        o = sorted(L, key=lambda l: (-twoK(l), rng.random()))
        stats['rev_ok'] += remove_seq(ch, [l['z'] for l in o]); stats['rev_n'] += 1
        o = L[:]; rng.shuffle(o)
        stats['rnd_ok'] += remove_seq(ch, [l['z'] for l in o]); stats['rnd_n'] += 1
    return len(L)

def exhaustive(n):
    cnt = 0
    def rec(p, k, t, Pt, K, Ps):
        nonlocal cnt
        if t == k-1:
            ch = dict(n=n, p=p, k=k, K=K+[set(Pt)], P=Ps+[set()])
            check_chain(ch, random.Random(cnt)); cnt += 1; return
        m2 = s_of(t, n)+s_of(t+1, n)
        orbits = []; seen = set()
        for x in sorted(Pt):
            y = m2-x
            if x in seen: continue
            if y in Pt: orbits.append(tuple(sorted({x, y}))); seen |= {x, y}
        for mask in range(1 << len(orbits)):
            pas = {x for i, o in enumerate(orbits) if mask >> i & 1 for x in o}
            rec(p, k, t+1, pas, K+[Pt-pas], Ps+[pas])
    for p in range(0, (n-1)//2+1):
        d = 2*p+1
        if n < d: continue
        W = set(range(p+1, n-p))
        if n == d:
            ch = dict(n=n, p=p, k=0, K=[], P=[W]); check_chain(ch, random.Random(1)); cnt += 1; continue
        for k in range(1, d+1):
            rec(p, k, 0, W, [], [W])
    return cnt

if __name__ == '__main__':
    tot = 0
    for n in range(1, 17):
        c = exhaustive(n); tot += c
        print("exhaustive n=%d chains=%d ok" % (n, c)); sys.stdout.flush()
    rng = random.Random(20261208)
    stats = dict(rev_ok=0, rev_n=0, rnd_ok=0, rnd_n=0)
    N = 0; leaves = 0
    for it in range(int(sys.argv[1]) if len(sys.argv) > 1 else 4000):
        nv = rng.choice([20, 21, 25, 30, 41, 50, 77, 100, 150, 199, 200, rng.randint(20, 200)])
        strat = rng.choice(['min', 'max', 'half', 'pass1', 'big', 'rand', 'rand'])
        ch = rand_chain(rng, nv, strat)
        leaves += check_chain(ch, rng, 2, stats); N += 1
    print("random chains", N, "leaves", leaves, "all ok")
    print("power (wrong orders that still pass): reverse-K %d/%d, random %d/%d" % (stats['rev_ok'], stats['rev_n'], stats['rnd_ok'], stats['rnd_n']))
