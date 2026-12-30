"""Play without take-backs (and with 100 placements) by the move with the largest G.
python3 play_count.py player trees_per sizes...      player = a name in PLAYERS"""
import sys, json, math, random, time
from common import *
from feats import facts, crude, NAMES

FORM = json.load(open(os.path.join(HERE, "formulas.json"))) if os.path.exists(os.path.join(HERE, "formulas.json")) else {}


def formula(name):
    cols, w = FORM[name]["cols"], FORM[name]["w"]
    def G(t, n, pos, was):
        f = facts(t, n, pos)[0]
        return sum(a * f[c] for c, a in zip(cols, w))
    return G


def keyed(*names):
    """compare facts one after another: names with a sign, e.g. "+orders", "-blocks" """
    idx = [(NAMES.index(s[1:]), 1 if s[0] == "+" else -1) for s in names]
    def G(t, n, pos, was):
        f = facts(t, n, pos)[0]
        return tuple(round(sg * f[i], 9) for i, sg in idx)
    return G


def big(extra):
    """the biggest branch first (most orders left), then the extra rule on the number placed"""
    def G(t, n, pos, was):
        k = n - bin(pos[0]).count("1")
        H = facts(t, n, pos)[0][0]
        return (round(H, 9),) + extra(t, n, pos, was, pos[0] ^ was[0])
    return G


def fewest_blocks(t, n, pos):
    free = ~pos[0] & ((1 << n) - 1)
    return bin(free & ~(free << 1)).count("1")


def outer(t, n, pos, was, bit):
    """fewest blocks, then the new number as near to 0 or n-1 as can be"""
    y = bit.bit_length() - 1
    return (-fewest_blocks(t, n, pos), max(y, n - 1 - y))


PLAYERS = {
    "blind": lambda t, n, pos, was: 0.0,                                          # random, never dead
    "crude": lambda t, n, pos, was: crude(t, n, pos, "pairs"),                    # the helm's crude count
    "crude_orders": lambda t, n, pos, was: crude(t, n, pos, "orders"),
    "big": keyed("+orders"),                                                      # ties at random
    "big_noblock": keyed("+orders", "-blocks"),
    "big_noblock_pairs": keyed("+orders", "-blocks", "+sum log e"),
    "big_outer": big(outer),
    "big_pairs": keyed("+orders", "+sum log e"),
}
class Model:
    def __init__(self, path):
        self.path, self.net = path, None

    def many(self, t, n, ms):
        import torch, net as N
        if self.net is None:
            torch.set_num_threads(1)
            self.net = N.Net(160)
            self.net.load_state_dict(torch.load(os.path.join(HERE, self.path)))
            self.net.eval()
        live = [p for p in ms if p[1]]
        with torch.no_grad():
            z = iter(self.net(*N.pack([N.featurise(t, n, p) for p in live])).tolist()) if live else iter([])
        return [next(z) if p[1] else 1e9 for p in ms]


PLAYERS["model"] = Model("model.pt")
if os.path.exists(os.path.join(HERE, "model_repair.pt")):
    PLAYERS["model_repair"] = Model("model_repair.pt")
class Ahead(Model):
    """G of a move = log of the sum of exp(G) over the moves after it (F is the sum of F over the moves)"""

    def many(self, t, n, ms):
        out = []
        for p in ms:
            if not p[1]:
                out.append(1e9)
                continue
            kids = [(q, m) for q, m in moves(t, n, p) if not is_dead(n, q)]
            z = Model.many(self, t, n, [q for q, _ in kids])
            z = [v + math.log(m) for v, (_, m) in zip(z, kids)]
            top = max(z, default=-1e9)
            out.append(top + math.log(sum(math.exp(v - top) for v in z) or 1))
        return out


if os.path.exists(os.path.join(HERE, "model_log.pt")):
    PLAYERS["model_log"] = Model("model_log.pt")
    PLAYERS["model_log_ahead"] = Ahead("model_log.pt")
for k_ in FORM:
    PLAYERS[k_] = formula(k_)


def play(G, t, n, budget, rng):
    """(finished, list of positions, list of G) ; budget None = never take a move back"""
    left = [budget or 10 ** 9]
    trail = []

    def key(pos, was):
        g = G(t, n, pos, was)
        return (g, rng.random())

    def keys(ms, was):
        if hasattr(G, "many"):  # the model scores all moves in one go
            return [(g, rng.random()) for g in G.many(t, n, ms)]
        return [key(p, was) for p in ms]

    def search(pos, was):
        if not pos[1]:
            return True
        ms = [p for p, _ in moves(t, n, pos) if not is_dead(n, p)]
        if not ms:
            return False
        done = [p for p in ms if not p[1]]
        if done:
            trail.append((done[0], None))
            return True
        scored = sorted(zip(keys(ms, pos), ms), key=lambda z: z[0], reverse=True)
        for g, p in scored:
            left[0] -= 1
            if left[0] < 0:
                return False
            trail.append((p, g[0]))
            if search(p, pos):
                return True
            if budget is None:
                return False  # keep the trail: where it died
            trail.pop()
        return False

    ks = dict(zip(range(n), keys([start(t, v) for v in range(n)], (0, ()))))
    roots = sorted(range(n), key=ks.get, reverse=True)
    for v in roots[: 1 if budget is None else n]:
        trail[:] = [(start(t, v), None)]
        if search(start(t, v), (0, ())):
            return True, trail, v
        if left[0] <= 0:
            break
    return False, trail, v


if __name__ == "__main__":
    name, per = sys.argv[1], int(sys.argv[2])
    for n in map(int, sys.argv[3:]):
        for kind, trees in test_trees(n, per):
            rng, t0 = random.Random(1), time.time()
            G = PLAYERS[name]
            res = [play(G, t, n, None, rng) for t in trees]
            row = dict(player=name, n=n, kind=kind, trees=len(trees), finished=sum(r[0] for r in res),
                       length_placed=round(sum((len(r[1]) - 1) / (n - 1) for r in res) / len(trees), 2))
            if os.environ.get("BACK"):
                row["takeback"] = sum(play(G, t, n, 100, rng)[0] for t in trees)
            row["s"] = int(time.time() - t0)
            print(json.dumps(row), flush=True)
