# pk.py -- explicit solutions of P(k) (the halved residual pairing of ../a4even; data exactly as resP.data).
# A block is (name, hubs, c): every hub h in the list gets the leaf c - h.  The tables are written in the
# original (halved-cell) coordinates of P(k), so they can be read off directly.
#   class "0 mod 4"     : k = 0 mod 4, k >= 8
#   class "2,6 mod 12"  : k = 2 or 6 mod 12, k >= 14
#   class "1,9 mod 16"  : k = 1 or 9 mod 16, k >= 17
import sys
sys.path.insert(0, '../a4even'); import resP

def rng(a, b, step=1): return list(range(a, b + 1, step))

def table(k):
    if k % 4 == 0 and k >= 8:
        return [
            ('A', rng(k+1, 3*k//2), 2*k),             # leaves [k/2, k-1]          lengths even 2..k
            ('B', rng(3*k//2+1, 2*k-2), 2*k-1),       # leaves [1, k/2-2]          lengths odd k+3..2k-3
            ('C', [5*k//2-1], 3*k-2),                 # leaf k/2-1                 length 2k
            ('D', rng(5*k//2+1, 3*k-1), 6*k+3),       # leaves [3k+4, 7k/2+2]      lengths odd 5..k+1
            ('E', [3*k], 6*k+1),                      # leaf 3k+1                  length 1
            ('F', [2*k+1], 5*k+4),                    # leaf 3k+3                  length k+2
            ('G', rng(2*k+4, 5*k//2, 2), 6*k+4),      # even hubs: leaves even [7k/2+4, 4k], lengths = 0 mod 4 in [k+4, 2k-4]
            ('H', rng(2*k+1, 5*k//2-3, 2), 6*k),      # odd hubs:  leaves odd [7k/2+3, 4k-1], lengths = 2 mod 4 in [k+6, 2k-2]
        ]
    if k % 12 in (2, 6) and k >= 14:
        h = (k+3)//3 if k % 12 == 6 else (k+7)//3      # h = 3 mod 4
        x = (h-3)//4
        return [
            ('A', rng(k+1, 3*k//2), 2*k),             # leaves [k/2, k-1]          lengths even 2..k
            ('B', rng(3*k//2+1, 2*k-2), 2*k-1),       # leaves [1, k/2-2]          lengths odd k+3..2k-3
            ('C', [5*k//2-1], 3*k-2),                 # leaf k/2-1                 length 2k
            ('D', [t for t in rng(5*k//2, 3*k) if t not in (3*k-1, 3*k+1-h)], 6*k+1),
                                                      # leaves [3k+1,7k/2+1]-{3k+2,3k+h}  lengths odd [1,k+1]-{3,2h-1}
            ('E', [3*k-1], 6*k+2*h-3),                # leaf 3k+2h-2               length 2h-1
            ('F', [3*k+1-h], 7*k+4-2*h),              # leaf 4k+3-h                length k+2
            ('G', [2*k+1], 5*k+h+1),                  # leaf 3k+h                  length k+h-1
            ('H', rng(2*k+1, 5*k//2-2*x, 2) + rng(5*k//2-2*x+1, 5*k//2-2), 6*k),
                                                      # odd hubs in [2k+1, 5k/2-2x], then every hub in [5k/2-2x+1, 5k/2-2]
            ('I', rng(2*k+4, 5*k//2-2*x-1, 2), 6*k+4),  # even hubs in [2k+4, 5k/2-2x-1]
        ]
    if k % 16 in (1, 9) and k >= 17:
        a = (k-9)//4; c0 = (3*k+1)//4; q = 3*k+1-c0       # q = (9k+3)/4
        if k % 16 == 1: T, E, hook = k-5, k, [('K', [2*k+3], 6*k+3)]
        else:           T, E, hook = k-4, k-2, [('K', [2*k+1], 6*k-1)]
        return [
            ('A', [t for t in rng(k+1, 2*k-1) if t != (3*k+5)//2], 2*k),   # leaves [1,k-1]-{(k-5)/2}, lengths even [2,2k-2]-{k+5}
            ('B', [2*k+1], (5*k-3)//2),               # leaf (k-5)/2               length (3k+7)/2
            ('C', [(3*k+5)//2], 5*k+5),               # leaf (7k+5)/2              length 2k
            ('D', rng(3*k+1-a, 3*k), 6*k+3),          # leaves [3k+2+... ] = [3k+3, 3k+2+a]   lengths odd 3..2a+1
            ('E', [(5*k+5)//2], (11*k+7)//2),         # leaf 3k+1                  length (k-3)/2
            ('F', [q], (11*k+3)//2),                  # leaf (13k+3)/4             length k
            ('G', [q-4], (11*k-3)//2),                # leaf (13k+7)/4             length k+5
            ('H', [t for t in rng(3*k+1-T, 3*k-a) if t != (5*k+5)//2 and not (t <= q and (q-t) % 4 == 0)], 6*k+5),
                                                      # every hub in [3k+1-T, 3k-a] except (5k+5)/2 and the hubs = q (mod 4) that are <= q
            ('J', rng(3*k+1-E, q-8, 4), 6*k-3),       # hubs = q (mod 4) in [3k+1-E, q-8]
        ] + hook
    raise ValueError("no table for k = %d" % k)

def classes(k):
    return (k % 4 == 0 and k >= 8) or (k % 12 in (2, 6) and k >= 14) or (k % 16 in (1, 9) and k >= 17)

def pairs(k):
    return sorted((h, c - h) for _, hs, c in table(k) for h in hs)

def check(k, P):
    """exact check of P against resP.data(k): hubs with multiplicity, leaves, lengths each exactly once."""
    hubs, need, leaves, Ls = resP.data(k)
    from collections import Counter
    if Counter(h for h, f in P) != Counter(need): return "hubs"
    if sorted(f for h, f in P) != sorted(leaves): return "leaves"
    if sorted(abs(h - f) for h, f in P) != sorted(Ls): return "lengths"
    return "ok"

if __name__ == "__main__":
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    ks = [k for k in range(lo, hi + 1) if classes(k)]
    bad = [k for k in ks if check(k, pairs(k)) != "ok"]
    by = {}
    for k in ks: by.setdefault('0 mod 4' if k % 4 == 0 else '2,6 mod 12' if k % 2 == 0 else '1,9 mod 16', []).append(k)
    for c, v in by.items(): print("%-11s %d values of k in [%d, %d]" % (c, len(v), v[0], v[-1]))
    print("failures:", bad[:20] if bad else "none")
