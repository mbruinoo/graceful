# Random tree samplers (deterministic for a given seed).  Output lines "<tag> a-b a-b ..." (vertices 0..n-1).
#   python3 gen_large.py leafy  N COUNT SEED   leafy tree: k = number of inner vertices uniform in 2..N//2,
#        skeleton = uniform random labelled tree on k vertices (Pruefer code), leaf counts = uniform random
#        composition of N-k into k positive parts.  Tag records k and the leaf counts' minimum.
#   python3 gen_large.py prufer N COUNT SEED   uniform random labelled tree on N vertices (Pruefer code).
#   python3 gen_large.py thin   N COUNT SEED   few leaves: l uniform in {3,4,5,6}; a bare path, then l-2
#        further bare paths each hung at a uniformly random existing vertex; path lengths = uniform random
#        composition of N into l-1 positive parts.  (Leaf count is l unless a path is hung at a leaf.)
#   python3 gen_large.py starsk BETA S1,S2,... star skeleton S_beta;s1,...,sk (centre, beta own leaves, arms).
import sys, random

def prufer_tree(k, R):
    if k == 1: return []
    if k == 2: return [(0, 1)]
    P = [R.randrange(k) for _ in range(k - 2)]
    deg = [1] * k
    for x in P: deg[x] += 1
    E = []
    import heapq
    leaves = [v for v in range(k) if deg[v] == 1]; heapq.heapify(leaves)
    for x in P:
        v = heapq.heappop(leaves); E.append((v, x)); deg[x] -= 1
        if deg[x] == 1: heapq.heappush(leaves, x)
    a, b = heapq.heappop(leaves), heapq.heappop(leaves); E.append((a, b))
    return E

def composition(total, parts, R):
    cuts = sorted(R.sample(range(1, total), parts - 1))
    b = [0] + cuts + [total]
    return [b[i + 1] - b[i] for i in range(parts)]

def leafy(N, R):
    k = R.randint(2, N // 2)
    E = prufer_tree(k, R); w = composition(N - k, k, R); nxt = k
    for v in range(k):
        for _ in range(w[v]): E.append((v, nxt)); nxt += 1
    return E, f'k{k}min{min(w)}'

def thin(N, R):
    l = R.randint(3, 6)
    lens = composition(N, l - 1, R)
    E = []; cnt = lens[0]
    for i in range(1, lens[0]): E.append((i - 1, i))
    for L in lens[1:]:
        at = R.randrange(cnt); prev = at
        for _ in range(L): E.append((prev, cnt)); prev = cnt; cnt += 1
    deg = [0] * N
    for a, b in E: deg[a] += 1; deg[b] += 1
    return E, f'l{sum(1 for d in deg if d == 1)}'

if __name__ == '__main__':
    fam = sys.argv[1]
    if fam == 'starsk':
        beta = int(sys.argv[2]); arms = list(map(int, sys.argv[3].split(',')))
        E = []; nxt = 1
        for _ in range(beta): E.append((0, nxt)); nxt += 1
        for s in arms:
            u = nxt; E.append((0, u)); nxt += 1
            for _ in range(s): E.append((u, nxt)); nxt += 1
        print(f'S{beta};' + ','.join(map(str, arms)), ' '.join(f'{a}-{b}' for a, b in E)); sys.exit()
    N, C, S = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    R = random.Random(S * 1000003 + N)
    for i in range(C):
        if fam == 'leafy': E, info = leafy(N, R)
        elif fam == 'prufer': E, info = prufer_tree(N, R), ''
        elif fam == 'thin': E, info = thin(N, R)
        # random relabelling so the input order carries no hint
        perm = list(range(N)); R.shuffle(perm)
        E = [(perm[a], perm[b]) for a, b in E]; R.shuffle(E)
        print(f'{fam}{N}_{i}{"_" + info if info else ""}', ' '.join(f'{a}-{b}' for a, b in E))
