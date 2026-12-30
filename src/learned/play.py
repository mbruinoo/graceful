"""The learned player against real trees. python3 play.py net.pt width layers [sizes...]
Prints for each size and kind of tree the share finished without taking a move back, and with up to BUDGET placements.
"model" ranks moves by the network; "blind" ranks them at random but never enters a position the dead test rejects."""
import os, sys, random, subprocess, json
import numpy as np, torch
from model import Data, Net, features, dead, runs_of

HERE = os.path.dirname(os.path.abspath(__file__))


def tree_from_edges(edges, n):
    adj = [[] for _ in range(n)]
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    return adj


def random_tree(n, rng):
    """uniform labelled tree, from its Pruefer code"""
    code = [rng.randrange(n) for _ in range(n - 2)]
    deg = [1] * n
    for v in code:
        deg[v] += 1
    edges = []
    for v in code:
        leaf = deg.index(1)
        edges.append((leaf, v))
        deg[leaf] -= 1
        deg[v] -= 1
    a, b = [v for v in range(n) if deg[v] == 1]
    return tree_from_edges(edges + [(a, b)], n)


def awkward(n, k, rng):
    lines = subprocess.run([sys.executable, os.path.join(HERE, "..", "rulebook", "awkward.py"), str(n)], capture_output=True, text=True).stdout.split("\n")
    lines = [l for l in lines if l]
    rng.shuffle(lines)
    return [tree_from_edges([tuple(map(int, e.split("-"))) for e in l.split("|")[1].split()], n) for l in lines[:k]]


class Tree:
    """a rooted branch is (node, parent); its note is computed once"""

    def __init__(self, adj):
        self.adj, self.cache = adj, {}

    def kids(self, b):
        v, up = b
        return [(w, v) for w in self.adj[v] if w != up]

    def info(self, b):
        """size, stem length, name, end of the stem"""
        if b not in self.cache:
            ks = self.kids(b)
            size = 1 + sum(self.info(c)[0] for c in ks)
            end, stem = b, 0
            while len(self.kids(end)) == 1:
                end, stem = self.kids(end)[0], stem + 1
            ek = self.kids(end)
            if not ek:
                name = 1
            elif all(not self.kids(c) for c in ek):
                name = 2
            else:
                name = 3 if self.caterpillar(b) else 0
            self.cache[b] = (size, stem, name, end)
        return self.cache[b]

    def caterpillar(self, b):
        big = [c for c in self.kids(b) if self.kids(c)]
        return not big or (len(big) == 1 and self.caterpillar(big[0]))

    def state(self, n, l, used, waiting, sel=-1):
        """waiting: (x, shown, branch or list of branches)"""
        items = []
        for i, (x, shown, what) in enumerate(waiting):
            kids = what if shown else self.kids(self.info(what)[3])
            me = (sum(self.info(c)[0] for c in what), 0, 0) if shown else self.info(what)[:3]
            rows = []
            for c in kids:
                s, t, k, end = self.info(c)
                sub = [self.info(g)[0] for g in self.kids(end)] if shown else []
                rows.append((s, t, k, len(sub), sum(sub), sum(1 for z in sub if z == 1), max(sub, default=0)))
            items.append((x, int(shown), int(i == sel), me, rows))
        return (n, l, used, items)


class Player:
    def __init__(self, net, rng):
        self.net, self.rng = net, rng

    def scores(self, states):
        if self.net is None:
            return [self.rng.random() - (100 if dead(s[0], s[1], s[2], s[3]) else 0) for s in states]
        d = Data([(s, 0) for s in states])
        with torch.no_grad():
            x, _ = d.batch(np.arange(len(d)))
            return self.net(*x).tolist()

    def play(self, tree, n, budget):
        """True if finished; budget = placements allowed. budget None: never take a move back"""
        roots = [(v, -1) for v in range(n)]
        first = self.scores([tree.state(n, n - 1, 1, [(0, False, r)]) for r in roots])
        order = sorted(range(n), key=lambda i: -first[i])
        left = [budget if budget else 10 ** 9]
        for i in order[: 1 if budget is None else n]:
            if self.search(tree, n, n - 1, 1, [(0, False, roots[i])], left, budget is None):
                return True
            if left[0] <= 0:
                break
        return False

    def moves(self, tree, n, l, used, waiting, i):
        x, shown, what = waiting[i]
        kids = what if shown else tree.kids(what)
        rest = waiting[:i] + waiting[i + 1:]
        out, seen = [], set()
        for j, c in enumerate(kids):
            for y in (x - l, x + l):
                if not 0 <= y < n or used >> y & 1:
                    continue
                now = used | 1 << y
                if len(runs_of(n, now)) > 3 or (tree.info(c)[:3], tree.info(c)[0], y) in seen:
                    continue
                seen.add((tree.info(c)[:3], tree.info(c)[0], y))
                more = kids[:j] + kids[j + 1:]
                new = list(rest)
                if more:
                    new.append((x, True, more))
                if tree.info(c)[0] > 1:
                    new.append((y, False, c))
                out.append((now, new))
        return out

    def search(self, tree, n, l, used, waiting, left, greedy):
        if not waiting:
            return True
        pick = self.scores([tree.state(n, l, used, waiting, i) for i in range(len(waiting))]) if len(waiting) > 1 else [0]
        for i in sorted(range(len(waiting)), key=lambda i: -pick[i]):
            moves = self.moves(tree, n, l, used, waiting, i)
            if moves:
                done = [m for m in moves if not m[1]]
                if done:
                    return True
                val = self.scores([tree.state(n, l - 1, u, w) for u, w in moves])
                for k in sorted(range(len(moves)), key=lambda k: -val[k]):
                    left[0] -= 1
                    if left[0] < 0:
                        return False
                    if self.search(tree, n, l - 1, moves[k][0], moves[k][1], left, greedy):
                        return True
                    if greedy:
                        return False
            if greedy:
                return False
        return False


if __name__ == "__main__":
    torch.set_num_threads(1)
    path, w, layers = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    sizes = [int(a) for a in sys.argv[4:]] or [14, 18, 25, 30, 40, 60]
    net = Net(w, layers)
    net.load_state_dict(torch.load(path))
    net.eval()
    trees_per = int(os.environ.get("TREES", 50))
    budget = int(os.environ.get("BUDGET", 300))
    for n in sizes:
        rng = random.Random(n)
        groups = [("random", [random_tree(n, rng) for _ in range(trees_per)]), ("awkward", awkward(n, trees_per, rng))]
        for kind, adjs in groups:
            row = dict(n=n, kind=kind, trees=len(adjs))
            for who, nt in (("model", net), ("blind", None)):
                p = Player(nt, random.Random(1))
                trees = [Tree(a) for a in adjs]
                row[who] = sum(p.play(t, n, None) for t in trees)
                if budget:
                    row[who + "_takeback"] = sum(p.play(t, n, budget) for t in trees)
            print(json.dumps(row), flush=True)
