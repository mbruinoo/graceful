"""Two-mark requests: root on slot t (allowed by balance) and one more node u at an end of its own side
(outer end = place 0, inner end = last place, next to the gap).  How many such requests have a line?  SAT, each
found line checked from the definition.  Usage: twomark.py n k seed"""
import sys,random
sys.path.insert(0,'.')
from gen3 import rand
from balance3 import allowed,feasible
from brk import parse,sides
from satline import solve
n,k,seed=map(int,sys.argv[1:4]); R=random.Random(seed)
tot=ok=0; byk={}
for _ in range(k):
    nm=rand(n,R); par,dep=parse(nm); deg=[0]*n
    for v in range(1,n): deg[v]+=1; deg[par[v]]+=1
    for t in allowed(nm):
        for u in range(1,n):
            for end in (0,1):
                m=sides(nm)[dep[u]%2]
                if not feasible(nm,{0:t,u:(0 if end==0 else m-1)}): continue
                r=solve(nm,t,mark=(u,end)); kind='leaf' if deg[u]==1 else ('leafnbr' if any(deg[w]==1 and (par[w]==u or par[u]==w) for w in range(n) if w!=0) else 'other')
                tot+=1; ok+=bool(r); a=byk.setdefault(kind,[0,0]); a[0]+=1; a[1]+=bool(r)
    print('#',nm,tot,ok,flush=True)
print('n',n,'branches',k,'requests',tot,'with a line %.1f%%'%(100*ok/tot),{k:'%d/%d'%(v[1],v[0]) for k,v in byk.items()})
