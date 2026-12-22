# dead.py CODE : p marked [ ].  All lines of T' with v on 0 (own plain search over node slots); for each line ready at p (y tried at every slot): which leaves come off alone, which pairs come off together.
import sys; from lib import *; from itertools import combinations
for s in sys.argv[1:]:
    P,M=parse(s); n=len(P); p=M['[']; N=n-1; seen=set(); adj=[[] for _ in P]
    for i in range(1,n): adj[P[i]].append(i)
    lines=set(); x=[-1]*n; x[0]=0; res=[]
    def rec(i,us,ul):
        if i==n: res.append(x[:]); return
        for t in range(1,n):
            d=abs(t-x[P[i]])
            if us>>t&1 or ul>>d&1: continue
            # twins in order
            if i>0 and not adj[i] and P[i]==P[i-1] and not adj[i-1] and t<x[i-1]: continue
            x[i]=t; rec(i+1,us|1<<t,ul|1<<d); x[i]=-1
    rec(1,1,1); R=set()
    for z in res:
        E=[(z[P[i]],z[i]) for i in range(1,n)]; key=(tuple(sorted(tuple(sorted(e)) for e in E)),z[p])
        if key in seen: continue
        seen.add(key); q=z[p]; g=lambda t,c:t+(t>=c)
        if not any(graceful([(g(a,c),g(b,c)) for a,b in E]+[(g(q,c),c)]) for c in range(1,n+1)): continue
        lv=[z[i] for i in range(1,n) if not adj[i] and i!=p]; o=[l for l in lv if alone(E,l)]; pr=[]
        for a,b in combinations(lv,2):
            h=lambda t:t-(t>a)-(t>b)
            if graceful([(h(u),h(w)) for u,w in E if not {u,w}&{a,b}]): pr.append((a,b))
        R.add((key[0],q,tuple(o),tuple(pr)))
    print(s,'nodes',n,'lines',len({k[0] for k in seen}),'ready at p',len(R),'with a leaf off alone',sum(bool(r[2]) for r in R),'with a pair off',sum(bool(r[3]) for r in R))
    for r in sorted(R)[:4]: print('   ',' '.join('%d-%d'%e for e in sorted(r[0],key=lambda e:e[0]-e[1])),'p',r[1],'alone',r[2],'pairs',r[3])
