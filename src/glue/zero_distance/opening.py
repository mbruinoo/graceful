#!/usr/bin/env python3
"""One pile at p, v at distance L >= 2: the opening of notes/zero_few_nonleaves.md, as a program.
A tree is a list B[0..L]: B[i] = the branches at the i-th node of the path p = q0, q1, ..., qL = v (path left out).
  python3 opening.py MAXSIZE     all trees with up to MAXSIZE nodes off the pile (p counted), one N per class mod 4
Counts what the opening settles; every labelling is written out and checked from scratch."""
import sys, os, random, itertools
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))+'/../zero_large')
import build as Z
from build import Nd, can, leafy, leg, units, add, pick, rr, tuples, fromt, Full
rnd = random.Random(7); Z.rnd = rnd
def final(h, kids, used, go):
    """last branches at a head on number h; go False: only say whether it works"""
    if not kids: return True
    if len(kids) == 1 and leafy(kids[0]): ok = h % 2 == 0; r = lambda: [(kids[0], h//2)]
    elif len(kids) == 1 and leg(kids[0]): ok = h % 4 == 0; r = lambda: [(kids[0], h//2), (kids[0].k[0], h//4)]
    elif len(kids) == 2 and all(map(leg, kids)):
        ok = h % 2 == 0
        def r(): y = rr(h//5, h//2, 2); return [(kids[0], y), (kids[1], h-y), (kids[0].k[0], y//2), (kids[1].k[0], (h-y)//2)]
    else: return False
    if ok and go: pick(used, r)
    return ok
def label(B, N, tries=24):
    """numbers with p on 0 before turning; returns (nodes, edges) with v lowest or highest, or None"""
    L = len(B)-1
    for t in range(tries):
        q = [Nd() for _ in range(L+1)]; br = [[fromt(x) for x in b] for b in B]
        dropped = [] if L % 2 == 0 else [x for x in br[L] if leafy(x)]       # leaves of v (v on top): put back last
        if L % 2: br[L] = [x for x in br[L] if not leafy(x)]
        n = N-len(dropped); low = [0]; top = []; E = []                       # the opening, from p outwards
        heads = []; lows = [q[0]]
        for i in range(1, L+1):
            if i % 2:
                top.append(q[i]); E.append((q[i-1], q[i])); rest = []
                lv = [x for x in br[i] if leafy(x)] if i < L else []
                j = rnd.randint(0, len(lv)); put = lv[:j]; rest = [x for x in br[i] if not any(x is y for y in put)]
                for x in put: lows.append(x); E.append((q[i], x))
                q[i].k = rest; heads.append(q[i])
            else:
                ex = br[i][:]; rnd.shuffle(ex); g = 0
                if i == 2 and ex and len(lows) == 1 and rnd.random() < .5:                    # holes: g leaves of the first branch go low
                    lv = [x for x in ex[0].k if leafy(x)]; g = rnd.randint(0, len(lv)); c0 = ex[0]
                    c0.k = [x for x in c0.k if not any(x is y for y in lv[:g])]
                    for x in lv[:g]: lows.append(x); E.append((c0, x)); top.append(None)
                lows.append(q[i]); E.append((q[i-1], q[i]))
                for x in ex: top.append(x); E.append((q[i], x)); heads.append(x)
        o = len(lows)-1; M = n-o-len(top)
        for a, x in enumerate(lows): x.x = -a
        for a, x in enumerate(top):
            if x: x.x = M+1+a
        used = {x.x for x in lows}|{M+1+a for a in range(len(top))}; q[0].k = br[0]; q[0].big = M
        st = []; dummy = Nd()
        while True:                                                          # take units away, in random order
            U = [(u, k, S, h) for h in heads for u, k, S in units(h, dummy)]+[(u, k, S, q[0]) for u, k, S in units(dummy, q[0]) if u is not dummy]
            if not U: break
            u, k, S, h = rnd.choice(U); u.k = [c for c in u.k if not any(c is s for s in S)]; st.append((u, k, S))
        if q[0].k or not all(final(h.x, h.k, used, False) for h in heads): continue
        try:
            for h in heads: final(h.x, h.k, used, True)
            for u, k, S in reversed(st): add(used, u, k, S, u is q[0]); u.k = u.k+S
        except Full: continue
        for h in heads+[q[0]]:
            for u in h.walk(): E += [(u, c) for c in u.k]
        v = q[L]; al = {id(x): x for e in E for x in e}
        for x in al.values(): x.x = x.x+o if L % 2 == 0 else n-o-x.x
        for i, x in enumerate(dropped): x.x = n+1+i; E.append((v, x)); al[id(x)] = x
        check(v, q[0], N, list(al.values()), E); return True
    return None
def check(v, p, N, al, E):
    num = {u.x for u in al}; assert v.x == 0 and len(num) == len(al) == len(E)+1 and min(num) >= 0 and max(num) <= N
    L = [abs(a.x-b.x) for a, b in E]+[abs(p.x-a) for a in range(N+1) if a not in num]
    assert sorted(L) == list(range(1, N+1))
def fam(n):
    """multisets of branches with n nodes together"""
    return tuples(n+1)
def trees(s):
    """all (B) with s nodes off the pile, L >= 2"""
    for L in range(2, s):
        for w in itertools.product(range(s-L), repeat=L+1):
            if sum(w) == s-L-1: yield from itertools.product(*[fam(x) for x in w])
if __name__ == '__main__':
    mx = int(sys.argv[1]); left = Counter(); ex = {}
    for s in range(3, mx+1):
        n = ok = 0
        for B in trees(s):
            if any(not t for t in B[0]): continue                            # a leaf at p belongs to the pile
            for r in range(4):
                n += 1; N = 4000+4*rnd.randrange(9)+r
                if label(B, N): ok += 1
                else: left[s] += 1; ex.setdefault(s, []).append((B, r))
        print(s, 'nodes off the pile:', n, 'cases (tree, v, N mod 4),', ok, 'labelled and checked', flush=True)
    for s in sorted(ex)[:3]:
        for B, r in ex[s]: print('  not settled:', B, 'N =', r, 'mod 4')
