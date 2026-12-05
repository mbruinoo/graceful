"""Which multiplicity patterns are reachable from the §20 base by inserting offset-J blocks that
are SETS (one leaf per hub per block)? Pattern = composition (n_1..n_r) of J: n_j hubs share the
j-th largest size. Needs nested realizable balanced U_1 c ... c U_{r-1} c H-J, |U_j| = n_1+..+n_j."""
import sys, itertools
from functools import lru_cache
from theorem_a import base as _b
def base(J, M): return _b(J, M)[0]
from ublocks import realize
def compositions(n):
    for k in range(n):
        for cuts in itertools.combinations(range(1, n), k):
            b = (0,) + cuts + (n,)
            yield tuple(b[i + 1] - b[i] for i in range(len(b) - 1))
def analyse(J, M=3):
    S = sorted(h - J for _, h, _ in base(J, M))
    R = set()
    for mask in range(1, 1 << J):
        T = [S[i] for i in range(J) if mask >> i & 1]
        if sum(T) == 0 and realize(T) is not None: R.add(mask)
    @lru_cache(None)
    def ok(mask, rest):  # can we extend chain from mask through remaining cumulative sizes
        if not rest: return True
        N = rest[0]
        for sup in R:
            if sup & mask == mask and bin(sup).count('1') == N and ok(sup, rest[1:]): return True
        return False
    good = []; bad = []
    for comp in compositions(J):
        cum = list(itertools.accumulate(comp))[:-1]
        (good if ok(0, tuple(cum)) else bad).append(comp)
    return S, good, bad
if __name__ == "__main__":
    for J in map(int, sys.argv[1:]):
        S, good, bad = analyse(J)
        oneodd = [c for c in itertools.chain(good, bad) if sum(x % 2 for x in c) == 1]
        alleven = [c for c in itertools.chain(good, bad) if all(x % 2 == 0 for x in c)]
        print("J=%d shifts %s: %d/%d patterns reachable; one-odd-multiplicity patterns %d (all reachable: %s); all-even %d (all reachable: %s)" %
              (J, S, len(good), len(good) + len(bad), len(oneodd), all(c in good for c in oneodd), len(alleven), all(c in good for c in alleven)))
        extra = [c for c in good if sum(x % 2 for x in c) != 1 and not all(x % 2 == 0 for x in c)]
        print("   reachable beyond the parity rule (first 12):", extra[:12], len(extra))
        print("   unreachable examples:", bad[:8])
