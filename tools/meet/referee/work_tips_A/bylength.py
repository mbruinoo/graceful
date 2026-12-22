# bylength.py : the exceptions of the first two rows again, by listing ALL graceful lines with a throat arc by arc (length n-1 down to 1) and recognising the tree.
from collections import Counter
from defs import *
def all_throat_lines(n):
    for c in range(1,n):
        R=[[(i,i+L) for i in range(max(0,c-L),min(c-1,n-1-L)+1)] for L in range(n-1,0,-1)]
        def go(k,par,E):
            if k==len(R): yield list(E); return
            for a,b in R[k]:
                if par[a]==par[b]: continue
                x,y=par[a],par[b]; E.append((a,b)); yield from go(k+1,[x if z==y else z for z in par],E); E.pop()
        yield from ((c,E) for E in go(0,list(range(n)),[]))

import sys
for a,m in ((2,1),(2,2),(2,3),(2,4),(2,6),(3,1),(3,2),(3,3),(3,5)):
    n=1+a+m; got=Counter(); lines=0
    for c,E in all_throat_lines(n):
        adj={u:[] for u in range(n)}
        for x,y in E: adj[x].append(y); adj[y].append(x)
        if len(adj[0])!=2 or any(len(adj[u])>2 for u in adj): continue
        for w in adj[0]:                                   # walk m steps through w to q, the other way to the tip
            def walk(w):
                p,o=0,[w]
                while len(adj[o[-1]])==2: x=o[-1]; o.append(next(z for z in adj[x] if z!=p)); p=x
                return o
            A=walk(w); B=walk(next(z for z in adj[0] if z!=w))
            if len(A)!=m or len(B)!=a: continue
            s={u:u for u in range(n)}; q,y=A[-1],B[-1]; t=depth(s,q,c); lines+=1; got[t,'line']+=1
            if comes_off(E,s,y) and not between(s,y,q,c): got[t,'good tip']+=1
    print('leg',a,'m',m,'lines',lines,'| depth 0/1 any line:',got[0,'line'],got[1,'line'],'| with a good tip:',got[0,'good tip'],got[1,'good tip'],'| depth 2,3 with a good tip:',got[2,'good tip'],got[3,'good tip'],flush=True)
