# pk2.py -- explicit solutions of P(k) for odd k not covered by ../pk/pk.py (data exactly as ../a4even/resP.data).
# Same interface as ../pk/pk.py: table(k) -> list of (name, hubs, c), every hub h in hubs gets leaf c - h;
# classes(k); pairs(k); check(k, P).
#
# Classes:   k = 3 (mod 4), k = 27 or k >= 35      (k = 3, 11 mod 16 and k = 7, 15 mod 16)
#            k = 5, 13 (mod 16), k >= 21
#
# One design for all of them ("one swap"): the lower half is two diagonals and one hub p = (3k+5)/2 sent up;
# one copy of hub 2k+1 comes down to leaf 1.  The upper half is described in mirrored coordinates
#     upper hub h = 3k+1-i,   upper leaf f = 3k+1+j,   length f - h = i + j,
# a block "i in X, d" meaning j = i + d (in original coordinates: leaf = c - h with c = 6k+2+d).
import sys
sys.path.insert(0, '../a4even'); import resP

def rng(a, b, step=1): return list(range(a, b + 1, step))

def lower(k):
    p = (3*k + 5)//2
    return [
        ('L1', rng(k+1, p-1), 2*k),        # leaves [(k-3)/2, k-1]   lengths even 2..k+3
        ('L2', rng(p+1, 2*k-1), 2*k+1),    # leaves [2, (k-5)/2]     lengths odd k+6..2k-3
        ('L3', [2*k+1], 2*k+2),            # leaf 1                  length 2k
        ('L4', [p], 5*k+1),                # leaf (7k-3)/2           length 2k-4
    ]

def upper_mirror(k):
    """list of (name, [i...], d) in mirrored coordinates."""
    m = (k - 1)//2
    B = []
    if k % 4 == 3:
        t = (k - 3)//4                     # m = 2t+1
        r = t % 4
        top, last = {2: (4*t-6, 4*t-3), 0: (4*t-8, 4*t-7), 1: (4*t-11, 4*t-9), 3: (4*t-15, 4*t-13)}[r]
        holes = rng(2*t+17, last, 8)       # d = -12 ; the first hole 2t+9 has d = -11
        B += [('U1', rng(1, 2*t-4), 1), ('U2', rng(2*t-3, 2*t+1), 3), ('H0', [2*t+9], -11), ('H', holes, -12),
              ('U3', [i for i in rng(2*t+2, top) if i != 2*t+9 and i not in holes], 4),
              ('Z', [4*t-5], -(4*t-5))]       # j = 0
        if r == 2:
            B += [('T1', [4*t-4, 4*t-2], 4), ('T2', [4*t-1], 0), ('T3', [4*t+1], -8), ('T4', [4*t+3], -2)]
        elif r == 0:
            B += [('T1', [4*t-6, 4*t-4, 4*t-2], 4), ('T2', [4*t-3, 4*t-1], 0), ('T3', [4*t+1], -12), ('T4', [4*t+3], -2)]
        elif r == 1:
            B += [('T1', [4*t-10], 12), ('T2', rng(4*t-8, 4*t-6) + [4*t-4, 4*t-2], 2), ('T3', [4*t-3], -10),
                  ('T4', [4*t-1, 4*t+1, 4*t+3], -2)]
        else:
            B += [('T1', [4*t-14], 16), ('T2', rng(4*t-12, 4*t-8) + [4*t-6, 4*t-4, 4*t-2], 2), ('T3', [4*t-7], -10),
                  ('T4', [4*t-3, 4*t-1, 4*t+1, 4*t+3], -2)]
        return B
    if k % 16 in (5, 13):
        last, top = (k-6, k-9) if k % 16 == 13 else (k-10, k-11)
        holes = rng(m+9, last, 8)          # d = -12
        B += [('U1', rng(1, m-5), 1), ('U2', rng(m-4, m+1), 3), ('H', holes, -12),
              ('U3', [i for i in rng(m+2, top) if i not in holes], 4), ('Z', [k-8], -(k-8))]
        if k % 16 == 13:
            B += [('T1', [k-7, k-5], 4), ('T2', [k-4], 0), ('T3', [k-2], -8), ('T4', [k], -2)]
        else:
            B += [('T1', [k-9, k-7, k-5], 4), ('T2', [k-6, k-4], 0), ('T3', [k-2], -12), ('T4', [k], -2)]
        return B
    raise ValueError("no table for k = %d" % k)

def classes(k):
    return (k % 4 == 3 and (k == 27 or k >= 35)) or (k % 16 in (5, 13) and k >= 21)

def table(k):
    if not classes(k): raise ValueError("no table for k = %d" % k)
    return lower(k) + [(n, [3*k+1-i for i in I], 6*k+2+d) for n, I, d in upper_mirror(k)]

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
    bad = []
    for k in ks:
        try:
            if check(k, pairs(k)) != "ok": bad.append(k)
        except Exception as e: bad.append((k, repr(e)))
    by = {}
    for k in ks: by.setdefault('3 mod 4 (k mod 16 = %d)' % (k % 16) if k % 4 == 3 else '5,13 mod 16 (k mod 16 = %d)' % (k % 16), []).append(k)
    for c, v in sorted(by.items()): print("%-28s %d values of k in [%d, %d]" % (c, len(v), v[0], v[-1]))
    print("failures:", bad[:20] if bad else "none")
