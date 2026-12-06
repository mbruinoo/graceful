# gencore.py -- Lemma 22.17 (deal) for a stored core in the stems3 format
# {"J","A","q","core":[[path coords c_1..c_A], [[same_side, coord], ...], delta]}.  Own code, from README sec. 22.
import json
def geom(C):
    J, A = C["J"], C["A"]; hub_top = A % 2 == 1; top = bot = s = 0
    for path, leaves, dl in C["core"]:
        for k in range(1, A + 1):
            if k % 2: top += 1
            else: bot += 1
        for same, c in leaves:
            s += bool(same)
            on_top = hub_top if same else not hub_top
            top += on_top; bot += not on_top
    beta = top - 1 if hub_top else bot
    return top, bot, s, beta, hub_top

def shifts(C):
    T, B, s, beta, ht = geom(C)
    return [path[-1] - (beta - s) for path, lv, dl in C["core"]]

def placement(C, items):
    """items: (hub index i, sigma, pi), sigma/pi bijections onto [1, D], pi - sigma = shift_i."""
    J, A, q = C["J"], C["A"], C["q"]; T, B, s, beta, ht = geom(C); t = shifts(C)
    D = len(items); m = J * (A + q) + D
    lab = lambda on_top, c: m - c if on_top else c
    extra = {i: [] for i in range(J)}
    for i, sg, pi in items:
        assert pi - sg == t[i]; extra[i].append(beta + pi)
    edges = []; sizes = []
    for i, (path, leaves, dl) in enumerate(C["core"]):
        prev = 0
        for k, c in enumerate(path, 1):
            v = lab(k % 2 == 1, c); edges.append((prev, v)); prev = v
        for same, c in leaves: edges.append((prev, lab(ht if same else not ht, c)))
        for c in extra[i]: edges.append((prev, lab(ht, c)))
        sizes.append(len(leaves) + len(extra[i]))
    return m, edges, sizes

def load(path):
    return [json.loads(l) for l in open(path)]
