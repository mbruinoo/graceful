"""onecut_ref.py N [first]: item 3. Own exhaustive list: every staircase on n nodes, every one of its edges f, every place for an edge e of the same length: all trees with one edge off a staircase.
Against the criterion, evaluated on each tree with one cut to caterpillars, from sets of places read off the staircases themselves (no spine arithmetic)."""
import sys, itertools, networkx as nx
def canon(ad):
    n = len(ad); deg = [len(a) for a in ad]; left = n; leaves = [v for v in range(n) if deg[v] <= 1]; lay = leaves
    while left > 2:
        left -= len(lay); new = []
        for v in lay:
            for w in ad[v]:
                deg[w] -= 1
                if deg[w] == 1: new.append(w)
        lay = new
    def h(v, p): return "(" + "".join(sorted(h(w, v) for w in ad[v] if w != p)) + ")"
    return max(h(c, -1) for c in lay)
def rcanon(ad, v, p=-1): return "(" + "".join(sorted(rcanon(ad, w, v) for w in ad[v] if w != p)) + ")"
def adj(n, E):
    ad = [[] for _ in range(n)]
    for a, b in E: ad[a].append(b); ad[b].append(a)
    return ad
def stairs(n):
    if n == 1: yield []; return
    for bits in itertools.product((0, 1), repeat=n - 2):
        i = 0; E = [(0, n - 1)]
        for k, b in zip(range(n - 2, 0, -1), bits): i += b; E.append((i, i + k))
        yield E
N = int(sys.argv[1])
# rooted caterpillar -> places from the outer end of its own side (depth) and labels (slot), over all staircases
depth, slot = {}, {}
for n in range(1, N):
    for E in stairs(n):
        ad = adj(n, E); lowmax = E[-1][0] if E else 0
        for v in range(n):
            k = rcanon(ad, v); slot.setdefault(k, set()).add(v)
            depth.setdefault(k, set()).add((lowmax - v if v <= lowmax else v - lowmax - 1))   # nodes of its side between it and the gap
for n in range(int(sys.argv[2]) if len(sys.argv) > 2 else 7, N + 1):
    off1 = {}
    for E in stairs(n):
        for j, (i, h) in enumerate(E):
            k = h - i; rest = E[:j] + E[j + 1:]; ad = adj(n, rest); comp = {0}; st = [0]
            while st:
                for w in ad[st.pop()]:
                    if w not in comp: comp.add(w); st.append(w)
            for a in range(n - k):
                if a != i and ((a in comp) != (a + k in comp)):
                    ad[a].append(a + k); ad[a + k].append(a); c = canon(ad); ad[a].pop(); ad[a + k].pop(); off1[c] = 1
    # leaf halfway, from the staircases: w a leaf of z in the staircase, halfway between z and u
    half = set()
    for E in stairs(n):
        ad = adj(n, E)
        for w in range(n):
            if len(ad[w]) == 1:
                z = ad[w][0]; u = 2 * w - z
                if 0 <= u < n: ad2 = [list(x) for x in ad]; ad2[w] = [u]; ad2[z].remove(w); ad2[u].append(w); half.add(canon(ad2))
    c1 = nest = onlyhalf = neither = wrong = 0; ex = []
    for T in nx.nonisomorphic_trees(n):
        ad = [list(T[v]) for v in range(n)]
        if rcanon(ad, 0) in slot if n < N else False: continue
        cut = met = False
        if all(sum(len(ad[w]) > 1 for w in ad[v]) <= 2 for v in range(n)): continue
        for u, w in T.edges:
            A, B = rcanon(ad, u, w), rcanon(ad, w, u)
            if A in depth and B in depth:
                cut = True
                if depth[A] & slot[B] or depth[B] & slot[A]: met = True; break
        if not cut: assert canon(ad) not in off1; continue
        c1 += 1; c = canon(ad); h = c in half
        nest += met; onlyhalf += (not met and h); neither += (not met and not h); wrong += ((met or h) != (c in off1))
    print(f"n={n}: one cut {c1}, nested {nest}, only halfway {onlyhalf}, neither {neither}; criterion against own list: {wrong} disagreements", flush=True)
