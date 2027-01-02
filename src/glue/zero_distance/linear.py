#!/usr/bin/env python3
"""What the opening leaves over, with more freedom: children of the nodes near 0 may also stay in the middle (their
length is then number + i), and what is left after the units is solved as a linear system: every length is the
number of some node (all permutations, all signs), all numbers between N/60 and the top.
  python3 linear.py MAXSIZE [CAP]    lists the cases (tree, v, N mod 4) that still have no labelling (CAP unknowns)"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from opening import *
from fractions import Fraction as Q
def solve(un, par, N, used, tries=60):
    """un: nodes without number; par: node id -> parent node.  Gives numbers (self-paid, large) or returns False"""
    m = len(un); ix = {id(u): i for i, u in enumerate(un)}; lo = N//60
    order = un
    def vec(x):
        r = [Q(0)]*(m+1)
        if id(x) in ix: r[ix[id(x)]] = Q(1)
        else: r[m] = Q(x.x)
        return r
    V = [vec(u) for u in un]; W = [vec(par[id(u)]) for u in un]; cnt = [0]
    def leafsol(rows, ine):
        piv = dict(rows); free = [i for i in range(m) if i not in piv]
        if sum(1 for _ in free) == 0: T = 1
        else: T = tries
        for _ in range(T):
            x = [None]*m
            for i in free: x[i] = Q(rnd.randrange(lo+1, N if rnd.random() < .5 else N//3))
            for i, R in piv.items(): x[i] = -R[m]-sum(R[j]*x[j] for j in free)
            if all(a.denominator == 1 and lo <= a < N for a in x) and len(set(x)) == m and not any(int(a) in used for a in x) \
               and all(sum(a*b for a, b in zip(d, x))+d[m] > 0 for d in ine):
                give = [int(a) for a in x]
                for u, a in zip(un, give): u.x = a; used.add(a)
                return True
        return False
    def go(u, mask, rows, ine):
        if u == m: return leafsol(rows, ine)
        cnt[0] += 1
        if cnt[0] > 60000: return False
        for s in rnd.sample((1, -1), 2):
            d = [s*(a-b) for a, b in zip(W[u], V[u])]
            if id(par[id(un[u])]) not in ix and (par[id(un[u])].x > N//2) != (s == 1): continue
            for t in rnd.sample(range(m), m):
                if mask >> t & 1: continue
                r = [a-b for a, b in zip(d, V[t])]
                for p, R in rows:
                    if r[p]: c = r[p]; r = [a-c*b for a, b in zip(r, R)]
                pv = next((i for i in range(m) if r[i]), None)
                if pv is None:
                    if r[m]: continue
                    new = rows
                else:
                    c = r[pv]; r = [a/c for a in r]; new = [(p, [a-R[pv]*b for a, b in zip(R, r)]) for p, R in rows]+[(pv, r)]
                if go(u+1, mask | 1 << t, new, ine+[d]): return True
        return False
    return go(0, 0, [], [])
def label2(B, N, cap, tries):
    L = len(B)-1
    for t in range(tries):
        q = [Nd() for _ in range(L+1)]; br = [[fromt(x) for x in b] for b in B]
        dropped = [x for x in br[L] if leafy(x)] if L % 2 else []
        if L % 2: br[L] = [x for x in br[L] if not leafy(x)]
        n = N-len(dropped); top = []; E = []; heads = []; lows = [q[0]]; mid = []
        for i in range(1, L+1):
            if i % 2:
                top.append(q[i]); E.append((q[i-1], q[i])); lv = [x for x in br[i] if leafy(x)] if i < L else []
                put = lv[:rnd.randint(0, len(lv))]; q[i].k = [x for x in br[i] if not any(x is y for y in put)]
                for x in put: lows.append(x); E.append((q[i], x))
                heads.append(q[i])
            else:
                ex = br[i][:]; rnd.shuffle(ex); g = 0
                if i == 2 and ex and len(lows) == 1 and rnd.random() < .5:                    # holes: g leaves of the first branch go low
                    lv = [x for x in ex[0].k if leafy(x)]; g = rnd.randint(0, len(lv)); c0 = ex[0]
                    c0.k = [x for x in c0.k if not any(x is y for y in lv[:g])]
                    for x in lv[:g]: lows.append(x); E.append((c0, x)); top.append(None)
                lows.append(q[i]); E.append((q[i-1], q[i]))
                j = 0 if g else rnd.choice((0, 0, 0, 1, 1, 2, len(ex)))
                for x in ex[j:]: top.append(x); E.append((q[i], x)); heads.append(x)
                for x in ex[:j]: mid.append((q[i], x))
        o = len(lows)-1; M = n-o-len(top)
        for a, x in enumerate(lows): x.x = -a
        for a, x in enumerate(top):
            if x: x.x = M+1+a
        used = {x.x for x in lows}|{M+1+a for a in range(len(top))}; q[0].k = br[0]; q[0].big = M; st = []; dummy = Nd(); md = [x for _, x in mid]
        stop = rnd.choice((0, 0, .15))
        while True:
            U = [(u, k, S) for h in heads+md for u, k, S in units(h, dummy)]+[(u, k, S) for u, k, S in units(dummy, q[0]) if u is not dummy]
            if not U or rnd.random() < stop: break
            u, k, S = rnd.choice(U); u.k = [c for c in u.k if not any(c is s for s in S)]; st.append((u, k, S))
        par = {}; un = []
        def walk(u):
            for c in u.k: par[id(c)] = u; un.append(c); walk(c)
        for h in heads+[q[0]]: walk(h)
        for w, x in mid: par[id(x)] = w; un.append(x); walk(x)
        if len(un) > cap: continue
        if un and not solve(un, par, n, used): continue
        try:
            for u, k, S in reversed(st): add(used, u, k, S, u is q[0]); u.k = u.k+S
        except Full: continue
        for w, x in mid: E.append((w, x))
        for h in heads+[q[0]]+md:
            for u in h.walk(): E += [(u, c) for c in u.k]
        v = q[L]; al = {id(x): x for e in E for x in e}
        for x in al.values(): x.x = x.x+o if L % 2 == 0 else n-o-x.x
        for i, x in enumerate(dropped): x.x = n+1+i; E.append((v, x)); al[id(x)] = x
        check(v, q[0], N, list(al.values()), E); return True
    return None
if __name__ == '__main__':
    mx = int(sys.argv[1]); cap = int(sys.argv[2]) if len(sys.argv) > 2 else 5
    for s in range(3, mx+1):
        n = 0; bad = []; op = 0
        for B in trees(s):
            if any(not t for t in B[0]): continue
            for r in range(4):
                n += 1; N = 20000+4*rnd.randrange(9)+r
                if label(B, N): op += 1; continue
                if not label2(B, N, cap, 150): bad.append((B, r))
        print(s, 'nodes off the pile:', n, 'cases,', op, 'by the opening alone,', n-op-len(bad), 'more here,', len(bad), 'left', flush=True)
        for B, r in bad: print('   left:', B, 'N =', r, 'mod 4', flush=True)
