# blocks.py: the two "shuffle blocks".
#   even block at a (a odd), m = k-1 dominoes (n = m/2): slot p = source domino (a+2p, a+2p+1);
#       target slot idx(p) = 2p+1 (p < n), 2(p-n) (p >= n); target domino (a+2 idx, a+2 idx+1);
#       shift 2(idx-p): {2,4,..,k-1} for p < n, {-(k-1),..,-2} for p >= n.  Source = target = [a, a+2k-3].
#   odd block at a' (a' odd), same slots, target domino (a'+1+2 idx, a'+2+2 idx), shift 1+2(idx-p):
#       {3,5,..,k} for p < n, {-(k-2),..,-1} for p >= n.  Source [a', a'+2k-3], target [a'+1, a'+2k-2].
# Together they use every shift of F = [-k,-1] u [2,k] (k odd) except -k.
import sys, itertools


def idx(p, n):
    return 2 * p + 1 if p < n else 2 * (p - n)


def even_block(a, k):
    n = (k - 1) // 2
    return [(a + 2 * p, a + 2 * p + 1, 2 * (idx(p, n) - p)) for p in range(2 * n)]


def odd_block(a, k):
    n = (k - 1) // 2
    return [(a + 2 * p, a + 2 * p + 1, 1 + 2 * (idx(p, n) - p)) for p in range(2 * n)]


if __name__ == "__main__":
    k = int(sys.argv[1])
    E = even_block(1, k); O = odd_block(1, k)
    sh = sorted(t for _, _, t in E + O)
    F = [t for t in range(-k, k + 1) if t not in (0, 1)]
    print(sorted(set(F) - set(sh)), len(sh) == len(set(sh)))
    print(sorted(x + t for b, l, t in E for x in (b, l)) == list(range(1, 2 * k - 1)))
    print(sorted(x + t for b, l, t in O for x in (b, l)) == list(range(2, 2 * k)))
