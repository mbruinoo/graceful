import sys, itertools
from psat import solve
J, MM, secs = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
for bs in itertools.combinations_with_replacement(range(0, MM + 1), J):
    bs = list(bs)
    r = solve(bs, secs)
    print(bs, r if r is None or r == "UNKNOWN" else r, flush=True)
