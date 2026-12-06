import sys
from Ftypes import type_of
from famlib import solve_type
from showfam import fmt
from fold import blocks
def conv(Ty):
    K, tgt, kinds, odd, even = Ty
    kk = tuple(2 if k == 'A' else (0 if s == 1 else 1) for k, s in kinds)
    return (K, tgt, kk, odd, even)
def parse_show(s, n):
    tau = [0]*n; typ = ['']*n
    for tok in s.split():
        k = tok[0]; a, b = tok[1:].split("->")
        if a.startswith("["):
            a1, a2 = map(int, a[1:-1].split("..")); b1, b2 = map(int, b[1:-1].split(".."))
            st = 1 if b2 >= b1 else -1
            for i, x in enumerate(range(a1, a2+1)): tau[x-1] = b1 + st*i; typ[x-1] = k
        else:
            tau[int(a)-1] = int(b); typ[int(a)-1] = k
    return tau, typ
if __name__ == "__main__":
    p, q = int(sys.argv[1]), int(sys.argv[2]); s = sys.argv[3]
    tau, typ = parse_show(s, p+q)
    T = conv(type_of(tau, typ, p, q))
    sol = solve_type(T)
    print(T); print(fmt(T, sol), "free:", sol[2])
