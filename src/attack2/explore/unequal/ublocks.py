"""Realizable balanced blocks: a multiset T of shifts is realizable if there are bijections
sigma, pi from T to [1..|T|] with pi(t) - sigma(t) = t (one leaf per element; the leaf of shift t
gets length offset sigma and label offset pi)."""
def realize(T):
    """backtracking: returns list of (t, sigma, pi) or None."""
    T = sorted(T, key=lambda t: -abs(t)); n = len(T)
    if sum(T) != 0: return None
    usedS = [False] * (n + 1); usedP = [False] * (n + 1); out = []
    def bt(i):
        if i == n: return True
        t = T[i]
        for s in range(1, n + 1):
            p = s + t
            if usedS[s] or p < 1 or p > n or usedP[p]: continue
            usedS[s] = usedP[p] = True; out.append((t, s, p))
            if bt(i + 1): return True
            usedS[s] = usedP[p] = False; out.pop()
        return False
    return list(out) if bt(0) else None
def full(r):   # [-r, r], explicit
    return [(t, t + 1, 2 * t + 1) if t >= 0 else (t, t + 2 * r + 2, 2 * t + 2 * r + 2) for t in range(-r, r + 1)]
def punct(r):  # [-r, r] \ {0}, explicit
    return [(t, t, 2 * t) if t > 0 else (t, t + 2 * r + 1, 2 * t + 2 * r + 1) for t in range(-r, r + 1) if t != 0]
def valid(blk):
    n = len(blk)
    return (sorted(s for _, s, _ in blk) == list(range(1, n + 1)) and
            sorted(p for _, _, p in blk) == list(range(1, n + 1)) and all(p - s == t for t, s, p in blk))
if __name__ == "__main__":
    for r in range(0, 400):
        assert valid(full(r)) and valid(punct(r)), r
    print("explicit full/punctured blocks valid for r < 400")
    for r in range(2, 9):
        odd = [0] + [s * a for a in range(2, r + 1) for s in (1, -1)]
        ev = [s * a for a in range(2, r + 1) for s in (1, -1)]
        print(r, "0,+-[2..r]:", realize(odd) is not None, " +-[2..r]:", realize(ev) is not None)
