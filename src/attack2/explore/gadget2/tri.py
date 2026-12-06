from collections import Counter
def F(p, q):
    return Counter([2*s*v for v in range(1, p+1) for s in (1, -1)] + [s*(2*v-1) for v in range(1, q+1) for s in (1, -1)])
def tri(p, q):
    n = 2*p + 2*q
    rho = {}
    for x in range(1, p+1):
        rho[x] = 3*x; rho[n+1-x] = n+1-3*x
    if any(not (1 <= y <= n) for y in rho.values()) or len(set(rho.values())) < 2*p: return None
    rest = sorted(set(range(1, n+1)) - set(rho.values()))
    for x, y in zip(range(p+1, p+2*q+1), rest): rho[x] = y
    return rho
for p in range(0, 12):
    print(p, "".join("Y" if (r := tri(p, q)) and Counter(r[x]-x for x in r) == F(p, q) else "." for q in range(1, 25)))
