"""Checks for notes/proofs/reserve.md: packets, the rule, the spread, the constants, the pair loads. Own code."""
import itertools, math, random
from fractions import Fraction as F
from repair import new, even
rng=random.Random(4)
class E:                                                         # hands out given values in place of random ones
    def __init__(s,v): s.k=iter(v)
    def randint(s,a,b): return next(s.k)
# --- packets ---------------------------------------------------------------------------------------------
for kind in ('leaf','path'):
    W,V,S,n=((0,1,5),(0,1,3),(1,2,3),3) if kind=='leaf' else ((0,2,13,18),(0,1,3,7),(1,2,3,4,6,7),4)
    cols=[(1,0),(2,0),(2,1)] if kind=='leaf' else [(1,0),(2,0),(3,0),(2,1),(3,2),(1,3)]
    perms=[p for p in itertools.permutations(range(n)) if n==3 or even(p)]; w=[W[a]-W[b] for a,b in cols]; pm=sorted(list(S)+[-x for x in S])
    for a,b in cols: assert sorted(V[p[a]]-V[p[b]] for p in perms)==pm
    codes=sorted(r*x for r in pm for x in w); assert len(set(codes))==len(codes)
    gap=min(y-x for x,y in zip(codes,codes[1:])); m=max(S); assert gap*100>2*m*6                      # ranges rt, |t| <= 6K, stay apart
    print('%s packets: each column shows every +-s once; the %d ranges are disjoint; entries within %d K of the centres'%(kind,len(codes),100*(m+1)*max(map(abs,w))+6*m))
# --- the rule (path windows, true centres) --------------------------------------------------------------------
c0=3*10**7; R=new('path',1); G0=R.cen; M=R.M; K=R.K; q=K//100
lim={0:(-.04,.04),1:(-.501,.499),2:(-.49,.49),3:(-.49,.49),4:(-.49,.798),5:(-.49,.49)}; top=0; cnt=0
for c in range(6):
    lo,hi=lim[c]
    for i in range(4001):
        t=int((lo+(hi-lo)*i/4000)*M)
        if i%4==1: t=rng.choice((-1,1))*int(K*math.exp(rng.random()*math.log(.04*c0)))
        if i%40==2: t=rng.randint(-K,K)
        for v in itertools.product((-q,q),repeat=2):
            d=R.disp(R.complete(c,t,E(v)))
            for j in range(6):
                if j==c: continue
                f=.934 if abs(t)>7*M//100 and c!=4 else .53
                assert abs(d[j])<=max(K,f*abs(t)),(c,t/M,j,d[j]/M); top=max(top,abs(d[j])/M)
            val=[x+y for x,y in zip(d,G0)]; a=val[0]; b=a+R.g
            assert .45*M<=a<=.55*M and .45*M<=b<=.55*M and all(0<=val[j]<=M for j in (1,2)) and all(abs(x)<=R.J for x in val[3:]); cnt+=1
print('rule, path windows: %d extreme choices: other displacements <= max(K, .934|t|) for |t| > .07M, <= max(K, .53|t|) otherwise; at most %.3f M; all ranges kept'%(cnt,top))
R2=new('path',1); R2.K=6000; r0=60; side=2*r0+1; worstbad=0; special=[R2.g,-R2.g,0,1,-1]
for c in range(6):
    for i in range(14):
        if i<5 and c>=3: t=special[i]-G0[c]
        elif i<9 and c in (1,2): t=rng.choice((G0[0],G0[0]+R.g,G0[1],G0[2]))-G0[c]+rng.randint(-3,3)
        else: t=int(rng.uniform(*lim[c])*M)
        if c>=3 and t+G0[c] in (0,R.g): continue
        bad=0
        for v in itertools.product(range(-r0,r0+1),repeat=2):
            p=R2.complete(c,t,E(v)); d=R2.disp(p); bad+=not R2.valid(p) or any(j!=c and d[j]+G0[j]==R.g for j in (3,4,5))
        worstbad=max(worstbad,bad/side); assert bad<=15*side,(c,t,bad/side)
print('rule: refused choices at most %.1f lines (allowed 15), also at values made to collide'%worstbad)
# --- the spread: same marginals, no large value ---------------------------------------------------------------------
r=3
def key(f): return (lambda z:z[f[0]]) if len(f)==1 else (lambda z:z[f[1]]-z[f[0]])
def marg(x,f):
    g=key(f); A={}
    for z,a in x.items(): A[g(z)]=A.get(g(z),0)+a
    return {u:a for u,a in A.items() if a}
for k in (2,4):
    forms=[(i,) for i in range(k)]+[(i,i+1) for i in range(k-1)]
    for side in (None,0):                                        # a group away from the ends; a group with coordinate 0 near the left end
        nu={}
        for _ in range(4):
            z=tuple((1 if side==0 and i==0 else rng.randint(21,24)) for i in range(k)); nu[z]=nu.get(z,F(0))+F(rng.randint(1,5),10)
        def U(f,x):
            blocks=[(i,) for i in range(k) if i not in f]+([f] if len(f)==2 else []); assert len(blocks)==k-1; out={}
            rg=[range(0,2*r+1) if side==0 and 0 in b else range(-r,r+1) for b in blocks]; N=(2*r+1)**(k-1)
            for z,a in x.items():
                for s in itertools.product(*rg):
                    y=list(z)
                    for b,e in zip(blocks,s):
                        for i in b: y[i]+=e
                    y=tuple(y); out[y]=out.get(y,0)+a/N
            return out
        if k==4:                                                 # seven averages are too many here: each one is checked, which is all the proof uses
            for f in forms:
                u=U(f,nu); assert marg(nu,f)==marg(u,f) and max(u.values())<=max(marg(nu,f).values())/F(2*r+1)**(k-1) and min(map(min,u))>=0
        else:
            x=dict(nu)
            for f in forms:
                for z,a in U(f,x).items(): x[z]=x.get(z,0)-a
            w=dict(nu)
            for z,a in x.items(): w[z]=w.get(z,0)-a
            assert all(marg(nu,f)==marg(w,f) for f in forms) and max(map(abs,w.values()))<=8*sum(nu.values())/(2*r+1) and min(min(z) for z in w)>=0
print('spread: marginals kept exactly, values bounded as claimed (leaf: whole formula; path: each average)')
# --- constants --------------------------------------------------------------------------------------------------------------
lg=math.log10; cK=1/c0; q_=cK/60
assert 256*c0**3<=1e25
d1=math.ceil(math.log(.49/.07)/(-2*math.log(.934))); d2=math.ceil(math.log(.07*c0)/(-2*math.log(.53))); G=d1+d2; assert G==27
assert math.ceil(math.log(.5*c0)/(-2*math.log(.53)))<=14
lT3=lg(216*25*480)+G*lg(25); p1=q_**2/2; assert p1>1.5e-19
need=[('candidates (two free numbers)',lg(q_)+5*lg(p1)-lg(8),5),('signs',lg(.009/16)+2*lg(p1),2),('rotation',lg(cK/12/1300),24)]
for nme,l,pw in need: print('   room for %-32s 10^%.1f theta^%d M'%(nme,l,pw))
assert lT3-150<=min(l for _,l,_ in need)
print('constants: depth %d; T3 <= 10^%.1f (rho M + e H); rho = e = 10^-150 theta^24 fits everywhere'%(G,lT3))
assert 72*max(16/1.4e9**2,1.7/1.4e9)<1e-6; print('loads of the ordinary rows at most 10^-6 theta')
# --- pair loads: a path of 4 nodes, raw numbers z, 1-z in turn, own shifts --------------------------------------------------
def pairs(H,Rr,contact):
    M=H-1; n=4; ed=[(0,1),(1,2),(2,3)]; idx=[(v,) for v in range(n)]+ed+[(contact,)]; joint={}; eq={}; N=H*(Rr+1)**(n+1)
    for z in range(H):
        for e0 in range(Rr+1):
            for e in itertools.product(range(Rr+1),repeat=n):
                x=[(z if i%2==0 else M-z)+e[i]-e0 for i in range(n)]; val=x+[abs(x[a]-x[b]) for a,b in ed]+[x[contact]-2]
                for i in range(len(val)):
                    for j in range(i):
                        k=(i,j,val[i],val[j]); joint[k]=joint.get(k,0)+1
                        if (i<n)==(j<n) and val[i]==val[j]: eq[i,j]=eq.get((i,j),0)+1
    be=F(H,Rr+1); worst=0
    for (i,j,_,_),a in joint.items():
        if set(idx[i])!=set(idx[j]): ratio=F(a,N)*H*H/(4*be**4); worst=max(worst,ratio); assert ratio<=1
    assert all(F(a,N)<=2*be**4/H for a in eq.values())
    return float(worst)
print('pair loads, exact on a path of 4 nodes: at most %.3f and %.3f of the bound'%(pairs(13,3,1),pairs(20,4,2)))
