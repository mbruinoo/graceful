#!/usr/bin/env python3
"""bases.py find | bases.py check: explicit base lines whose clones (clone lemma) serve every star, for ALL a, b.
'find' collects candidates with out/ssc (buildable) and out/dchk (graceful), picks few of them greedily, writes bases.txt.
'check' uses nothing but bases.txt: re-reads each line, checks graceful, v on slot 0, the shape, the clean set serving each star, (for L <= 4) buildable by peeling, whole line and the rest after each serving set, and recomputes the coverage for a, b <= 60."""
import sys, itertools, subprocess, re, functools
X = 60
def graceful(E): n = len(E)+1; return sorted(abs(a-b) for a, b in E) == list(range(1, n)) and {z for e in E for z in e} == set(range(n))
def info(E):
    A = {}
    for a, b in E: A.setdefault(a, set()).add(b); A.setdefault(b, set()).add(a)
    return A
def clean(E, D, A):  # every bracket passes over as many dots of D as D has shorter brackets
    ln = [abs(d-next(iter(A[d]))) for d in D]
    return all(sum(min(e) < d < max(e) for d in D) == sum(l < abs(e[0]-e[1]) for l in ln) for e in E)
def shape(A):  # -> (kind, j, L, hubA, hubB[, d]) with v = 0
    lv = lambda w: [y for y in A[w] if len(A[y]) == 1 and y != 0]
    j = len(lv(0)); r = [y for y in A[0] if len(A[y]) > 1]; assert len(r) == 1; p, c, L = 0, r[0], 1
    while len(A[c]) == 2: p, c, L = c, next(iter(A[c]-{p})), L+1
    ch = sorted(A[c]-{p}); assert len(ch) == 2 and all(len(A[x]) > 1 for x in ch)
    st = [x for x in ch if A[x]-{c} == set(lv(x))]
    if len(st) == 2: return ("star", j, L, st[0], st[1])
    d = [x for x in ch if x not in st][0]; B = [y for y in A[d]-{c} if len(A[y]) > 1]; assert len(st) == 1 and len(B) == 1 and len(lv(d)) == 1 and A[B[0]]-{d} == set(lv(B[0]))
    return ("hook", j, L, st[0], B[0], d)
def types(E, A, hubs, need=False):  # need: the rest must be buildable as well
    def ok(E, D, A): return clean(E, D, A) and (not need or build(rest(E, D)))
    lv = [y for y in A if len(A[y]) == 1 and y != 0]; T = []
    for w in hubs:
        me = [y for y in lv if w in A[y]]
        T.append("s" if any(ok(E, [y], A) for y in me) else "p" if any(ok(E, D, A) for D in itertools.combinations(me, 2)) else "c" if any(ok(E, [y, z], A) for y in me for z in lv if z not in me) else "-")
    return T
@functools.lru_cache(None)
def build(E):
    if len(E) == 1: return True
    A = info(E); lv = [y for y in A if len(A[y]) == 1 and y != 0]
    for k in (1, 2):
        for D in itertools.combinations(lv, k):
            up = lambda s: s-sum(d < s for d in D); F = tuple(sorted(tuple(sorted((up(a), up(b)))) for a, b in E if a not in D and b not in D))
            if F and graceful(F) and build(F): return True
    return False
def rest(E, D):
    up = lambda s: s-sum(d < s for d in D); return tuple(sorted(tuple(sorted((up(a), up(b)))) for a, b in E if a not in D and b not in D))
def cone(E):
    A = info(E); s = shape(A); T = types(E, A, s[3:], s[2] <= 4); 
    if "-" in T: return None
    a, b = [sum(len(A[y]) == 1 for y in A[w]) for w in s[3:5]]; st = {"s": 1, "p": 2, "c": 999}
    C = {(u, w) for u in range(a, X+1, st[T[0]]) for w in range(b, X+1, st[T[1]])}
    if s[0] == "star": C |= {(w, u) for u, w in C}
    return s, a, b, "".join(T), C
rd = lambda t: tuple(sorted(tuple(map(int, e.split("-"))) for e in t.split()))
if sys.argv[1] == "find":
    from names import tree
    cand = {}
    inp = "".join("x %s\n" % tree(K, 2, a, b, L) for K in ("star", "hook") for L in range(1, 5) for a in range(1, 5) for b in range(1, 7) if a+b+L+(5 if K == "star" else 7) <= 17) + "".join("x %s\n" % tree("hook", 2, a, 1, 1) for a in range(5, 12))
    for l in subprocess.run(["out/ssc", "3"], input=inp, capture_output=True, text=True, env={"SHOW": "1"}).stdout.splitlines():
        for p in l.split(" | ")[1:]: E = rd(p.split(" : ")[1]); cand[E] = 1
    q = " ".join("2 %d %d %d" % (a, b, L) for L in (5, 6) for a, b in [(1, 1), (1, 2), (1, 3), (1, 4), (1, 5), (2, 2)])
    seen = set()
    for l in subprocess.run(["out/dchk"]+q.split(), capture_output=True, text=True, env={"SHOW": "1"}).stdout.splitlines():
        if l.startswith("   "):
            if "last g/b 0/" in l: continue
            E = rd(l.strip()[2:].split("  |")[0]); c = cone(E)
            if c and (c[0][2], c[1], c[2], c[3]) not in seen: seen.add((c[0][2], c[1], c[2], c[3])); cand[E] = 1
    G = {}
    for E in cand:
        c = cone(E)
        if c: G.setdefault(c[0][:3], []).append((E, c))
    with open("bases.txt", "w") as f:
        for k in sorted(G):
            got = set()
            while True:
                E, c = max(G[k], key=lambda z: (len(z[1][4]-got), -len(z[0]), z[0]))
                if not c[4]-got: break
                got |= c[4]; f.write("%s\t%d\t%d\t%d\t%d\t%s\t%s\n" % (k[0], k[2], k[1], c[1], c[2], c[3], " ".join("%d-%d" % e for e in E)))
C = {}; nb = {}
for l in open("bases.txt"):
    K, L, j, a, b, T, t = l.rstrip("\n").split("\t"); E = rd(t); assert graceful(E); c = cone(E); assert c and (c[0][0], c[0][2], c[0][1], c[1], c[2], c[3]) == (K, int(L), int(j), int(a), int(b), T)
    bu = build(E); k = (K, int(L)); assert bu or int(L) > 4; C.setdefault(k, set()).update(c[4]); nb.setdefault(k, []).append("(%s,%s)%s%s" % (a, b, T, "" if bu else "*"))
for k in sorted(C): print(k[0], "L=%d:" % k[1], " ".join(nb[k]), "| not covered, a,b <= %d:" % X, sorted((a, b) for a in range(1, X+1) for b in range(1, X+1) if (a, b) not in C[k] and (k[0] == "hook" or a <= b))[:12])
