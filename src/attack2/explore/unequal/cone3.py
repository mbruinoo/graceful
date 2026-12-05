"""J=3: which (A,B,C) are reached from a base beta=(b1,b3,b4) (hubs labelled 1,3,4) with seams at
offsets 3 and 2, by inserting atoms (hub1,hub3,hub4) += (0,1,0),(1,0,2) [offset 3], (1,1,0),(2,0,1) [offset 2]."""
import itertools, sys
def reach(x, y, z):
    if min(x, y, z) < 0: return False
    for a in range(z // 2 + 1):
        d = z - 2 * a; L = a + 2 * d
        if x - y <= L <= x: return True
    return False
bases = [(1, 3, 1), (2, 2, 1), (1, 2, 3)]
N = int(sys.argv[1])
unc = []
for A in range(1, N + 1):
    for B in range(1, A + 1):
        for C in range(1, B + 1):
            ok = False
            for (b1, b3, b4) in bases:
                for (s1, s3, s4) in set(itertools.permutations((A, B, C))):
                    if reach(s1 - b1, s3 - b3, s4 - b4): ok = True; break
                if ok: break
            if not ok: unc.append((A, B, C))
print(len(unc), unc[:60])
