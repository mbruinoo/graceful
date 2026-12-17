# check_decomp.py M : every B / B* decomposition reported by bm.B_decompositions recomposes, by the forward move
# bm.apply_B with some connector, into exactly the original placement (m <= M).
import sys, bm
M = int(sys.argv[1]); nd = bad = 0
for m in range(2, M + 1):
    for pos in bm.all_graceful(m):
        for gen in (False, True):
            for old, g, blk, b in bm.B_decompositions(pos, general=gen):
                nd += 1; target = sorted(bm.edges_of(pos))
                ok = any(sorted(tuple(sorted(e)) for e in bm.apply_B(old, g, blk, x, y)[0]) == target
                         for x in range(len(old) + 1) for y in range(b))
                bad += not ok
print("decompositions checked:", nd, "not recomposing:", bad)
