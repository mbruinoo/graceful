"""Theorem A (nested centred rows): build a centre-0 growth placement of B(M_1..M_J) when
 (i) J odd and exactly one size value has odd multiplicity (min size >= 2 if J = 3 mod 4, J >= 7), or
 (ii) J = 0 mod 4 or J = 6, and every size value has even multiplicity.
Base: S(J,2,v_min) from README §20; blocks inserted at the seam (2J, J) (J=3: (5,2); J=6: (10,4)), written (p, tau).
Every output is checked against the definition by check.py."""
import random, sys, itertools
from collections import Counter
from bases import thm203
from ublocks import full, punct
import os
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'allJ'))
from coord_allj import stems as fam_stems
from check import check_banana

def base(J, M):
    if J in (3, 6): return thm203(J, M), ((5, 2) if J == 3 else (10, 4))
    return fam_stems(J, M), (2 * J, J)

def eligible(J, Ms):
    c = Counter(Ms); odd = [v for v in c if c[v] % 2]
    if J % 2 == 1:
        return len(odd) == 1 and min(Ms) >= (2 if (J % 4 == 3 and J >= 7) else 1)
    if J % 4 == 0 or J == 6:
        return not odd and min(Ms) >= 1
    return False

def build(J, Ms):
    assert eligible(J, Ms)
    c = Counter(Ms); vals = sorted(c, reverse=True)           # v_1 > ... > v_r
    N = list(itertools.accumulate(c[v] for v in vals))      # N_j
    st, (p, tau) = base(J, vals[-1]); cshift = p - tau        # offset J
    assert cshift == J
    # chain of shift sets U_j; hub with shift t gets size v_j for t in U_j \ U_{j-1}
    def U(n): return full((n - 1) // 2) if n % 2 else punct(n // 2)
    stems = {h - J: [x, h, list(L)] for x, h, L in st}      # shift -> stem
    assert sorted(stems) == sorted(t for t, _, _ in U(J))
    for j in range(len(vals) - 1):
        blk = U(N[j]); q = vals[j] - vals[j + 1]; k = len(blk)
        for _ in range(q):                                   # insert one block at seam (p, tau)
            for s in stems.values():
                s[0] = s[0] + k if s[0] > p else s[0]
                s[2] = [l + k if l > p else l for l in s[2]]
            for t, sg, pi in blk:
                stems[t][2].append(p + pi)
    return [tuple(s) for s in stems.values()]

if __name__ == "__main__":
    random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    n = 0
    # exhaustive: all eligible multisets with sizes <= S for small J
    for J, S in [(3, 9), (4, 8), (5, 7), (6, 6), (7, 6), (8, 5), (9, 4), (11, 3), (12, 3), (13, 3)]:
        for Ms in itertools.combinations_with_replacement(range(1, S + 1), J):
            if eligible(J, list(Ms)):
                st = build(J, list(Ms)); e = check_banana(list(Ms), st); assert e is None, (J, Ms, e); n += 1
    print("exhaustive small cases passed:", n)
    # random: J up to 61, sizes up to 40
    m = 0
    for J in range(3, 62):
        if J % 4 == 2 and J != 6: continue
        for _ in range(40):
            # random eligible multiset: pick values with even multiplicities, plus one odd class if J odd
            while True:
                Ms = []
                r = random.randint(1, 6); mult = []
                rem = J
                vals = random.sample(range(1, 41), min(r, 40))
                Ms = []
                for i, v in enumerate(vals):
                    if rem <= 0: break
                    k = rem if i == len(vals) - 1 else random.randint(0, rem)
                    Ms += [v] * k; rem -= k
                if len(Ms) == J and eligible(J, Ms): break
            st = build(J, Ms); e = check_banana(Ms, st); assert e is None, (J, Ms, e); m += 1
    print("random cases passed:", m)
