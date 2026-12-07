"""Coverage map of the window 4m+3 <= k <= 6m+4 by the explicit families of this folder.
Each block is built and checked from the definition (core.check).
Usage: python3 coverage.py M [check]  -> map for m <= M (check=1 re-checks every block)."""
import sys
from even import E_legs
from r3 import R3_legs
from core import check

def families(m, k):
    """Return (name, legs) for the first explicit family covering (m, k), else None."""
    j = k - 4*m - 2
    if 1 <= j <= 2*m+2 and j % 2 == 0:
        return 'E', E_legs(m, j//2)
    if k == 6*m+3:
        return 'R3', R3_legs(m)
    try:
        from odd import odd_family
        r = odd_family(m, k)
        if r: return r
    except ImportError:
        pass
    return None

if __name__ == '__main__':
    M = int(sys.argv[1]); chk = len(sys.argv) > 2 and sys.argv[2] == '1'
    miss = []; bad = []; tot = 0
    for m in range(1, M+1):
        row = ''
        for k in range(4*m+3, 6*m+5):
            r = families(m, k); tot += 1
            if r is None: row += '.'; miss.append((m, k)); continue
            name, legs = r
            if chk and not check(m, k, legs): bad.append((m, k, name)); row += '!'; continue
            row += name[0]
        print(f"{m:3d} {row}")
    print(f"cases {tot}, uncovered {len(miss)}, failed checks {bad}")
