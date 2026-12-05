import sys, itertools
from seamsat import solve, seams
hubs = list(map(int, sys.argv[1].split(','))); offs = list(map(int, sys.argv[2].split(',')))
MM = int(sys.argv[3]); secs = float(sys.argv[4])
for bs in itertools.product(range(MM + 1), repeat=len(hubs)):
    r = solve(list(bs), hubs, offs, secs)
    if r is not None:
        print(bs, r, seams(r[0]) if r != "UNKNOWN" else "", flush=True)
print("done", hubs, offs, MM)
