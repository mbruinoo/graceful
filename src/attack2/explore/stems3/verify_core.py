# verify_core.py -- check the hypotheses of the Core Lemma (REPORT.md, Lemma 1) for core data, directly.
# Core data: dict(J, A, q, tau, beta, core=[(path_coords[1..A], [(same_side, coord), ..q], delta), ..]).
# Coordinates: w_k with k odd is on top (co-label u = m - label), k even at the bottom (label b);
# the centre is the bottom coordinate 0.  Leaves with same_side=True sit on the hub's side.
def verify(C):
    J, A, q, tau, beta = C["J"], C["A"], C["q"], C["tau"], C["beta"]
    core = C["core"]
    if len(core) != J or tau + beta != A + q: return "shape"
    hub_top = A % 2 == 1
    top, bot, small, co, deltas, slots = [], [], [], [], [], []
    for path, leaves, d in core:
        if len(path) != A or len(leaves) != q: return "shape"
        side = lambda k: (k % 2 == 1)           # True = top
        for k in range(1, A + 1): (top if side(k) else bot).append(path[k - 1])
        c = [0] + list(path)
        for k in range(1, A + 1): co.append(c[k - 1] + c[k])
        for k in range(2, A + 1):                 # same-side path coordinates increase along the stem
            if not c[k] > c[k - 2]: return "order(path)"
        h = path[-1]; par = c[A - 1]
        for same, x in leaves:
            is_top = hub_top if same else not hub_top
            (top if is_top else bot).append(x)
            if same: small.append(abs(h - x))
            else:
                co.append(h + x)
                if not x > par: return "order(leaf)"
        deltas.append(d); slots.append(h + d)
    if sorted(top) != list(range(tau * J)): return "top"
    if sorted(bot) != list(range(1, beta * J + 1)): return "bottom"
    if len(small) % J: return "small count"
    sig = len(small) // J; kap = A + q - sig
    if sorted(small) != list(range(1, sig * J + 1)): return "small"
    if sorted(co) != list(range(kap * J)): return "co"
    if sorted(deltas) != list(range(sig * J + 1, sig * J + J + 1)): return "delta"
    lo = tau * J if hub_top else beta * J + 1
    if sorted(slots) != list(range(lo, lo + J)): return "slot"
    return "ok"
