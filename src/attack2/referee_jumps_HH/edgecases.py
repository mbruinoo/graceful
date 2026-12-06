from lemmaS import *
import lemmaS as L
allX = gen_all(18)
stats = Counter()
for X in allX:
    P=[x for x in X if x>0]; M=max(P); n1=X.count(-1); n2=X.count(-2)
    rho=theoremA(X); check(X,rho)
    stats['total']+=1
    if M==1: stats['M=1']+=1
    if M==2: stats['M=2']+=1
    if n2==0: stats['n2=0']+=1
    if n1==0: stats['n1=0']+=1
    if len(P)==1: stats['alpha=1']+=1
    if sum(P)%2: stats['r=1']+=1
    if sum(P)%2 and len(P)<=3: stats['r=1,alpha<=3']+=1
    if n2==sum(P)//2: stats['n2 max']+=1
print(dict(stats))
# toggles needed?
import io,contextlib
need=0
for X in allX:
    P=[x for x in X if x>0]; M=max(P); K=(M+1)//2
    deg=[0]*(K+1)
    for h in P:
        if h%2: deg[(h-1)//2]+=1; deg[(h-1)//2+1]+=1
        else: deg[h//2]+=2
    O={v for v in range(K+1) if deg[v]%2}; T={0,1} if sum(P)%2 else set()
    if O!=T: need+=1
print("multisets where toggling needed:", need)
print([X for X in allX if len(X)<=5])
