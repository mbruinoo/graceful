#!/usr/bin/env python3
"""Symbolic interval bookkeeping for the punctured-window families in pwfam.py.
Every quantity is affine in a (m = 4a+res).  For each family the script lists
  domain run (values r, consecutive), shift d, image run r+d, sum run 2r+d (step 2),
then checks SYMBOLICALLY (as identities of affine functions) that
  (1) domain runs chain into [1,m] and [m+2,2m+1];  (2) image runs chain into the same two intervals;
  (3) sum runs chain, in each parity class, into [m+2,3m+2] minus {2m+2};
and finds a0 such that every run is nonempty and every order relation used holds for all a >= a0
(an affine function c*a+e is >= 0 for all a >= a0 iff c >= 0 and c*a0+e >= 0).
Usage: pwproof.py [--table]"""
import sys
sys.dont_write_bytecode = True
from pwfam import FAM

class Af:
    def __init__(s, c, e): s.c, s.e = c, e
    def __add__(s, o): o = o if isinstance(o, Af) else Af(0, o); return Af(s.c + o.c, s.e + o.e)
    def __sub__(s, o): o = o if isinstance(o, Af) else Af(0, o); return Af(s.c - o.c, s.e - o.e)
    def __rmul__(s, k): return Af(k * s.c, k * s.e)
    def __eq__(s, o): o = o if isinstance(o, Af) else Af(0, o); return s.c == o.c and s.e == o.e
    def at(s, a): return s.c * a + s.e
    def __repr__(s):
        if s.c == 0: return str(s.e)
        t = ("" if s.c == 1 else "-" if s.c == -1 else str(s.c)) + "a"
        return t + (f"+{s.e}" if s.e > 0 else f"{s.e}" if s.e < 0 else "")

def nonneg_from(f):
    """least a0 >= 0 with f(a) >= 0 for all a >= a0, or None"""
    if f.c < 0: return None
    if f.c == 0: return 0 if f.e >= 0 else None
    a0 = 0
    while f.at(a0) < 0: a0 += 1
    return a0

def analyse(res, show):
    m = Af(4, res); conds = []
    runs = []; prev = Af(0, 0)
    for (ue, ve, ud, vd) in FAM[res]:
        E = Af(ue, ve); d = Af(ud, vd)
        # positions prev+1 .. E ; position i -> r = i (i <= m), i+1 (i > m).  Split at m.
        lo, hi = prev + 1, E
        side = None
        # decide placement relative to m at large a, then require it for all a >= a0
        A = 10 ** 6
        if hi.at(A) <= m.at(A):
            conds.append(m - hi); runs.append((lo, hi, d))
        elif lo.at(A) > m.at(A):
            conds.append(lo - m - 1); runs.append((lo + 1, hi + 1, d))
        else:
            conds += [m - lo, hi - m - 1]
            runs.append((lo, m, d)); runs.append((m + 2, hi + 1, d))
        conds.append(hi - lo)   # nonempty run of positions
        prev = E
    # chain checker for step-st runs (start, end) affine, sorted at large a
    def chain(segs, lo, hi, st, name):
        A = 10 ** 6
        segs = sorted(segs, key=lambda z: z[0].at(A))
        ok = segs[0][0] == lo and segs[-1][1] == hi
        for (s1, e1), (s2, e2) in zip(segs, segs[1:]):
            ok &= (s2 == e1 + st)
        for (s, e) in segs: conds.append(e - s)
        if show: print(f"   {name}: " + ", ".join(f"[{s}..{e}]" for s, e in segs) + ("  chains" if ok else "  BROKEN"))
        return ok
    if show:
        print(f"m = 4a+{res}:  runs of R (r values), shift d, image, sums (step 2)")
        for (lo, hi, d) in runs:
            print(f"   r in [{lo}..{hi}]  d = {d}:  image [{lo + d}..{hi + d}],  sums [{2*lo + d}..{2*hi + d}] step 2")
    ok = chain([(lo, hi) for lo, hi, d in runs], Af(0, 1), 2 * m + 1, 1, "domain") if False else True
    # domain: two intervals [1,m], [m+2,2m+1]
    dom = sorted([(lo, hi) for lo, hi, d in runs], key=lambda z: z[0].at(10 ** 6))
    low = [z for z in dom if z[1].at(10 ** 6) <= m.at(10 ** 6)]; high = [z for z in dom if z not in low]
    ok &= chain(low, Af(0, 1), m, 1, "domain low") and chain(high, m + 2, 2 * m + 1, 1, "domain high")
    img = [(lo + d, hi + d) for lo, hi, d in runs]
    il = [z for z in img if z[1].at(10 ** 6) <= m.at(10 ** 6)]; ih = [z for z in img if z not in il]
    ok &= chain(il, Af(0, 1), m, 1, "image low") and chain(ih, m + 2, 2 * m + 1, 1, "image high")
    sums = [(2 * lo + d, 2 * hi + d) for lo, hi, d in runs]
    for par in (0, 1):
        cls = [z for z in sums if z[0].e % 2 == par]
        assert all(z[0].c % 2 == 0 for z in cls)
        # parity class of [m+2, 3m+2] minus {2m+2}: 2m+2 is even
        lo_c = m + 2 if (res + 2) % 2 == par else m + 3
        hi_c = 3 * m + 2 if (3 * res + 2) % 2 == par else 3 * m + 1
        if par == 0:   # even class contains the hole 2m+2: split
            lowc = [z for z in cls if z[1].at(10 ** 6) < (2 * m + 2).at(10 ** 6)]; highc = [z for z in cls if z not in lowc]
            ok &= chain(lowc, lo_c, 2 * m, 2, "sums even low") and chain(highc, 2 * m + 4, hi_c, 2, "sums even high")
        else:
            ok &= chain(cls, lo_c, hi_c, 2, "sums odd")
    a0s = [nonneg_from(f) for f in conds]
    a0 = None if None in a0s else max(a0s)
    return ok, a0

if __name__ == "__main__":
    for res in sorted(FAM):
        ok, a0 = analyse(res, "--table" in sys.argv)
        print(f"m = 4a+{res}: symbolic chaining {'OK' if ok else 'FAILS'}; all runs nonempty and ordered for a >= {a0} (m >= {4*a0+res if a0 is not None else '?'})")
