"""Lemma 1 and Lemma 2's list, by brute force: every tree (v side, p side without pile leaves) with at most
n nodes off the pile; find all with no removable unit, and all kernels (not bad, every unit removal leaves a
bad tree); each kernel must be a row of section 7 (as an isomorphic rooted tree) or a chain ending in a
'u free' row."""
import sys
from functools import lru_cache
from common import *

def main(n):
    R = rows()
    direct = {'odd': {}, 'two': {}}; ufree = {'odd': set(), 'two': set()}
    for r in R:
        direct[r['mod']].setdefault(r['T'], []).append((r['place'], r['unit']))
        if r['place'].endswith('u free'):
            ufree[r['mod']].add(r['T'][1][0])
    def chain(T, mod):
        V, P = T
        if V == (L,) and len(P) == 1: s, depth = P[0], 0
        elif len(V) == 1 and not P and V[0]: s, depth = V[0], 0
        else: return False
        startc = not P
        while True:
            if s in ufree[mod] and (depth >= 1 or not startc): return True
            if len(s) == 2 and L in s and s[0 if s[1] == L else 1] != L:
                s = s[0 if s[1] == L else 1]; depth += 1
            else: return False
    total = 0; nk = {'odd': 0, 'two': 0}; nchain = {'odd': 0, 'two': 0}; missing = []; lemma1 = []; used = set()
    for k in range(1, n+1):             # k nodes off the pile, v included
        for a in range(1, k+1):
            for tv in trees(a):
                for P in forests(k-a):
                    if any(s == L for s in P): continue
                    T = (tv, P); total += 1
                    rem = removals(T)
                    if not rem:
                        if not base_ok(T): lemma1.append(T)
                        continue
                    for mod, N in (('odd', 1001), ('two', 1002)):
                        if badtype(T, N) or any(not badtype(T2_, N) for T2_, _ in rem): continue
                        nk[mod] += 1
                        if T in direct[mod]: used.add((mod, T))
                        elif chain(T, mod): nchain[mod] += 1
                        else: missing.append((mod, T))
        print('n <= %d: trees %d, kernels odd %d, 2mod4 %d, of them long chains %d/%d, Lemma 1 exceptions %d, kernels without a row %d'
              % (k, total, nk['odd'], nk['two'], nchain['odd'], nchain['two'], len(lemma1), len(missing)), flush=True)
    for m in missing[:15]: print('MISSING', m)
    unused = [(mod, T, direct[mod][T]) for mod in direct for T in direct[mod] if (mod, T) not in used and nnodes(T) <= n]
    print('rows that are not kernels (harmless):', len(unused))
    for u in unused: print('  ', u[0], u[2], u[1])

if __name__ == '__main__': main(int(sys.argv[1]))
