"""Lemma S of spread_B (every even permutation of 3^k positions in any number n >= 40k^2+2 of plain stages),
written again from its proof.  A stage is an array th: position p goes to th[p]."""
import numpy as np
from functools import lru_cache

@lru_cache(None)
def digits(k):
    p = np.arange(3**k)
    return np.array([(p//3**j) % 3 for j in range(k)])
def pack(d): return sum(d[j]*3**j for j in range(len(d)))
@lru_cache(None)
def P(k): return pack((digits(k)+1) % 3) if k else np.array([0])
@lru_cache(None)
def Pinv(k): return np.argsort(P(k))
def Kof(k): return 40*k*k+2

def matching(adj, n):
    """perfect matching in a regular bipartite multigraph; adj[y] = list of (y', edge)"""
    mate, me = [-1]*n, [-1]*n
    def tryit(y, seen):
        for z, e in adj[y]:
            if z in seen: continue
            seen.add(z)
            if mate[z] < 0 or tryit(mate[z], seen):
                mate[z], me[z] = y, e
                return True
        return False
    for y in range(n): assert tryit(y, set())
    return me

def layers(perm, k):
    if k == 1: return [(0, np.array(perm))]
    n = 3**(k-1); adj = [[] for _ in range(n)]
    for p in range(3*n): adj[p//3].append((int(perm[p])//3, p))
    col = {}
    for c in range(3):
        es = set(matching(adj, n))
        for e in es: col[e] = c
        adj = [[(z, e) for z, e in a if e not in es] for a in adj]
    first, last = np.zeros(3*n, int), np.zeros(3*n, int)
    sub = [np.zeros(n, int) for _ in range(3)]
    for p, c in col.items():
        first[p] = 3*(p//3)+c; sub[c][p//3] = perm[p]//3; last[3*(perm[p]//3)+c] = perm[p]
    rec = [layers(s, k-1) for s in sub]
    mid = []
    for i in range(len(rec[0])):
        L = np.zeros(3*n, int)
        for c in range(3):
            assert rec[c][i][0] == rec[0][i][0]
            L[np.arange(n)*3+c] = rec[c][i][1]*3+c
        mid.append((rec[0][i][0]+1, L))
    return [(0, first)]+mid+[(0, last)]

class Word:
    """a list of steps (direction j, turn t of each position); where = position now of each start position"""
    def __init__(s, k): s.k, s.w, s.steps, s.where = k, 3**k, [], np.arange(3**k)
    def turn(s, j, t):
        if not t.any(): return
        d = digits(s.k)[j]; to = np.arange(s.w)+(((d+t) % 3)-d)*3**j
        s.steps.append((j, t)); s.where = to[s.where]
    def line(s, j, pos, t):
        a = np.zeros(s.w, int); b = pos-(pos//3**j % 3)*3**j
        a[[b, b+3**j, b+2*3**j]] = t % 3; s.turn(j, a)

def cycle3(W, x, y, z):
    """x -> y -> z -> x by at most 4k+1 turned lines (weave_B, Lemma 2)"""
    k = W.k; tok = [x, y, z]; done = []
    dg = lambda p, j: p//3**j % 3
    def mv(j, i, t):
        base = tok[i]-dg(tok[i], j)*3**j
        W.line(j, tok[i], t); done.append((j, tok[i], t))
        for a in range(3):
            if tok[a]-dg(tok[a], j)*3**j == base: tok[a] = base+(dg(tok[a], j)+t) % 3*3**j
    d = [dg(p, 0) for p in tok]
    if len(set(d)) == 1: mv(0, 1, 1); mv(0, 2, 2)
    elif len(set(d)) == 2:
        a, b = [(a, b) for a in range(3) for b in range(a) if d[a] == d[b]][0]
        c = 3-a-b; g = a if tok[a]//3 != tok[c]//3 else b
        mv(0, g, (3-sum(set(d))-d[g]) % 3)
    for j in range(1, k):
        for i in (1, 2):
            t = (dg(tok[0], j)-dg(tok[i], j)) % 3
            if t: mv(j, i, t)
    W.line(0, tok[0], (tok[1]-tok[0]) % 3)
    for j, p, t in reversed(done): W.line(j, p, -t)
    assert 2*len(done)+1 <= 4*k+1

SIX = ((1, 'a', (2,), 1), (0, 'b', (1,), 1), (1, 'a', (1,), 1), (0, 'b', (1,), 1), (1, 'a', (1, 2), 2), (0, 'b', (0,), 1))
def word(perm, k):
    W = Word(k); w = 3**k; D = digits(k); perm = np.array(perm)
    for j, L in layers(perm, k):
        want = np.zeros(w, int); wait = np.zeros(w, bool); t = np.zeros(w, int)
        for b in np.where(D[j] == 0)[0]:
            ln = [b, b+3**j, b+2*3**j]; im = [(L[p]-b)//3**j for p in ln]
            if (im[1]-im[0]) % 3 != 1:                        # odd: a turn, then the swap of 0 and 1
                im = [(1, 0, 2)[v] for v in im]; wait[ln] = True
            assert (im[1]-im[0]) % 3 == 1 and (im[2]-im[1]) % 3 == 1
            t[ln] = im[0]
        W.turn(j, t)
        for i in range(k):
            if i == j: continue
            if not wait.any(): break
            sh = np.full(w, -1)                                 # shift b of the block: columns b, b+1 are swapped
            new = np.zeros(w, bool)
            for b in np.where((D[j] == 0) & (D[i] == 0))[0]:
                col = [bool(wait[b+c*3**i]) for c in range(3)]
                if not col[0] and not col[1]: s = -1; left = col[2]
                elif col[0] and col[1]: s = 0; left = col[2]
                elif col[0]: s = 2; left = not col[2]           # columns 2 and 0
                else: s = 1; left = not col[2]                  # columns 1 and 2
                for a in range(3):
                    for c in range(3): sh[b+a*3**j+c*3**i] = s
                    new[b+a*3**j+2*3**i] = left
            for dr, wh, vals, turn in SIX:
                key = D[j] if wh == 'a' else (D[i]-sh) % 3
                W.turn(i if dr else j, np.where((sh >= 0) & np.isin(key, vals), turn, 0))
            wait = new
    for _ in range(4*k+9):                                      # what is left: few swaps, done by 3-cycles
        res = np.empty(w, int); res[W.where] = perm             # strand now at W.where[p] belongs at perm[p]
        bad = np.where(res != np.arange(w))[0]
        if not len(bad): break
        x = next((int(x) for x in bad if res[res[x]] != x), int(bad[0]))
        y = int(res[x]); z = int(res[y]) if res[y] != x else int(next(b for b in bad if b not in (x, y)))
        cycle3(W, x, y, z)
    assert (W.where == perm).all()
    assert len(W.steps) <= 20*k*k, len(W.steps)
    return W

def stages(perm, k, n):
    """n plain stages carrying p to perm[p]"""
    W = word(perm, k); D = digits(k); out = []
    for j, t in W.steps:
        a = (D+1) % 3; a[j] = (D[j]+np.array([1, 2, 1])[t]) % 3
        th1 = pack(a); b = (a-1) % 3; b[j] = (a[j]+np.array([2, 2, 1])[t]) % 3
        th2 = np.empty(3**k, int); th2[th1] = pack(b); out += [th1, th2]
    r = n-len(out); assert r >= 2
    if r % 2: out += [P(k)]*3; r -= 3
    out += [P(k), Pinv(k)]*(r//2)
    return out

def parity(perm):
    seen = np.zeros(len(perm), bool); e = 0
    for i in range(len(perm)):
        c = 0
        while not seen[i]: seen[i] = True; i = perm[i]; c += 1
        if c: e += c-1
    return e % 2

if __name__ == '__main__':
    rng = np.random.default_rng(5)
    for k in (2, 3, 4, 5, 6):
        q = (3**k-1)//2; mx = 0
        for _ in range(6):
            p = rng.permutation(3**k)
            if parity(p): p[[0, 1]] = p[[1, 0]]
            S = stages(p, k, Kof(k)+int(rng.integers(2))); at = np.arange(3**k)
            for th in S:
                assert (np.sort(th+np.arange(3**k)) == np.arange(q, 3*q+1)).all() and len(set(th)) == 3**k
                at = th[at]
            assert (at == p).all(); mx = max(mx, len(word(p, k).steps))
        print('sorting k =', k, 'right; most steps', mx, 'of', 20*k*k)
