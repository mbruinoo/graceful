# brute force least number of leaves a for b legs of length L at offset m (leaves fill unused labels)
import sys, itertools
def legs_in(lo,hi,L):
    out=[]
    def ext(leg,last):
        if len(leg)==L:
            lab=frozenset(leg); ln=[leg[0]]+[abs(leg[i]-leg[i+1]) for i in range(L-1)]
            out.append((tuple(leg),lab,frozenset(ln))); return
        for y in range(lo,hi+1):
            if y in leg: continue
            d=abs(y-leg[-1])
            if lo<=d<last: ext(leg+[y],d)
    for x in range(lo,hi+1): ext([x],x)
    return out
def exists(m,a,b,L):
    lo,hi=m+1,m+a+L*b
    legs=legs_in(lo,hi,L)
    # leaf lemma: need disjoint legs with union labels == union lengths
    def dfs(i,k,labs,lens):
        if k==b: return labs==lens
        for j in range(i,len(legs)):
            l,A,B=legs[j]
            if A&labs or B&lens: continue
            if dfs(j+1,k+1,labs|A,lens|B): return True
        return False
    return dfs(0,0,frozenset(),frozenset())
for L,b,M in [(3,1,6),(3,3,3),(4,1,6),(4,3,3)]:
    for m in range(0,M+1):
        if b>2*m+1: continue
        a=0
        while not exists(m,a,b,L): a+=1
        print(f'L={L} b={b} m={m}: least a={a}  2m+1-b={2*m+1-b}', 'OK' if a==2*m+1-b else 'DIFF')
