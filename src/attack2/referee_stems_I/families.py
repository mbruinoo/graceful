"""Referee I: the M = 1 hooked families of m1hook/REPORT.md, typed from its tables.

Each family returns a list of rows (hub, slot e, leaf f), one per table row/element.
A block "j = 1..n" with n < 1 contributes nothing.
"""


def rng(a, b):
    return range(a, b + 1)  # empty when b < a


def odd_family(J):
    """Section 2: J = 4s+3, k = 2s+1."""
    assert J % 4 == 3
    s = (J - 3) // 4
    k = 2 * s + 1
    slot = []
    slot.append((k, 2 * k + 1))
    slot.append((k + 1, 2 * k + 3))
    for h in rng(k + 3, k + s + 3):
        slot.append((h, 4 * k + 8 - h))
    for h in rng(k + s + 4, 2 * k + 2):
        slot.append((h, 4 * k + 6 - h))
    for h in rng(2 * k + 3, 2 * k + s + 1):
        slot.append((h, 6 * k + 5 - h))
    for h in rng(2 * k + s + 2, 2 * k + s + 3):
        slot.append((h, 5 * k + 6 - h))
    for h in rng(2 * k + s + 4, 3 * k + 1):
        slot.append((h, 6 * k + 7 - h))
    leaf = []  # (hub, leaf) rows; duplicates detected later
    leaf.append((k, k + 2))
    leaf.append((k + 1, 1))
    for j in rng(1, s - 1):
        leaf.append((k + 2 + j, k - j))
    leaf.append((k + s + 2, 3 * k + s + 2))
    for j in rng(1, s):
        leaf.append((k + s + 2 + j, k - s + 1 - j))
    leaf.append((2 * k + 2, 4 * k + 3))
    for j in rng(1, s):
        leaf.append((2 * k + 2 + j, 4 * k + 2 - j))
    for j in rng(1, s):
        leaf.append((2 * k + 2 + s + j, 4 * k + 1 - s - j))
    H = {k, k + 1} | set(rng(k + 3, 3 * k + 1))
    return H, slot, leaf


def even_family(J):
    """Section 3: J = 4r+2, k = 2r+1; sub-case by parity of r."""
    assert J % 4 == 2
    r = (J - 2) // 4
    k = 2 * r + 1
    slot = []
    slot.append((1, 2 * k))
    slot.append((k, 3 * k + 1))
    for h in rng(k + 3, 2 * k + 1):
        slot.append((h, 4 * k + 3 - h))
    for h in rng(2 * k + 2, 3 * k):
        slot.append((h, 6 * k + 2 - h))
    leaf = [(1, k + 1), (k, k + 2)]
    for i in rng(0, r - 1):
        leaf.append((3 * k - i, 3 * k + 1 + i))
    if r % 2 == 0:
        q = r // 2
        for j in rng(1, r - 1):
            leaf.append((k + 2 + j, k - j))
        leaf.append((k + r + 2, 3 * k + r + 2))
        for j in rng(1, r):
            leaf.append((k + r + 2 + j, k - r + 1 - j))
        for m in rng(0, q - 1):
            leaf.append((2 * k + 2 + 2 * m, 4 * k - 2 - 2 * m))
        for m in rng(0, q - 1):
            leaf.append((2 * k + 3 + 2 * m, 4 * k + 1 - 2 * m))
    else:
        t = (r - 1) // 2
        for j in rng(1, 3 * t):
            leaf.append((k + 2 + j, k - j))
        leaf.append((k + 3 * t + 3, 3 * k + 3 * t + 3))
        for j in rng(1, t):
            leaf.append((k + 3 * t + 3 + j, t + 2 - j))
        leaf.append((2 * k + 1, 3 * k + 2 * t + 2))
        for j in rng(1, t - 1):
            leaf.append((2 * k + 1 + j, 4 * k - j))
        leaf.append((2 * k + t + 1, t + 2))
        for j in rng(1, t):
            leaf.append((2 * k + t + 1 + j, 4 * k - t - j))
        leaf.append((2 * k + 2 * t + 2, 4 * k + 1))
    H = {1, k} | set(rng(k + 3, 3 * k))
    return H, slot, leaf


def family(J):
    return odd_family(J) if J % 4 == 3 else even_family(J)
