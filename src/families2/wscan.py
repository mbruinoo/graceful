"""Wrap lines: a core line (outside-in zigzag of A, w, p1..pk: A on slot 0, w on the last slot, with B and some
leaves inserted) wrapped by an outside-in zigzag of p_{k+1}..p_L (p_{k+1} on the far right end, p_{k+2} on the far
left end, ...).  Reports graceful two-port wrap lines.  Usage: python3 wscan.py LMIN LMAX [leaves]"""
import sys, itertools
from lines import tree_par, graceful, ports, compatible
def core_zig(k, first='A'):
    names = [first, 'w'] + ['p%d' % i for i in range(1, k + 1)]
    M = len(names); line = [None] * M; l, r = 0, M - 1
    for i, v in enumerate(names):
        if i % 2 == 0: line[l] = v; l += 1
        else: line[r] = v; r -= 1
    return line
def wrap(core, L, k):
    t = L - k; left = []; right = []
    for i in range(t):
        v = 'p%d' % (k + 1 + i)
        if i % 2 == 0: right.insert(0, v)
        else: left.append(v)
    return left + core + right
def scan(L, leafsets):
    par = tree_par(L); out = []
    for k in range(1, L):
        for first in ('A', 'B'):
            other = 'B' if first == 'A' else 'A'
            Z = core_zig(k, first)
            for leaves in leafsets:
                items = [other] + leaves; m = len(Z) + len(items)
                for gs in itertools.combinations(range(m), len(items)):
                    for perm in set(itertools.permutations(items)):
                        core = list(Z); it = iter(perm)
                        for g in gs: core.insert(g, next(it))
                        line = wrap(core, L, k)
                        if not graceful(line, par): continue
                        pa, pb = ports(line, par, 'A'), ports(line, par, 'B')
                        tp = [(ga, gb) for ga in pa for gb in pb if compatible(line, par, ga, gb)]
                        if tp: out.append((k, first, ''.join(l[0] for l in leaves), ' '.join(line)))
    return out
if __name__ == "__main__":
    L0, L1 = int(sys.argv[1]), int(sys.argv[2]); lv = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    leafsets = [[]] + ([['x1'], ['y1']] if lv >= 1 else []) + ([['x1', 'x2'], ['x1', 'y1'], ['y1', 'y2']] if lv >= 2 else [])
    for L in range(L0, L1 + 1, 3):
        res = scan(L, leafsets)
        best = sorted(res, key=lambda t: len(t[2]))
        print(L, L % 12, L % 60, len(res), best[0][:3] if best else None, flush=True)
