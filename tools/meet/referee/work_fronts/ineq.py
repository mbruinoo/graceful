# Referee A: Theorem 1 on ALL graceful labellings (trees) with N edges <= 9, plus the form restricted to ends of long edges
import itertools,math
kap=3-2*math.sqrt(2)
tot=fail=fail2=0;worst=-9
for N in range(2,10):
    for lows in itertools.product(*[range(N+1-d) for d in range(1,N+1)]):
        E=[(a,a+d) for d,a in enumerate(lows,1)]
        p=list(range(N+1))
        def f(x):
            while p[x]!=x:p[x]=p[p[x]];x=p[x]
            return x
        for a,b in E:
            ra,rb=f(a),f(b)
            if ra==rb:break
            p[ra]=rb
        else:
            tot+=1
            adj=[[] for _ in range(N+1)]
            for a,b in E:adj[a].append(b);adj[b].append(a)
            val=[]
            for v in range(N+1):
                l=sum(len(adj[u])==1 for u in adj[v]);k=len(adj[v])-l
                val.append(None if len(adj[v])==1 else 1-k/2-kap*l)
            t=[min(v,N-v) for v in range(N+1)]
            for Z in range(1,N//2+1):
                s=sum(val[v]/(t[v]+1) for v in range(N+1) if val[v] is not None and t[v]<Z)
                W={x for a,b in E if N-(b-a)<Z for x in (a,b)}
                s2=sum((val[v] if v in W else 1)/(t[v]+1) for v in range(N+1) if t[v]<Z and val[v] is not None)
                worst=max(worst,s-(2-2/(Z+1)))
                fail+=s>2-2/(Z+1)+1e-9;fail2+=s2>2-2/(Z+1)+1e-9
print('labellings',tot,'fail',fail,'fail restricted form',fail2,'max lhs-rhs',worst)
print('max of 2/(1+y)-1/y on grid',max(2/(1+y/1e4)-1e4/y for y in range(1,10**6)),kap)
print('fork entry',1-.5-2*kap,'2/it',2/(1-.5-2*kap))
