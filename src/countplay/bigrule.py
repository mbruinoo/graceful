"""Does every tree stay winnable if only a largest hanging branch may be placed next?
python3 bigrule.py all n...   every tree of n nodes      python3 bigrule.py random n count"""
import sys, random, subprocess, os, time
from common import *


def winnable(n, trees, big=True):
    lines = []
    for t in trees:
        lines += [text(t, start(t, v)) for v in range(n)]
    out = subprocess.run([os.path.join(HERE, "bigrule")], input=f"{n}\n" + "\n".join(lines) + "\n", capture_output=True, text=True, check=True,
                         env=dict(os.environ, BIG="1") if big else os.environ).stdout.split()
    return [any(float(x) > 0 for x in out[i * n:(i + 1) * n]) for i in range(len(trees))]


if __name__ == "__main__":
    if sys.argv[1] == "all":
        import networkx as nx
        for n in map(int, sys.argv[2:]):
            t0 = time.time()
            adj = [[sorted(g[v]) for v in range(n)] for g in nx.nonisomorphic_trees(n)]
            win = []
            for a in range(0, len(adj), 500):
                win += winnable(n, [Tree(x) for x in adj[a:a + 500]])
            lost = [a for a, w in zip(adj, win) if not w]
            print(n, "trees", len(adj), "lost under the rule", len(lost), int(time.time() - t0), "s", "first:", [(u, v) for u in range(n) for v in lost[0][u] if u < v] if lost else None, flush=True)
    else:
        n, count = int(sys.argv[2]), int(sys.argv[3])
        rng = random.Random(n)
        won = done = 0
        for _ in range(count):
            won += winnable(n, [Tree(random_tree(n, rng))])[0]
            done += 1
            print(n, won, "of", done, flush=True)
