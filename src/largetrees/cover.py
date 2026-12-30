# The conditions of one arrangement (side3.cpp) as linear inequalities in A, B, C (leg = 2A or 2A+1, and so on) and the
# cut points, with all parities fixed; and the elimination of the cut points by the "dark shadow" rule, which only ever
# keeps integer points that certainly extend. Used by cegar.py, check.py and equal.py.
from math import gcd
import itertools
def L(c=0,**v): d=dict(v); d['1']=c; return d
def add(x,y,s=1):
    r=dict(x)
    for k,v in y.items(): r[k]=r.get(k,0)+s*v
    return r
def sc(x,s): return {k:v*s for k,v in x.items()}
def norm(c):     # c >= 0, integers: divide by the gcd of the variable coefficients and round the constant down
    g=0
    for k,v in c.items():
        if k!='1': g=gcd(g,abs(v))
    if g==0: return None if c.get('1',0)>=0 else False
    return tuple(sorted((k,v//g) for k,v in c.items() if k!='1' and v))+(('1',c.get('1',0)//g),)
def clean(cons):
    best={}
    for c in cons:
        n=norm(c)
        if n is None: continue
        if n is False: return None
        key=n[:-1]; best[key]=min(best.get(key,10**9),n[-1][1])
    for key,v in best.items():          # quick contradiction: e>=-v and -e>=-w
        neg=tuple((k,-x) for k,x in key)
        if neg in best and v+best[neg]<0: return None
    return [dict(key+(('1',v),)) for key,v in best.items()]
def eliminate(cons,vars_,cap=250):
    """remove the variables, keeping only integer points that certainly extend (dark shadow). vars_ None: cheapest first.
    Gives up (None) if the list of inequalities grows past cap."""
    left=list(vars_) if vars_ is not None else None
    todo=dict.fromkeys(k for c in cons for k in c if k[0]=='X') if vars_ is None else None
    while (left if left is not None else todo):
        if left is not None: x=left.pop(0)
        else:
            x=min(todo,key=lambda v:sum(c.get(v,0)>0 for c in cons)*sum(c.get(v,0)<0 for c in cons)); del todo[x]
        lo=[c for c in cons if c.get(x,0)>0]; up=[c for c in cons if c.get(x,0)<0]; rest=[c for c in cons if c.get(x,0)==0]
        if len(lo)*len(up)>cap*8: return None
        for p in lo:
            for q in up:
                a=p[x]; b=-q[x]
                r=add(sc(p,b),sc(q,a)); r.pop(x,None); r['1']=r.get('1',0)-(a-1)*(b-1); rest.append(r)
        cons=clean(rest)
        if cons is None or len(cons)>cap: return None
    return cons
def systems(h,pl,pc):
    """base constraints and, per odd piece, the list of alternatives avoiding the path exception"""
    k,order,bd=h
    legs=[L(pl[i],**{'ABC'[i]:2}) for i in range(3)]
    cons=[]; ends={}; cutv=[]; t=0
    for i in range(3):
        prev=L(0)
        for j in range(k[i]):
            if j==k[i]-1: e=legs[i]
            else:
                v='X%d'%t; e=L(pc[t],**{v:2}); cutv.append(v); t+=1
            cons.append(add(add(e,prev,-1),L(-1))); ends[(i,j)]=(prev,e); prev=e
    def par(e): return e['1']%2
    def half(e):                # floor(e/2) of a linear form whose variable coefficients are even
        assert all(v%2==0 for k_,v in e.items() if k_!='1'); return {k_:v//2 for k_,v in e.items()}
    size={}; even={}
    for key,(p,e) in ends.items():
        size[key]=add(e,p,-1); even[key]=add(half(e),half(p),-1)
    tt=L(0); t0=L(0); below={}; M=[]
    for x in order:
        key=(x//10,x%10); below[key]=(t0,add(tt,t0,-1)); tt=add(tt,size[key]); t0=add(t0,even[key]); M.append(tt)
    alts=[]
    for i in range(3):
        P=add(add(M[bd[i][0]],t0,-1),L(-1))
        for j in range(k[i]):
            p,e=ends[(i,j)]; n=size[(i,j)]; s=add(p,L(1)); rs=par(s); re=par(e); b=below[(i,j)]
            loc=add(P,b[rs],-1); hn=half(add(n,L(-1)))           # floor((n-1)/2)
            other=add(hn,loc,-1)
            cnt_e=add(n,even[(i,j)],-1) if re else even[(i,j)]
            cons+=[loc, other, add(add(cnt_e,other,-1),L(-1))]
            if par(n)==1:     # n != 4 loc + 1 (n odd)
                f=add(n,sc(loc,4),-1)        # n - 4 loc
                alts.append([[add(f,L(-3))], [add(sc(f,-1),L(-1))], [add(n,L(-1),1), add(sc(n,-1),L(1)), ]])
            if j+1<k[i]:
                Pe=add(other,b[re]); P=add(add(M[bd[i][j+1]],Pe,-1),L(-1))
    return cons,alts,cutv
