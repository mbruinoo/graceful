import sys
from famlib import *
P = int(sys.argv[1]); Q = int(sys.argv[2])
types = []
for f in sys.argv[3:]:
    types += [parse(l) for l in open(f)]
sols = [(T, solve_type(T)) for T in types]
cov = {}
for p in range(0, P+1):
    for q in range(1, Q+1):
        for idx, (T, s) in enumerate(sols):
            if len([f for f in s[2] if f < T[0]]) > 1: continue
            L = lengths(T, p, q, s)
            if L:
                tau, typ = build(T, L, p, q)
                assert check_F(unfold(tau, typ), p, q), (T, p, q, L)
                cov[p, q] = idx; break
print("extra-free counts:", sorted(set(len([f for f in s[2] if f < T[0]]) for T, s in sols)))
for q in range(Q, 0, -1):
    print("%3d " % q + "".join("#" if (p, q) in cov else "." for p in range(0, P+1)))
print("    " + "".join(str(p % 10) for p in range(0, P+1)))
print("uncovered:", [(p, q) for p in range(P+1) for q in range(1, Q+1) if (p, q) not in cov][:80])
