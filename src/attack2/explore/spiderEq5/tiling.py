#!/usr/bin/env python3
"""Print the bookkeeping of a family: for each line (numbers, labels) the pieces in increasing order,
as affine functions of a: a family's level-j values form an arithmetic progression in u with step 1 or
2; single legs are single values.  Endpoints are fitted from a = 1000, 1001 and the order and
adjacency of the pieces are checked symbolically (coefficients of a and constants).
Usage: tiling.py r   (family K = 3a + r of rule5.py, r = 3, 4, 5)"""
import sys
import rule5


def aff(v0, v1):
    A = v1 - v0
    return (A, v0 - 1000 * A)


def s(t):
    A, B = t
    out = ("%da" % A if A not in (0, 1) else ("a" if A == 1 else "")) if A else ""
    if B or not out:
        out += ("+%d" % B if B > 0 and out else ("%d" % B if (B < 0 or not out) else ""))
    return out or "0"


def pieces(r, which):
    legs0 = rule5.deal(3 * 1000 + r); legs1 = rule5.deal(3 * 1001 + r)
    # families: legs are emitted family by family; group legs by family using the rule's order
    out = []
    names = []
    a0, a1 = 1000, 1001
    sizes0 = fam_sizes(r, a0); sizes1 = fam_sizes(r, a1)
    i0 = i1 = 0
    for (name, n0), (_, n1) in zip(sizes0, sizes1):
        fam0 = legs0[i0:i0 + n0]; fam1 = legs1[i1:i1 + n1]
        i0 += n0; i1 += n1
        for j in range(5):
            if n0 == 1 and name.startswith("T"):
                v0 = fam0[0][which][j]; v1 = fam1[0][which][j]
                out.append((aff(v0, v1), aff(v0, v1), 1, "%s%d" % (name, j + 1)))
            else:
                vals0 = sorted(l[which][j] for l in fam0); vals1 = sorted(l[which][j] for l in fam1)
                st = vals0[1] - vals0[0]
                out.append((aff(vals0[0], vals1[0]), aff(vals0[-1], vals1[-1]), st, "%s%d" % (name, j + 1)))
    return out


def fam_sizes(r, a):
    if r == 3:
        return [("A", a), ("B", a), ("C", a), ("T1", 1), ("T2", 1), ("T3", 1)]
    if r == 4:
        return [("A", a), ("B", a), ("C", a + 1), ("T1", 1), ("T2", 1), ("T3", 1)]
    return [("A", a + 1), ("B", a + 1), ("C", a), ("T1", 1), ("T2", 1), ("T3", 1)]


def fix_order(r, legs_by_family):
    pass


if __name__ == "__main__":
    r = int(sys.argv[1])
    # rule5 emits A,B,C interleaved per u for r = 3; reorder there
    for which, title in ((0, "numbers"), (1, "labels")):
        ps = pieces(r, which)
        ps.sort(key=lambda p: (p[0][0] * 10 ** 6 + p[0][1]))
        print(title + ":")
        line = []
        prev_end = (0, 0)
        ok = True
        k = 0
        while k < len(ps):
            lo, hi, st, nm = ps[k]
            if st == 2 and k + 1 < len(ps) and ps[k + 1][2] == 2:
                lo2, hi2, _, nm2 = ps[k + 1]
                line.append("[%s, %s] %s+%s" % (s(lo), s(max(hi, hi2)), nm, nm2))
                if lo2 != (lo[0], lo[1] + 1): ok = False
                end = max(hi, hi2)
                k += 2
            else:
                line.append(("%s %s" % (s(lo), nm)) if lo == hi else "[%s, %s] %s" % (s(lo), s(hi), nm))
                end = hi
                k += 1
            if lo != (prev_end[0], prev_end[1] + 1):
                ok = False
            prev_end = end
        print("  " + "; ".join(line))
        print("  consecutive and ending at m:", ok and prev_end == (15, 5 * r))
