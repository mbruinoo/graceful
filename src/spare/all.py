# all rooted trees with n nodes (level sequences, Beyer and Hedetniemi), one input line each for spare.cpp
import sys
n = int(sys.argv[1]); L = list(range(1, n+1)); k = 0
while True:
    last, par = {}, []
    for i, l in enumerate(L):
        if i: par.append(last[l-1])
        last[l] = i
    k += 1
    print(f"t{n}.{k}", n-1, *par, 1, n)
    p = next((i for i in range(n-1, -1, -1) if L[i] > 2), None)
    if p is None: break
    q = next(i for i in range(p-1, -1, -1) if L[i] == L[p]-1)
    for i in range(p, n): L[i] = L[i-(p-q)]
