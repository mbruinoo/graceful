# Independent check from the tree definition: build labels of S(J,3,M) from a core (Lemma 22.1 recipe),
# then test: labels 0..m once, edge lengths 1..m once, shape S(J,3,M) with centre at label 0,
# lengths strictly decreasing along every path away from label 0.
def labels(C, M):
    J = C["J"]; q = 2; m = J * (3 + M); stems = []
    for (u1, b2, uh), leaves, d in C["core"]:
        path = [m - u1, b2, m - uh]
        lv = [(m - c) if top else c for top, c in leaves]
        lv += [m - (uh + d + J * t) for t in range(M - q)]
        stems.append((path, lv))
    return m, stems
def check(C, M):
    J = C["J"]; m, stems = labels(C, M)
    if len(stems) != J: return False
    allv = [0]; lens = []
    for path, lv in stems:
        if len(lv) != M: return False
        allv += path + lv
        seq = [0] + path
        pl = [abs(seq[k + 1] - seq[k]) for k in range(3)]
        if not (pl[0] > pl[1] > pl[2]): return False
        ll = [abs(path[2] - x) for x in lv]
        if max(ll) >= pl[2]: return False
        lens += pl + ll
    return sorted(allv) == list(range(m + 1)) and sorted(lens) == list(range(1, m + 1))
