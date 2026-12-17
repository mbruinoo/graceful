# Family generators for the smallest-L+D-failure hunt. Output lines "tag u v u v ..." (input format of ldsearch).
# usage: python3 fam.py FAMILY NMIN NMAX [SAMPLES_PER_N] [SEED]
# Families
#   sp4, sp5, sp6     all spiders with exactly 4 / 5 / 6 legs (legs >= 1), tag S_a_b_c_d...
#   subst             subdivided stars S(k,...,k), r >= 3 legs
#   H                 H-trees H(a,b;p;c,d): centres x,y joined by a path with p edges, legs a,b at x and c,d at y (all)
#   dsp               double spiders: centres joined by a path of p edges, 2..4 legs at each centre (random sample)
#   lob1              lobsters: spine path, each spine vertex carries c_i >= 0 pendant 2-paths (one leaf per inner vertex);
#                     all spine vertices carry exactly one ("comb of cherries"-free P2 comb) plus random samples
#   bare22            long bare path x0..xp, x_p carries two legs of length 2, x_0 carries a random small tree (sample);
#                     also the exact family H(2,2;p;c,d) is in H
#   catleg            caterpillar (random leaves on a spine) plus one long leg at a random spine vertex (sample)
#   thin              random trees with few branch vertices: random tree on B branch points, edges subdivided at random
import sys, random

def spider(legs):
    E = []; nxt = 1
    for L in legs:
        prev = 0
        for _ in range(L): E.append((prev, nxt)); prev = nxt; nxt += 1
    return E

def parts(total, k, lo=1):
    if k == 1:
        if total >= lo: yield (total,)
        return
    for x in range(lo, total // k + 1):
        for r in parts(total - x, k - 1, x): yield (x,) + r

class B:
    def __init__(s): s.E = []; s.n = 0
    def v(s): s.n += 1; return s.n - 1
    def path(s, a, L):  # hang a path with L new vertices at a, return its end
        for _ in range(L): b = s.v(); s.E.append((a, b)); a = b
        return a

def out(tag, E): print(tag, ' '.join(f"{u} {v}" for u, v in E))

def H(a, b, p, c, d):
    t = B(); x = t.v(); y = t.path(x, p); t.path(x, a); t.path(x, b); t.path(y, c); t.path(y, d); return t.E

fam = sys.argv[1]; N0 = int(sys.argv[2]); N1 = int(sys.argv[3])
K = int(sys.argv[4]) if len(sys.argv) > 4 else 50
rng = random.Random(int(sys.argv[5]) if len(sys.argv) > 5 else 1)

if fam in ('sp4', 'sp5', 'sp6'):
    k = int(fam[2])
    for n in range(N0, N1 + 1):
        for legs in parts(n - 1, k): out('S_' + '_'.join(map(str, legs)), spider(legs))
elif fam == 'subst':
    for r in range(3, N1):
        for kk in range(1, N1):
            n = 1 + r * kk
            if N0 <= n <= N1: out(f'SS_{r}x{kk}', spider([kk] * r))
elif fam == 'H':  # a<=b, c<=d, (a,b)<=(c,d), p>=1, legs >= 1
    for n in range(N0, N1 + 1):
        for p in range(1, n):
            rest = n - 1 - p  # a+b+c+d
            for a in range(1, rest):
                for b in range(a, rest):
                    for c in range(1, rest):
                        d = rest - a - b - c
                        if d < c: continue
                        if (a, b) > (c, d): continue
                        out(f'H_{a}_{b}_{p}_{c}_{d}', H(a, b, p, c, d))
elif fam == 'dsp':
    for n in range(N0, N1 + 1):
        seen = set()
        for _ in range(K):
            while True:
                kx, ky = rng.randint(2, 4), rng.randint(2, 4); p = rng.randint(1, n // 2)
                rest = n - 1 - p; m = kx + ky
                if rest < m: continue
                cuts = sorted(rng.sample(range(1, rest), m - 1)); L = [b - a for a, b in zip([0] + cuts, cuts + [rest])]
                key = (tuple(sorted(L[:kx])), p, tuple(sorted(L[kx:])))
                if key in seen: continue
                seen.add(key); break
            t = B(); x = t.v(); y = t.path(x, p)
            for l in L[:kx]: t.path(x, l)
            for l in L[kx:]: t.path(y, l)
            out(f'DS_{"-".join(map(str,key[0]))}_{p}_{"-".join(map(str,key[2]))}', t.E)
elif fam == 'lob1':
    for n in range(N0, N1 + 1):
        if (n - 0) % 3 == 0:  # spine of k with one P2 on each: n = 3k
            k = n // 3; t = B(); s = [t.v()]
            for _ in range(k - 1): s.append(t.path(s[-1], 1))
            for z in s: t.path(z, 2)
            out(f'LOBc_{k}', t.E)
        for j in range(K):
            while True:  # spine length k, random distribution of P2s, last vertex count fills
                k = rng.randint(2, max(2, n // 2)); r = n - k
                if r % 2 == 0 and r >= 2: break
            c = [0] * k
            for _ in range(r // 2): c[rng.randrange(k)] += 1
            t = B(); s = [t.v()]
            for _ in range(k - 1): s.append(t.path(s[-1], 1))
            for z, cz in zip(s, c):
                for _ in range(cz): t.path(z, 2)
            out(f'LOB_{n}_{j}', t.E)
elif fam == 'bare22':
    for n in range(N0, N1 + 1):
        for j in range(K):
            while True:
                m = rng.randint(1, 10); p = n - 4 - m  # small tree on m vertices incl. x0, then path with p edges
                if p >= 1: break
            t = B(); x0 = t.v(); vs = [x0]
            for _ in range(m - 1): u = rng.choice(vs); w = t.v(); t.E.append((u, w)); vs.append(w)
            xp = t.path(x0, p); t.path(xp, 2); t.path(xp, 2)
            out(f'B22_{n}_{j}_m{m}', t.E)
elif fam == 'catleg':
    for n in range(N0, N1 + 1):
        for j in range(K):
            while True:
                Lg = rng.randint(3, n - 4); k = rng.randint(2, n - Lg - 1); lv = n - Lg - k
                if lv >= 0: break
            t = B(); s = [t.v()]
            for _ in range(k - 1): s.append(t.path(s[-1], 1))
            for _ in range(lv): t.path(rng.choice(s), 1)
            t.path(rng.choice(s), Lg)
            out(f'CL_{n}_{j}_L{Lg}', t.E)
elif fam == 'thin':
    Bmax = K // 1000 if K >= 1000 else 5; K = K % 1000 if K >= 1000 else K
    for n in range(N0, N1 + 1):
        for j in range(K):
            nb = rng.randint(3, max(3, Bmax))  # vertices of the skeleton tree
            while True:
                # random skeleton by Pruefer code, then keep only if few leaves
                if nb == 2: sk = [(0, 1)]
                else:
                    pr = [rng.randrange(nb) for _ in range(nb - 2)]; deg = [1] * nb
                    for x in pr: deg[x] += 1
                    sk = []
                    for x in pr:
                        l = min(i for i in range(nb) if deg[i] == 1); sk.append((l, x)); deg[l] -= 1; deg[x] -= 1
                    u, v = [i for i in range(nb) if deg[i] == 1]; sk.append((u, v))
                if n - 1 >= len(sk): break
            extra = n - 1 - len(sk); w = [1] * len(sk)
            for _ in range(extra): w[rng.randrange(len(sk))] += 1
            t = B(); t.n = nb
            for (u, v), L in zip(sk, w):
                a = u
                for _ in range(L - 1): b = t.v(); t.E.append((a, b)); a = b
                t.E.append((a, v))
            out(f'TH_{n}_{j}_b{nb}', t.E)
elif fam == 'twolong':
    # a small rooted tree K (k <= K vertices, all rooted trees via networkx, root r) with two long legs b <= c hung at r,
    # b >= 6; n = k + b + c. Generalises S(a,b,c) (K = path with root at an end). Tag TL_k_i_r_b_c.
    import networkx as nx
    kmax = K if K <= 9 else 7; small = []
    for k in range(1, kmax + 1):
        for i, T in enumerate(nx.nonisomorphic_trees(k) if k > 1 else [nx.empty_graph(1)]):
            # one root per orbit is enough; cheap proxy: roots with distinct (degree, sorted distance profile)
            seen = set()
            for r in T.nodes():
                d = nx.single_source_shortest_path_length(T, r); key = (T.degree(r), tuple(sorted(d.values())),
                    tuple(sorted(T.degree(x) for x in T.nodes() if d[x] == 1)))
                if key in seen: continue
                seen.add(key); small.append((k, i, r, list(T.edges())))
    for n in range(N0, N1 + 1):
        for (k, i, r, E0) in small:
            for b in range(6, (n - k) // 2 + 1):
                c = n - k - b
                t = B(); t.n = k; t.E = list(E0); t.path(r, b); t.path(r, c)
                out(f'TL_{k}_{i}_{r}_{b}_{c}', t.E)
elif fam == 'tscale':
    # skeletons of the tourney counterexamples (branch vertices and leaves), each skeleton edge replaced by a path of
    # random length, n vertices in total; K samples per n per skeleton. Tag TS_j_n_s.
    trees = ["1-0 1-2 1-6 0-7 0-12 2-3 3-4 4-5 7-8 8-9 9-10 10-11 12-13", "1-0 1-2 0-6 0-11 2-3 2-5 3-4 6-7 6-10 7-8 8-9 11-12 11-13",
             "1-0 1-2 1-5 0-6 0-11 2-3 3-4 6-7 6-10 7-8 8-9 11-12", "1-0 1-2 1-3 1-4 0-5 0-8 5-6 5-7 8-9",
             "1-0 1-2 1-5 0-8 2-3 2-4 5-6 5-7 8-9 8-12 9-10 9-11", "1-0 1-2 0-6 0-11 2-3 3-4 4-5 6-7 7-8 8-9 9-10 11-12",
             "1-0 1-2 0-5 2-3 2-4 5-6 5-7", "1-0 1-2 0-7 2-3 2-6 3-4 4-5 7-8 8-9 9-10 10-11", "1-0 1-2 0-5 2-3 3-4 5-6 5-8 6-7 8-9",
             "1-0 1-2 1-6 0-8 2-3 3-4 3-5 6-7 8-9 9-10 10-11", "1-0 1-2 0-6 2-3 3-4 3-5 6-7 7-8 7-10 8-9 10-11"]
    for j, s in enumerate(trees):
        E = [tuple(map(int, e.split('-'))) for e in s.split()]; m = max(max(e) for e in E) + 1
        adj = {v: [] for v in range(m)}
        for u, v in E: adj[u].append(v); adj[v].append(u)
        keyv = [v for v in range(m) if len(adj[v]) != 2]; sk = []
        for a in keyv:
            for nb in adj[a]:
                prev, cur, L = a, nb, 1
                while len(adj[cur]) == 2: prev, cur = cur, [x for x in adj[cur] if x != prev][0]; L += 1
                if a < cur: sk.append((a, cur))
        nk = len(keyv); idx = {v: i for i, v in enumerate(keyv)}
        for n in range(max(N0, nk), N1 + 1):
            for s_ in range(K):
                w = [1] * len(sk)
                for _ in range(n - 1 - sum(w)): w[rng.randrange(len(sk))] += 1
                t = B(); t.n = nk
                for (u, v), L in zip(sk, w):
                    a = idx[u]
                    for _ in range(L - 1): b = t.v(); t.E.append((a, b)); a = b
                    t.E.append((a, idx[v]))
                out(f'TS_{j}_{n}_{s_}', t.E)
