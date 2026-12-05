"""Which B(M_1..M_J) have a LAYERED centre-0 placement: mids are the top J labels and the
mid-hub lengths are the next J lengths (growth is then automatic).
Usage: python3 layered.py J MMAX SECS"""
import sys, itertools
from bsat import solve
def lay(md, x, h, lf, a, b, m):
    J = len(x)
    for i in range(J):
        md.Add(x[i] > m - J); md.Add(a[i] > m - 2 * J)
if __name__ == "__main__":
    J, MM, secs = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
    none, unk, ex = [], [], {}
    for Ms in itertools.combinations_with_replacement(range(1, MM + 1), J):
        Ms = sorted(Ms, reverse=True)
        r = solve(Ms, secs, extra=lay)
        if r is None: none.append(Ms)
        elif r == "UNKNOWN": unk.append(Ms)
        else: ex[tuple(Ms)] = r
    print("J=%d MMAX=%d layered-none=%s unknown=%s" % (J, MM, none, unk))
    for k in list(ex)[:8]: print(k, ex[k])
