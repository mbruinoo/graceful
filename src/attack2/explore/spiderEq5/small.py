#!/usr/bin/env python3
"""All valid deals of the spider with K legs of length L for small K, by exhaustive search
(numbers handed out from m down; a leg takes the next number only if it is its next level)."""
import sys


def deals(K, L, first=True):
    m = K * L
    pos = [0] * K           # current label of each leg's tip
    cnt = [0] * K           # numbers received
    used = [False] * (m + 1)
    used[0] = True
    legs = [[] for _ in range(K)]
    out = []

    def rec(w):
        if w == 0:
            out.append([list(l) for l in legs])
            return first
        seen_fresh = False
        for i in range(K):
            if cnt[i] == L:
                continue
            if cnt[i] == 0:
                if seen_fresh:
                    continue
                seen_fresh = True
            if m - w + 1 < 0:
                continue
            for s in ((1,) if cnt[i] == 0 else (1, -1)):
                y = pos[i] + s * w
                if 0 < y <= m and not used[y]:
                    used[y] = True; old = pos[i]; pos[i] = y; cnt[i] += 1; legs[i].append((w, y))
                    if rec(w - 1):
                        return True
                    legs[i].pop(); cnt[i] -= 1; pos[i] = old; used[y] = False
        return False
    rec(m)
    return out


if __name__ == "__main__":
    L = int(sys.argv[1])
    for K in range(1, int(sys.argv[2]) + 1):
        d = deals(K, L)
        print("K =", K, "L =", L, ":", d[0] if d else "none")
