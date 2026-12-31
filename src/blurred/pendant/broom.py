# One node u with one strand more and one broom x on the other side, in one window (PENDANT.md 5). Prints INFEASIBLE, a pattern, or UNKNOWN.
# window from a balanced row (own 0..w-1) to a balanced row (own h..h+w-1), h new nodes on each side; u: one more down, x: no down, any number of leaves at x (clean split)
import sys
from ortools.sat.python import cp_model
def solve(w,h,su,sx,tl,g=1):
    h2=h+(1 if sx==1 else -1)
    q=(w-1)//2; m=cp_model.CpModel(); no=h+w; H=2*(h+w)+3
    on=range(no); ot=range(h2); nodes=[(0,i) for i in on]+[(1,i) for i in ot]
    e={}   # e[a,b]: directed down edge a->b (opposite sides)
    for a in nodes:
        for b in nodes:
            if a[0]!=b[0] and q<=a[1]+b[1]<q+h+h2 and not(a[0]==0 and a[1]>=h) and not(b[0]==0 and b[1]<w): e[a,b]=m.NewBoolVar('')
    U={a:m.NewBoolVar('') for a in nodes if a[0]==su and not(a[0]==0 and a[1]>=h)}
    X={a:m.NewBoolVar('') for a in nodes if a[0]==sx and not(a[0]==0 and a[1]>=h)}
    m.Add(sum(U.values())==1); m.Add(sum(X.values())==1)
    for a in U:
        if a in X: m.Add(U[a]+X[a]<=1)
    lev={a:m.NewIntVar(0,H,'') for a in nodes}
    for (a,b),v in e.items(): m.Add(lev[b]>=lev[a]+1).OnlyEnforceIf(v)
    for a in nodes:
        dn=[v for (x,y),v in e.items() if x==a]; up=[v for (x,y),v in e.items() if y==a]
        if not(a[0]==0 and a[1]>=h): m.Add(sum(dn)==1+g*U.get(a,0)-X.get(a,0))
        else: m.Add(sum(dn)==0)
        m.Add(sum(up)==(0 if a[0]==0 and a[1]<w else 1))
    for s in range(q,q+h+h2): m.Add(sum(v for (a,b),v in e.items() if a[1]+b[1]==s)==1)
    # clean split: n1 = first shifted number of the side opposite to x, T = x+n1
    n=m.NewIntVar(0,(h2 if sx==0 else no),''); xp=m.NewIntVar(0,no,''); m.Add(xp==sum(a[1]*v for a,v in X.items()))
    if sx==1: m.Add(n>=w)
    T=m.NewIntVar(0,3*no,''); m.Add(T==n+xp)
    big={}
    for a in nodes:
        if a[0]!=sx: z=m.NewBoolVar(''); big[a]=z; m.Add(a[1]>=n).OnlyEnforceIf(z); m.Add(a[1]<n).OnlyEnforceIf(z.Not())
    for (a,b),v in e.items():
        o=a if a[0]!=sx else b; s=a[1]+b[1]
        m.Add(T<=s).OnlyEnforceIf([v,big[o]]); m.Add(T>s).OnlyEnforceIf([v,big[o].Not()])
    S=cp_model.CpSolver(); S.parameters.max_time_in_seconds=tl; S.parameters.num_workers=2; st=S.Solve(m)
    r=S.StatusName(st)
    if st in(2,4):
        r+=f" u={[a for a in U if S.Value(U[a])]} x={[a for a in X if S.Value(X[a])]} n={S.Value(n)} T={S.Value(T)} :"+' '.join(f"{'oO'[a[0]]}{a[1]}>{'oO'[b[0]]}{b[1]}" for (a,b),v in e.items() if S.Value(v))
    return r
if __name__=='__main__':
    for w,h in((3,3),(3,4),(3,5),(3,6),(3,8),(5,5),(5,6),(5,7),(5,8),(5,10),(7,7),(7,10)):
        for su in(0,1): print(w,h,'u side',su,'x side',1-su,solve(w,h,su,1-su,25),flush=True)
