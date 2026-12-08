# fam.py BETA S KMIN KMAX : lines "S<beta>;<s>^<k> edges" for a centre with BETA leaves and k arms of S leaves each.
import sys
b, s, k0, k1 = map(int, sys.argv[1:5])
for k in range(k0, k1 + 1):
    E = []; v = 1
    for _ in range(b): E.append((0, v)); v += 1
    for _ in range(k):
        u = v; E.append((0, u)); v += 1
        for _ in range(s): E.append((u, v)); v += 1
    print(f"S{b};{s}^{k}_n{v}", ' '.join(f"{a}-{c}" for a, c in E))
