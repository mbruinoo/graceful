"""gentrees.py small A B | hard | rand COUNT NMIN NMAX SEED  -> lines "tag n u v u v ..." """
import sys, random, networkx as nx
def out(tag, E):
    n = len(E) + 1; print(tag, n, " ".join("%d %d" % e for e in E))
m = sys.argv[1]
if m == "small":
    for n in range(int(sys.argv[2]), int(sys.argv[3]) + 1):
        for i, T in enumerate(nx.nonisomorphic_trees(n)): out("t%d_%d" % (n, i), list(T.edges()))
elif m == "hard":  # two stars a,b leaves, centres A,B joined via w, path of L edges on w
    for a in range(1, 5):
        for b in range(a, 5):
            for L in range(0, 11):
                E = []; nid = [3]
                def new(): nid[0] += 1; return nid[0] - 1
                A, B, w = 0, 1, 2
                E += [(A, w), (B, w)]
                for _ in range(a): E.append((A, new()))
                for _ in range(b): E.append((B, new()))
                p = w
                for _ in range(L): q = new(); E.append((p, q)); p = q
                out("h%d_%d_%d" % (a, b, L), E)
else:
    cnt, a, b, seed = map(int, sys.argv[2:6]); rng = random.Random(seed)
    for i in range(cnt):
        n = rng.randint(a, b); T = nx.random_labeled_tree(n, seed=rng.randint(0, 10**9)) if hasattr(nx, "random_labeled_tree") else nx.random_tree(n, seed=rng.randint(0, 10**9))
        out("r%d_%d" % (n, i), list(T.edges()))
