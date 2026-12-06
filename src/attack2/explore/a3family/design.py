# design.py -- the explicit part of the J = 8k (k even) construction found so far.
#   stems d = 1..J; b2 = d; delta = J + d; hub h_d (three blocks); leaf f(h) for every hub; Skolem pieces.
from explore7 import hubs


def hub(k):
    return hubs(8 * k, 2 * k)          # d -> h_d


def leaf_of_hub(k):
    L = {}
    for j in range(2 * k):                         # H1 <-> U1, odds 1..4k-1
        L[22 * k - 1 - j] = 22 * k + j
    for j in range(k):                             # H2 top <-> U2
        L[18 * k - 4 - 2 * j] = 18 * k + 2 * j     # diffs 4j+4
        L[18 * k - 3 - 2 * j] = 18 * k - 1 + 2 * j # diffs 4j+2
    L[15 * k - 1] = 20 * k - 1                     # diff 5k
    for j in range(2 * k):                         # H3 down, odds 4k+1..8k-1
        L[10 * k + j] = 6 * k - 1 - j
    L[18 * k - 2] = 10 * k - 2                     # diff 8k
    for h in range(14 * k - 1, 16 * k - 2):        # H2 down: reflection 24k-4-h with two hooks
        if h == 15 * k - 1:
            continue
        L[h] = 24 * k - 4 - h
    L[29 * k // 2 - 2] = 15 * k // 2 - 6           # diff 7k+4
    L[31 * k // 2] = 19 * k // 2 - 2               # diff 6k+2
    return L


def skolem_fixed(k):
    return {2 * j + 3: 14 * k - 2 - j for j in range(2 * k - 1)}   # (14k-2-j, 14k+1+j)


def Pset(k):
    J = 8 * k
    H = set(hub(k).values())
    F = set(leaf_of_hub(k).values())
    return sorted(set(range(3 * J)) - H - F)
