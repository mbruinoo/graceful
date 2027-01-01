# One layer of the path cover (section 5 of long_stretches_number.md) carried out with toy constants:
# lists with the holes of a prescribed path, marks moved back to meet (I1), then both matchings found by a solver.
import random,time  # the identity (I1) fixes how far the marks move
from math import isqrt
from ortools.sat.python import cp_model
def run(seed,t,extra):
    rnd=random.Random(seed); pos=lambda x:max(x,0); N=3*t
    # prescribed: a crossing path from a leaf of the tree at 0.7t or so, upwards in steps of 7 to 17, out of sight
    P=[int(t*rnd.uniform(.6,.8))]
    while P[-1]<2*N: P.append(P[-1]+rnd.randint(7,17))
    hX=set(P[::2]);hY=set(P[1::2]);hZ=set(u+v for u,v in zip(P,P[1:]))
    x=[i for i in range(N) if i not in hX];y=[i for i in range(N) if i not in hY];z=[i for i in range(2*N) if i not in hZ]
    b=min(range(len(x)),key=lambda i:abs(x[i]-t))
    def marks(b,slack):
        t=x[b];W=2*sum(pos(t-a) for a in x)+2*sum(pos(t-a) for a in y)-sum(pos(2*t-a) for a in z)
        if W<=100: return None
        l=isqrt(W)-slack
        need=2*sum(x[:b+l])+2*sum(y[:b])-sum(z[:2*b])      # what the marks must add up to
        mk=x[b-l:b+l]; A=sum(mk)-need
        i=0
        while A>0:                                        # move early marks back, staying distinct
            free=[v for v in x[max(0,b-l-extra+2):b-l] if v not in mk]
            if i>=len(mk) or not free: return None
            v=mk[i]; c=min((f for f in free if v-f<=A),default=None)
            if c is None: return None
            mk[i]=c; A-=v-c; i+=1
        return (t,W,l,sorted(mk)) if A==0 else None
    o=marks(b,1)
    if not o: return None
    t0,W,l,old=o; b2=b+2*isqrt(W)+extra; o2=marks(b2,1)
    if not o2: return None
    _,_,l2,new=o2
    if l2<l or min(new)<x[b+l]: return None
    Q=b2-b; newX=x[b+l:b2+l2]; newY=y[b:b2]; sums=z[2*b:2*b2]
    d2=[v for v in newX if v not in new]; dl=l2-l
    first=old+d2+new[:dl]; second=[v for v in newX if v not in new[:dl]]
    assert len(first)==len(second)==len(newY)==Q and len(d2)==Q-2*l-dl
    assert sum(first)+sum(second)+2*sum(newY)==sum(sums)
    M=cp_model.CpModel(); dom=cp_model.Domain.FromValues(sums); S=[];V=[]
    for lst in (first,second):
        vs=[M.NewIntVar(0,Q-1,"") for _ in range(Q)]; M.AddAllDifferent(vs); V.append(vs)   # index of the new Y given to each entry
        for a,v in zip(lst,vs):
            yy=M.NewIntVarFromDomain(cp_model.Domain.FromValues(newY),""); M.AddElement(v,newY,yy)
            s=M.NewIntVarFromDomain(dom,""); M.Add(s==a+yy); S.append(s)
    M.AddAllDifferent(S)
    inv=[M.NewIntVar(0,Q-1,"") for _ in range(Q)]; M.AddInverse(V[1],inv)
    good=cp_model.Domain.FromValues([i for i,v in enumerate(second) if v in new])
    for a,v in zip(first,V[0]):                            # the Y of a doubled X gets a private mark
        if a in d2 or a in new[:dl]:
            w=M.NewIntVarFromDomain(good,""); M.AddElement(v,inv,w)
    so=cp_model.CpSolver(); so.parameters.num_search_workers=1; so.parameters.max_time_in_seconds=60; so.parameters.random_seed=seed
    r=so.Solve(M)
    if r not in (cp_model.OPTIMAL,cp_model.FEASIBLE): return "no answer in time" if r==cp_model.UNKNOWN else "no solution"
    E=[(a,newY[so.Value(v)]) for lst,vs in zip((first,second),V) for a,v in zip(lst,vs)]
    assert sorted(a+c for a,c in E)==sums
    y1={newY[so.Value(v)]:a for a,v in zip(first,V[0])}; nxt={a:newY[so.Value(v)] for a,v in zip(first,V[0])}
    sec={newY[so.Value(v)]:a for a,v in zip(second,V[1])}
    hit=[];L=[]
    for s in old+new[:dl]:
        c=s;k=0
        while 1:
            c=sec[nxt[c]];k+=2
            if c in new: break
        assert k<=4; hit.append(c);L.append(k)
    assert sorted(hit+new[:dl])==new
    return (b,l,Q,l2,P[0],max(L))
done=0;t0=time.time();res=[]
for seed in range(1,400):
    if done==8 or time.time()-t0>300: break
    r=run(seed,[200,500,1000][seed%3],[8,11,15][seed%3])
    if r is None: continue
    if isinstance(r,str): print(seed,r); continue
    done+=1;res.append(r)
print("cover: layers built (b, l, Q, next l, leaf at, longest gain of an end):",res); assert done
