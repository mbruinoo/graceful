# core.py -- core data for S(J,A,M) (README Lemma 22.1), hypothesis checker, lift, direct tree checker.
# A core is a list of J stems (path, leaves, delta): path = [c_1..c_A] coordinates,
# leaves = [(same_side: bool, coord)] (q of them), delta = offset.
# Coordinates: w_k on top if k odd (label m - u), bottom if k even (label b); centre = bottom 0.


def hyp(J, A, q, core):
    """Return 'ok' or the name of the first failing hypothesis (T,B,S,K,P,O)."""
    hub_top = A % 2 == 1
    top, bot, small, co, deltas, hubs = [], [], [], [], [], []
    if len(core) != J:
        return "shape"
    for path, leaves, d in core:
        if len(path) != A or len(leaves) != q:
            return "shape"
        c = [0] + list(path)
        for k in range(1, A + 1):
            (top if k % 2 else bot).append(c[k])
            co.append(c[k - 1] + c[k])
            if k >= 3 and not c[k] > c[k - 2]:
                return "O(path)"
        h = c[A]
        for same, x in leaves:
            on_top = hub_top if same else not hub_top
            (top if on_top else bot).append(x)
            if same:
                small.append(abs(h - x))
            else:
                co.append(h + x)
                if not x > c[A - 1]:
                    return "O(leaf)"
        deltas.append(d)
        hubs.append(h)
    T, B, s = len(top), len(bot), len(small)
    K = J * (A + q) - s
    if sorted(top) != list(range(T)):
        return "T"
    if sorted(bot) != list(range(1, B + 1)):
        return "B"
    if sorted(small) != list(range(1, s + 1)):
        return "S"
    if sorted(co) != list(range(K)):
        return "K"
    if sorted(deltas) != list(range(s + 1, s + J + 1)):
        return "P(delta)"
    lo = T if hub_top else B + 1
    if sorted(h + d for h, d in zip(hubs, deltas)) != list(range(lo, lo + J)):
        return "P(slot)"
    return "ok"


def lift(J, A, q, core, M):
    """Lemma 22.1: return list of stems, each (path_labels[w_1..w_A], leaf_labels), centre label 0."""
    T = sum(1 for path, leaves, d in core for k in range(1, A + 1) if k % 2) + \
        sum(1 for path, leaves, d in core for same, x in leaves if (same == (A % 2 == 1)))
    m = J * (A + M)
    R = M - q
    lab = lambda top, x: m - x if top else x
    hub_top = A % 2 == 1
    out = []
    for path, leaves, d in core:
        pl = [lab(k % 2 == 1, path[k - 1]) for k in range(1, A + 1)]
        ll = [lab(hub_top if same else not hub_top, x) for same, x in leaves]
        h = path[-1]
        ll += [lab(hub_top, h + d + J * t) for t in range(R)]
        out.append((pl, ll))
    return out


def check_tree(J, A, M, stems):
    """Independent check of the tree definition: S(J,A,M) with centre 0, graceful, lengths strictly
    decreasing along every path away from label 0."""
    m = J * (A + M)
    if len(stems) != J:
        return "stems"
    labels = [0]
    edges = []  # (parent_label, child_label, parent_edge_length)
    for pl, ll in stems:
        if len(pl) != A or len(ll) != M:
            return "shape"
        prev, plen = 0, None
        for x in pl:
            edges.append((prev, x, plen))
            plen = abs(prev - x)
            prev = x
            labels.append(x)
        for y in ll:
            edges.append((prev, y, plen))
            labels.append(y)
    if sorted(labels) != list(range(m + 1)):
        return "labels"
    lens = [abs(a - b) for a, b, _ in edges]
    if sorted(lens) != list(range(1, m + 1)):
        return "lengths"
    for (a, b, pl), L in zip(edges, lens):
        if pl is not None and not L < pl:
            return "decrease"
    return "ok"
