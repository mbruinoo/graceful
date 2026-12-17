# brute.py M BMAX : items 1 and 5. For every graceful placement P with m <= M edges, every gap g = 0..m+1, every
# graceful block Q on b <= BMAX vertices and every connector (old label x, block label y), build the result from the
# definition (apply_B + from_edges: labels 0..m+b, lengths exactly 1..m+b, a tree) and compare with
#   item 1 rule (all brackets cross g):  valid  <=>  connector length == b
#   item 5 rule (any g):  valid  <=>  non-crossing lengths == {b, 2b, ..., kb} for some k >= 0 and connector == (k+1)b
import sys, time
import bm
M = int(sys.argv[1]); BMAX = int(sys.argv[2])
blocks = {b: bm.all_graceful(b - 1) for b in range(1, BMAX + 1)}
def predict(pos, g, b, ell):
    m = len(pos); C = set(bm.crossing(pos, g)); N = sorted(set(range(1, m + 1)) - C)
    k = len(N)
    return N == [b * j for j in range(1, k + 1)] and ell == (k + 1) * b
tot = Counter = 0; stats = {}; t0 = time.time(); last = 0
for m in range(1, M + 1):
    G = bm.all_graceful(m)
    s = stats[m] = dict(cases=0, valid=0, mismatch=0, allcross_cases=0, allcross_valid=0, allcross_mismatch=0)
    for idx, pos in enumerate(G):
        if time.time() - last > 1:
            last = time.time(); bm.progress(f"blockmove brute m={m} b<={BMAX}", idx, len(G), pos)
        for g in range(0, m + 2):
            allc = len(bm.crossing(pos, g)) == m
            for b, Qs in blocks.items():
                for Q in Qs:
                    for x in range(m + 1):
                        for y in range(b):
                            E, nv = bm.apply_B(pos, g, Q, x, y)
                            real = bm.from_edges(E, nv) is not None
                            ell = abs((x + b if x >= g else x) - (g + y))
                            pr = predict(pos, g, b, ell)
                            s['cases'] += 1; s['valid'] += real; s['mismatch'] += (real != pr)
                            if allc:
                                s['allcross_cases'] += 1; s['allcross_valid'] += real; s['allcross_mismatch'] += (real != (ell == b))
                            if real != pr and s['mismatch'] <= 3: print("MISMATCH", pos, g, Q, x, y, real, pr)
    print(m, s, flush=True)
print("done", round(time.time() - t0, 1), "s")
