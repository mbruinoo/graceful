"""Multi-pump: insert r_i new leaves of hub i right after label p_i (all at once)."""
def pump(st, cuts, r):
    """st: list of (mid, hub, leaves); cuts: {i: p_i}; r: {i: r_i}. Returns new stems."""
    order = sorted(cuts, key=lambda i: cuts[i])
    def R(v):  # total inserted below old label v
        return sum(r.get(i, 0) for i in cuts if cuts[i] < v)
    new = []
    for i, (x, h, L) in enumerate(st):
        new.append([x + R(x), h + R(h), [l + R(l) for l in L]])
    for i in cuts:
        base = cuts[i] + R(cuts[i] + 1) - r.get(i, 0) if False else cuts[i] + sum(r.get(j, 0) for j in cuts if cuts[j] < cuts[i])
        new[i][2] += list(range(base + 1, base + r.get(i, 0) + 1))
    return [(a, b, sorted(c)) for a, b, c in new]
