#!/usr/bin/env python3 -u
"""Checks for FIVE_SEVENTHS.md (at least ceil(3n/4) different lengths). Run:  g++ -O3 -o best best.cpp && python3 check.py
best.cpp only searches; every numbering it returns is re-checked here."""
import subprocess, sys, math

def lengths(par, lab, rooted=None):
    """par[i-1] = parent of node i. Returns number of different lengths; asserts a bipartite numbering."""
    n = len(par)+1
    assert sorted(lab) == list(range(n))
    col = [0]*n
    for i in range(1, n): col[i] = 1-col[par[i-1]]
    lo = col[lab.index(0)]
    m = col.count(lo)
    assert all((lab[i] < m) == (col[i] == lo) for i in range(n)), "not bipartite"
    if rooted is not None: assert lab[rooted] == 0
    return len({abs(lab[i]-lab[par[i-1]]) for i in range(1, n)})

need = lambda n: (3*n+3)//4

def certify(items, root, what):
    inp = "".join("%s %d %s %d\n" % (name, len(p)+1, " ".join(map(str, p)), root) for name, p in items)
    out = subprocess.run(["./best", "0", "40", "400000"], input=inp, capture_output=True, text=True, check=True).stdout.split("\n")
    tight = 0
    for (name, p), line in zip(items, out):
        t = line.split(); assert t[0] == name
        c = lengths(p, [int(a) for a in t[3:]], rooted=(root if root >= 0 else None))
        assert c >= need(len(p)+1), (what, name, c)
        tight += c == need(len(p)+1)
    print("%s: %d trees, all reach ceil(3n/4)" % (what, len(items)))

# ---------- all trees ----------
def canon(adj, v, up): return "(" + "".join(sorted(canon(adj, u, v) for u in adj[v] if u != up)) + ")"
def free_key(adj):
    n = len(adj); deg = [len(a) for a in adj]; left = n
    layer = [i for i in range(n) if deg[i] <= 1]
    while left > 2:
        left -= len(layer); nxt = []
        for v in layer:
            for u in adj[v]:
                deg[u] -= 1
                if deg[u] == 1: nxt.append(u)
        layer = nxt
    return min(canon(adj, c, -1) for c in layer)
def all_trees(N):
    trees = [[]]
    for n in range(2, N+1):
        seen = {}
        for p in trees:
            for a in range(n-1):
                q = p+[a]; adj = [[] for _ in range(n)]
                for i, x in enumerate(q, 1): adj[i].append(x); adj[x].append(i)
                seen.setdefault(free_key(adj), q)
        trees = list(seen.values())
        yield n, trees

# ---------- the trees: centre z (node 0) ----------
def build(k, q, r, s, t):
    par = []
    def add(p): par.append(p); return len(par)
    for _ in range(k):                      # k copies of the 7-node tree, hung by their middles
        c = add(0)
        for _ in range(3): v = add(c); add(v)
    for _ in range(q): x = add(0); add(x); add(x)
    for _ in range(r): y = add(0); v = add(y); add(v)
    for _ in range(s): v = add(0); add(v)
    for _ in range(t): add(0)
    return par

# ---------- the formulas used by hand ----------
def alpha(q, r):                            # Rosa-Siran, Proposition 5
    if q == 0 and r == 0: return 0
    th = 1 if r > 0 and r % 2 == 0 else 0
    return (math.ceil(7*(q+r)/3) if r <= 2*q+1 else math.ceil(2*q+5*r/2)) - th
T = lambda s: (5*s+1)//3 if s else 0        # Rosa-Siran, Propositions 3 and 4

def D(k, s):
    """s paths of two nodes and k copies of the 7-node tree at z, z numbered 0 (section 3)."""
    par = []
    x, y = [0], [None]                      # x for z's colour, y for the other
    def add(p, xx, yy): par.append(p); x.append(xx); y.append(yy); return len(par)
    for i in range(1, s+1):
        c = add(0, None, i-1); add(c, i, None)
    K = s+k; M = 3*k
    for j in range(k):
        c = add(0, None, s+j)
        for h in range(1, 4):
            m = 3*j+h-1
            v = add(c, s+m+1, None)
            add(v, None, K + (m if k % 2 else (m+1) % M))
    a = sum(e is not None for e in x)
    lab = [a-1-x[i] if x[i] is not None else a+y[i] for i in range(len(x))]
    # z has x = 0, so it is a-1; the reverse numbering gives it 0
    rev = [a-1-l if l < a else len(lab)+a-1-l for l in lab]
    return par, rev

def check_formulas():
    for k in range(1, 61):
        for s in range(0, 121):
            par, lab = D(k, s)
            c = lengths(par, lab, rooted=0)
            if k <= s: assert c >= 5.75*k+1.5*s-1, (k, s, c)
            else:      assert c >= 5.5*k+1.75*s-1, (k, s, c)
            if s == 0: assert c == (11*k+1)//2 if k % 2 else c == 11*k//2-(k % 4 == 0), (k, c)
    print("construction of section 3: k <= 60, s <= 120, bounds hold")
    for q in range(400):
        for r in range(400):
            assert alpha(q, r)-9*(q+r)/4 >= max((q+r)/12-1, -0.75)
    for s in range(1000): assert T(s) >= 1.5*s and T(s)-1.5*s >= s/6-1/3
    print("the two inequalities on Rosa-Siran's formulas hold")

# ---------- which trees the formulas do not settle ----------
def end_exceptions():
    out = []
    for t in range(0, 8):
        for q in range(0, 40):
            for r in range(0, 40):
                for s in range(0, 30):
                    n = 1+3*q+3*r+2*s+t
                    if n < 4 or (q, r, s, t) == (0, 0, 3, 0): continue
                    if alpha(q, r)+T(s)+t < need(n): out.append((q, r, s, t))
    return out

def centre_exceptions():
    """k <= 9 copies and q+r >= 1; larger values are settled by hand (section 4). t = 0: leaves are added for free."""
    Dval = {(k, s): lengths(*D(k, s)) for k in range(1, 10) for s in range(0, 26)}
    out = []
    for k in range(1, 10):
        for s in range(0, 26):
            for n_ in range(1, 52-2*s):
                for q in range(n_+1):
                    r = n_-q; n = 7*k+3*n_+2*s+1
                    ok = Dval[k, s]+alpha(q, r) >= need(n) or 5*k+alpha(q, r)+T(s) >= need(n)
                    if not ok: out.append((k, q, r, s))
    return out

if __name__ == "__main__":
    check_formulas()
    known = [1, 1, 2, 3, 6, 11, 23, 47, 106, 235, 551, 1301, 3159]
    for n, trees in all_trees(14):
        assert len(trees) == known[n-2]
        if n >= 4:
            items = []
            for i, p in enumerate(trees):
                deg = [0]*n
                for c, a in enumerate(p, 1): deg[c] += 1; deg[a] += 1
                if n == 7 and sorted(deg) == [1, 1, 1, 2, 2, 2, 3]:
                    centre = deg.index(3)
                    nb = [c if a == centre else a for c, a in enumerate(p, 1) if centre in (c, a)]
                    if all(deg[v] == 2 for v in nb): continue      # the 7-node tree itself
                items.append(("%d_%d" % (n, i), p))
            certify(items, -1, "all trees on %d nodes%s" % (n, " but the 7-node tree" if n == 7 else ""))
    e = end_exceptions()
    print("end trees not settled by Rosa-Siran's formulas:", len(e), "largest nodes", max(1+3*q+3*r+2*s+t for q, r, s, t in e))
    certify([("e%d_%d_%d_%d" % c, build(0, *c)) for c in e], -1, "end trees")
    certify([("S%d" % k, build(k, 0, 0, 0, 0)) for k in (2, 4)], 0, "2 and 4 copies alone, centre numbered 0")
    f = centre_exceptions()
    print("centre trees not settled by the formulas:", len(f), "largest nodes", max(7*k+3*q+3*r+2*s+1 for k, q, r, s in f),
          "largest k,q+r,s", max(c[0] for c in f), max(c[1]+c[2] for c in f), max(c[3] for c in f))
    certify([("f%d_%d_%d_%d" % c, build(*c, 0)) for c in f], 0, "centre trees, centre numbered 0")
    print("ALL CHECKS PASSED")
