"""Alpha lines (a gap crossed by every bracket) vs all-sorted lines; k(g) sequences of all-sorted lines. python3 alpha.py M"""
import sys
from collections import Counter
from peelgap import trees, sorted_gaps, lines
M = int(sys.argv[1])
for n in range(4, M+1):
    tdis = 0; first_t = None; c = Counter(); ex = {}; seqs = Counter(); nonuni = 0; nonuni_ex = None
    for T, adj, order, par, E in trees(n):
        ha = hs = False
        for lab in lines(n, adj, order, par):
            sg = sorted_gaps(n, lab, E)
            als = any(k == n-1 for k in sg.values())
            # alpha gap need not be sorted-detected only if crossed by all: crossing all brackets = k n-1 sorted automatically
            allsorted = len(sg) == n+1
            c[(als, allsorted)] += 1
            if als != allsorted and (als, allsorted) not in ex: ex[(als, allsorted)] = (sorted(E), lab)
            ha |= als; hs |= allsorted
            if allsorted:
                seq = tuple(sg[g] for g in range(n+1)); seqs[seq] += 1
                d = [seq[i+1]-seq[i] for i in range(n)]
                s = ''.join('+' if x > 0 else '-' if x < 0 else '0' for x in d).replace('0', '')
                if '-+' in s:
                    nonuni += 1; nonuni_ex = nonuni_ex or (seq, sorted(E), lab)
        if ha != hs:
            tdis += 1; first_t = first_t or (sorted(E), ha, hs)
    print("n=%d trees with alpha-line != all-sorted-line: %d %s" % (n, tdis, first_t))
    print("  per line (alpha, allsorted):", dict(c), "first per class:", ex)
    print("  all-sorted lines: distinct k(g) sequences %d, non-unimodal lines %d %s" % (len(seqs), nonuni, nonuni_ex), flush=True)
    if n <= 6: print("  seqs:", dict(seqs))
