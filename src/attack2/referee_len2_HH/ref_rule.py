"""Independent re-implementation of the len-2 spider deal rule, written from REPORT.txt only.
Graph edge = (u, w, lab). Normal edge lab = u+w. Difference edge lab = u-w (o*=u, x*=w).
Leg for oriented normal edge o->x: labels (o+x, o), lengths (o+x, x).
Difference leg o*->x*: labels (i*, o*), lengths (i*, x*), o* = i*+x*  (goes up twice).
"""
import sys
from collections import Counter

# c: (beta, g, J0, J1, small, cross, bottom, top, diff)  diff = (o*,x*,i*) as (a,b) -> a+b*n
CAP = {
 3: (0,1,0,0, [], [(1,2)], [], [], None),
 6: (0,3,1,2, [(1,3)], [(1,5)], [(1,2),(1,4)], [(1,1),(2,2),(2,3),(1,5)], None),
 9: (-1,7,5,5, [(1,4),(1,6)], [(3,6)],
     [(1,3),(1,4),(4,2),(5,2),(3,5),(2,7),(2,8),(3,9),(4,10),(5,11)],
     [(1,-2),(1,0),(4,-1),(2,3),(5,1),(5,2),(4,4),(3,6),(2,8),(3,8)], None),
 2: (0,1,0,1, [], [], [], [(1,1)], ((3,4),(1,1),(2,3))),
 5: (0,3,1,2, [(1,3)], [], [(1,2),(1,4)], [(1,1),(2,2),(2,3)], ((6,4),(1,1),(5,3))),
 8: (-2,7,5,5, [(1,3)], [(3,5)],
     [(2,2),(3,2),(5,1),(1,6),(1,7),(4,5),(3,8),(4,9),(5,10)],
     [(1,-3),(1,-1),(4,-2),(2,2),(5,0),(5,1),(4,3),(3,5),(2,7),(3,7)], ((10,3),(4,1),(6,2))),
}
STORED = {
 (6,0): "5+7 3+8 2+8 2+7 1+5 1+3",
 (9,0): "8+10 6+11 6+10 4+11 2+12 1+12 1+8 3+4 2+3",
 (9,3): "11+25 13+22 10+24 11+22 7+25 10+21 6+24 9+20 7+21 8+19 6+20 4+19 5+13 5+9 4+8",
 (9,6): "18+36 17+35 17+36 18+33 15+35 14+34 13+33 12+32 11+31 10+30 15+34 19+28 14+31 11+32 12+29 9+30 8+29 10+28 7+9 7+13 8+19",
 (5,0): "5+5 3+6 4+4 1+6 3-1",
 (8,0): "8+8 5+10 5+9 4+9 6+6 1+10 3+4 3-1",
 (8,3): "17+17 13+20 11+21 7+24 8+22 7+22 4+24 6+21 6+20 12+13 11+12 9+10 8+10 9-4",
 (8,6): "26+26 19+32 19+31 18+31 12+36 11+36 9+37 11+34 7+37 9+34 10+32 13+28 13+27 12+27 10+28 17+18 16+17 14+16 14+15 15-7",
}

def parse_stored(s):
    out = []
    for t in s.split():
        if '+' in t:
            u, w = t.split('+'); u, w = int(u), int(w); out.append((u, w, u+w))
        else:
            u, w = t.split('-'); u, w = int(u), int(w); out.append((u, w, u-w))
    return out

def pattern_cap(c, n, data=None):
    beta, g, J0, J1, small, cross, bottom, top, diff = (data or CAP)[c]
    h3 = (c+1)//3
    h = n + h3
    H = lambda j: 3*n + c + j
    E = []
    for j in range(J0+1, h-J1+1):
        E.append((H(j), n+j+beta, H(j)+n+j+beta))
        E.append((H(j), n+j+beta+g, H(j)+n+j+beta+g))
    for (j, v) in bottom:
        E.append((H(j), n+v, H(j)+n+v))
    for (jp, vp) in top:
        j = h-J1+jp; v = n+vp
        E.append((H(j), n+v, H(j)+n+v))
    for (a, b) in small:
        E.append((n+a, n+b, 2*n+a+b))
    for (p, q) in cross:
        E.append((n+p, 2*n+q, 3*n+p+q))
    if diff:
        (oa, ob), (xa, xb), (ia, ib) = diff
        o, x, i = oa+ob*n, xa+xb*n, ia+ib*n
        E.append((o, x, i))   # difference edge; label i given by formula
    return E

def cap_edges(c, n, allow_stored=True, data=None):
    if allow_stored and (c, n) in STORED:
        return parse_stored(STORED[(c, n)])
    return pattern_cap(c, n, data)

def cap_range(c, n):
    dd = c-1
    return set(range(n+1, 2*n+dd+1)) | set(range(3*n+dd+1, 6*n+2*c+1))

def check_cap(E, c, n, diffmark=None):
    """standalone check of a cap graph from the definition. returns (ok, msg)"""
    deg = Counter()
    for (u, w, lab) in E:
        deg[u] += 1; deg[w] += 1
    bad = [v for v, d in deg.items() if d != 2]
    if bad: return False, "degree!=2 at %s" % bad[:3]
    V = set(deg)
    labs = [e[2] for e in E]
    if len(set(labs)) != len(labs): return False, "repeated edge label"
    if V & set(labs): return False, "vertex label also edge label"
    if V | set(labs) != cap_range(c, n): return False, "labels != required range"
    if len(V) != len(labs): return False, "count mismatch"
    return True, ""

def is_split(E, T):
    return all((u > T) + (w > T) == (lab > T) for (u, w, lab) in E)

def is_diff(e):
    return e[2] != e[0] + e[1]

def shift(E, T, delta):
    f = lambda x: x + delta if x > T else x
    out = []
    for (u, w, lab) in E:
        assert lab == u + w, "cannot shift difference edge"
        out.append((f(u), f(w), f(u) + f(w)))
    return out

CACHE = {}
def build(k, allow_stored=True):
    key = (k, allow_stored)
    if key in CACHE: return CACHE[key]
    if k == 0: G = []
    elif k % 3 == 1:
        G0 = build(k-1, allow_stored)
        assert is_split(G0, k-1)
        G = shift(G0, k-1, 1) + [(k, k, 2*k)]
    else:
        c = {3:3, 6:6, 0:9, 2:2, 5:5, 8:8}[k % 9]
        n = (k-c)//3
        assert n % 3 == 0 and n >= 0
        G0 = build(n, allow_stored)
        assert is_split(G0, n), ("sub-graph not split", n)
        G = shift(G0, n, n+c-1) + cap_edges(c, n, allow_stored)
    CACHE[key] = G
    return G

def legs_from_graph(E):
    """orient cycles; returns list of (labels (a,b), lengths (l1,l2))"""
    adj = {}
    for idx, (u, w, lab) in enumerate(E):
        adj.setdefault(u, []).append(idx)
        if w != u: adj.setdefault(w, []).append(idx)
    used = [False]*len(E)
    legs = []
    def take(idx, frm):
        u, w, lab = E[idx]
        used[idx] = True
        to = w if frm == u else u
        if is_diff(E[idx]):
            o, x = u, w   # stored/pattern convention: (o*, x*)
            assert frm == o, "difference edge must leave o*"
            legs.append(((lab, o), (lab, x)))
        else:
            legs.append(((lab, frm), (lab, to)))   # labels (o+x, o); lengths (o+x, x)
        return to
    # difference edge first
    for idx, e in enumerate(E):
        if is_diff(e) and not used[idx]:
            cur = take(idx, e[0])
            while True:
                nxt = [i for i in adj[cur] if not used[i]]
                if not nxt: break
                cur = take(nxt[0], cur)
    for v in list(adj):
        while True:
            nxt = [i for i in adj[v] if not used[i]]
            if not nxt: break
            cur = v
            while True:
                nx = [i for i in adj[cur] if not used[i]]
                if not nx: break
                cur = take(nx[0], cur)
    assert all(used)
    return legs

def check_deal(legs, k):
    """legs: list of (a,b) labels (centre 0 - a - b). Pure definition check."""
    m = 2*k
    if len(legs) != k: return False, "wrong leg count"
    labels, lengths = [], []
    for (a, b) in legs:
        labels += [a, b]
        l1, l2 = abs(a-0), abs(b-a)
        lengths += [l1, l2]
        if not l1 > l2: return False, "lengths not decreasing in leg %s" % ((a, b),)
    if sorted(labels) != list(range(1, m+1)): return False, "labels not 1..m once"
    if sorted(lengths) != list(range(1, m+1)): return False, "lengths not 1..m once"
    return True, ""

def deal(k, allow_stored=True):
    E = build(k, allow_stored)
    legs = legs_from_graph(E)
    labs = []
    for (lab_pair, len_pair) in legs:
        a, b = lab_pair
        # lab_pair already holds the vertex labels (inner, outer)
        labs.append((a, b))
    return labs

def check_k(k, allow_stored=True):
    L = deal(k, allow_stored)
    ok, msg = check_deal(L, k)
    if not ok: return False, msg
    up2 = sum(1 for (a, b) in L if b > a)
    want = 1 if k % 3 == 2 else 0
    if up2 != want: return False, "legs going up twice = %d, want %d" % (up2, want)
    if k % 3 == 0 and k > 0 and not is_split(build(k), k): return False, "no split at k"
    return True, ""

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "rule":
        K = int(sys.argv[2]); fails = []
        for k in range(1, K+1):
            ok, msg = check_k(k)
            if not ok: fails.append((k, msg))
        print("rule k=1..%d (m up to %d): failures %d" % (K, 2*K, len(fails)), fails[:10])
    elif mode == "caps":
        N = int(sys.argv[2])
        for c in (2, 3, 5, 6, 8, 9):
            for stored in (False, True):
                bad = []
                for n in range(0, N+1):
                    if stored and (c, n) not in STORED: continue
                    ok, msg = check_cap(cap_edges(c, n, stored), c, n)
                    if not ok: bad.append(n)
                tag = "stored tables" if stored else "pattern (no stored)"
                if stored and not any((c, n) in STORED for n in range(N+1)): continue
                if stored:
                    print("cap_%d %s: failing n =" % (c, tag), bad)
                else:
                    good = [n for n in range(N+1) if n not in bad]
                    # smallest n0 such that all n>=n0 pass
                    n0 = max(bad)+1 if bad else 0
                    print("cap_%d %s: failing n (<=%d) = %s ; all n in [%d,%d] pass" % (c, tag, N, bad[:40], n0, N))
