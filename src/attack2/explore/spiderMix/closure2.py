#!/usr/bin/env python3
"""Closure of spider leg multisets under LEAF (Lemma 6), FATTEN (Theorem 13) and SPLIT (Theorem A: split fattening).
   SPLIT: S (m edges) plus, for a partition of [-m, m] into symmetric self-similar blocks of sizes b_1..b_r
   (found by exhaustive search for m <= PMAX), b_t copies of T_t, where T_1..T_r are any reached spiders with a
   common number n of edges.  (Any coarsening of a partition is again one, so only the finest are needed,
   but types may repeat, which covers coarsenings.)
   Usage: closure2.py MMAX [PMAX] [base ...]   bases: len2 len3 (equal legs of length 2 / 3, all counts)
   Output: per m the counts, and with option LIST the leaf-free reached spiders."""
import sys, itertools, os
from test_splitfat import sym_ss_blocks, partitions
def parts(n, mx=None):
    if mx is None: mx = n
    if n == 0: yield (); return
    for x in range(min(n, mx), 0, -1):
        for p in parts(n - x, x): yield (x,) + p
def add(*xs):
    out = []
    for x in xs: out += list(x)
    return tuple(sorted(out, reverse=True))
def patterns(m):
    """block-size multisets of partitions of [-m, m] into symmetric self-similar blocks"""
    return sorted(set(tuple(sorted(len(I) for I, _ in q)) for q in partitions(m, sym_ss_blocks(m))))
def closure(MMAX, PMAX, extra=(), use_split=True):
    pats = {m: (patterns(m) if (use_split and m <= PMAX) else [(2 * m + 1,)]) for m in range(0, MMAX + 1)}
    R = {()}
    for L in range(2 if os.environ.get('NOLEAF') else 1, MMAX + 1): R.add((L,))
    for fam in extra:
        L = {'len2': 2, 'len3': 3}[fam]
        for k in range(1, MMAX // L + 1): R.add((L,) * k)
    changed = True
    while changed:
        changed = False
        byn = {}
        for T in R: byn.setdefault(sum(T), []).append(T)
        new = set()
        for S in list(R):
            m = sum(S)
            if m + 1 <= MMAX and not os.environ.get('NOLEAF'): new.add(add(S, (1,)))
            k = 2 * m + 1
            for n in range(1, (MMAX - m) // k + 1):
                Ts = byn.get(n, [])
                for pat in pats[m]:
                    for choice in itertools.product(Ts, repeat=len(pat)):
                        new.add(add(S, *[T * b for T, b in zip(choice, pat)]))
        if not new <= R: R |= new; changed = True
    return R
if __name__ == '__main__':
    MMAX = int(sys.argv[1]); PMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 6; extra = sys.argv[3:]
    for m in range(0, min(PMAX, MMAX) + 1): print('m=%d block patterns: %s' % (m, patterns(m)))
    R0 = closure(MMAX, PMAX, extra, use_split=False); R = closure(MMAX, PMAX, extra, use_split=True)
    tot = a0 = a1 = 0
    for m in range(1, MMAX + 1):
        ps = [p for p in parts(m) if len(p) >= 3]
        nol = [p for p in ps if 1 not in p]
        r0 = [p for p in ps if p in R0]; r1 = [p for p in ps if p in R]
        n0 = [p for p in nol if p in R0]; n1 = [p for p in nol if p in R]
        newl = [p for p in n1 if p not in R0]
        tot += len(ps); a0 += len(r0); a1 += len(r1)
        print('m=%2d spiders=%5d  thm13: %4d (leaf-free %2d)  +split: %4d (leaf-free %2d)  new leaf-free: %s' % (m, len(ps), len(r0), len(n0), len(r1), len(n1), ' '.join('(' + ','.join(map(str, p)) + ')' for p in newl)))
    print('all m<=%d: %d spiders with >=3 legs; Theorem 13 closure reaches %d, with split fattening %d' % (MMAX, tot, a0, a1))
    with open('closure2_%d.txt' % MMAX, 'w') as f:
        for X in sorted(R, key=lambda x: (sum(x), x)):
            f.write('%d: %s%s\n' % (sum(X), ' '.join(map(str, X)), '' if X in R0 else '   [needs split]'))
