# Exact deal reach of the section-20 bases (own code), compared with the sum condition and Prop. 4.
# reach: exists base (shift set S, base size b0) and an assignment of the sizes to the hubs with
# all sizes >= b0 such that the shifts, each taken (size-b0) times, form a jump multiset.
import sys
from cc import *
from sympy.utilities.iterables import multiset_permutations

def bases(J):
    out = []
    for M in (1, 2):
        try: st = base_stems(J, M)
        except Exception: continue
        if check_tree(stems_edges(st), J, 2, [M] * J): continue
        sm = [(p, t) for p, t in seams(st) if p - t == J and all(mid > p for mid, _, _ in st)]
        if not sm: continue
        p, t = sm[0]
        S = sorted(h - (p - t) for _, h, _ in st)
        if (tuple(S), M) not in out: out.append((tuple(S), M))
    # drop b0=2 base if same shifts as a b0=1 base (it is dominated only if S is a jump multiset)
    return out

def reach(J, sizes, B):
    cache = {}
    sumok = False
    for S, b0 in B:
        if min(sizes) < b0: continue
        for perm in multiset_permutations(sorted(sizes)):
            d = [x - b0 for x in perm]
            if sum(t * di for t, di in zip(S, d)) != 0: continue
            sumok = True
            X = tuple(sorted(sum(([t] * di for t, di in zip(S, d)), [])))
            if X not in cache: cache[X] = is_jump(X)
            if cache[X]: return True, True
    return False, sumok

if __name__ == "__main__":
    ranges = {3: 8, 4: 7, 5: 6, 6: 5, 7: 5, 8: 4, 9: 4, 10: 4, 11: 4, 12: 3, 13: 3, 14: 3, 15: 3}
    if len(sys.argv) > 1: ranges = {int(a.split(':')[0]): int(a.split(':')[1]) for a in sys.argv[1:]}
    for J, top in ranges.items():
        B = bases(J)
        tot = r = s = 0; exc = []
        for v in itertools.combinations_with_replacement(range(1, top + 1), J):
            tot += 1
            a, b = reach(J, list(v), B)
            r += a; s += b
            if b and not a: exc.append(v[::-1])
        print('J=%d sizes 1..%d: vectors %d, reach %d, sum-condition %d, exceptions %s ; bases %s'
              % (J, top, tot, r, s, exc, [(len(S), b0, sum(S)) for S, b0 in B]), flush=True)
