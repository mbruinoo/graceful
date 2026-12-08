# Even k: does F(beta,s,k) have a buildable placement with c at 0?
# (a) exhaustive: all graceful labellings with c at 0 for small trees, each tested for buildability;
# (b) re-check the even-k band solutions printed in arms/bandsearch.out with this checker.
import sys, re
from core import is_graceful, peel_greedy, is_F

def F_tree(beta, s, k):
    V = ['c'] + [('x', i) for i in range(beta)] + [('a', j) for j in range(k)] + \
        [('l', j, i) for j in range(k) for i in range(s)]
    E = [('c', ('x', i)) for i in range(beta)] + [('c', ('a', j)) for j in range(k)] + \
        [(('a', j), ('l', j, i)) for j in range(k) for i in range(s)]
    return V, E

def c0_labellings(beta, s, k):
    """All graceful labellings with c = 0, up to permuting leaves of one parent and permuting arms
    (symmetry broken: sibling leaves increasing; arm vertices increasing; centre leaves increasing)."""
    V, E = F_tree(beta, s, k); m = len(E)
    order = ['c'] + [('a', j) for j in range(k)] + [('x', i) for i in range(beta)] + \
            [('l', j, i) for j in range(k) for i in range(s)]
    par = {('x', i): 'c' for i in range(beta)}; par.update({('a', j): 'c' for j in range(k)})
    par.update({('l', j, i): ('a', j) for j in range(k) for i in range(s)})
    prev = {}
    for j in range(1, k): prev[('a', j)] = ('a', j - 1)
    for i in range(1, beta): prev[('x', i)] = ('x', i - 1)
    for j in range(k):
        for i in range(1, s): prev[('l', j, i)] = ('l', j, i - 1)
    lab = {'c': 0}; usedL = set(); usedV = {0}
    def dfs(t):
        if t == len(order): yield dict(lab); return
        v = order[t]; pl = lab[par[v]]
        lo = lab[prev[v]] + 1 if v in prev else 1
        for x in range(lo, m + 1):
            if x in usedV: continue
            L = abs(x - pl)
            if L in usedL: continue
            lab[v] = x; usedV.add(x); usedL.add(L)
            yield from dfs(t + 1)
            usedV.discard(x); usedL.discard(L); del lab[v]
    for l in dfs(1): yield l, E

def exhaustive(beta, s, k):
    tot = good = 0; ex = None
    for lab, E in c0_labellings(beta, s, k):
        tot += 1
        ok, _, _ = peel_greedy(lab, E)
        if ok:
            good += 1
            if ex is None: ex = sorted((lab[a], lab[b]) for a, b in E)
    return tot, good, ex

def from_bandsearch(path):
    for line in open(path):
        mm = re.match(r'beta=(\d+) s=(\d+) k=(\d+) p=(\d+) q=(\d+) \| (.*)', line.strip())
        if not mm: continue
        beta, s, k, p, q = map(int, mm.groups()[:5])
        if k % 2: continue
        seq = mm.group(6).split(); N = s * k; m = p + q + N
        lab = {'c': 0}; E = []
        for b in range(1, p + 1): lab[('B', b)] = b; E.append(('c', ('B', b)))
        for t in range(1, q + 1): lab[('T', t)] = m - q + t; E.append(('c', ('T', t)))
        for i, tok in enumerate(seq, 1):
            a, lam = tok.split(':'); arm = (a[0], int(a[1:])); v = ('l', i); lab[v] = p + i; E.append((arm, v))
            assert abs(lab[arm] - lab[v]) - p == int(lam)
        pos = dict(lab)
        print('bandsearch', beta, s, k, p, q, 'graceful', is_graceful(pos, E), 'F', is_F(lab, E, beta, s, k, 'c'),
              'buildable', peel_greedy(lab, E)[0], 'c at', lab['c'])

if __name__ == '__main__':
    for beta, s, k in [(1, 1, 2), (2, 1, 2), (1, 2, 2), (3, 1, 2), (2, 2, 2), (1, 3, 2), (1, 1, 4),
                       (1, 4, 2), (2, 1, 4), (1, 2, 4)]:
        if len(sys.argv) > 1 and (s + 1) * k + beta + 1 > int(sys.argv[1]): continue
        tot, good, ex = exhaustive(beta, s, k)
        print('F(%d,%d,%d) n=%d: graceful labellings with c=0 (sym-reduced) %d, buildable %d, e.g. %s'
              % (beta, s, k, (s + 1) * k + beta + 1, tot, good, ex), flush=True)
    from_bandsearch('../arms/bandsearch.out')
