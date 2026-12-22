# nothroat.py N : trees on N nodes, deg v >= 3, with no throat line with v on slot 0: how many, by deg v, number of leaves not on v, legs of exactly 2 nodes, diameter part
import sys; from collections import Counter
sys.path.insert(0,'../w3'); from plant import trees,parse
from prof import code
n=int(sys.argv[1]); H=set(l.split()[1] for l in open('out/a%d'%n) if l[0]=='H')
C=Counter();F=Counter();ex={}
for t in trees(n):
    ch=parse(t)
    if len(ch[0])<3: continue
    par=[-1]*n
    for u in range(n):
        for w in ch[u]: par[w]=u
    L=[y for y in range(1,n) if not ch[y] and par[y]]
    def leg(y):
        k=1
        while par[y] and len(ch[par[y]])==1: y=par[y]; k+=1
        return k
    l=[leg(y) for y in L]; two=sum(x==2 for x in l); one=sum(x==1 for x in l)
    ok=code(ch,0,0) in H
    for key in [('degv',len(ch[0])),('legs of 2',two),('leaves of v',sum(not ch[c] for c in ch[0])),('shortest leg',min(l) if l else 0),('inner leaves',one)]:
        C[key]+=1
        if not ok: F[key]+=1; ex.setdefault(key,t)
for k in sorted(C): print(n,k,'%d of %d without'%(F[k],C[k]),ex.get(k,''))
