"""PATHLIKE.md: (1) slack formula for a whole tree with an alpha-labelling: slack(t) = t/2 + sum_branch (d-2)(t-2c)+/2 - sum_leaf (t-2l)+/2 up to a bounded multiple of L (number counted from its own end).
(2) short pieces cannot make a start: the largest number of places 0..t-1 that vertex-disjoint paths of p nodes can cover, by the slack rule (ends put on the largest numbers).
Expected before the run: (1) error at most about 2L; (2) a bounded t for each p, about linear in p."""
import random,sys;sys.path.insert(0,'src/figs')
from pathlike import build
R=random.Random(5);worst={};
for _ in range(200):
    S=[R.randint(1,3)]
    while sum(S)<27:
        m=2*sum(S)+R.randint(0,3)
        if m%4!=1:S.append(m)
        if len(S)>4:break
    r=build(S,R)
    if not r: continue
    H,_p=r;N=len(H)-1;low=None
    # sides: colour classes; low side contains 0
    import networkx as nx
    col=nx.bipartite.color(H);c0=col[0];u={x:(x if col[x]==c0 else N-x) for x in H};side={x:col[x]!=c0 for x in H}
    ends=[sorted(u[x] for x in H if side[x]==s for _ in range(H.degree(x))) for s in(False,True)]
    L=sum(d==1 for _,d in H.degree());W=0
    for k in range(N):
        W+=k-ends[0][k]-ends[1][k];t=k+1;assert 0<=W<=(L-1)*t/2
        f=t/2+sum((H.degree(x)-2)*max(0,t-2*u[x])/2 for x in H if H.degree(x)!=2)
        worst[L]=max(worst.get(L,0),abs(W-f))
print('(1) leaves: largest |slack - formula|',dict(sorted(worst.items())))
def reach(p,tmax=4000):
    # t places need t(1+1/(p-1)) numbers; cheapest ends: distinct numbers 0,1,.. each side, two ends each, except 2/(p) of them one; best case: the one-end numbers are the largest
    for t in range(1,tmax):
        q=-(-t//(p-1));m=t+q;tot=0
        nums=sorted([i for i in range((m+1)//2)]+[i for i in range(m//2)]);one=2*q
        tot=2*sum(nums)-sum(nums[-one:])
        if tot>t*(t-1)//2: return t-1
    return None
print('(2) nodes per path: places that can be covered, AT EVERY LEVEL t with the best choice at the last level only',{p:reach(p) for p in(2,3,4,6,10,20)})
