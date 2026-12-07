"""Own check of top3 family F2 (k = 2m+2 legs of length 3 at offset m), built from the written table,
checked as a top block and, stacked on a zigzag long leg of length m, as a graceful spider from the definition.
Also Lemma N3 by brute force for small m: no block with k <= 2m."""
import sys
def F2(m):
    L = [(6*m+8-i, m+i, 3*m+3+2*i) for i in range(1, m+1)]
    L += [(5*m+7, 2*m+1, 5*m+6), (3*m+4, 2*m+2, 3*m+3), (5*m+5, 3*m+2, 5*m+4)]
    L += [(7*m+7-j, 2*m+2+j, 3*m+4+2*j) for j in range(1, m)]
    return L
def ok(m, legs):
    k = len(legs); R = list(range(m+1, m+3*k+1)); lens = []
    for a, b, c in legs:
        e = [a, abs(a-b), abs(b-c)]
        if not (e[0] > e[1] > e[2]): return False
        lens += e
    return k == 2*m+2 and sorted(x for l in legs for x in l) == R and sorted(lens) == R
def graceful(m, legs):
    path = [0]; lo, hi = 1, m
    for j in range(m):
        if j % 2 == 0: path.append(hi); hi -= 1
        else: path.append(lo); lo += 1
    edges = list(zip(path, path[1:])); verts = list(path)
    for leg in legs:
        q = (0,) + tuple(leg); edges += list(zip(q, q[1:])); verts += list(leg)
    N = len(edges)
    return sorted(verts) == list(range(N+1)) and sorted(abs(a-b) for a, b in edges) == list(range(1, N+1))
M = int(sys.argv[1]); bad = [m for m in range(1, M+1) if not (ok(m, F2(m)) and graceful(m, F2(m)))]
print(f"F2 (2m+2 legs of length 3 at offset m), m = 1..{M}: failures {bad}")
def exists(m, k):
    lo, hi = m+1, m+3*k; usedL = set(); usedN = set()
    # place lengths from the top down: length d goes on some leg (growth order)
    tips = []  # (tip label, count)
    def rec(d):
        if d < lo: return all(c == 3 for _, c in tips)
        # start a new leg
        if len(tips) < k and d not in usedL:
            usedL.add(d); tips.append((d, 1))
            if rec(d-1): return True
            tips.pop(); usedL.discard(d)
        for i, (t, c) in enumerate(tips):
            if c == 3: continue
            for v in (t+d, t-d):
                if lo <= v <= hi and v not in usedL:
                    usedL.add(v); tips[i] = (v, c+1)
                    if rec(d-1): return True
                    tips[i] = (t, c); usedL.discard(v)
        return False
    return rec(hi)
for m in (1, 2, 3):
    print("m", m, [(k, exists(m, k)) for k in range(1, 2*m+3)])
