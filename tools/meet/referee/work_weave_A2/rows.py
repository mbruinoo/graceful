"""rows 3.1 (all a,b allowed), 3.2, 3.3, 3.4 and the turning-over formula, w=9..729, by the sums only"""
from build8 import *
for k in range(2,7):
    L=Lines(k);w,q=L.w,L.q;ok=lambda e,s:sorted(x+y for x,y in e)==list(range(s,s+len(e)))
    c=0
    for a in range(0,2*(k-1)+1,2):
        for b in range(0,(w+8)//9):
            src=list(range(w));own=[]
            for j in range(a//2):
                for e in(-1,1): own.append(q+e*3**j);src[own[-1]]=q
            e=[(src[x],L.P[x]) for x in range(w)]+[(q,w+i) for i in range(b)];assert ok(e,q)
            assert ok([(p,L.P[p-b]) for p in range(b,w+b)],q+b)
            use=[q]+own+[L.I[i] for i in range(b)];assert len(set(use))==1+a+b
            assert all(src[L.I[i]]==L.I[i]!=q for i in range(b));c+=1
    print(w,'3.1:',c,'pairs a,b')
