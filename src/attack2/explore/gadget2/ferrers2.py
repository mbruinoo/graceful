# Q(O) = Y1 + Y2 with each half a Ferrers JM: Y = lambda' u (-lambda) (column heights lambda', rows lambda).
# Search partitions lam (sub-multiset of the positive part T), mu = T - lam, with lam' + mu' = T and equal sizes.
import sys, itertools
from collections import Counter
def conj(parts):
    parts = sorted(parts, reverse=True)
    return [sum(1 for x in parts if x > i) for i in range(parts[0])] if parts else []
def search(T, half, limit=3):
    T = Counter(T); vals = sorted(T); out = []
    for take in itertools.product(*[range(T[v] + 1) for v in vals]):
        lam = [v for v, t in zip(vals, take) for _ in range(t)]
        mu = list((T - Counter(lam)).elements())
        if not lam or not mu: continue
        if len(lam) + max(lam) != half or len(mu) + max(mu) != half: continue
        if Counter(conj(lam)) + Counter(conj(mu)) == T:
            out.append((sorted(lam), sorted(mu)))
            if len(out) >= limit: break
    return out
if __name__ == "__main__":
    N = int(sys.argv[1])
    for a in range(1, N):
        for b in range(a+1, N+1):
            T = [v for v in range(1, a+1)] + [v for v in range(1, b+1)]
            r = search(T, a + b, 2)
            if r or b == a + 1: print(a, b, r, flush=True)
