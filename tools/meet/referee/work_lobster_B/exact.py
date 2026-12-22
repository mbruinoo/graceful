"""Exact small searches, straight from the definition.  python3 exact.py"""
import itertools, sys
from math import gcd
from ref import check, theorem2, bare, graceful, alpha

def pair_ring(K1, A, K2, B):
    """is there a ring for (K1; A)-(K2; B)?  x1 on 0, cut, x2 just above it.  Every choice of centres, every hand-over."""
    p, q = K2+len(B)+sum(A), K1+len(A)+sum(B); P = p+1; full = (1 << (P+q+1)) - 2
    for F in itertools.permutations(range(P+1, P+q+1), len(A)):
        if any(a == b and x > y for a, b, x, y in zip(A, A[1:], F, F[1:])): continue
        for H in itertools.permutations(range(1, P), len(B)):
            if any(a == b and x > y for a, b, x, y in zip(B, B[1:], H, H[1:])): continue
            fixed = 1 << P
            for y in F: fixed |= 1 << y
            for y in H: fixed |= 1 << (P-y)
            slots = [s for s in range(1, P) if s not in H] + [s for s in range(P+1, P+q+1) if s not in F]
            slots.sort(key=lambda s: -abs(P/2-s))
            def go(i, used, a, b, k1, k2):
                if i == len(slots): return used == full
                s = slots[i]
                if s < P:
                    opts = [(P-s, None)] if k2 else []
                    opts += [(y-s, j) for j, y in enumerate(F) if a[j]]
                    for l, j in opts:
                        if used >> l & 1: continue
                        a2 = a if j is None else a[:j]+(a[j]-1,)+a[j+1:]
                        if go(i+1, used | 1 << l, a2, b, k1, k2-(j is None)): return True
                else:
                    opts = [(s, None)] if k1 else []
                    opts += [(s-y, j) for j, y in enumerate(H) if b[j]]
                    for l, j in opts:
                        if used >> l & 1: continue
                        b2 = b if j is None else b[:j]+(b[j]-1,)+b[j+1:]
                        if go(i+1, used | 1 << l, a, b2, k1-(j is None), k2): return True
                return False
            if go(0, fixed, tuple(A), tuple(B), K1, K2): return True
    return False

def has_cut_labelling(spec):
    """any labelling with a cut at all, x anywhere: label the smaller-degree problem by edges, longest first"""
    n, e = bare(spec); adj = [[] for _ in range(n)]
    for u, v in e: adj[u].append(v); adj[v].append(u)
    col = [0]*n; st = [0]; seen = {0}
    while st:
        v = st.pop()
        for w in adj[v]:
            if w not in seen: seen.add(w); col[w] = 1-col[v]; st.append(w)
    for low in (0, 1):
        s = col.count(low)
        lab = {}; inv = {}
        def rec(l):
            if l == 0: return True
            for a in range(max(0, s-l), min(s, n-l)):
                b = a+l; u, v = inv.get(a), inv.get(b)
                if u is not None and v is not None:
                    if v in adj[u]: return rec(l-1)
            tried = set()
            for a in range(max(0, s-l), min(s, n-l)):
                b = a+l; u, v = inv.get(a), inv.get(b)
                if u is not None and v is not None: continue
                for x in ([u] if u is not None else [z for z in range(n) if col[z] == low and z not in lab]):
                    for y in ([v] if v is not None else [z for z in adj[x] if z not in lab]):
                        if y in adj[x]:
                            key = (a, u, v, sig[x], sig[y])
                            if key in tried: continue
                            tried.add(key)
                            new = [(a, x)]*(u is None) + [(b, y)]*(v is None)
                            for c, z in new: lab[z] = c; inv[c] = z
                            if consistent(new, l) and rec(l-1): return True
                            for c, z in new: del lab[z]; del inv[c]
            return False
        def consistent(new, l):           # a new node may not close an edge longer than or equal to l other than this one
            return all(not (w in lab and abs(lab[w]-c) >= l and {w, z} != {inv[k] for k in [c2 for c2, _ in new]} and abs(lab[w]-c) > l) for c, z in new for w in adj[z])
        sig = [(col[z], len(adj[z]), tuple(sorted((len(adj[w]), w if len(adj[w]) > 1 else -1) for w in adj[z]))) for z in range(n)]
        if rec(n-1): return True
    return False

if __name__ == "__main__":
    bad = []; cnt = 0
    for a in range(1, 6):
        for b in range(1, 6):
            g = gcd(a, b); c1, c2 = b//g-1, a//g-1
            for K1 in range(0, c1+2):
                for K2 in range(0, c2+2):
                    cnt += 1
                    if pair_ring(K1, (a,), K2, (b,)) != (K1 >= c1 and K2 >= c2): bad.append((K1, a, K2, b))
    print(f"one arm each, sizes to 5: ring exists exactly at or above the bound in {cnt-len(bad)} of {cnt}; exceptions {bad}", flush=True)
    print("arms 1,2 against 1,3, no leaves:", pair_ring(0, (1, 2), 0, (1, 3)), flush=True)
    for A, B in [((1,), (1, 1)), ((1, 1), (1,)), ((2,), (1, 1)), ((1,), (1, 2)), ((2,), (1, 2)), ((1,), (2, 2))]:
        ok = [(i, j) for i in range(5) for j in range(5) if pair_ring(i, A, j, B)]
        print("arms", A, "against", B, "rings at leaf numbers (K1,K2), 0..4:", ok, flush=True)
    for K in range(0, 5):
        print("single spine node, arms 1,1,1 and", K, "leaves: labelling with a cut:", has_cut_labelling([(K, [1, 1, 1])]), flush=True)
    for s in ([(0, [1, 1])], [(2, [3])], [(0, [1]), (0, [1])], [(1, [1]), (0, [2])], [(0, [2]), (0, [1])], [(0, [1, 1]), (0, [1])]):
        print("control", s, has_cut_labelling(s), flush=True)
