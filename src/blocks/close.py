"""The last ring needs no throat.  Finds one for two comb arms of a and b spine nodes hung on one node at depth 0. usage: close.py a b"""
import sys
a,b=map(int,sys.argv[1:3]);par=[]
for k in (a,b):
    q=-1
    for i in range(k):par.append(q);q=len(par)-1;par.append(q)
m=len(par)
def rec(i,lab,used):
    if i==m:return lab
    q=-1 if par[i]<0 else lab[par[i]]
    for s in range(m):
        d=abs(s-q)
        if s not in lab and d not in used:
            r=rec(i+1,lab+[s],used|{d})
            if r:return r
    return None
print(a,b,'spine nodes and leaves in order, slots',rec(0,[],frozenset()))
