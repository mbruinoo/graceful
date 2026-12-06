# identity.py -- checks the downward-length identity on stored and new cores.
# For core data with every core leaf on the hub's side: the leaves whose coordinate is below their
# hub's coordinate have total length exactly A*J*(J-1)/8 (any q).  Also reports the general value.
import json, sys, glob
from fractions import Fraction as Fr
import core as C

def down(J, A, q, core):
    dn = 0; nopp = 0
    for path, leaves, d in core:
        h = path[-1]
        for same, x in leaves:
            if same and x < h:
                dn += h - x
            nopp += (not same)
    return dn, nopp

def load(paths):
    for p in paths:
        for line in open(p):
            line = line.strip()
            if not line: continue
            D = json.loads(line)
            core = [(list(pp), [(bool(s), x) for s, x in lv], d) for pp, lv, d in D["core"]]
            yield D["J"], D["A"], D["q"], core, p

if __name__ == "__main__":
    files = sys.argv[1:] or sorted(glob.glob("../stems3/certs_*.jsonl")) + ["../../referee_stems_M/certs_A3q1_mixed.jsonl"]
    n_same = n_ok = 0
    for J, A, q, core, p in load(files):
        if C.hyp(J, A, q, core) != "ok":
            print("not a core", p, J); continue
        dn, nopp = down(J, A, q, core)
        if nopp == 0:
            n_same += 1
            n_ok += Fr(dn) == Fr(A * J * (J - 1), 8)
            if Fr(dn) != Fr(A * J * (J - 1), 8): print("MISMATCH", p, J, A, q, dn)
    print("cores with all leaves on hub side:", n_same, "identity holds:", n_ok)


def predicted(J, A, q, core):
    """General downward length (any opposite leaves): 4 Dn = A J (J-1)/2 + g + Z, where for even A
    g = A J n - n(n-1)/2, Z = X - 3 Hopp (X = sum of opposite-leaf coordinates, Hopp = sum of their hubs);
    for odd A g = n((A+2)J - 4) - n(n-1)/2, Z = Y - 3 Hopp (Y = sum of opposite-leaf coordinates)."""
    n = X = H = 0
    for path, leaves, d in core:
        for same, x in leaves:
            if not same:
                n += 1; X += x; H += path[-1]
    g = A * J * n - Fr(n * (n - 1), 2) if A % 2 == 0 else n * ((A + 2) * J - 4) - Fr(n * (n - 1), 2)
    return (Fr(A * J * (J - 1), 2) + g + X - 3 * H) / 4


def check_all(files):
    tot = good = 0
    for J, A, q, core, p in load(files):
        if C.hyp(J, A, q, core) != "ok":
            continue
        tot += 1
        good += down(J, A, q, core)[0] == predicted(J, A, q, core)
    return tot, good
