# Referee A: section 6.4 carried out with small L, g: nodes really placed g apart, sums g apart; then W(t) from its definition
# against the two bounds of the text, and the count (C) before T.
import random, bisect
from extreme_trees import star,cat,rnd,tree,grid
random.seed(9)
L=10;g=3;La=140*g*L**5
def run(name,ed,longshare):
    adj=tree(ed);m=len(ed)+1; adj[0]=adj[0]+['cut'];adj['cut']=[0]   # the cut connection hangs at 0
    ch,pr,co,last=grid(adj,0,'cut');pos={v:La*c for v,c in co.items()};pos[last]=10*La*m
    Tp=32*La*m;Em=400*g*L*L*m
    P=sorted(pos.values());S=[]
    def far(A,x):
        i=bisect.bisect_left(A,x);return (i==len(A) or A[i]-x>=g) and (i==0 or x-A[i-1]>=g)
    edges=[]
    kids=sorted((v for v in pos if pr[v] is not None),key=lambda v:pos[v])
    ln={v:(10**9 if random.random()<longshare else random.choice((1,1,2,3,7,50,3*L*L))) for v in kids}
    def sm(a,b): bisect.insort(S,a+b);edges.append((min(a,b),max(a,b)))
    for v in kids:
        if ln[v]==1: assert far(S,pos[v]+pos[pr[v]]); sm(pos[v],pos[pr[v]])
    def put(lo,hi,nb):
        for _ in range(200):
            x=random.randint(lo,hi)
            if far(P,x) and all(far(S,x+b) for b in nb): bisect.insort(P,x);[sm(x,b) for b in nb];return x
        raise Exception('no room')
    anch=[]
    for v in kids:
        q,p=pos[v],pos[pr[v]]
        if ln[v]==1: continue
        if ln[v]<=3*L*L:
            r=ln[v]-1;cur=p;w=q/(2*L)
            for i in range(r): cur=put(int(q+1+i*w/r),int(q+(i+1)*w/r)-1,[cur]+([q] if i==r-1 else []))
        else:
            for cur in (p,q):
                for j in range(L*L+1):
                    a,b=q+j*q//L+1,q+(2*j+1)*q//(2*L)-1
                    if b>=Tp: break
                    cur=put(a,b,[cur])
                anch.append(cur)
    anch.append(0)
    for c in anch: put(Tp,Tp+Em-1,[c])
    deg={}
    for a,b in edges: deg[a]=deg.get(a,0)+1;deg[b]=deg.get(b,0)+1
    colr={0:0};nb={}
    for a,b in edges: nb.setdefault(a,[]).append(b);nb.setdefault(b,[]).append(a)
    sta=[0]
    # alternate colours inside each component; other components start with colour 0 (worst over both is checked through |Z-R| only)
    for s in nb:
        if s in colr and s!=0: continue
        colr.setdefault(s,0);sta=[s]
        while sta:
            x=sta.pop()
            for y in nb[x]:
                if y not in colr: colr[y]=1-colr[x];sta.append(y)
    worst=0;low=1e9;cc=-9
    for i in range(1,161):
        tau=int(Tp*(i/160)**2)
        pl=P[:bisect.bisect_left(P,tau)];sl=S[:bisect.bisect_left(S,2*tau)]
        # W(P0+tau)-P0-tau = -2 sum(tau-i)+ + sum(2tau-z)+
        W=tau-2*(tau*len(pl)-sum(pl))+2*tau*len(sl)-sum(sl)
        sp=sum(pos[v]-pos[pr[v]] for v in kids if pos[v]<=tau)
        assert W>=-tau+sp-10*tau*tau/(L*La), (name,i,W,sp)
        cc=max(cc,(sp-tau-W)*L*La/tau**2)
        assert W<=3*tau*tau/La
        d=abs(sum(1-2*colr[x] for x in pl))+abs(len(sl)-len(pl)); assert d<=20*L*L*(1+tau/La)
        worst=max(worst,d/(20*L*L*(1+tau/La)))
        if tau>1024*La: low=min(low,sp*La/tau**2)
    print(f"{name:18s} m={m:4d} nodes={len(P):6d} bounds on W hold at 160 places; count (C) uses at most {worst:.3f} of its bound; loss constant {cc:.2f} (text: 10); least spans*Lambda/tau^2 {low:.1e}")
for s in (0,.3,1):
    run("star",star(2),s);run("star",star(150),s);run("caterpillar",cat(60),s);run("random",rnd(150),s)
