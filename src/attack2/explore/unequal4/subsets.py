# subsets.py -- which sets of distinct hubs can take one inserted row (shift multiset is a displacement
# multiset, DM), for each core with J <= 14. Prints the admissible shift sets by size.
import sys
from itertools import combinations
from lib import *
def run(C, show=True):
    t = sorted(shifts(C)); J = len(t)
    adm = {}
    for N in range(1, J + 1):
        for S in combinations(t, N):
            if sum(S) != 0: continue
            r = dm_solve(list(S))
            assert r != "timeout"
            if r is not None: adm.setdefault(N, []).append(S)
    return t, adm
if __name__ == "__main__":
    Jmax = int(sys.argv[1]) if len(sys.argv) > 1 else 14
    cores = [core_odd(J) for J in range(5, Jmax + 1, 2)]
    cores += [C for J, C in sorted(stored("stems3/certs_A4.jsonl").items()) if J <= Jmax]
    cores += [C for J, C in sorted(stored("a4even/certs_A4even.jsonl").items()) if J <= Jmax]
    for C in cores:
        t, adm = run(C)
        print("J=%d q=%d %s shifts %s" % (C["J"], C["q"], C["src"], t))
        for N in sorted(adm):
            print("   size %d: %d sets %s" % (N, len(adm[N]), adm[N][:4] if len(adm[N]) > 1 or True else ""))
