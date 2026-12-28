"""Second check of Lemma W, without any search: reads lemmaW.txt, tests every labelling from the definition, then reads letters round v
in all ways and asks for four neighbouring kappa.   python3 checkW.py lemmaW.txt"""
import sys
from collections import defaultdict
def tree(w):
    side, edges, spine, letter = [], [], [], []
    def new(s, i): side.append(s); letter.append(i); return len(side)-1
    for i, ch in enumerate(w):
        x = new(i % 2, i)
        if spine: edges.append((spine[-1], x))
        spine.append(x)
        if ch != "0":
            m = new(1-i % 2, i); edges.append((x, m))
            for _ in range(int(ch)-1): edges.append((m, new(i % 2, i)))
    return side, edges, spine, letter
have = defaultdict(set); n = 0
for line in open(sys.argv[1]):
    f = line.split(); w = f[0]; x, ty, k, a = map(int, f[1:5]); pl = list(map(int, f[5:]))
    side, edges, spine, letter = tree(w); N = len(side); assert len(pl) == N and "000" not in w
    for s in (0, 1): assert sorted(p for p, q in zip(pl, side) if q == s) == list(range(side.count(s)))
    assert sorted(pl[u]+pl[v] for u, v in edges) == list(range(N-1))
    e, g = spine[0], spine[-1]
    assert (pl[e] if ty == 0 else side.count(side[e])-1-pl[e]) <= 8 and pl[g] <= 8
    assert letter[x] == a and x != spine[a] and N-int(w[a])-1 <= 18
    out = sum(1 for y in range(N) if side[y] == side[x] and (letter[y] > a or (letter[y] < a and ty == 0)))
    assert pl[x]-out == k and -7 <= k <= 5; n += 1
    have[w[a], x-spine[a], ty].add((w[:a][::-1], w[a+1:], k))
nodes = lambda s: sum(int(c)+1 for c in s)
tot = 0
def read(L, R, H, role):
    """L, R: letters read outward"""
    global tot
    ks = {k for l, r, k in H if L.startswith(l) and R.startswith(r)}
    if any(all(k+j in ks for j in range(4)) for k in ks): tot += 1; return
    assert nodes(L)+nodes(R) < 40, ("open", L, role, R)
    for c in "0123":
        l, r = (L+c, R) if nodes(L) <= nodes(R) else (L, R+c)
        if "000" not in l[::-1]+role[0]+r: read(l, r, H, role)
for role in ("11", "21", "22", "31", "32"):
    for ty in (0, 1):
        off = int(role[1]); H = have[role[0], off, ty]; read("", "", H, role)
print("Lemma W:", n, "labellings tested,", tot, "readings, 0 open")
