# Independent check of dectree/alphabet: stable rows, first red, partition as a sufficient state.
import itertools, sys
def colour_rows(m, K):
    """rows[k] = colour string of row k (k=1..K) in decision-tree order: G green, R red, K black."""
    rows = {}
    # node in row k = tuple of starts (a_1..a_k), a_j in 0..j-1, bracket j has length m-j
    level = [((), list(range(m)), 'G')]
    for k in range(1, K + 1):
        nxt = []
        d = m - k
        for starts, par, col in level:
            for a in range(0, k):
                if a + d > m - 1: raise ValueError
                if col != 'G':
                    nxt.append((starts + (a,), par, 'K')); continue
                p = par[:]
                def f(x):
                    while p[x] != x: x = p[x]
                    return x
                ra, rb = f(a), f(a + d)
                if ra == rb: nxt.append((starts + (a,), p, 'R'))
                else:
                    p[ra] = rb; nxt.append((starts + (a,), p, 'G'))
        level = nxt
        rows[k] = ''.join(c for _, _, c in level)
    return rows
def main():
    # stable rows
    KMAX = 7
    cache = {}
    for m in range(2, 2 * KMAX + 4):
        cache[m] = colour_rows(m, min(KMAX, m - 1))
    for k in range(1, KMAX + 1):
        ms = [m for m in cache if k in cache[m]]
        same = [m for m in ms if m >= 2 * k - 1]
        ref = cache[2 * k - 1][k] if 2 * k - 1 in cache and k in cache[2*k-1] else None
        agree = all(cache[m][k] == ref for m in same)
        below = [m for m in ms if m < 2 * k - 1 and cache[m][k] == ref]
        g = ref.count('G') if ref else None; r = ref.count('R') if ref else None
        print(f"row {k}: same string for all m in {min(same)}..{max(same)}: {agree}; m below 2k-1 that also agree: {below}; greens {g} reds {r}")
    # first red row
    for m in range(3, 16):
        rows = colour_rows(m, min(m - 1, 5))
        first = next((k for k in sorted(rows) if 'R' in rows[k]), None)
        print('m', m, 'first red row', first, 'reds in row 4:', rows[4].count('R') if 4 in rows else '-')
main()
