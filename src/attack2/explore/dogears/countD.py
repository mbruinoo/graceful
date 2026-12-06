"""Count growth placements on n vertices whose brackets are all born with debt <= D
(debt at birth = used labels strictly between the two feet = unused labels outside the new bracket).
Dynamic programme over the set of used labels, which is all a move depends on.
Compares with the number of trees on n vertices: a tree needs its own placement, so if the count
falls below the number of trees, some tree has no build with max debt <= D.
Usage: python3 -B countD.py D nmax
"""
import sys

# numbers of unlabelled trees, OEIS A000055, n = 1..60 (n = 1..26 also reproduced by the repo's generators)
A000055 = [1, 1, 1, 1, 2, 3, 6, 11, 23, 47, 106, 235, 551, 1301, 3159, 7741, 19320, 48629, 123867, 317955,
           823065, 2144505, 5623756, 14828074, 39299897, 104636890, 279793450, 751065460, 2023443032,
           5469566585, 14830871802, 40330829030, 109972410221, 300628862480, 823779631721,
           2262366343746, 6226306037178, 17169677490714, 47436313524262, 131290543779126,
           363990257783343, 1010748076717151, 2810986483493475, 7828986221124835, 21835027912963086,
           60978390985918906, 170508699155987862, 477355090753926460, 1337946100045842285,
           3754194185716399992, 10545233702911509534, 29651981033831616426, 83453839014627707546,
           235092211596195098490, 662831101722262049726, 1870203226104133640120, 5280761898969082520614,
           14920972244022780939370, 42185101103436011026870, 119336962003048063508378, 337779542659866012219394]

def count(n, D):
    m = n - 1
    full = (1 << (m + 1)) - 1
    layer = {1 | (1 << m): 1}
    for k in range(m - 1, 0, -1):  # k unused labels before the step = length of the bracket
        nxt = {}
        for used, c in layer.items():
            un = full & ~used
            x = un
            while x:
                low = x & -x; xi = low.bit_length() - 1; x ^= low
                for y in (xi - k, xi + k):
                    if 0 <= y <= m and (used >> y) & 1:
                        lo, hi = min(xi, y), max(xi, y)
                        between = used & (((1 << hi) - 1) & ~((1 << (lo + 1)) - 1))
                        if bin(between).count("1") <= D:
                            u2 = used | low
                            nxt[u2] = nxt.get(u2, 0) + c
        layer = nxt
    return sum(layer.values()), len(layer)

if __name__ == "__main__":
    D = int(sys.argv[1]); nmax = int(sys.argv[2])
    prev = None
    for n in range(4, nmax + 1):
        c, _ = count(n, D)
        t = A000055[n]
        r = f"{c / prev:.3f}" if prev else "-"
        print(f"D={D} n={n} placements={c} ratio={r} trees={t} placements/trees={c / t:.4g}", flush=True)
        prev = c
