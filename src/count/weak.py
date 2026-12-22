# T on n+1 nodes, v any: is there a leaf y not on v coming off alone in some line?  python3 weak.py n
import sys; from collections import defaultdict; from mono import parse,enc,nodes
n=int(sys.argv[1]); T={}; LT={}
for l in open('out/r%d'%(n+1)):
    t=l.split(); LT.setdefault(t[0],(int(t[2]),int(t[4])))
for l in open('out/r%d'%n):
    t=l.split()
    if int(t[7])==0: continue
    x=parse(t[6])
    for q,_,_ in nodes(x):
        if q[0]: q[0]=False; q[1].append([False,[]]); break
    k=enc(x); T[k]=T.get(k,0)+int(t[13])
z=defaultdict(list);c=defaultdict(int);m={}
for t,(d,L) in LT.items():
    if t=='('+'()'*n+')': continue
    c[min(d,5)]+=1; a=T.get(t,0)
    if a==0: z[d].append((t,L))
    k=min(d,5)
    if k not in m or a<m[k][0]: m[k]=(a,t,L)
    if t.count('(())')*0==0: pass
from an import vleaf
q=[(T.get(t,0),t,L) for t,(d,L) in LT.items() if d>=4 and vleaf(t)==0]
print(n+1,'zeros at deg v>=3:',sum(len(z[d]) for d in z if d>=3),'of',sum(c[d] for d in c if d>=3),'| least, deg v=3:',m.get(3),'| least, deg v>=4 and no leaf on v:',min(q) if q else '-') if len(sys.argv)>2 else print(n+1,{d:(len(z[d]),c[min(d,5)],z[d][:3]) for d in sorted(c)},'least total count',{d:m[d] for d in sorted(m) if d>=2})
