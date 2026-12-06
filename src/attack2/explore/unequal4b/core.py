# core.py -- Theorem 22.8 core (A = 4, q = 2, odd J >= 5), written from README sec. 22, and the
# placement of Lemma 22.17 (deal lemma).  Own code.
# A core is a list of stems (path coords [u1, b2, u3, b4], leaf coords (bottom, same side), delta).
def pairing(J):
    """hub h in [k+1, 3k+1] -> list of even-leaf partners x (Family 1 of Thm 20.8 or table R of 22.8)."""
    k = (J - 1) // 2; f = {}
    if J % 4 == 1:
        s = k // 2
        for j in range(1, s + 1): f[k + j] = [k + 1 - j]                     # A
        f[k + s + 1] = [3 * k + 2 + s]                                         # B
        for j in range(1, s + 1): f[k + s + 1 + j] = [s + 1 - j]              # C
        f[2 * k + 2] = [3 * k + 2]                                             # D
        for j in range(1, s + 1): f[2 * k + 2 + j] = [4 * k + 3 - j]          # E
        for j in range(1, s): f[2 * k + s + 2 + j] = [3 * k + 2 + s - j]      # F
    else:
        s = (k - 1) // 2
        for h in range(k + 1, k + s + 2): f[h] = [2 * k + 1 - h]               # A
        f[k + s + 2] = [3 * k + s + 3]                                         # B
        for h in range(k + s + 3, 2 * k + 1): f[h] = [2 * k + 2 - h]           # C
        f[2 * k + 1] = [1, 3 * k + 2]                                          # D
        for h in range(2 * k + 3, 2 * k + s + 3): f[h] = [6 * k + 5 - h]       # E
        for h in range(2 * k + s + 3, 3 * k + 2): f[h] = [6 * k + 4 - h]       # G
    return f

def core(J):
    assert J % 2 == 1 and J >= 5
    k = (J - 1) // 2; f = pairing(J); out = []
    for j in range(J):
        path = [J - 1 - j, 2 * j + 1, 2 * J - 1 - j, J + 1 + 2 * j]
        if J % 4 == 1: ts = [2 * j] if j <= k else [2 * j - J]
        else: ts = [2 * j + 1] if j < k else ([] if j == k else ([0, 2] if j == k + 1 else [2 * (j - k)]))
        leaves = [2 * J + 1 + 2 * t for t in ts] + [2 * x for x in f.get(k + 1 + j, [])]
        out.append((path, leaves, 3 * J - j))
    return out

def half_shift(J, j):
    """stem j has hub b4 = J+1+2j, shift b4 - 2J = 2h, h = j - k."""
    return j - (J - 1) // 2

def placement(J, rho_items):
    """rho_items: list of (stem j, sigma, pi) with sigma, pi bijections onto [1, D] and pi - sigma = 2h(j).
    Returns (m, edges, sizes).  Lemma 22.17 with beta = B = 4J, s = 2J; dealt leaf at bottom coord 4J + pi."""
    C = core(J); D = len(rho_items); m = 6 * J + D
    extra = {j: [] for j in range(J)}
    for j, sg, pi in rho_items:
        assert pi - sg == 2 * half_shift(J, j)
        extra[j].append(4 * J + pi)
    edges = []; sizes = []
    for j, (path, leaves, dl) in enumerate(C):
        prev = 0
        for k, c in enumerate(path, 1):
            v = m - c if k % 2 else c        # odd positions on top: label m - u
            edges.append((prev, v)); prev = v
        for c in leaves + extra[j]: edges.append((prev, c))
        sizes.append(len(leaves) + len(extra[j]))
    return m, edges, sizes
