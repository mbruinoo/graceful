"""For the cases with no fixed-offset pattern: one pattern per class of N modulo L, every number
a0 + s*(N-N0)/L.  Needs the output of `scan list 28 40` for those cases.
usage: residues.py DIR list-file"""
import sys, json, collections
from rests import name
from verify import full_check

d = sys.argv[1]
rs = {c["id"]: c for c in json.load(open(d + "/rests.json"))}
sols = collections.defaultdict(list)
for ln in open(d + "/" + sys.argv[2]):
    p = ln.split(); sols[(int(p[1]), int(p[2]))].append(tuple(map(int, p[4:])))

def pattern(i, k0, L):
    """a pattern through the class of k0 mod L, or None"""
    c = rs[i]
    for a in sols[(i, k0)]:
        for b in sols[(i, k0 + L)]:
            s = [y - x for x, y in zip(a, b)]
            if not all(0 <= t <= L for t in s): continue
            def at(j):
                v = [x + t * j for x, t in zip(a, s)]
                return full_check(c, k0 + L * j, v[0], v[1:])
            if all(at(j) for j in list(range(2, 12)) + [40, 200]):
                return (a, s)

for i in sorted({i for i, _ in sols}):
    for L in (1, 2, 3, 4, 5, 6):
        got = {k0: pattern(i, k0, L) for k0 in range(28, 28 + L)}
        if all(got.values()):
            print(name(rs[i]), ": one pattern in each class mod", L)
            for k0, (a, s) in got.items():
                N0 = rs[i]["r"] + k0
                def show(x, t):
                    if t == 0: return str(x)
                    if t == L: return "N" if x == N0 else "N-%d" % (N0 - x)
                    off = x * L - t * N0
                    return "(%s%+d)/%d" % ("N" if t == 1 else "%dN" % t, off, L) if off else "%sN/%d" % (t if t > 1 else "", L)
                print("     N = %d mod %d: " % (N0 % L, L), " ".join(show(x, t) for x, t in zip(a, s)))
            break
    else:
        print(name(rs[i]), ": no pattern with L <= 6")
