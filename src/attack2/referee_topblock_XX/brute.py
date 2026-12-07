"""Independent brute force (all inner sets x all bijections) to cross-check enum.cpp counts."""
import itertools, sys
def count(m, k):
    vals = list(range(m + 1, m + 2 * k + 1)); c = 0
    for I in itertools.combinations(vals, k):
        O = [v for v in vals if v not in I]; Os = set(O)
        for perm in itertools.permutations(O):
            xs = [abs(u - v) for u, v in zip(I, perm)]
            if all(x < u for x, u in zip(xs, I)) and sorted(xs) == O:
                c += 1
    return c
for m, k in [(1, 3), (1, 4), (1, 5), (1, 6), (2, 5), (2, 6), (3, 7)]:
    print("m=%d k=%d blocks=%d" % (m, k, count(m, k)))
