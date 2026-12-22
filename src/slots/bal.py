# S against balance, by largest degree (edge above the root counted)
import sys
from collections import Counter,defaultdict
from concurrent.futures import ProcessPoolExecutor
from feat2 import par
def job(ls):
    c=defaultdict(Counter);ex=[]
    for l in ls:
        m,f,S,b,j=l.split();n=len(m)//2;f,S,b=int(f),int(S),int(b);a=(1<<f)-1;p=par(m);k=Counter(p[1:]);d=max(k[u]+1 for u in range(n))
        x=b&~S;mid=(1<<f//2) if f&1 else 0;end=1|1<<f-1
        q='=bal' if not x else 'mid' if x==mid else 'ends' if x==end else 'mid+ends' if x==end|mid else 'all' if not S else 'more'
        c[n,min(d,8)][q]+=1
        if b!=a: c[n,min(d,8)]['bal<all']+=1
        if d==3 and x and n>12: ex.append((n,q,m,format(S,'0%db'%f),format(b,'0%db'%f)))
    return c,ex
L=open('out/all.txt').readlines();N=1500;C=defaultdict(Counter);X=[]
with ProcessPoolExecutor(4) as e:
    for c,ex in e.map(job,[L[i::97] for i in range(97)]):
        for k in c: C[k]+=c[k]
        X+=ex
for d in range(2,9):
    print('largest degree',d if d<8 else '8+')
    for n in range(5,17):
        c=C[n,d];t=sum(c.values())-c['bal<all']
        if t: print('  n',n,t,'S=balance %.1f%%'%(100*c['=bal']/t),dict(c))
open('out/d3x.txt','w').write('\n'.join(' '.join(map(str,x)) for x in sorted(X)))
