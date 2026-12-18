# gen.py : instances "tag r u v u v ..." for zb.
#   python3 gen.py random N COUNT SEED   -> for random Pruefer trees on N vertices, COUNT instances of each vertex kind:
#        leaf (degree 1), lnb (internal with a leaf neighbour), bridge (deep, degree 2), deep3 (deep, degree >= 3).
#        Each tree contributes at most one instance per kind (a random vertex of that kind).
#   python3 gen.py fam   -> structured families (spiders 3/4 legs centre, caterpillars spine vertex, binary trees root)
import sys, random
def pruefer(n, rnd):
    if n == 2: return [(0, 1)]
    seq = [rnd.randrange(n) for _ in range(n - 2)]; deg = [1] * n
    for x in seq: deg[x] += 1
    E = []
    import heapq
    leaves = [i for i in range(n) if deg[i] == 1]; heapq.heapify(leaves)
    for x in seq:
        l = heapq.heappop(leaves); E.append((l, x)); deg[x] -= 1
        if deg[x] == 1: heapq.heappush(leaves, x)
    a = heapq.heappop(leaves); b = heapq.heappop(leaves); E.append((a, b)); return E
def kinds(n, E):
    adj = [[] for _ in range(n)]
    for u, v in E: adj[u].append(v); adj[v].append(u)
    K = {}
    for v in range(n):
        d = len(adj[v])
        if d == 1: k = 'leaf'
        elif any(len(adj[y]) == 1 for y in adj[v]): k = 'lnb'
        elif d == 2: k = 'bridge'
        else: k = 'deep3'
        K.setdefault(k, []).append(v)
    return K
def line(tag, r, E): return tag + ' ' + str(r) + ' ' + ' '.join('%d %d' % e for e in E)
def spider(legs):
    E = []; c = 0; nx = 1
    for L in legs:
        p = c
        for _ in range(L): E.append((p, nx)); p = nx; nx += 1
    return E
if __name__ != "__main__": pass
elif sys.argv[1] == "random":
    N, C, S = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]); rnd = random.Random(S)
    got = {'leaf': 0, 'lnb': 0, 'bridge': 0, 'deep3': 0}; t = 0
    while min(got.values()) < C and t < 5000:
        E = pruefer(N, rnd); K = kinds(N, E); t += 1
        for k in got:
            if got[k] < C and k in K: r = rnd.choice(K[k]); got[k] += 1; print(line('r%d_%d_%s' % (N, t, k), r, E))
elif sys.argv[1] == 'fam':
    rnd = random.Random(5)
    for n in (20, 30, 50, 75, 100):
        for J in (3, 4):
            for rep in range(4):   # random leg lengths summing to n-1
                while True:
                    cuts = sorted(rnd.sample(range(1, n - 1), J - 1)); legs = [b - a for a, b in zip([0] + cuts, cuts + [n - 1])]
                    if min(legs) >= 1: break
                print(line('sp%d_%d_%s' % (J, n, '-'.join(map(str, legs))), 0, spider(legs)))
        for rep in range(4):       # caterpillar: spine of length s, leaves distributed at random; r random spine vertex
            s = rnd.randint(max(2, n // 5), n // 2); E = [(i, i + 1) for i in range(s - 1)]; nx = s
            while nx < n: E.append((rnd.randrange(s), nx)); nx += 1
            print(line('cat_%d_s%d' % (n, s), rnd.randrange(s), E))
    for h in range(2, 7):          # complete binary tree with 2^(h+1)-1 vertices, root 0
        N = 2 ** (h + 1) - 1; E = [((i - 1) // 2, i) for i in range(1, N)]
        print(line('bin_h%d_%d' % (h, N), 0, E))
