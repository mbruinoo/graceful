# ee_thmB_more.py -- further exhaustive ranges for Theorem B (same build and checker as ee_thmB.py)
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from ee_thmB import build, vectors
from ee_lib import core_A4, core_hyp_A4, check_tree
tb = tx = 0
for J, H in [(5, 14), (7, 9), (9, 6), (11, 5), (13, 5)] + [(J, 3) for J in range(25, 34, 2)] + [(J, 4) for J in (17, 19, 21)]:
    st = core_A4(J); assert core_hyp_A4(J, st) is True
    nb = nx = 0
    for v in vectors(J, H):
        E, used = build(J, list(v), st)
        if E is None: nx += 1; continue
        assert check_tree(J, 4, list(v), E) is True, (J, v); nb += 1
    print("J=%d sizes 2..%d: built+checked %d, excluded %d" % (J, H, nb, nx), flush=True); tb += nb; tx += nx
print("total built+checked", tb, "excluded", tx)
