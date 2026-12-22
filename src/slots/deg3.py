# exceptions by largest degree (degree inside the branch; and counting the edge above the root)
import sys
from collections import defaultdict,Counter
from feat2 import par
D=int(sys.argv[1]);c=defaultdict(Counter);ex=defaultdict(list)
for l in open('out/all.txt'):
    m,f,S,b,j=l.split();n=len(m)//2;f,S=int(f),int(S);a=(1<<f)-1;p=par(m);k=Counter(p[1:]);d=max(k[u]+1 for u in range(n))   # with the edge above
    if d>D: continue
    q='full' if S==a else 'none' if S==0 else 'mid' if f&1 and S==a^(1<<f//2) else 'other'
    c[n][q]+=1
    if q!='full': ex[n].append((m,f,format(S,'0%db'%f),q))
for n in c: print(n,dict(c[n]))
for n in ex:
    if n>=int(sys.argv[2]): print(n,*[(m,s) for m,f,s,q in ex[n]][:int(sys.argv[3])],sep='\n  ')
