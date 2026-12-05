import itertools, json, sys
from seamsat import solve
J = int(sys.argv[1]); MM = int(sys.argv[2]); offs = [list(map(int, o.split(','))) for o in sys.argv[3:]]
out = []
for o in offs:
    for bs in itertools.product(range(MM + 1), repeat=J):
        if list(bs) != sorted(bs): pass
        r = solve(list(bs), None, o, 15)
        if r and r != "UNKNOWN": out.append(r[0])
json.dump(out, open("bases%d.json" % J, "w"))
print(len(out))
