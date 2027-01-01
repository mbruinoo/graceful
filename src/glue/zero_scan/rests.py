"""The rests: trees H rooted at the pile node p (no leaf child at p), with at most 7 other nodes,
and every node v of H up to symmetry.  One line: id r v parents.. previous-identical-sibling..
Also names the cases Van Bussel's conjecture excepts (README section 15)."""
import sys, json
from functools import lru_cache

@lru_cache(None)
def rooted(n):
    if n == 1: return ((),)
    out = set()
    def forests(left, maxkey):
        if left == 0: yield (); return
        for size in range(left, 0, -1):
            for t in rooted(size):
                if (size, t) <= maxkey:
                    for rest in forests(left - size, (size, t)): yield (t,) + rest
    for f in forests(n - 1, (n, ())): out.add(tuple(sorted(f)))
    return tuple(sorted(out))

def nodes(t):
    """preorder parent list of a tree given as nested tuples"""
    par = [-1]
    def go(t, i):
        for c in t:
            par.append(i); go(c, len(par) - 1)
    go(t, 0)
    return par

def mark(par, v):
    """marked canonical form, then renumber with preorder; returns key, par, v, prev"""
    kids = [[] for _ in par]
    for i in range(1, len(par)): kids[par[i]].append(i)
    def key(i): return (0 if i == v else 1, tuple(sorted(key(c) for c in kids[i])))
    np_, prev, nv = [-1], [0], [0]
    def go(i, j):
        if i == v: nv[0] = j
        last, lastk = 0, None
        for c in sorted(kids[i], key=key):
            np_.append(j); here = len(np_) - 1
            k = key(c); prev.append(last if k == lastk else 0); last, lastk = here, k
            go(c, here)
    go(0, 0)
    return key(0), np_, nv[0], prev

def excepted(par, v, k):
    """None, or (a, b, L): the tree is D'(a,b,L) and v its far end (L=0: w itself)."""
    n = len(par) + k
    adj = [[] for _ in range(n)]
    for i in range(1, len(par)): adj[i].append(par[i]); adj[par[i]].append(i)
    for j in range(len(par), n): adj[0].append(j); adj[j].append(0)
    # walk from v towards w along a bare path
    prevn, w, L = -1, v, 0
    if len(adj[v]) == 1:
        prevn, w, L = v, adj[v][0], 1
        while len(adj[w]) == 2:
            nxt = [u for u in adj[w] if u != prevn][0]; prevn, w, L = w, nxt, L + 1
    others = [u for u in adj[w] if u != prevn]
    if len(others) != 2: return None
    sizes = []
    for q in others:
        if any(len(adj[z]) != 1 for z in adj[q] if z != w): return None
        sizes.append(len(adj[q]) - 1)
    return (max(sizes), min(sizes), L)

def carries(a, b):
    """README section 15, divisor rule: w carries 0 in D(a,b)"""
    m = a + b + 2
    for d in range(1, m // 2 + 1):
        if m % d: continue
        for j in range(d):
            if d % 2 and j % 2: continue
            if m // d - 2 + j in (a, b): return True
    return False

def rests(rmax=7):
    out, seen = [], set()
    for r in range(1, rmax + 1):
        for t in rooted(r + 1):
            if any(c == () for c in t): continue
            par = nodes(t)
            for v in range(len(par)):
                key, np_, nv, prev = mark(par, v)
                if key in seen: continue
                seen.add(key)
                out.append(dict(id=len(out), r=r, v=nv, par=np_, prev=prev))
    return out

def name(c):
    return "p:%s v:%d" % (",".join(map(str, c["par"][1:])), c["v"])

def line(c):
    return "%d %d %d %s %s\n" % (c["id"], c["r"], c["v"], " ".join(map(str, c["par"][1:])), " ".join(map(str, c["prev"][1:])))

if __name__ == "__main__":
    rs = rests()
    d = sys.argv[1]
    json.dump(rs, open(d + "/rests.json", "w"))
    for r in range(1, 8):
        open("%s/rests%d.txt" % (d, r), "w").writelines(line(c) for c in rs if c["r"] == r)
        print("r =", r, ":", sum(c["r"] == r for c in rs), "cases (rest, v)")
    # pairs (case, k) where README section 15 proves v cannot carry 0
    sk = []
    for c in rs:
        for k in range(1, 1201):
            e = excepted(c["par"], c["v"], k) if c["v"] else None
            if e and not carries(e[0], e[1]): sk.append("%d %d\n" % (c["id"], k))
    open(d + "/skip.txt", "w").writelines(sk)