import sys,random
from zz2 import *
from itertools import combinations_with_replacement
def parts(tot,k,mn=1):
    if k==1:
        if tot>=mn: yield (tot,)
        return
    for x in range(mn,tot//k+1):
        for r in parts(tot-x,k-1,x): yield (x,)+r
mode=sys.argv[1]
if mode=='all':
    K,N=int(sys.argv[2]),int(sys.argv[3]); dfs=len(sys.argv)>4
    tot=0;bad=[]
    for n in range(K+1,N+1):
        for legs in parts(n-1,K):
            tot+=1
            if build(legs,dfs=dfs,budget=[10**5]) is None: bad.append(legs)
    print('K=%d n<=%d: %d spiders, %d fail; first fails: %s'%(K,N,tot,len(bad),bad[:15]))
