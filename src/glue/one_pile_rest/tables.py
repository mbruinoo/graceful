#!/usr/bin/env python3
"""Closing tables of notes/zero_one_pile_rest.md: which lists of heads close, by the remainders of their numbers mod 12.
Contents: 1 = l (a leaf), S (a star with two leaves), P (a path of two nodes), 2 (two such paths).
tables.json holds, for each list of contents, rows.  A row gives the number of every open node as a linear form in some free numbers and the head
numbers (coefficients times 12), so that the lengths are the numbers.  An entry (r1, r2, ..) is in the table if some row gives whole numbers there.
usage: tables.py check                         test every row, count the entries (no other program is used)
       tables.py make path_to_closeup [out]    rebuild the rows (fixed seed): ask closeup at real numbers for each remainder not yet covered"""
import sys, os, json, itertools, random, subprocess
from fractions import Fraction as Q
HERE = os.path.dirname(os.path.abspath(__file__)); FILE = os.path.join(HERE, 'tables.json')
KEYS = ['1', 'S', 'P', '2', '11', '1S', 'SS', '1P', 'PS', '12', 'S2', 'PP', 'P2', '22', '111', '11P', '1PP', 'PPP', '112', '1P2', '122', 'PP2', 'P22', '222', '1111', '111P', '11PP', '1PPP', 'PPPP', '1112']
def shape(key):
    """parent of each open node: -(j+1) for head j, else an index"""
    par = []
    for j, c in enumerate(key):
        for t in range(2 if c == '2' else 1):
            a = len(par); par.append(-(j+1)); par += [a]*{'1': 0, 'S': 2, 'P': 1, '2': 1}[c]
    return par
def entries(F, n, k):
    """all remainders mod 12 of the heads for which the free numbers can be chosen so that every form is whole"""
    free = [i for i in range(n) if F[i] == [12*(j == i) for j in range(n+k)]]; res = []
    for m in (4, 3):
        ok = set()
        for x in itertools.product(range(m), repeat=len(free)):
            b = [sum(f[j]*v for j, v in zip(free, x)) for f in F]
            for h in itertools.product(range(m), repeat=k):
                if h not in ok and all((c+sum(f[n+i]*v for i, v in enumerate(h))) % m == 0 for c, f in zip(b, F)): ok.add(h)
        res.append(ok)
    crt = {(x % 4, x % 3): x for x in range(12)}
    return {tuple(crt[a, b] for a, b in zip(p, q)) for p in res[0] for q in res[1]}
def good(F, par, k, rnd):
    """the lengths are the numbers, as forms; and with every head at 1 the free numbers can be chosen with all numbers between .01 and 1"""
    n = len(par); free = [i for i in range(n) if F[i] == [12*(j == i) for j in range(n+k)]]
    if any(f[j] for f in F for j in range(n) if j not in free) or len({tuple(f) for f in F}) < n: return False
    for _ in range(4000):
        x = {i: rnd.random() for i in free}; v = [(sum(f[i]*x[i] for i in free)+sum(f[n:]))/12 for f in F]
        if not all(.01 < a < .999 for a in v): continue
        L = []
        for i, p in enumerate(par):
            a = F[p] if p >= 0 else [12*(j == n-p-1) for j in range(n+k)]; s = 1 if (v[p] if p >= 0 else 1) > v[i] else -1
            L.append(tuple(s*(c-d) for c, d in zip(a, F[i])))
        if sorted(L) == sorted(map(tuple, F)): return True
    return False
def row(heads, par, x):
    """from one solution: which number is which length, solved with the heads as symbols"""
    n = len(par); k = len(heads); S = []; idx = {v: i for i, v in enumerate(x)}
    for i in range(n):
        p = par[i]; d = (x[p] if p >= 0 else heads[-p-1])-x[i]; s = 1 if d > 0 else -1; r = [Q(0)]*(n+k); r[p if p >= 0 else n-p-1] += s; r[i] -= s; r[idx[abs(d)]] -= 1
        for pv, R in S:
            if r[pv]: c = r[pv]; r = [a-c*b for a, b in zip(r, R)]
        pv = next((j for j in range(n) if r[j]), None)
        if pv is None:
            if any(r): return None          # holds for these heads only
            continue
        c = r[pv]; r = [a/c for a in r]; S = [(q, [a-R[pv]*b for a, b in zip(R, r)]) for q, R in S]+[(pv, r)]
    piv = dict(S); F = [[-a if j != q else Q(0) for j, a in enumerate(piv[q])] if q in piv else [Q(j == q) for j in range(n+k)] for q in range(n)]
    return None if any(12 % a.denominator for f in F for a in f) else [[int(12*a) for a in f] for f in F]
def smaller(T, key, h):
    """closes group by group, by shorter lists"""
    def go(I):
        if not I: return True
        for m in range(0, len(I) if len(I) < len(key) else len(I)-1):
            for S in itertools.combinations(I[1:], m):
                g = (I[0],)+S
                if tuple(h[i] for i in g) in T.get(''.join(key[i] for i in g), ()) and go(tuple(i for i in I if i not in g)): return True
        return False
    return len(key) > 1 and go(tuple(range(len(key))))
def count(T, D, key):
    """entries of this list: from its own rows, and group by group"""
    par = shape(key); T[key] = set()
    for F in D.get(key, []): T[key] |= entries(F, len(par), len(key))
    own = len(T[key])
    for h in itertools.product(range(12), repeat=len(key)):
        if h not in T[key] and smaller(T, key, h): T[key].add(h)
    return own
if __name__ == '__main__':
    rnd = random.Random(1)
    if sys.argv[1] == 'make':
        P = subprocess.Popen([sys.argv[2], '0', '20000', '80'], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True); D = {}; T = {}
        for key in KEYS:
            par = shape(key); k = len(key); D[key] = []; count(T, D, key); miss = set()
            for h in itertools.product(range(12), repeat=k):
                if h in T[key] or set(key) == {'1'} and sum(h) % 2: continue
                s = tuple(sorted(zip(key, h)))
                if s in miss: continue
                for a in range(4 if k < 4 else 1):
                    N = 1200000+12*rnd.randrange(100); hs = [N-12*o+r for o, r in zip(rnd.sample(range(1, 60), k), h)]
                    P.stdin.write(f"{N+12} {k} {' '.join(map(str, hs))} {len(par)} {' '.join(map(str, par))} 0\n"); P.stdin.flush(); r = P.stdout.readline()
                    F = row(hs, par, list(map(int, r.split(';')[1].split()))) if r[0] == '1' else None
                    if F and good(F, par, k, rnd) and h in (new := entries(F, len(par), k)): T[key] |= new; D[key].append(F); break
                else: miss.add(s)
            print(key, 'rows', len(D[key]), 'entries', len(T[key]), 'of', 12**k, flush=True)
            json.dump(D, open(sys.argv[3] if len(sys.argv) > 3 else FILE, 'w'), separators=(',', ':'))
    else:
        D = json.load(open(FILE)); T = {}; bad = 0
        for key in D:
            b = sum(not good(F, shape(key), len(key), rnd) for F in D[key]); bad += b; own = count(T, D, key)
            print(f'{key}: rows {len(D[key])}, faulty {b}; entries {len(T[key])} of {12**len(key)} ({own} by rows of its own, the rest group by group)', flush=True)
        print('faulty rows', bad); sys.exit(bad > 0)
