"""build_own on every pair (v side with leaves, p side without pile leaves) with at most n nodes off the pile
(v counted), one N in each class mod 4; then random larger trees of shapes meant to hit the hard places."""
import sys, random
from common import *
import build_own as B

def main(n, nrand):
    N0 = 10**15 // 48 * 48
    tot = two = 0; fails = []
    for k in range(1, n+1):
        for a in range(1, k+1):
            for tv in trees(a):
                for P in forests(k-a):
                    if any(s == L for s in P): continue
                    r = B.run(tv, P, N0)
                    if r == 'D': two += 1
                    else: tot += 4; fails += r
        print('n <= %d: labelled %d, two-star pairs %d, failures %d' % (k, tot - len(fails), two, len(fails)), flush=True)
        if fails: break
    for f in fails[:10]: print('FAIL', f)
    print(B.COUNT); print('rows used', len(B.USED_ROWS), 'of', len(B.ROWS))

    R = random.Random(5)
    def rtree(m, mode):
        """random rooted tree with about m nodes as nested tuple"""
        ch = [[] for _ in range(m)]
        for i in range(1, m):
            j = i-1 if mode == 'deep' and R.random() < .8 else R.randrange(i) if mode != 'wide' else R.randrange(min(i, 3))
            ch[j].append(i)
        def t(i): return S(t(c) for c in ch[i])
        return t(0)
    def even(depth, budget):
        """every node has an even number of children"""
        if budget <= 0 or depth > 7 or R.random() < .35: return ()
        k = R.choice((2, 2, 2, 4, 6))
        return S(even(depth+1, budget//k - 1) for _ in range(k))
    def chain(u, length):
        for _ in range(length): u = S((L, u))
        return u
    US = [S(w) for w in UNITS.values()]
    nf = tot = two = 0; bad = []
    for i in range(nrand):
        kind = i % 6
        if kind == 0:
            mode = R.choice(['any', 'deep', 'wide'])
            V = rtree(R.randrange(1, 60), mode); P = tuple(s for s in rtree(R.randrange(1, 40), mode) if s != L)
        elif kind == 1:      # class B1: only v odd
            V = S(even(1, 200) or (L, L) for _ in range(R.choice((1, 1, 1, 3, 5))))
            P = () if R.random() < .6 else tuple(x for x in (even(1, 60) for _ in range(R.randrange(3))) if x)
        elif kind == 2:      # class B1 with one child of v and p bare, wide c (large small number t)
            k = R.choice((2, 4, 10, 20, 40))
            kids = [L]*(k-1) + [even(1, 80) or (L, L)]
            V = (S(kids),); P = ()
        elif kind == 3:      # long chains with a unit at the end
            u = R.choice(US + [()]); ln = R.randrange(1, 9)
            if R.random() < .5: V = (chain(u, ln),); P = ()
            else: V = (L,); P = (chain(u, ln),) if chain(u, ln) != L else ()
        elif kind == 4:      # near two stars: D(a) with small extras
            a = R.randrange(1, 12); V = (S((L,)*a),); P = ()
            extra = R.choice(US + [rtree(R.randrange(1, 6), 'any')])
            w = R.randrange(4)
            if w == 0: V = S(V + extra)
            elif w == 1: V = (S(V[0] + extra),)
            elif w == 2: V = (S(V[0][1:] + (S(extra),)),)
            else: P = (S(extra),) if extra else ()
        else:                # two or three legs at v and additions
            V = S((LEG,)*R.randrange(1, 4) + R.choice(US + [()])); P = R.choice([(), (LEG,), (T1,), (T2,), (S((L, L)),)])
        P = tuple(sorted(s for s in P if s != L))
        r = B.run(V, P, N0 + 4*R.randrange(12), tries=8)
        if r == 'D': two += 1
        else: tot += 4; bad += r
    print('random: trees %d, labelled %d, two stars %d, failures %d' % (nrand, tot - len(bad), two, len(bad)))
    for f in bad[:8]: print('FAIL', str(f)[:600])
    print(B.COUNT); print('rows used', len(B.USED_ROWS), 'of', len(B.ROWS))
    for row in B.ROWS:
        if (row['mod'], row['place'], row['unit']) not in B.USED_ROWS: print('  row not exercised', row['mod'], row['place'], row['unit'])

if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]))
