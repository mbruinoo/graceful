# Which leaf-count profiles (c_0..c_k), c_j = number of leaves hung from even point 2j, occur among hanging patterns?
import sys
from math import comb
exec(open('hang.py').read().split('for k in range')[0])
from collections import Counter
for k in range(1,int(sys.argv[1])+1):
    C=Counter()
    for p in patterns(k):
        c=[0]*(k+1)
        for j in p: c[j]+=1
        C[tuple(c)]+=1
    # test simple necessary conditions on the missing ones
    def comps(n,parts):
        if parts==1: yield (n,); return
        for a in range(n+1):
            for r in comps(n-a,parts-1): yield (a,)+r
    miss=[c for c in comps(k,k+1) if c not in C]
    # candidate rule: point 2j can reach at most min(...) odd points with distinct lengths: c_j <= k always; middle points see each odd length twice
    print('k=%d: %d profiles occur out of %d ways to distribute k leaves; missing %d'%(k,len(C),comb(2*k,k),len(miss)),flush=True)
    if k<=4: print('    missing:',miss)
    # candidate: cap_j = max number of distinct odd lengths available from 2j = max(j, k-j)
    cap=lambda c: all(c[j]<=max(j,k-j) for j in range(k+1))
    bad=[c for c in miss if cap(c)]; print('    missing although every c_j <= max(j,k-j): %d'%len(bad), bad[:6])
