"""Find (CP-SAT) and store the base blocks for even m: class C_m(n) for N0 <= n < 3N0+3 (n = 0 mod 3),
and direct blocks for the k the rule does not reach."""
import sys, json
from solve4 import solve
from core import check, is_split
from even import needed, BASEFILE, load
m = int(sys.argv[1]); TL = float(sys.argv[2]) if len(sys.argv) > 2 else 300
B = load(); b = B.get(str(m), {})
# N0: least n = 0 mod 3 with C_m(n) nonempty (first try from the bottom)
N0 = b.get('N0')
if N0 is None:
    n = (5*m//2 + 1 + 2)//3*3
    while True:
        r = solve(m, n - m//2, splits=[n], time=TL)
        print("try N0", n, "->", "found" if isinstance(r, list) else r, flush=True)
        if isinstance(r, list): break
        n += 3
    N0 = n; b = {'N0': N0, 'C': {str(n): r}, 'direct': {}}
direct, base = needed(m, N0)
for n in base:
    if str(n) in b['C']: continue
    r = solve(m, n - m//2, splits=[n], time=TL)
    print("C", m, n, "found" if isinstance(r, list) else r, flush=True)
    assert isinstance(r, list) and check(m, r) and is_split(r, n)
    b['C'][str(n)] = r; B[str(m)] = b; json.dump(B, open(BASEFILE, 'w'))
for k in direct:
    if str(k) in b['direct']: continue
    r = solve(m, k, time=TL)
    print("direct", m, k, "found" if isinstance(r, list) else r, flush=True)
    assert isinstance(r, list) and check(m, r)
    b['direct'][str(k)] = r; B[str(m)] = b; json.dump(B, open(BASEFILE, 'w'))
B[str(m)] = b; json.dump(B, open(BASEFILE, 'w'))
print("done m =", m, "N0 =", N0, "base n:", base, "direct k:", direct)
