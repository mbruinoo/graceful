# lp_grid.py : linear programme behind the dead ends: total violation left when a patch may only sit in windows at given fractions of s.
import sys
from ortools.linear_solver import pywraplp
def lp(K,t,W,zones,show=False,T=12):
    s=2*K+2*t+1; M=2*K; S=set(); L=set(range(1,M+1)); zs={}; zl={}
    for i in range(t+1,t+K+1):
        j=s-i; x=i if i%2==0 else j; h=[n for n,(a,b) in enumerate(W) if a<=i<=b]
        if h: S|={i,j}; z=zones[h[0]]; zs[i]=z; zs[j]=T-z; zl[x]=zs[x]; zl[j-i]=T-2*z
        else: L-={x,j-i}
    m=pywraplp.Solver.CreateSolver('GLOP'); c={}
    for v in S: c['s',v]=m.Constraint(1,1)
    for v in L: c['l',v]=m.Constraint(1,1)
    # elastic: minimise total violation, dual = certificate
    obj=m.Objective(); obj.SetMinimization()
    for k in c:
        p=m.NumVar(0,m.infinity(),''); q=m.NumVar(0,m.infinity(),''); c[k].SetCoefficient(p,1); c[k].SetCoefficient(q,-1); obj.SetCoefficient(p,1); obj.SetCoefficient(q,1)
    V={}
    for x in S:
        if x not in L or zs[x]!=zl.get(x,0): continue
        for y in S:
            l=abs(x-y)
            if x==y or l==x or l not in L or abs(zs[x]-zs[y])!=zl.get(l,0): continue
            v=m.NumVar(0,m.infinity(),''); V[x,y]=v
            for k in (('s',x),('s',y),('l',x),('l',l)): c[k].SetCoefficient(v,1)
    m.Solve(); o=obj.Value()
    print(K,t,W,zones,'violation',round(o,4))
    if show and o>1e-6:
        for ty in 'sl': print(ty,' '.join('%d(%s):%.2f'%(v,zs[v] if ty=='s' else zl.get(v,0),c[ty,v].dual_value()) for t2,v in sorted(c) if t2==ty))
if __name__=='__main__':
    K=150
    for t in (2,4):
        s=2*K+2*t+1; q=s//4; h=s//3
        lp(K,t,[(t+1,t+10),(s//2-10,s//2)],[0,6],t==2)
        lp(K,t,[(t+1,t+20),(s//2-20,s//2)],[0,6])
        lp(K,t,[(t+1,t+20),(q-8,q+8),(s//2-20,s//2)],[0,3,6])
        lp(K,t,[(t+1,t+20),(h-8,h+8),(s//2-20,s//2)],[0,4,6])
        lp(K,t,[(t+1,t+20),(q-8,q+8),(h-8,h+8),(s//2-20,s//2)],[0,3,4,6])
