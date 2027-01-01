# the column survivors on all rooted trees with n nodes, by SAT: every length b can be the free one; some (b,b)
import sys, time, big, common as c
n, part, parts = map(int, sys.argv[1:4])
t0 = time.time(); bad = []; T = c.trees(n)[part::parts]
for t in T:
    L = big.Lab(t); N = L.N
    ok = all(L.ask(b=b) is True for b in range(1, N+1))
    d = any(L.ask(a=b, b=b) is True for b in range(1, N+1))
    a1 = L.ask(a=1) is True
    if not (ok and d and a1): bad.append((c.name(t), ok, d, a1))
    L.sol.delete()
print(f"n={n} part {part}/{parts}: {len(T)} rooted trees, failures {len(bad)} {bad[:3]} [{time.time()-t0:.0f}s]")
