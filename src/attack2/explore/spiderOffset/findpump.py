"""Search pumping certificates: for spider S(L,T), a spiral deal plus a gap set G passing check_pump.
Usage: python3 findpump.py "2 2" LMIN LMAX PMAX"""
import sys, subprocess, itertools
from pump import *

def deals(T, L, cap=20000):
    out = subprocess.run(['/tmp/claude-0/spiraldeals'] + T.split() + ['--', str(L), str(cap)], capture_output=True, text=True).stdout
    for line in out.split():
        yield [list(map(int, leg.split(','))) for leg in line.split('|')]

def search(Tlegs, m, PMAX):
    sp, X = deal_from_T(Tlegs, m)
    lo = sorted(X)[: (len(X) + 1) // 2]; A = lo[-1]
    for P in range(1, PMAX + 1):
        for G in itertools.combinations(range(m + 1), P):
            if sum(1 for g in G if g < A) != sum(1 for g in G if g > A): continue
            ok, why = check_pump(Tlegs, m, G)
            if ok: return G
    return None

def verify_iter(Tlegs, m, G, times=6):
    for _ in range(times):
        sp, X = deal_from_T(Tlegs, m)
        if not is_valid_deal([sp] + Tlegs, m): return False
        if not check_pump(Tlegs, m, G)[0]: return False
        Tlegs, m, G = insert(Tlegs, m, G)
    sp, X = deal_from_T(Tlegs, m)
    return is_valid_deal([sp] + Tlegs, m)

if __name__ == "__main__":
    T = sys.argv[1]; t = sum(map(int, T.split()))
    for L in range(int(sys.argv[2]), int(sys.argv[3]) + 1):
        m = L + t; res = None
        for Tl in deals(T, L):
            G = search(Tl, m, int(sys.argv[4]))
            if G is not None: res = (Tl, G); break
        if res:
            print("L=%d m=%d deal T=%s G=%s period=%d iterate-check=%s" % (L, m, res[0], list(res[1]), len(res[1]), verify_iter(res[0], m, res[1])))
        else: print("L=%d m=%d no certificate" % (L, m))
        sys.stdout.flush()
