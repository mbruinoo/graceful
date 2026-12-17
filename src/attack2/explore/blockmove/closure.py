# closure.py LEVELS_PKL : item 3. R = placements reachable from one edge by L, D and B moves, where the block of a
# B move is any placement already in R (b >= 2 vertices; b = 1 is an L move). Computed backwards from every graceful
# placement (keys of the levels pickle from gog/levels.py): pos is in R iff deleting one or two leaves gives a member
# of R, or pos splits as one B move (old part in R, block in R). Variant RS also allows B* (the item-5 rule, where
# brackets not crossing the block may stay).
import sys, pickle
from collections import Counter, defaultdict
import bm
level = pickle.load(open(sys.argv[1], 'rb'))
byM = defaultdict(list)
for pos in level: byM[len(pos)].append(pos)
R = {}; RS = {}; why = Counter()
for m in sorted(byM):
    for idx, pos in enumerate(sorted(byM[m])):
        if idx % 2000 == 0: bm.progress(f"blockmove closure m={m}", idx, len(byM[m]), pos)
        if m == 1: R[pos] = RS[pos] = True; continue
        lv = bm.leaves(pos)
        def ld(S):
            for k in (1, 2):
                for i in range(len(lv)):
                    for j in (range(i + 1, len(lv)) if k == 2 else [None]):
                        q = bm.remove_leaves(pos, {lv[i]} if j is None else {lv[i], lv[j]})
                        if q is not None and S.get(q): return True
            return False
        r = ld(R); why_r = 'LD' if r else None
        if not r:
            for old, g, blk, b in bm.B_decompositions(pos):
                if R.get(old) and R.get(blk): r = True; why_r = 'B'; break
        R[pos] = r
        rs = ld(RS)
        if not rs:
            for old, g, blk, b in bm.B_decompositions(pos, general=True):
                if RS.get(old) and RS.get(blk): rs = True; break
        RS[pos] = rs
        why[(m, why_r)] += 1
print("m | total | level counts | in R (L+D+B) by level | in RS (L+D+B+B*) by level")
for m in sorted(byM):
    if m < 2: continue
    lc = Counter(level[p] for p in byM[m]); rc = Counter(level[p] for p in byM[m] if R[p]); sc = Counter(level[p] for p in byM[m] if RS[p])
    print(m, len(byM[m]), dict(sorted(lc.items())), "R:", dict(sorted(rc.items())), "RS:", dict(sorted(sc.items())), flush=True)
# 3b: trees
trees = defaultdict(lambda: [False, False, False])  # any placement level<=2, in R, in RS
for p in level:
    c = bm.canon(p); t = trees[(len(p) + 1, c)]
    t[0] |= level[p] <= 2; t[1] |= R[p]; t[2] |= RS[p]
for n in sorted(set(k[0] for k in trees)):
    ks = [k for k in trees if k[0] == n]
    print("trees n=%d: %d trees; with L+D placement %d; in R %d; in RS %d" % (n, len(ks), sum(trees[k][0] for k in ks),
          sum(trees[k][1] for k in ks), sum(trees[k][2] for k in ks)))
pickle.dump((R, RS), open(sys.argv[1].replace('levels', 'closure'), 'wb'))
