"""Referee O: the q = 2, A = 4 core of a4family/REPORT.md section 1,
written from the report text and README Theorem 20.8 (Family 1) only.

A core is a list of stems; each stem is a dict
  path  = [c1, c2, c3, c4]   (c1, c3 top; c2, c4 bottom; c0 = 0 is the centre)
  leaves = [(coord, 'same' | 'opp'), ...]
  delta = offset
"""


def family1(J):
    """Theorem 20.8 Family 1 as a dict hub -> leaf on [1, 2J], J = 4s+1."""
    assert J % 4 == 1 and J >= 5
    s = (J - 1) // 4
    k = 2 * s
    f = {}
    for j in range(1, s + 1):            # A: hubs [k+1, k+s], leaves [s+1, 2s]
        f[k + j] = k + 1 - j
    f[k + s + 1] = 3 * k + 2 + s         # B
    for j in range(1, s + 1):            # C: hubs [k+s+2, 2k+1], leaves [1, s]
        f[k + s + 1 + j] = s + 1 - j
    f[2 * k + 2] = 3 * k + 2             # D
    for j in range(1, s + 1):            # E: hubs [2k+3, 2k+2+s], leaves [4k+3-s, 4k+2]
        f[2 * k + 2 + j] = 4 * k + 3 - j
    for j in range(1, s):                # F: hubs [2k+s+3, 3k+1], leaves [3k+3, 3k+1+s]
        f[2 * k + 2 + s + j] = 3 * k + 2 + s - j
    return {h: [x] for h, x in f.items()}


def table_R(J):
    """The 'reverse-hooked' table R of the report, J = 3 mod 4: hub -> list of leaves."""
    assert J % 4 == 3
    k = (J - 1) // 2
    s = (k - 1) // 2
    R = {}

    def put(h, x):
        R.setdefault(h, []).append(x)

    for h in range(k + 1, k + s + 2):            # A
        put(h, 2 * k + 1 - h)
    put(k + s + 2, 3 * k + s + 3)                 # B
    for h in range(k + s + 3, 2 * k + 1):         # C
        put(h, 2 * k + 2 - h)
    put(2 * k + 1, 1)                             # D
    put(2 * k + 1, 3 * k + 2)
    for h in range(2 * k + 3, 2 * k + s + 3):     # E
        put(h, 6 * k + 5 - h)
    for h in range(2 * k + s + 3, 3 * k + 2):     # G
        put(h, 6 * k + 4 - h)
    return R


def odd_ts(J, j):
    """Values t of the odd leaves 2J+1+2t of stem j."""
    k = (J - 1) // 2
    if J % 4 == 1:
        return [2 * j] if j <= k else [2 * j - J]
    if j < k:
        return [2 * j + 1]
    if j == k:
        return []
    if j == k + 1:
        return [0, 2]
    return [2 * (j - k)]


def core(J):
    assert J % 2 == 1 and J >= 5
    k = (J - 1) // 2
    pair = family1(J) if J % 4 == 1 else table_R(J)
    stems = []
    for j in range(J):
        u1, b2, u3, b4 = J - 1 - j, 2 * j + 1, 2 * J - 1 - j, J + 1 + 2 * j
        leaves = [(2 * J + 1 + 2 * t, 'same') for t in odd_ts(J, j)]
        leaves += [(2 * x, 'same') for x in pair.get(k + 1 + j, [])]
        stems.append({'path': [u1, b2, u3, b4], 'leaves': leaves,
                      'delta': 3 * J - j})
    return stems
