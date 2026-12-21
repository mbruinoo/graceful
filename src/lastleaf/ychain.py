# ychain.py KMAX: explicit last move for Y(k,2) (centre c, leg c-u-w-x, star A with k leaves, star B with 2 leaves).
# Final line (n = k+8 dots): c 0, u 1, w n-3, A n-2, B n-1, B's leaves 2 and s+1, x on slot s, A's leaves on
# {3..n-4} minus {s, s+1}, for any s in 3..n-5. Checks: graceful; x and the B-leaf on s+1 are added by one near-miss
# move N (x first, one short; then the B-leaf); the line before the move is rebuilt down to one edge by reverse
# T2/N moves (depth-first search, every step re-checked with the exact rules T1 and the N conditions).
import sys
sys.setrecursionlimit(100000)
def graceful(E, lab, m):
    L = sorted(abs(lab[a]-lab[b]) for a, b in E); return L == list(range(1, m))
def present_edges(E, lab): return [(a, b) for a, b in E if lab[a] >= 0 and lab[b] >= 0]
def peel(lab, v):
    s = lab[v]; r = dict(lab); r[v] = -1
    for z in r:
        if r[z] > s: r[z] -= 1
    return r
def nbrs(E, lab, v): return [b if a == v else a for a, b in E if (a == v or b == v) and lab[a] >= 0 and lab[b] >= 0]
def revN(E, lab, l1, l2):
    """N move adding l1 (one short) then l2: return the line before, or None."""
    m = sum(1 for z in lab if lab[z] >= 0)
    if len(nbrs(E, lab, l2)) != 1: return None
    r1 = peel(lab, l2)
    if len(nbrs(E, r1, l1)) != 1: return None
    r2 = peel(r1, l1); E2 = present_edges(E, r2)
    if not graceful(E2, r2, m-2): return None
    p1 = nbrs(E, r1, l1)[0]; p2 = nbrs(E, lab, l2)[0]; g1 = r1[l1]; g2 = lab[l2]; mm = m-2
    cross = [abs(r2[a]-r2[b]) for a, b in E2 if min(r2[a], r2[b]) < g1 <= max(r2[a], r2[b])]
    k = len(cross); D = mm-1-k
    if D < 1 or abs(r1[p1]-g1) != D: return None
    if any(L < mm-k for L in cross): return None
    if abs(lab[p2]-g2) != D+2: return None
    return r2
memo = {}
def build(E, lab, trace):
    m = sum(1 for z in lab if lab[z] >= 0)
    if m == 2: return True
    key = tuple(sorted((z, lab[z]) for z in lab if lab[z] >= 0))
    if key in memo: return memo[key]
    pres = [z for z in lab if lab[z] >= 0]; leaves = [z for z in pres if len(nbrs(E, lab, z)) == 1]
    for v in leaves:
        r = peel(lab, v)
        if graceful(present_edges(E, r), r, m-1) and build(E, r, trace):
            trace.append(("T2", v)); memo[key] = True; return True
    for a in leaves:
        for b in leaves:
            if a != b:
                r = revN(E, lab, a, b)
                if r is not None and build(E, r, trace):
                    trace.append(("N", a, b)); memo[key] = True; return True
    memo[key] = False; return False
KMAX = int(sys.argv[1]); allok = True
for k in range(1, KMAX+1):
    n = k+8; c, u, w, x, A, B = 0, 1, 2, 3, 4, 5
    E = [(c, u), (u, w), (w, x), (c, A), (c, B)]; Al = list(range(6, 6+k)); Bl = [6+k, 7+k]
    E += [(A, z) for z in Al] + [(B, z) for z in Bl]
    oks = []
    for s in range(3, n-4):
        lab = {c: 0, u: 1, w: n-3, A: n-2, B: n-1, x: s, Bl[0]: 2, Bl[1]: s+1}
        for z, t in zip(Al, [t for t in range(3, n-3) if t not in (s, s+1)]): lab[z] = t
        g = graceful(E, lab, n); r2 = revN(E, lab, x, Bl[1]); memo.clear(); trace = []
        b = r2 is not None and build(E, r2, trace)
        oks.append((s, g, r2 is not None, b))
        if s == 3 and k <= 3: print(f"  k={k} s=3 chain (first move last):", list(reversed(trace)))
    good = all(g and nm and b for _, g, nm, b in oks); allok &= good
    print(f"Y({k},2) n={n}: slots s=3..{n-5}: graceful {all(o[1] for o in oks)}, last move N {all(o[2] for o in oks)}, line before rebuilt from an edge {all(o[3] for o in oks)}")
print("ALL OK" if allok else "SOME FAIL")
