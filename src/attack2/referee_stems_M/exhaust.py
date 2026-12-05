"""Exhaustive small-case test of the Core Lemma.
For given J, A, q enumerate ALL core data satisfying (T),(B),(S),(K) (every
per-stem split of the q leaves into same/opposite side, so sigma*J and tau*J
range over all integers, not just multiples of J), up to permuting stems.
For each: compare (O) with the direct check at M = q (R = 0, deltas unused);
then for every assignment of the first middle row to the stems (delta := slot - c_A)
compare (P and O) with the direct check at M = q+1..q+3.
Usage: python3 -B exhaust.py J A q [maxcores]"""
import sys, os, itertools
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lemma import hypotheses, construct, direct_check, side_top

def enum_cores(J, A, q, svec):
    hub_top = side_top(A)
    ntop = sum(1 for k in range(1, A + 1) if side_top(k))
    sJ = sum(svec)
    tJ = J * ntop + sum(s if hub_top else q - s for s in svec)
    bJ = J * (A + q) - tJ
    kJ = J * (A + q) - sJ
    utop, ubot, ucol, uslen = set(), set(), set(), set()
    out = []
    stems = []
    def leaves_rec(i, c, s, j, leaves, prev_same, prev_opp):
        if j == q:
            stems.append((list(c[1:]), list(leaves)))
            stem_rec(i + 1); stems.pop(); return
        same = j < s
        ltop = hub_top if same else not hub_top
        pool = range(0, tJ) if ltop else range(1, bJ + 1)
        used = utop if ltop else ubot
        lo = prev_same if same else prev_opp
        for cf in pool:
            if cf <= lo or cf in used: continue
            if same:
                L = abs(c[A] - cf)
                if L > sJ or L in uslen: continue
                used.add(cf); uslen.add(L)
                leaves.append((True, cf))
                leaves_rec(i, c, s, j + 1, leaves, cf, prev_opp)
                leaves.pop(); used.discard(cf); uslen.discard(L)
            else:
                C = c[A] + cf
                if C >= kJ or C in ucol: continue
                used.add(cf); ucol.add(C)
                leaves.append((False, cf))
                leaves_rec(i, c, s, j + 1, leaves, prev_same, cf)
                leaves.pop(); used.discard(cf); ucol.discard(C)
    def path_rec(i, c):
        k = len(c)
        if k == A + 1:
            leaves_rec(i, c, svec[i], 0, [], -1, -1); return
        top = side_top(k)
        pool = range(0, tJ) if top else range(1, bJ + 1)
        used = utop if top else ubot
        for x in pool:
            if x in used: continue
            if k == 1 and i > 0 and svec[i] == svec[i - 1] and x < stems[i - 1][0][0]: continue
            C = c[-1] + x
            if C >= kJ or C in ucol: continue
            used.add(x); ucol.add(C); c.append(x)
            path_rec(i, c)
            c.pop(); used.discard(x); ucol.discard(C)
    def stem_rec(i):
        if i == J:
            out.append([(p[:], lv[:]) for p, lv in stems]); return
        path_rec(i, [0])
    stem_rec(0)
    return out, Fraction(tJ, J), Fraction(bJ, J), sJ, tJ, bJ

def main():
    J, A, q = map(int, sys.argv[1:4])
    hub_top = side_top(A)
    stats = dict(cores=0, O=0, agreeM0=0, disagree=0, Pcand=0, P=0, Pfail=0, nonP_ok=0, full=0)
    show = len(sys.argv) > 4
    for svec in itertools.combinations_with_replacement(range(q + 1), J):
        cores, tau, beta, sJ, tJ, bJ = enum_cores(J, A, q, list(svec))
        for core in cores:
            stats["cores"] += 1
            d0 = [(p, lv, 0) for p, lv in core]
            f = hypotheses(J, A, q, tau, beta, d0)
            assert not (set(f) - {"P", "O"}), f
            O = "O" not in f
            stats["O"] += O
            m, e, _ = construct(J, A, q, tau, beta, d0, q)
            r = direct_check(J, A, q, m, e)
            if (r is None) != O:
                stats["disagree"] += 1; print("DISAGREE M=q", svec, core, f, r)
            row = list(range(tJ, tJ + J)) if hub_top else list(range(bJ + 1, bJ + J + 1))
            for perm in itertools.permutations(row):
                dl = [(p, lv, perm[i] - p[-1]) for i, (p, lv) in enumerate(core)]
                if any(x <= 0 for _, _, x in dl): continue
                stats["Pcand"] += 1
                f2 = hypotheses(J, A, q, tau, beta, dl)
                good = not f2
                stats['full'] += good
                if good and show: print('FULL', 'tauJ', tJ, 'sigmaJ', sJ, dl)
                stats["P"] += ("P" not in f2)
                for M in range(q + 1, q + 4):
                    m, e, _ = construct(J, A, q, tau, beta, dl, M)
                    r = direct_check(J, A, M, m, e)
                    if good and r is not None:
                        stats["Pfail"] += 1; print("SOUNDNESS FAIL", J, A, q, M, dl, r)
                    if not good and r is None:
                        stats["nonP_ok"] += 1; print("valid without hyps", J, A, q, M, dl, f2)
    print(J, A, q, stats)

main()
