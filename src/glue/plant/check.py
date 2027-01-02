"""Second program for the page notes/spare_leaf_plant.md. Numbers are given node by node (classes.cpp, rule2.cpp: length by length). python3 check.py 7 DIR  (DIR holds the built rule2, classes)"""
import sys, os, re, subprocess
from math import comb, prod, factorial as fac
from itertools import combinations
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from spare_brute import trees, L
M, DIR = int(sys.argv[1]), sys.argv[2]
def parents(t):
    par = []
    def walk(t, p):
        i = len(par); par.append(p)
        for b in t: walk(b, i)
    walk(t, -1); return par
def classes(t):
    par = parents(t); n = len(par); num = [0]*n; N = {}
    full = (1 << n+1) - 2
    def rec(i, P, Q):
        if i == n:
            k = ((full & ~P).bit_length()-1, (full & ~Q).bit_length()-1); N[k] = N.get(k, 0)+1; return
        for v in range(1, n+1):
            d = abs(v-num[par[i]])
            if not P >> v & 1 and not Q >> d & 1: num[i] = v; rec(i+1, P | 1 << v, Q | 1 << d)
    rec(1, 0, 0); return N
def s(t): return "("+"".join(sorted(map(s, t)))+")"
above = []
for n in range(2, M+1):
    only_top = []; odd = []
    for t in trees(n):
        N = classes(t); Z = N.get((n, n), 0); anti = sum(N.get((n+1-b, b), 0) for b in range(1, n+1))
        assert L(t) == sum(N.get((a, a), 0) for a in range(1, n+1)) and L((t,)) == Z+anti          # the two formulas of section 1
        assert n*L((t,)) >= L(t)
        par = parents(t); deg = [sum(q == i for q in par)+(i > 0) for i in range(n)]
        if n % 2 == 0 and all(d % 2 for d in deg[1:]): odd.append(t); assert anti == 0 and all((a-b) % 2 == 0 for a, b in N)     # parity
        if not anti: only_top.append(t)
        if max(N.get((a, a), 0) for a in range(1, n+1)) > Z+anti: above.append(s(t))
        for k in range(1, 3): assert n+k > 7 or L(tuple(sorted(t+((),)*k))) >= fac(k+1)*L(t)           # rule 1, S a star
    extra = [s(t) for t in only_top if t not in odd]; print("nodes", n, "trees", len(trees(n)), "only top:", len(only_top), "all-odd:", len(odd), "other:", extra)
    assert set(odd) <= set(only_top) and all(re.fullmatch(r"\(\((\(\))+\)\)", e) for e in extra)
print("one class above the planted count:", above)
# double stars: root with j leaves and a neighbour with p leaves, n = p+j+2
def E(p, N): i = p//2; return fac(p)*(comb(N//2, i+1) if p % 2 else sum(comb((x-1)//2, i) for x in range(1, N+1)))
for p in range(1, 6):
    for j in range(0, 6-p): assert L(tuple(sorted((((),)*p,)+((),)*j))) == fac(j+1)*E(p, p+j+2)
for p in range(1, 41):
    for n in range(p+2, 200):
        m = p+1; assert n*E(p, n-1) >= (n-m)*E(p, n)
        if n % 2 == 0: assert (p % 2 and n*E(p, n-1) == (n-m)*E(p, n)) or (p % 2 == 0 and n*E(p, n-1)*(n-m) == (n-m)*E(p, n)*(n-m+p//2))
# the C++ program on the same double stars and on T0 v leaves
for m in range(2, 5):
    for t in trees(m+1):
        if () in t: continue
        out = subprocess.run([DIR+"/rule2", str(m), "7", "show"], env={"TREE": s(t)}, capture_output=True, text=True).stdout
        for n, e, e1, d in re.findall(r"n=(\d+) E (\d+) E' (\d+) D (\d+)", out):
            n, e, e1, d = map(int, (n, e, e1, d)); j = n-1-m
            if n > 6: continue
            u = tuple(sorted(t+((),)*j))
            def mult(q):
                return fac(sum(b == () for b in q))*prod(mult(b) for b in q)
            k = mult(t); assert L(u) == fac(j+1)*e*k and L((u,)) == fac(j)*(e1+d)*k, (s(t), n)
# how many nodes must change: double star, p = 2i leaves on x, n even; source x = n, target x' < n with the top number on a leaf of the root
for n in range(8, 21, 2):
    far = (0,)
    for i in range(1, (n-2)//2):
        S = [set(c) | {n-c_ for c_ in c} for c in combinations(range(1, n//2), i)]
        T = [(x, set(c) | {x-c_ for c_ in c}) for x in range(2*i+1, n) for c in combinations(range(1, (x+1)//2), i)]
        for A in S:
            R = set(range(1, n))-A     # numbers of the root's leaves and of the spare leaf; the spare leaf keeps none of them for sure
            f = min(1+2*i-len(A & B) for x, B in T); far = max(far, (f, i, sorted(A)))
    print("n", n, "farthest: at least", far[0], "nodes change; leaves", 2*far[1], "on", far[2])
print("all asserts passed")
