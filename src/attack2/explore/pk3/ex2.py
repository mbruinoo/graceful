import sys
from ex1 import data, tmpl
def build(k, x, exc):
    I, need, J, S = data(k)
    P = []
    exh = {}
    for i, j in exc: exh[i] = exh.get(i, 0) + 1
    for i in I:
        for _ in range(need[i] - exh.get(i, 0)): P.append((i, i + tmpl(k, x, i)))
    P += exc
    return P
def chk(k, P):
    I, need, J, S = data(k)
    from collections import Counter
    if Counter(i for i, j in P) != Counter(need): return "hubs"
    if sorted(j for i, j in P) != sorted(J): return "leaves"
    if sorted(i+j for i, j in P) != sorted(S): return "sums"
    return "ok"
def exc_A(k):
    return [(2, (2*k-17)//3), ((k-4)//3, (k+71)//3), ((k+35)//3, (2*k+19)//3), ((2*k+13)//3, (k-7)//3), (k, (k+32)//3)]
if __name__ == "__main__":
    for k in range(22, 400, 12):
        ok = [x for x in range(0, k//4) if chk(k, build(k, x, exc_A(k))) == "ok"]
        print(k, k % 24, ok)
