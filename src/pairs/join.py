# is P(T1 joined T2 at v) determined by P(T1), P(T2) and the sizes?
import sys, common as c
nmax = int(sys.argv[1])
P = {}
for n in range(1, nmax + 1):
    T = c.trees(n)
    if n == 1: P[()] = (1,); continue
    P.update(zip(T, c.grids(T)))
seen = {}; seenleaf = {}; found = None; foundleaf = None; conflicts = 0; keys = set()
mono = None; diagrule = None; splits = 0
for n in range(3, nmax + 1):
    for t in c.trees(n):
        k = len(t)
        for mask in range(1, 2 ** k - 1):
            a = tuple(t[i] for i in range(k) if mask >> i & 1)
            b = tuple(t[i] for i in range(k) if not mask >> i & 1)
            ma, mb = c.size(a) - 1, c.size(b) - 1
            key = (ma, P[a], mb, P[b]); splits += 1
            if mono is None and not c.pairs(P[a]) <= c.pairs(P[t]):
                mono = (n, c.name(a), c.name(b), sorted(c.pairs(P[a]) - c.pairs(P[t])))
            if key in seen:
                a0, b0, u0 = seen[key]
                if u0 != P[t]:
                    conflicts += 1; keys.add(key)
                    if found is None: found = (n, (a0, b0, u0), (a, b, P[t]))
                    if foundleaf is None and b == ((),) and b0 == ((),): foundleaf = (n, (a0, b0, u0), (a, b, P[t]))
            else: seen[key] = (a, b, P[t])
def show(f):
    if f is None: return print("  none")
    n, x, y = f
    for a, b, u in (x, y):
        print(f"  n={n}: T1={c.name(a)} T2={c.name(b)}  P(union) has {len(c.pairs(u))} pairs")
    print("  P(T1):", sorted(c.pairs(P[x[0]])), " P(T2):", sorted(c.pairs(P[x[1]])))
    print("  pairs in one union and not the other:", sorted(c.pairs(x[2]) ^ c.pairs(y[2])))
print(f"splits checked to {nmax} nodes: {splits}; conflicting splits {conflicts}, conflicting keys {len(keys)}")
print("smallest pair of joins with equal sets and sizes and different unions:"); show(found)
print("smallest with T2 = one leaf:"); show(foundleaf)
print("first failure of P(T1) inside P(union):", mono)
