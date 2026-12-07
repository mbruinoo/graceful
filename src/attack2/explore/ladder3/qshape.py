import sys
sys.dont_write_bytecode = True
from qrun import run
def runs(L):
    L = sorted(L); out = []; i = 0
    while i < len(L):
        j = i
        while j+1 < len(L) and L[j+1] == L[j]+1: j += 1
        out.append((L[i], L[j]) if j > i else L[i]); i = j+1
    return out
tl = float(sys.argv[1]); dk = int(sys.argv[2])
for m in map(int, sys.argv[3:]):
    h = m+2 if m % 2 else m+3
    st, v, _ = run(m, h, m+dk, tl, False)
    print(m, h, st, flush=True)
    if v:
        p, q, a, b, c = v
        print("  P:", runs(p)); print("  A:", runs(a))
        print("  (s,p,f):", [(m+1+j, p[j], p[j]+m+1+j) for j in range(2*h)])
