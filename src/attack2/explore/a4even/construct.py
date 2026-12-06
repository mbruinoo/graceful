# construct.py -- core for A = 4, q = 2, even J = 2k (both core leaves at the bottom with the hub).
# Explicit: path coordinates, offsets, cross leaves, three special hubs.  The remaining "residual" leaves are a
# halved pairing P(k) (resP.py) found by CP-SAT for each k.
# Stem c = 0..J-1:  u1 = c, u3 = J + c, b2 = J + r(c) - c, b4 = 2J + w(c) - c, delta = 2J + 1 + c.
import resP

def r_of(J):
    return [J - 1, 0] + [J - c for c in range(2, J)]

def w_of(J):
    k = J // 2; p = k - 2
    w = [J - 1 - c for c in range(J)]
    w[p], w[p + 1], w[p + 2] = J - 1 - (p + 1), J - 1 - (p + 2), J - 1 - p
    return w

def leaves_by_hub(J, P):
    k = J // 2; L = {}
    add = lambda h, f: L.setdefault(h, []).append(f)
    for h in range(J + 1, 2 * J - 2, 2): add(h, 2 * h + 2)           # cross, lower odd hubs, length h+2
    for h in range(2 * J + 5, 3 * J, 2): add(h, 2 * h - 2 * J)       # cross, upper odd hubs, length h-2J
    if k % 2 == 0:
        add(2 * J, 2 * J + 3); add(2 * J, 2 * J + 6)
        add(2 * J + 2, 3 * J + 3); add(2 * J + 2, 4 * J)
        add(2 * J - 3, 2 * J - 2)
    else:
        add(2 * J, 2 * J - 2); add(2 * J, 2 * J + 3)
        add(2 * J + 2, 3 * J + 3); add(2 * J + 2, 4 * J)
        add(2 * J + 7, 2 * J + 6)
    for t, tp in P: add(2 * t - 1, 2 * tp - 1)                        # residual, odd class, halved t -> cell 2t-1
    return L

def core(J, P=None):
    assert J % 2 == 0 and J >= 8
    if P is None:
        P = resP.solve(J // 2)
        if P is None: return None
    r, w = r_of(J), w_of(J); L = leaves_by_hub(J, P)
    out = []
    for c in range(J):
        b2 = J + r[c] - c; b4 = 2 * J + w[c] - c
        out.append((c, b2, J + c, b4, sorted(L[b4]), 2 * J + 1 + c))
    return out
