# cp.py : block (K,t) as an exact cover (CP-SAT).  Slots t+1..t+2K, lengths 1..2K; a leg q-x-y uses slots x, y and lengths x, |x-y|.
# Nested pairs i + j = s (s = 2K+2t+1, even one next to q) are kept outside the given windows (ranges of the lower end i).
from ortools.sat.python import cp_model
def fill(K,t,ranges,tip=None,limit=20,minimise=False,nocentretop=True,seed=1,workers=1,zones=None,T=12):
    # zones: shift of each window when s grows by T (low 0, centre T/2); then a length may only be used by a leg whose length grows alike
    M=2*K; s=2*K+2*t+1; S=set(); L=set(range(1,M+1)); bg=[]; zs={}; zl={}
    for i in range(t+1,t+K+1):
        j=s-i
        h=[n for n,(a,b) in enumerate(ranges) if a<=i<=b]
        if h:
            S|={i,j}; z=zones[h[0]] if zones else 0; zs[i]=z; zs[j]=T-z; zl[i if i%2==0 else j]=zs[i if i%2==0 else j]; zl[j-i]=T-2*z
        else:
            x=i if i%2==0 else j
            if x>M or x not in L or j-i not in L or x==j-i: return None
            L-={x,j-i}; bg.append((x,s-x))
    if tip and not (tip[0] in S and tip[0]+tip[1] in S): return None
    y0,d=tip or (0,0)
    okx=lambda u: not tip or u==y0+d or ((u>d)==(u>y0))
    m=cp_model.CpModel(); cs={v:[] for v in S}; cl={v:[] for v in L}; V={}
    if tip:
        for x,y in bg:
            a,b=min(x,y),max(x,y)
            if not okx(x) or (b-a>d)!=(a<y0<b): return None
    for x in S:
        if x not in L or not okx(x) or (zones and zs[x]!=zl.get(x,0)): continue
        for y in S:
            l=abs(x-y)
            if y==x or l not in L or l==x: continue
            a,b=min(x,y),max(x,y)
            if zones and zs[b]-zs[a]!=zl.get(l,0): continue
            if tip:
                if (y==y0)!=(l==d) or (l==d and x!=y0+d): continue
                if l!=d and (l>d)!=(a<y0<b): continue
            if nocentretop and a>.42*s and l>.25*s: continue
            v=m.NewBoolVar(''); V[x,y]=v; cs[x].append(v); cs[y].append(v); cl[x].append(v); cl[l].append(v)
    if tip:
        if (y0+d,y0) not in V: return None
        m.Add(V[y0+d,y0]==1)                   # the tip leg itself must be there
    if not all(cs.values()) or not all(cl.values()): return None
    for v in cs.values(): m.AddExactlyOne(v)
    for v in cl.values(): m.AddExactlyOne(v)
    if minimise: m.Maximize(sum(v for (x,y),v in V.items() if x+y==s and x%2==0))
    z=cp_model.CpSolver(); z.parameters.max_time_in_seconds=limit; z.parameters.num_workers=workers; z.parameters.random_seed=seed
    r=z.Solve(m)
    if r in (cp_model.OPTIMAL,cp_model.FEASIBLE): return [k for k,v in V.items() if z.Value(v) and not(minimise and sum(k)==s and k[0]%2==0)]
    return False if r==cp_model.INFEASIBLE else None
