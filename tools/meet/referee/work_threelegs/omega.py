"""Own exact integer emptiness test (Pugh's Omega test) and region subtraction.  A constraint is (c0,c1..)>=0."""
from math import gcd
def norm(cons):
    best={}
    for c in cons:
        g=0
        for x in c[1:]: g=gcd(g,x)
        if g==0:
            if c[0]<0: return None
            continue
        key=tuple(x//g for x in c[1:]); k=c[0]//g
        if key not in best or k<best[key]: best[key]=k
    for key,k in best.items():
        nk=tuple(-x for x in key)
        if nk in best and k+best[nk]<0: return None
    return [(k,)+key for key,k in best.items()]
def shadow(cons,v,dark):
    lo=[c for c in cons if c[v]>0]; hi=[c for c in cons if c[v]<0]
    out=[c for c in cons if c[v]==0]
    for l in lo:
        a=l[v]
        for u in hi:
            b=-u[v]
            r=[b*x+a*y for x,y in zip(l,u)]
            if dark: r[0]-=(a-1)*(b-1)
            out.append(tuple(r))
    return out
memo={}
def sat(cons):
    cons=norm(cons)
    if cons is None: return False
    if not cons: return True
    key=frozenset(cons)
    r=memo.get(key)
    if r is None:
        r=_sat(cons)
        if len(memo)>200000: memo.clear()
        memo[key]=r
    return r
def _sat(cons):
    n=len(cons[0]); best=None
    for v in range(1,n):
        lo=[c[v] for c in cons if c[v]>0]; hi=[-c[v] for c in cons if c[v]<0]
        if not lo and not hi: continue
        if not lo or not hi: return sat([c for c in cons if c[v]==0])
        exact=max(lo)==1 or max(hi)==1
        cost=(not exact, len(lo)*len(hi))
        if best is None or cost<best[0]: best=(cost,v,exact)
    _,v,exact=best
    if exact: return sat(shadow(cons,v,False))
    if not sat(shadow(cons,v,False)): return False
    if sat(shadow(cons,v,True)): return True
    mb=max(-c[v] for c in cons if c[v]<0)
    for l in [c for c in cons if c[v]>0]:
        a=l[v]
        for i in range((mb*a-a-mb)//mb+1):
            eq=list(l); eq[0]-=i          # l - i = 0
            if sat_eq(cons,eq): return True
    return False
def negc(c): return (-c[0]-1,)+tuple(-x for x in c[1:])
def uncovered(region,polys):
    """disjoint pieces of region (integer points) not in any polyhedron"""
    out=[]
    def rec(reg,cand):
        cand=[i for i in cand if sat(reg+polys[i])]
        if not cand: out.append(reg); return
        # take the candidate with fewest constraints not already implied
        def cutting(i): return [g for g in polys[i] if sat(reg+[negc(g)])]
        best=None
        for i in cand[:12]:
            cs=cutting(i)
            if best is None or len(cs)<len(best[1]): best=(i,cs)
            if len(cs)<=1: break
        i,cs=best
        rest=[j for j in cand if j!=i]
        pre=[]
        for g in cs:
            r=norm(reg+pre+[negc(g)])
            if r is not None and sat(r): rec(r,rest)
            pre.append(g)
    reg=norm(region)
    if reg is not None and sat(reg): rec(reg,list(range(len(polys))))
    return out

def sat_eq(cons,eq):
    """cons plus the equality eq=0: unimodular change of variables until a coefficient is +-1, then substitute"""
    eq=list(eq); cons=[list(c) for c in cons]; n=len(eq)
    g=0
    for x in eq[1:]: g=gcd(g,x)
    if g==0: return eq[0]==0 and sat([tuple(c) for c in cons])
    if eq[0]%g: return False
    eq=[x//g for x in eq]
    while True:
        m=min((i for i in range(1,n) if eq[i]),key=lambda i:abs(eq[i]))
        if abs(eq[m])==1: break
        for j in range(1,n):
            if j!=m and eq[j]:
                q=eq[j]//eq[m]
                for row in [eq]+cons: row[j]-=q*row[m]
    sg=eq[m]
    for c in cons:
        f=c[m]*sg
        for i in range(n): c[i]-=f*eq[i]
    return sat([tuple(c) for c in cons])
