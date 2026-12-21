"""Open triples (L = 1 mod 3, a, b >= 1, |a-b| odd or >= 4) covered by families1 (R3, R4, F1) or by the two-port
bases of gen2.py.  Usage: python3 coverage2.py AMAX LMAX  (counts triples with a, b <= AMAX, both orders)"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'families1'))
from gen import chain_lines
import gen2
def old(a, b, L): return chain_lines(a, b, L) is not None or chain_lines(b, a, L) is not None
def r3(a, b, L):  # family R3 of families1 alone (L = 1, or L = 7, 13 mod 15: every a, b)
    return L == 1 or L % 15 in (7, 13)
def new(a, b, L):
    if (a, b, L) in gen2.FIXED or (b, a, L) in gen2.FIXED: return True
    return any((a >= a0 and b >= b0) or (b >= a0 and a >= b0) for _, a0, b0 in gen2.bases(L))
if __name__ == "__main__":
    AM, LM = int(sys.argv[1]), int(sys.argv[2]); tot = c_old = c_any = 0; miss = {}
    for L in range(1, LM + 1, 3):
        for a in range(1, AM + 1):
            for b in range(1, AM + 1):
                if not gen2.is_open(a, b, L): continue
                tot += 1; o = old(a, b, L); c_old += o
                if o or new(a, b, L): c_any += 1
                else: miss.setdefault(L, []).append((a, b))
    print("open: %d; families1: %d; families1 + two-port bases: %d; uncovered: %d" % (tot, c_old, c_any, tot - c_any))
    r3new = sum(1 for L in range(1, LM + 1, 3) for a in range(1, AM + 1) for b in range(1, AM + 1)
                if gen2.is_open(a, b, L) and (r3(a, b, L) or new(a, b, L)))
    print("R3 + two-port bases alone (no R4, no F1): %d" % r3new)
    outside = sorted({L for L in range(1, LM + 1, 3) for a in range(1, AM + 1) for b in range(1, AM + 1)
                      if gen2.is_open(a, b, L) and not (r3(a, b, L) or new(a, b, L))})
    print("  L where R3 + two-port bases miss a triple:", outside)
    for L in miss:   # in the class L = 19 (mod 60): uncovered = open with a, b both even or odd < d, d = (L-1)/6
        d = (L - 1) // 6
        U = lambda t: t % 2 == 0 or t < d
        pred = sorted((a, b) for a in range(1, AM + 1) for b in range(1, AM + 1) if gen2.is_open(a, b, L) and U(a) and U(b))
        print("  L=%d: uncovered set equals {a, b in U(L)}: %s" % (L, pred == sorted(miss[L])))
    for L in miss: print("  L=%d (mod 12: %d, mod 60: %d): %d uncovered, first %s" % (L, L % 12, L % 60, len(miss[L]), miss[L][:8]))
