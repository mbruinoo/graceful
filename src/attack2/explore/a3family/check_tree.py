# check_tree.py -- independent checks, sharing no code with the searches.
#  (1) hyp(core): the hypotheses T, B, S, K, P, O of README Lemma 22.1 for A = 3.
#  (2) realise(core, M): the labelling of S(J,3,M) that Lemma 22.1 prescribes.
#  (3) tree_ok(J, M, centre, stems): the tree definition directly -- shape S(J,3,M), labels 0..m once,
#      edge lengths 1..m once, centre labelled 0, lengths strictly decreasing along every path away from 0.
# core = list over stems of ((c1, c2, c3), [(same_side, coord), ...], delta); c1, c3 on top, c2 at the bottom.


def hyp(core):
    J = len(core)
    q = len(core[0][1])
    top, bot, small, co, dl, slots = [], [], [], [], [], []
    for (c1, c2, c3), lv, d in core:
        if len(lv) != q:
            return "q"
        top += [c1, c3]
        bot.append(c2)
        co += [c1, c1 + c2, c2 + c3]
        if not c3 > c1:
            return "O path"
        for same, x in lv:
            if same:
                top.append(x)
                small.append(abs(c3 - x))
            else:
                bot.append(x)
                co.append(c3 + x)
                if not x > c2:
                    return "O leaf"
        dl.append(d)
        slots.append(c3 + d)
    T, B, s = len(top), len(bot), len(small)
    K = J * (3 + q) - s
    if sorted(top) != list(range(T)):
        return "T"
    if sorted(bot) != list(range(1, B + 1)):
        return "B"
    if sorted(small) != list(range(1, s + 1)):
        return "S"
    if sorted(co) != list(range(K)):
        return "K"
    if sorted(dl) != list(range(s + 1, s + J + 1)):
        return "P delta"
    if sorted(slots) != list(range(T, T + J)):
        return "P slot"
    return "ok"


def realise(core, M):
    J = len(core)
    q = len(core[0][1])
    m = J * (3 + M)
    lab_top = lambda u: m - u
    stems = []
    for (c1, c2, c3), lv, d in core:
        leaves = [lab_top(x) if same else x for same, x in lv]
        leaves += [lab_top(c3 + d + J * t) for t in range(M - q)]
        stems.append(([lab_top(c1), c2, lab_top(c3)], leaves))
    return m, 0, stems


def tree_ok(J, M, centre, stems):
    m = J * (3 + M)
    if len(stems) != J or centre != 0:
        return "shape/centre"
    labels = [centre]
    edges = []          # (parent label, child label), parent nearer the centre
    for path, leaves in stems:
        if len(path) != 3 or len(leaves) != M:
            return "shape"
        labels += path + leaves
        prev = centre
        for v in path:
            edges.append((prev, v)); prev = v
        for x in leaves:
            edges.append((path[2], x))
    if sorted(labels) != list(range(m + 1)):
        return "labels"
    if sorted(abs(a - b) for a, b in edges) != list(range(1, m + 1)):
        return "lengths"
    # strict decrease away from 0: each edge shorter than the edge above it
    for path, leaves in stems:
        L = [abs(centre - path[0]), abs(path[0] - path[1]), abs(path[1] - path[2])]
        if not (L[0] > L[1] > L[2]):
            return "decrease path"
        if any(abs(path[2] - x) >= L[2] for x in leaves):
            return "decrease leaf"
    return "ok"


def full_check(core, Ms):
    h = hyp(core)
    if h != "ok":
        return "hyp:" + h
    J = len(core)
    for M in Ms:
        m, c, st = realise(core, M)
        r = tree_ok(J, M, c, st)
        if r != "ok":
            return f"tree M={M}: {r}"
    return "ok"


if __name__ == "__main__":
    import json, sys
    # self-test on the stored certificates of the repository (read only)
    for path in sys.argv[1:]:
        last = {}
        for line in open(path):
            C = json.loads(line)
            last[(C["J"], len(C["core"][0][1]))] = C
        for (J, q), C in sorted(last.items()):
            core = [(tuple(c), [tuple(x) for x in lv], d) for c, lv, d in C["core"]]
            print(path.split("/")[-1], J, q, full_check(core, range(q, 21)))
