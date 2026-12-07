# gen.py dprime NMIN NMAX : every failing D' pair with one more leaf hung on its end (the pairs where the 0-end insertion is impossible)
# gen.py random N COUNT SEED : random trees on N vertices (random Pruefer code), one random leaf each
# gen.py all N : every tree on N vertices, every leaf orbit (networkx)
import sys, random
sys.path.insert(0, '../zero')
mode = sys.argv[1]
if mode == 'dprime':
    from dfam import tree; from dcheck import centre_ok
    for n in range(int(sys.argv[2]), int(sys.argv[3]) + 1):
        for L in range(0, n):
            s = n - 3 - L
            for b in range(1, s // 2 + 1):
                a = s - b
                if centre_ok(a, b): continue
                v, N, E = tree(a, b, L); E = E + [(v, N)]
                print(N, N + 1, ' '.join(f'{x} {y}' for x, y in E))
elif mode == 'random':
    import networkx as nx
    N, C = int(sys.argv[2]), int(sys.argv[3]); random.seed(int(sys.argv[4]))
    for _ in range(C):
        T = nx.from_prufer_sequence([random.randrange(N) for _ in range(N - 2)])
        v = random.choice([x for x in T if T.degree(x) == 1])
        print(v, N, ' '.join(f'{x} {y}' for x, y in T.edges()))
