from cover import *
def add(S,l):
    K,L,C,p=parse(l); m0=max(0,3-len(K[0]))
    if L[0]!=m0 or L[p]!=(0 if K[p] else 1): return
    code,orders=codes(K,p)
    for o in orders: S[code].add((tuple(L[u] for u in o),tuple(0 if u in(0,p) else (C[u] if L[u] else 9) for u in o)))
