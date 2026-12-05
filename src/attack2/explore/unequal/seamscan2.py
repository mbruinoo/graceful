import sys, itertools
from seamsat import solve, seams
J = int(sys.argv[1]); offs = list(map(int, sys.argv[2].split(','))); MM = int(sys.argv[3]); secs = float(sys.argv[4])
for bs in itertools.combinations_with_replacement(range(MM + 1), J):
    r = solve(list(bs), None, offs, secs)
    if r is not None:
        print(bs, r, seams(r[0]) if r != "UNKNOWN" else "", flush=True)
print("done", J, offs, MM, flush=True)
