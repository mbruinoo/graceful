# smallest exchange: nest with s = 2K+1, lengths wanted: all of 1..2K, but o not at all and e twice. zones classes kept apart.
import sys
from ortools.sat.python import cp_model
from concurrent.futures import ProcessPoolExecutor
def gad(K,o,e,T,w,limit):
    s=2*K+1; M=2*K; W=[]; 
    for z in range(T//2+1):
        c=s*z//T; W.append((2,2*w) if z==0 else (s//2-w,s//2) if 2*z==T else (c-w//2,c+w//2))
    zs={}; dem={}
    for z,(a,b) in enumerate(W):
        for i in range(a,b+1):
            j=s-i; zs[i]=z; zs[j]=T-z; x=i if i%2==0 else j; dem[zs[x],x]=dem.get((zs[x],x),0)+1; k=(T-2*z,j-i); dem[k]=dem.get(k,0)+1
    if dem.get((0,o),0)!=1: return None
    dem[0,o]=0; dem[0,e]=dem.get((0,e),0)+1
    m=cp_model.CpModel(); cs={v:[] for v in zs}; cl={k:[] for k in dem}; V={}
    for x in zs:
        if not dem.get((zs[x],x)): continue
        for y in zs:
            a,b=min(x,y),max(x,y); k=(zs[b]-zs[a],b-a)
            if x==y or not dem.get(k): continue
            v=m.NewBoolVar(''); V[x,y]=v; cs[x].append(v); cs[y].append(v); cl[zs[x],x].append(v); cl[k].append(v)
    for v in cs.values(): m.AddExactlyOne(v)
    for k,v in cl.items(): m.Add(sum(v)==dem[k])
    keep=[v for (x,y),v in V.items() if x+y==s and x%2==0]
    m.Maximize(sum(keep)); z=cp_model.CpSolver(); z.parameters.max_time_in_seconds=limit; z.parameters.num_workers=1
    r=z.Solve(m)
    if r in (2,4):
        L=[(x,y) for (x,y),v in V.items() if z.Value(v) and not(x+y==s and x%2==0)]
        return len(L),'optimal' if r==4 else 'best bound %d'%(len(zs)//2-z.BestObjectiveBound()),[(zs[x],x,zs[y],y) for x,y in L]
    return 'INF' if r==3 else 'timeout'
def go(a): return a,gad(*a)
if __name__=='__main__':
    J=[(400+k,o,e,T,w,26) for T,w in ((8,12),(12,8)) for k in (0,1) for o,e in ((3,2),(5,2),(7,4))][:8]
    with ProcessPoolExecutor(4) as ex:
        for x in ex.map(go,J): print(*x,flush=True)
