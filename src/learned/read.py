"""what trees a setter grows, and how often the player fails on them. python3 read.py player.pt width layers setter.pt n..."""
import sys, random
from collections import Counter
import numpy as np, torch
from model import Net
from play import Player, Tree, random_tree
from setter import grow, policy
torch.set_num_threads(1)
path, w, layers, sp = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
p = Net(w, layers); p.load_state_dict(torch.load(path)); p.eval()
s = policy(); s.load_state_dict(torch.load(sp))
player = Player(p, random.Random(0))
def shape(a):
    n = len(a)
    def far(v):
        d = {v: 0}; q = [v]
        for x in q:
            for y in a[x]:
                if y not in d:
                    d[y] = d[x] + 1; q.append(y)
        u = max(d, key=d.get); return u, d[u]
    deg = sorted((len(x) for x in a), reverse=True)
    return dict(leaves=deg.count(1) / n, top=deg[0], deg2=deg.count(2) / n, branching=sum(d >= 3 for d in deg), diameter=far(far(0)[0])[1])
torch.manual_seed(1)
rng = random.Random(2)
for n in map(int, sys.argv[5:]):
    for who, trees in (("setter", [grow(s, n, False)[0] for _ in range(100)]), ("random", [random_tree(n, rng) for _ in range(100)])):
        sh = [shape(a) for a in trees]
        fail = sum(not player.play(Tree(a), n, None) for a in trees)
        print(n, who, "player fails %d/100" % fail, " ".join("%s %.2f" % (k, np.mean([x[k] for x in sh])) for k in sh[0]), flush=True)
    a = grow(s, n, False)[0]
    print("  one of them:", [len(x) for x in a], [(i, j) for i in range(n) for j in a[i] if i < j])
