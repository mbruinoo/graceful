# mkcore.py: turn an R_J-style solution (pairs with shifts, Q, B = B0) into a BP_J solution and an
# A = 3 core, and verify it (bp3 checker check_bp + the independent tree checker treechk.py).
import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "../bp3"))
from bp import check_bp, to_core
from bq import w0
from treechk import check as tcheck


def build(J, prs, Q):
    """prs: list of (b, l, t) covering the pairs incl. (1,2) and (6,.)."""
    part = {t: [b, l] for b, l, t in prs}
    assert len(part) == len(prs), "repeated shift"
    part[0] = [3, 4, 5]; part[1] = [Q]
    w = {t: w0(J, p[0]) for t, p in part.items()}
    r = check_bp(J, part, w)
    if r is not True: return None, r
    return to_core(J, part, w), True


def verify(J, prs, Q, Ms=range(2, 7)):
    C, r = build(J, prs, Q)
    if C is None: return False, r
    for M in Ms:
        v = tcheck(C, M)
        if v is not True: return False, f"tree M={M}: {v}"
    return True, C
