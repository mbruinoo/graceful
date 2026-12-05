"""Lemma U2 and the hub-shift claims of Theorem A, plus U0 on every seam seen."""
import sys
from core import *

Jmax = int(sys.argv[1]) if len(sys.argv) > 1 else 60
Mmax = int(sys.argv[2]) if len(sys.argv) > 2 else 8
nseam = 0
for J in range(3, Jmax + 1):
    for M in range(1, Mmax + 1):
        try:
            P, (p, tau) = base(J, M)
        except ValueError:
            continue
        assert check(P, [M] * J) is None, (J, M)
        S = seams(P)
        assert (p, tau) in S, (J, M, S)
        assert p - tau == J
        if J not in (3, 6):
            assert (p, tau) == (2 * J, J)
        sh = sorted(s[1] - J for s in P)
        assert sh == sorted(interval(J)), (J, sh)
        for (pp, tt) in S:
            q = sum(1 for s in P if s[0] <= pp)
            assert pp - tt == J - q
            nseam += 1
print("bases ok for J<=%d, M<=%d; U0 held on %d seams" % (Jmax, Mmax, nseam))

# J = 7, Theorem 20.3: any seam of offset 7?
for M in range(1, 30):
    P = th203(7, M)
    assert check(P, [M] * 7) is None
    assert all(p - t != 7 for p, t in seams(P))
print("Th 20.3 J=7: no offset-7 seam, M<=29")
# Family 4 hub sets are never centred intervals
for J in range(10, 400, 4):
    H = fam4_hubs(J)
    assert len(H) == J
    assert sorted(h - J for h in H) != sorted(interval(J)), J
print("Family 4 hub set is not the punctured interval, J=10..398")
# J=3 and J=6: is (2J,J) a seam?
for J in (3, 6):
    for M in range(1, 6):
        print("J=%d M=%d seams:" % (J, M), seams(th203(J, M))[:4], "(2J,J) seam:", (2 * J, J) in seams(th203(J, M)))
