"""A trunk with side combs of ANY length.  Fork: node c at depth 0; a side comb of a spine nodes that ends; b trunk nodes (each with a leaf), the last one, c',
again at depth 0: the next fork starts there (or the trunk goes on alone for ever).  m(a) = least b for which this is reached with the rings of FILE; every
larger b then follows (trunk alone at depth 0).  If from L0L0 a chain of rings comes back to L0L0 after di side and dj trunk nodes, then
m(a + di) <= m(a) + dj for every a.   usage: trunk.py FILE AMAX      (FILE from ALL=1 fork)"""
import sys
from check_fork import *
T=4
def rings(f):
    L,F=load(f);J={}
    for (st,a,b),v in F.items():
        for l,p in v:J.setdefault(st,{}).setdefault((len(a),len(b),ring(L,st,a,b,l,p)),(l,p))
    return L,J
def reach(J,A,B,s0=(0,0,0,0)):
    """all (i,j,state) reached from s0 with both arms still going on"""
    s=(0,0,s0);pr={s:None};Q=[s]
    for x in Q:
        for (i,j,r),lp in J.get(x[2],{}).items():
            y=(x[0]+i,x[1]+j,r)
            if y[0]<=A and y[1]<=B and r[1]<=T and r[3]<=T and y not in pr:pr[y]=(x,(x[2],i,j,lp));Q.append(y)
    return pr
def grow1(H):
    """one trunk node with 1 to 3 leaves more"""
    slot,E,p,c=dict(H[0]),list(H[1]),H[2],H[3]
    for k in [0]+[1]*random.randint(1,3):
        low=slot[c]<p;n=len(slot)
        for u in slot:
            if slot[u]>=p:slot[u]+=1
        slot[n]=p;E.append((c,n))
        if not low:p+=1
        if k==0:c=n
    return slot,E,p,c
def chain(pr,y):
    P=[]
    while pr[y]:y,s=pr[y];P.append((s[0],(0,)*s[1],(0,)*s[2],s[3][0],s[3][1]))
    return P[::-1]
if __name__=='__main__':
    L,J=rings(sys.argv[1]);AM=int(sys.argv[2]);print('rings',sum(map(len,J.values())),'all correct');pr=reach(J,AM,7)
    m={}
    for (a,b,s) in pr:
        if a and b and s[3]==0:m[a]=min(m.get(a,99),b)
    print('m(a) for a = 1 ..',AM,':',[m.get(a) for a in range(1,AM+1)])
    # all lengths: go to a state S, turn there n times (each turn di side and dj trunk nodes), finish
    best=None;S={y[2] for y in pr if y[0] and y[1]}
    for h in S:
        q=reach(J,16,2,h);cyc=[(i,j) for (i,j,s) in q if s==h and i]
        for di,dj in cyc:
            if dj>=1 and (best is None or di/dj>best[0]):best=(di/dj,h,di,dj)
    _,h,di,dj=best;pin={}
    for (a,b,s) in pr:
        if s==h and a:pin[a]=min(pin.get(a,99),b)
    q=reach(J,di+8,7,h);fin={}
    for (a,b,s) in q:
        if s[3]==0 and (a or b):fin[a]=min(fin.get(a,99),b)
    base=[min((pin[i]+fin[a-i] for i in pin if a-i in fin),default=99) for a in range(1,AM+1)]
    print('state',h,'turn: side',di,'trunk',dj,'| least b through this state, a = 1 ..:',base)
    w=[a for a in range(1,AM+1) if a+di-1<=AM and max(base[a-1:a+di-1])<99];a0=w[0] if w else None
    if w:print('so for every a >=',a0,': b >=',dj,'* floor((a -',a0,') /',di,') +',max(base[a0-1:a0+di-1]),'is enough')
    if len(sys.argv)>3:
        # whole trees: trunk with random forks, comb host; assembled and tested
        random.seed(5);big=0;N=int(sys.argv[3])
        for _ in range(N):
            slot,E,p,c=host(L,[1]*random.randint(0,3));H=(slot,E,p,c);f=0
            while len(H[0])<int(sys.argv[4]):
                y=random.choice([y for y in pr if y[0] and y[1] and y[2][3]==0]);H=whole(L,H,chain(pr,y),None,True);f+=1
                if random.random()<.5:H=grow1(H)
            big=max(big,len(H[0]))
        print(N,'whole trees, trunk with side combs of up to',AM,'spine nodes, largest',big,'nodes, v on slot 0: 0 wrong')
