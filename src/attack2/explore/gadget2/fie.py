# Search splits Q(O) = Y1 + Y2 where each half is the jump multiset of a
# flipped interval exchange (blocks moved as wholes, possibly reversed) with <= K blocks.
import sys, itertools
from collections import Counter, defaultdict

def comps(n, k):
    for cuts in itertools.combinations(range(1, n), k - 1):
        c = (0,) + cuts + (n,)
        yield [c[i+1] - c[i] for i in range(k)]

def fie_all(n, K):
    """yield (jumps tuple sorted, description)"""
    for k in range(1, K + 1):
        for lens in comps(n, k):
            for order in itertools.permutations(range(k)):
                # dest order: blocks in sequence 'order'
                dstart = {}
                pos = 1
                for b in order:
                    dstart[b] = pos; pos += lens[b]
                sstart = []
                pos = 1
                for b in range(k):
                    sstart.append(pos); pos += lens[b]
                for flips in itertools.product((0, 1), repeat=k):
                    J = []
                    for b in range(k):
                        L = lens[b]
                        for i in range(L):
                            x = sstart[b] + i
                            y = dstart[b] + (L - 1 - i if flips[b] else i)
                            J.append(y - x)
                    yield tuple(sorted(J)), (tuple(lens), order, flips)

def Q(O):
    return Counter(s * v for b in O for v in range(1, b + 1) for s in (1, -1))

if __name__ == "__main__":
    K = int(sys.argv[1]); N = int(sys.argv[2])
    cache = {}
    for a in range(1, N):
        for b in range(a + 1, N + 1):
            n = a + b
            if n not in cache:
                d = {}
                for J, desc in fie_all(n, K):
                    if J not in d: d[J] = desc
                cache[n] = d
            d = cache[n]
            q = Q((a, b)); found = None
            for J, desc in d.items():
                c = Counter(J)
                if any(c[v] > q[v] for v in c): continue
                rest = tuple(sorted((q - c).elements()))
                if rest in d:
                    found = (J, desc, rest, d[rest]); break
            print(a, b, "YES" if found else "no", found if found else "")
            sys.stdout.flush()
