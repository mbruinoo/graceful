import pickle,sys
from collections import Counter, defaultdict
level=pickle.load(open('levels_9.pkl','rb'))
def adj(pos):
    m=len(pos); A=defaultdict(list)
    for i,p in enumerate(pos): A[p].append(p+i+1); A[p+i+1].append(p)
    return A
def canon(pos):
    A=adj(pos); n=len(pos)+1
    # centre(s)
    deg={v:len(A[v]) for v in range(n)}; L=[v for v in range(n) if deg[v]<=1]; rem=n
    while rem>2:
        rem-=len(L); N=[]
        for v in L:
            for w in A[v]:
                deg[w]-=1
                if deg[w]==1: N.append(w)
            deg[v]=0
        L=N
    def enc(v,p): return '('+''.join(sorted(enc(w,v) for w in A[v] if w!=p))+')'
    return min(enc(c,-1) for c in L)
def cross(pos):
    iv=[(p,p+i+1) for i,p in enumerate(pos)]; c=nst=0
    for i in range(len(iv)):
        for j in range(i):
            a,b=iv[j]; x,y=iv[i]   # i longer
            if (a<x<b<y) or (x<a<y<b): c+=1
            elif x<=a and b<=y: nst+=1
    return c,nst
for m in range(4,10):
    P=[p for p in level if len(p)==m]
    tmin=defaultdict(lambda:99); 
    for p in P:
        t=canon(p); tmin[t]=min(tmin[t],level[p])
    print('m',m,'trees',len(tmin),'tree min level',sorted(Counter(tmin.values()).items()))
    by=defaultdict(list)
    for p in P: by[level[p]].append(cross(p))
    for l in sorted(by):
        v=by[l]; print('   level',l,'count',len(v),'mean crossing %.2f nested %.2f'%(sum(x for x,_ in v)/len(v),sum(y for _,y in v)/len(v)), 'min/max cross',min(x for x,_ in v),max(x for x,_ in v))
# stuck at m=7: show; distinguish no-removal-at-all vs removal leads to stuck
import itertools
sys.path.insert(0,'.')
P=[p for p in level if len(p)==7 and level[p]==99]
for p in P: print([(q,q+i+1) for i,q in enumerate(p)], canon(p))
