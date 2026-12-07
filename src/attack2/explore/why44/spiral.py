"""Spiral deals of the spider (L, 2, 1): shared helpers.

A spiral deal: labels 0..m (m = L+3), centre 0, leaf at label a, 2-leg 0 -> b -> c
with e = |c-b| < b, and the long leg is the zigzag (spiral) of X = {0..m} minus
{a, b, c}.  By the Spiral Lemma (generalised by referee VV to allow core holes)
the long leg's lengths are {1..m} minus the shadows of a, b, c; so the deal is
valid iff the shadows are exactly {a, b, e} (three distinct numbers).
"""


def shadows(m, H):
    """Shadow of each hole in H (dict hole -> (side, facing label, shadow)).
    side: 'L' low, 'H' high, 'C' core."""
    Hs = set(H)
    X = [x for x in range(m + 1) if x not in Hs]
    N = len(X) - 1
    nlo = (N + 2) // 2            # ceil((N+1)/2)
    Lo, Hi = X[:nlo], X[nlo:]
    maxLo = Lo[-1]
    minHi = Hi[0] if Hi else m + 1
    HiDesc = Hi[::-1]
    out = {}
    import bisect
    for h in H:
        if h < maxLo:
            j = bisect.bisect_left(Lo, h)          # elements of Lo below h
            f = HiDesc[j - 1]
            out[h] = ('L', f, f - h)
        elif h > minHi:
            j = len(Hi) - bisect.bisect_right(Hi, h)   # elements of Hi above h
            f = X[j]
            out[h] = ('H', f, h - f)
        else:
            out[h] = ('C', maxLo, h - maxLo)
    return out


def spiral_walk(m, H):
    Hs = set(H)
    X = [x for x in range(m + 1) if x not in Hs]
    i, j = 0, len(X) - 1
    walk = [X[0]]
    i += 1
    up = True
    while i <= j:
        if up:
            walk.append(X[j]); j -= 1
        else:
            walk.append(X[i]); i += 1
        up = not up
    return walk


def is_deal(m, a, b, c):
    """Direct check of the definition for a spiral long leg (independent of the lemma)."""
    if len({0, a, b, c}) < 4 or not all(0 < x <= m for x in (a, b, c)):
        return False
    e = abs(c - b)
    if not e < b:
        return False
    w = spiral_walk(m, (a, b, c))
    lens = [abs(w[k + 1] - w[k]) for k in range(len(w) - 1)]
    if any(lens[k + 1] >= lens[k] for k in range(len(lens) - 1)):
        return False
    return sorted(lens + [a, b, e]) == list(range(1, m + 1))


def is_deal_lemma(m, a, b, c):
    if len({0, a, b, c}) < 4 or not all(0 < x <= m for x in (a, b, c)):
        return False
    e = abs(c - b)
    if not e < b:
        return False
    s = shadows(m, (a, b, c))
    return sorted(v[2] for v in s.values()) == sorted((a, b, e)) and len({a, b, e}) == 3
