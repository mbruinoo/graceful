# peelid.py : is "delete the tips of B and C of lab_d(a, b) and close up" equal to lab_d(a, b-1) (same leg order),
# possibly mirrored x -> m-x?  And what is the path left at b = 0?
import sys
from blockrule import lab0, lab2, lab3, lab1, edges_of
from spiderrule import compress
LABS = {0: lab0, 1: lab1, 2: lab2, 3: lab3}
for d in (0, 1, 2, 3):
    lab = LABS[d]; res = {}
    for a in range(1, 16):
        for b in range(1, 16):
            K, legs = lab(a, b); m = a + 2 * b + d
            gone = [legs[1][-1], legs[2][-1]]
            E, r = compress(edges_of(K, legs), gone)
            legs2 = [[r[x] for x in L if x not in gone] for L in legs]; K2 = r[K]
            if b - 1 >= 1:
                Kt, lt = lab(a, b - 1); m2 = m - 2
                same = (K2 == Kt and legs2 == lt)
                mir = (m2 - K2 == Kt and [[m2 - x for x in L] for L in legs2] == lt)
                key = 'same' if same else 'mirror' if mir else 'other'
            else:
                key = 'b=1->path'
            res[key] = res.get(key, 0) + 1
    print('d =', d, res)
# the path left at b = 0, d = 2 (A + centre + C1 C2), d = 3 (A + centre + C1 C2 C3), d = 0 (A + centre)
for d in (0, 2, 3):
    for a in (4, 5):
        K, legs = LABS[d](a, 1); gone = [legs[1][-1], legs[2][-1]]
        E, r = compress(edges_of(K, legs), gone)
        print('d', d, 'a', a, 'path after last BC peel:', [r[x] for x in legs[0][::-1]], r[K], [r[x] for x in legs[2][:-1]])
