import sys
from collections import Counter,defaultdict
for fn in sys.argv[1:]:
    c=defaultdict(Counter)
    for l in open(fn):
        m,f,S,b,j,q=l.split();n=len(m)//2;S,q=int(S),int(q);assert q&~S==0;c[n]['b']+=1;c[n]['branches with all slots glued']+=S==q;c[n]['slots']+=bin(S).count('1');c[n]['glued']+=bin(q).count('1')
    print(fn,*['n %d: slots glued %.1f%%, whole set %.1f%%, sets short %d'%(n,100*x['glued']/x['slots'],100*x['branches with all slots glued']/x['b'],x['b']-x['branches with all slots glued']) for n,x in c.items()],sep='\n  ')
