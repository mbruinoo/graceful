"""bare.py: rooted trees (T, v), m <= M, with no L-receiver placement among L-buildable (resp. LD-buildable)
placements: are they all 'bare' roots (v not a leaf and with no leaf neighbour)?"""
import sys, pickle, collections, pl
from bld import adj
def canon(A, v, p=-1):
    return '(' + ''.join(sorted(canon(A, w, v) for w in A[v] if w != p)) + ')'
def bare_of(c):
    # c = canonical rooted string; root is bare iff it has >= 1 child and no child is '()' ... and root not a leaf
    # children of root: split top level
    inner = c[1:-1]; kids = []; dep = 0; st = 0
    for i, ch in enumerate(inner):
        dep += 1 if ch == '(' else -1
        if dep == 0: kids.append(inner[st:i + 1]); st = i + 1
    return len(kids) >= 2 and '()' not in kids
M = int(sys.argv[1])
allp, bL, bLD = pickle.load(open('bld%d.pkl' % M, 'rb'))
for m in range(2, M + 1):
    allR = set(); recL = set(); recLD = set()
    for lo in allp[m]:
        A = adj(lo); cs = [canon(A, v) for v in range(m + 1)]; allR.update(cs)
        if lo not in bLD[m]: continue
        for g, t, nlo in pl.L_moves(lo):
            recLD.add(cs[t])
            if lo in bL[m]: recL.add(cs[t])
    missL = allR - recL
    print('m=%d L-only misses %d, of which bare roots %d; LD misses %d; bare roots in total %d' %
          (m, len(missL), sum(bare_of(c) for c in missL), len(allR - recLD), sum(bare_of(c) for c in allR)))
    if missL: print('   smallest:', sorted(missL, key=len)[:3])
