"""Room lemma (section 6), from the text.
(1) exact LP duality: for each of the nine cases the largest C allowed by ALL inequalities the text states
    (rational certificate rebuilt from a float LP and re-added in Fractions);
(2) the six sums as printed, added in whole numbers;
(3) largest C with an integer point that satisfies everything (small MILP)."""
from fractions import Fraction as F
import itertools, numpy as np
from scipy.optimize import linprog, milp, LinearConstraint, Bounds
V="C p q e1 e2 m n0 r s u v v_ u_".split(); I={x:i for i,x in enumerate(V)}
def L(**k):
    a=[F(0)]*(len(V)+1)
    for x,c in k.items():
        a[len(V) if x=='one' else I[x]]=F(c)
    return a
def add(a,b,c=1): return [x+c*y for x,y in zip(a,b)]
def ex(*t):
    z=L()
    for a in t: z=add(z,a)
    return z
def v(x): return L(**{x:1})
def k(c): return L(one=c)
def mul(c,a): return [c*x for x in a]
# pieces (side0, side1)
P={"y'":(v('u_'),v('v_')),"N0":(v('m'),v('n0')),"O":(add(v('p'),v('r'),-1),add(v('q'),v('n0'),-1)),"R0":(v('r'),v('s')),"y":(v('u'),v('v'))}
order=["y'","N0","O","R0","y"]
E=[ex(v('v'),mul(-1,v('e1')),mul(-1,v('n0')),v('s')), ex(v('u_'),mul(-1,v('e2')),mul(-1,v('r')),v('m'))]   # =0
G={} # name -> expr >= 0
for i in range(5):
    for j in range(i,5):
        a=ex(*[P[x][0] for x in order[i:j+1]]); b=ex(*[P[x][1] for x in order[i:j+1]]); n=''.join(order[i:j+1])
        G['b '+n]=b; G['a '+n]=a
        G['F3b '+n]=ex(mul(2,a),k(1),mul(-1,b)); G['F3a '+n]=ex(mul(2,b),k(1),mul(-1,a))
        for e,w in(('e1','y'),('e2',"y'")):
            if w in order[i:j+1]:
                G['Fe%s-b '%e+n]=ex(mul(2,a),k(5),mul(-1,b),mul(-1,v(e))); G['Fe%s-a '%e+n]=ex(mul(2,b),k(5),mul(-1,a),mul(-1,v(e)))
G['p']=ex(v('p'),mul(-1,v('C'))); G['q']=ex(v('q'),mul(-1,v('C')))
G['Ap']=ex(v('e2'),v('r'),v('u'),mul(-1,v('C')),k(-1)); G['Bq']=ex(v('e1'),v('n0'),v('v_'),mul(-1,v('C')),k(-1))
G['H']=ex(v('p'),v('q'),k(2),*[mul(-1,v(x)) for x in('e1','e2','r','u','n0','v_')])
for e in('e1','e2'): G[e+'<=7']=ex(k(7),mul(-1,v(e))); G[e+'>=1']=ex(v(e),k(-1))
R1={'A':ex(v('v'),k(1),mul(-1,v('p'))),'B':ex(v('u'),k(2),mul(-1,P['O'][1]),mul(-1,v('s'))),'D':ex(v('u'),k(2),mul(-1,v('v_')),mul(-1,v('n0')))}
R2={"A'":ex(v('u_'),k(1),mul(-1,v('q'))),"B'":ex(v('v_'),k(2),mul(-1,v('m')),mul(-1,P['O'][0])),"D'":ex(v('v_'),k(2),mul(-1,v('u')),mul(-1,v('r')))}
nv=len(V)
def show(z):
    # reduce modulo equalities: eliminate v and u_
    z=add(z,E[0],-z[I['v']]); z=add(z,E[1],-z[I['u_']]); return z
def lp(x,y):
    g=dict(G);g[x]=R1[x];g[y]=R2[y];N=list(g)
    A=np.array([[float(-c) for c in g[n][:nv]] for n in N]);b=np.array([float(g[n][nv]) for n in N])
    Ae=np.array([[float(c) for c in e[:nv]] for e in E]);c=np.zeros(nv);c[0]=-1
    r=linprog(c,A_ub=A,b_ub=b,A_eq=Ae,b_eq=[0,0],bounds=[(None,None)]*nv,method='highs')
    y_=[F(-t).limit_denominator(2000) for t in r.ineqlin.marginals]
    z=L()
    for t,n in zip(y_,N):
        assert t>=0; z=add(z,g[n],t)
    z=show(z); ok=all(c==0 for i,c in enumerate(z[:nv]) if i!=0) and z[0]<0
    cert=z[nv]/-z[0] if ok else None
    cc=[LinearConstraint(-A,-b,np.inf),LinearConstraint(Ae,0,0)]
    mi=milp(c,constraints=cc,integrality=np.ones(nv),bounds=Bounds(-500,500))
    return cert,-r.fun,-mi.fun
print("case: exact bound from rational certificate, float LP, largest integer C")
for x in R1:
    for y in R2: print(x,y,*lp(x,y))
yN="y'N0"
sums={
("A","A'"):[(1,v('m')),(1,'F3a R0'),(2,'H'),(2,'Ap'),(1,"Fee2-a y'"),(2,'A'),(2,"A'")],
("A","B'"):[(1,'F3b N0'),(1,'F3a R0'),(1,v('u')),(1,'H'),(1,'p'),(1,'e1<=7'),(1,"Fee2-b y'N0O"),(2,'A'),(2,"B'")],
("A","D'"):[(1,'a O'),(1,'F3a R0'),(2,'p'),(1,'e1<=7'),(2,'e2<=7'),(2,"Fee2-b y'N0"),(1,'Fee1-b y'),(3,'A'),(2,"D'")],
("B","B'"):[(2,"F3b y'N0"),(2,'F3b N0'),(1,'F3b N0O'),(1,'F3a OR0y'),(3,'F3a R0'),(1,'F3a R0y'),(4,'H'),(1,'p'),(1,'q'),(6,'B'),(6,"B'")],
("B","D'"):[(1,'F3a OR0'),(2,'F3a R0'),(1,'b R0y'),(1,'H'),(3,'q'),(3,'e2<=7'),(4,"Fee2-b y'N0"),(6,'B'),(5,"D'")],
}
print("printed sums: 0 <= const - coeff*C")
for key,ts in sums.items():
    g={**G,**R1,**R2};z=L()
    for c,t in ts: z=add(z,g[t] if isinstance(t,str) else t,c)
    z=show(z);left={V[i]:str(c) for i,c in enumerate(z[:nv]) if c}
    print(key,left,'const',z[nv])
