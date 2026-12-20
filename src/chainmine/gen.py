# usage: gen.py small NMAX ROOTS_PER  | gen.py rand COUNT NMIN NMAX ROOTS SEED  -> lines "tag root u v u v ..."
import sys, random, networkx as nx
def emit(tag, T, roots):
    T = nx.convert_node_labels_to_integers(T)
    es = " ".join("%d %d" % e for e in T.edges())
    for r in roots: print("%s_r%d %d %s" % (tag, r, r, es))
def pick(T, k, rng):
    vs = list(T.nodes()); 
    if len(vs) <= k: return vs
    deg = dict(T.degree()); c = nx.center(T)[0]
    cand = [max(vs, key=lambda v: deg[v]), min(vs, key=lambda v: deg[v]), c]
    while len(cand) < k: cand.append(rng.choice(vs))
    return list(dict.fromkeys(cand))[:k]
rng = random.Random(1)
if sys.argv[1] == "small":
    N = int(sys.argv[2]); K = int(sys.argv[3])
    for n in range(3, N + 1):
        for i, T in enumerate(nx.nonisomorphic_trees(n)):
            T = nx.convert_node_labels_to_integers(T)
            emit("t%d_%d" % (n, i), T, list(T.nodes()) if n <= 9 else pick(T, K, rng))
else:
    cnt, a, b, K, seed = map(int, sys.argv[2:7]); rng = random.Random(seed)
    for i in range(cnt):
        n = rng.randint(a, b); T = nx.random_labeled_tree(n, seed=rng.randint(0, 10**9)) if hasattr(nx, "random_labeled_tree") else nx.random_tree(n, seed=rng.randint(0, 10**9))
        emit("r%d_%d" % (n, i), T, pick(T, K, rng))
