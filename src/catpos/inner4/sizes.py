"""INNER4, sizes. For t >= T0 every pair (v,t) has a layout all of whose size conditions hold.
All quantities are divided by t. A term that is only bounded (a node count of B, a rounding, a place 0 or 1) is an ATOM with a stated range, counted in nodes;
it enters with weight e = 1/t. The constraints and the conditions get easier as e falls, so a certificate at e = 1/T0 serves every t >= T0 (text, section 5).
Certificate: depth-first search. At a node the linear program asks for the least rho such that every condition list met so far has a condition with value <= rho.
Every condition is an inequality "whole number >= 0", so one that fails is <= -1 (functions fails and holds: how one run covers every t >= T0).
A node is closed if the least rho is above 1e-6. That bound is recomputed from the dual solution (class Problem, lp), so it does not depend on the tolerance of the solver. Otherwise the list with the best value at the LP solution is added, one child for each condition that may fail."""
import sys,os,time
import numpy as np
from scipy.optimize import linprog
from conds import F
N=int(os.environ.get('N','40')); d=1.0/N; T0=float(os.environ.get('T0','4000')); e=1/T0
W=int(os.environ.get('W','18')); BS=int(os.environ.get('BS','29'))   # Lemma 1: at most W steps of B on each side of v's step; at most BS nodes of B on each side of the tree
SL=0.26
NU=float(os.environ.get('NU','3'))     # hypothesis n >= NU t (n > 3t always, so NU = 3 is no restriction)
LAM=float(os.environ.get('LAM','2'))   # hypothesis R >= LAM t + 1 (LAM = 2 is no restriction: t <= (R-1)/2)
RNG={}                                   # atom -> (lo,hi)
class E:                                 # linear expression: LP variables (tuples/strings), '1' constant, atoms in RNG
    __slots__=('v',)
    def __init__(s,v=None): s.v=dict(v or {})
    def __add__(s,o):
        o=o if isinstance(o,E) else nodes(o); r=dict(s.v)
        for k,c in o.v.items(): r[k]=r.get(k,0)+c
        return E(r)
    __radd__=__add__
    def __mul__(s,c): return E({k:c*x for k,x in s.v.items()})
    __rmul__=__mul__
    def __neg__(s): return s*-1.0
    def __sub__(s,o): return s+(-(o if isinstance(o,E) else nodes(o)))
    def __rsub__(s,o): return (-s)+o
def nodes(n): return E({'n':float(n)})   # n nodes
def var(k): return E({k:1.0})
def const(c): return E({'1':float(c)})   # c times t
cnt=[0]
def atom(lo,hi,name=None):
    if name is None: cnt[0]+=1; name='q%d'%cnt[0]
    RNG[name]=(lo,hi); return E({name:1.0})
def parts(x):
    """replace atoms by their worst values: returns (LP part, constant in units of t, number of nodes)"""
    lp={}; c=0.0; m0=0.0; g={}
    for k,a in x.v.items():
        if k=='1': c+=a
        elif k=='n': m0+=a
        elif k in ('gR','gO','hR','hO'): g[k]=a
        elif k in RNG: lo,hi=RNG[k]; m0+=min(a*lo,a*hi)
        elif abs(a)>1e-15: lp[k]=a
    for s in 'RO':                       # 0<=g,h<=W and g+h<=BS (one side)
        p,q=g.get('g'+s,0),g.get('h'+s,0); m=max(0,BS-W); m0+=min(p*i+q*j for i,j in ((0,0),(W,0),(0,W),(W,min(W,m)),(min(W,m),W)))
    return lp,c,m0
def fails(x):
    """condition x >= 0 (a whole number). If it fails at some t >= T0, then lp + c + (m+1)/t <= 0, hence lp + c + min(m+1,0)/T0 <= 0. Returns (lp, c + min(m+1,0)/T0)."""
    lp,c,m=parts(x); return lp,c+e*min(m+1,0)
def holds(x):
    """hypothesis x >= 0 at some t >= T0, with best values: lp + c + m/t >= 0, hence lp + c + max(m,0)/T0 >= 0"""
    lp,c,m=parts(-x); return {k:-v for k,v in lp.items()},-c+e*max(-m,0)
gg=(E({'gR':1.0}),E({'gO':1.0})); hh=(E({'hR':1.0}),E({'hO':1.0})); U=(nodes(1),atom(0,1,'U')); C=atom(7,10,'c')
bb=tuple(gg[s]+U[s]+hh[s] for s in (0,1))
def rngs(x):
    """range of an expression made of atoms only"""
    return parts(x)[2],-parts(-x)[2]
def near(P,dr):
    """a cut whose number of R-nodes is that of the base cut P plus dr (atoms): its O-nodes differ by at most 2|dr|+1"""
    lo,hi=rngs(dr); return (P[0]+dr, P[1]+atom(-(2*max(0,-lo)+1) if lo<0 else 0, 2*max(0,hi)+1 if hi>0 else (1 if hi==0 else 0)))
def free(P): return near(P,atom(0,6))    # the first cut after P on the wanted side, or two or four steps later
def mu(m): return SL*(m[0]+m[1])-3       # at least the threshold floor(26|M|/100)-3
def minus(p,q): return (p[0]-q[0],p[1]-q[1])
def plus(*ps): return (sum((p[0] for p in ps),E()),sum((p[1] for p in ps),E()))
def M27(m): return m[0]-18               # 18 nodes on R give 27 nodes
RO='RO'
def shorts(k,H,G,XX,Yh):
    """options for slab k (k d <= X_R/t <= (k+1) d). H(i,0): base cut right of v with floor(i d t) nodes on R; H(i,1): with t-X_R+floor(i d t). G(i): left of v. The conditions are those of conds.py."""
    O=[]; x=minus(XX,gg); be=[atom(0,BS-1) for _ in (0,1)]; K=lambda lo,hi: atom(lo,hi); a=(bb,be,mu,K)
    def put(name,tag,*P): O.extend((name+tag+n[len(name) if n.startswith(name) else 0:],c) for n,c in F[name](*P,be,mu,K))
    endS=near(H(0,1),hh[0]+gg[0]-C); M=minus(endS,hh); y=minus(Yh,endS)          # cut decided by t when X lies below v
    q0=near(H(N,0),hh[0]-C); y0=minus(Yh,q0)                                     # and when it lies above
    put('S','',x,bb,M,y); put('L0','',x,bb,minus(q0,hh),y0); put('L1','',x,bb,M,y)
    for i in range(1,N+k):
        z=free(H(i,0)); dz=z[0]-H(i,0)[0]; q=near(H(i,1),dz+gg[0]-C); put('L2',str(i),x,bb,minus(z,hh),minus(q,z),minus(Yh,q))
    for i in range(1,N-k-1):
        z=free(H(i,0)); put('L4',str(i),x,bb,minus(z,hh),minus(endS,z),y); put('L7',str(i),x,bb,minus(z,hh),minus(endS,z),y)
    for i in range(1,N-1):
        z=free(H(i,0)); put('L6',str(i),x,bb,minus(z,hh),minus(q0,z),y0)
    for i in range(1,k+1):
        z=free(G(i)); dz=z[0]-G(i)[0]; q=near(H(i,1),dz+hh[0]-C); put('W',str(i),minus(XX,z),minus(z,gg),bb,minus(q,hh),minus(Yh,q))
    return O
KAPS=(.98,.96,.95,.9,.8,.7,.6,.5,.4,.3)   # X' of R2 and W keeps floor(kappa t) nodes on R (long X); above .95 only if X_R >= t
def longs(XX,Yh,G1,Gk,Gs,H1,Hk,Hs):
    """both sides long. G1/H1: cut with t nodes on R. Gk[j]/Hk[j]: the cut that leaves the outer piece X' (Y') floor(kappa_j t) nodes on R, None if not offered; Gs[j]/Hs[j]: cut with t-floor(kappa_j t) nodes on R."""
    O=[]; be=[atom(0,BS-1) for _ in (0,1)]; K=lambda lo,hi: atom(lo,hi)
    def one(tag,X,Y,g,h,G1,Gk,Hs):
        z=near(G1,g[0]-C); O.extend(('I'+tag+n[1:],c) for n,c in F['I'](minus(X,z),minus(z,g),bb,minus(Y,h),be,mu,K))
        for j in range(len(KAPS) if Gk else 0):
            if Gk[j] is None: continue
            dz=atom(-6,0); z=near(Gk[j],dz); q=near(Hs[j],h[0]-C+dz)          # z moves out by -dz nodes, X' loses... the count t stays right through q
            for f in ('R2','W'): O.extend((f[0]+tag+str(j)+n,c) for n,c in F[f](minus(X,z),minus(z,g),bb,minus(q,h),minus(Y,q),be,mu,K))
    for tag,X,Y,g,h,A in (('',XX,Yh,gg,hh,H1),("'",Yh,XX,hh,gg,G1)):          # L0: M on the side of Y
        q=near(A,h[0]-C); O.extend(('L'+tag+n[2:],c) for n,c in F['L0'](minus(X,g),bb,minus(q,h),minus(Y,q),be,mu,K))
    one('',XX,Yh,gg,hh,G1,Gk,Hs); one("'",Yh,XX,hh,gg,H1,Hk,Gs); return O
class Problem:
    def __init__(S,opts,hyps):
        S.O=opts; ks=set(['1'])
        L=[holds(x) for x in hyps]; S.opt=[[fails(x) for x in l] for _,l in opts]
        V=set(); [V.update(a) for a,_ in L]; [V.update(a) for l in S.opt for a,_ in l]
        S.V=sorted(V,key=str)+['rho']; S.ix={v:i for i,v in enumerate(S.V)}
        def row(a): 
            r=np.zeros(len(S.V)); 
            for k,c in a.items(): r[S.ix[k]]=c
            return r
        S.A=np.array([-row(a) for a,_ in L]); S.B=np.array([c for _,c in L]); S.C=[(np.array([row(a) for a,_ in l]),np.array([c for _,c in l])) for l in S.opt]
        # all conditions stacked, for speed
        S.big=np.vstack([c[0] for c in S.C]); S.bc=np.concatenate([c[1] for c in S.C]); S.st=np.cumsum([0]+[len(c[1]) for c in S.C])[:-1]
        S.nl=S.lv=S.ni=0; S.ms=9.; S.rc=S.gap=0.; S.used={}; S.cert=[]
    def lp(S,rows,rhs):
        S.nl+=1; c=np.zeros(len(S.V)); c[-1]=1; A=np.vstack([S.A]+rows) if rows else S.A; B=np.concatenate([S.B,rhs]) if rows else S.B
        r=linprog(c,A_ub=A,b_ub=B,bounds=[(0,None)]*(len(S.V)-1)+[(-1,1)],method='highs')
        if r.status==2:                                                        # no solution at all: do not trust the solver, bound from below the least s with A x - s <= B, 0 <= s <= 9
            c1=np.append(0*c,1.); r=linprog(c1,A_ub=np.hstack([A,-np.ones((len(A),1))]),b_ub=B,bounds=[(0,None)]*(len(S.V)-1)+[(-1,1),(0,9)],method='highs'); assert r.status==0,r.message
            y=np.maximum(0,-r.ineqlin.marginals); red=A.T@y; lb=-(y@B)-abs(red[-1])+9*min(0,1-y.sum()); S.rc=max(S.rc,-red[:-1].min()); assert lb>1e-6,('infeasible not certified',lb)
            S.ni+=1; S.ms=min(S.ms,lb); return 9.,None
        assert r.status==0,r.message
        y=np.maximum(0,-r.ineqlin.marginals); red=c+A.T@y                      # weak duality: any feasible point has rho >= red.x - y.B, with red.x >= 0 up to rounding
        lb=-(y@B)-abs(red[-1]); S.rc=max(S.rc,-red[:-1].min()); S.gap=max(S.gap,abs(r.fun-lb)); return min(r.fun,lb),r.x      # |rho| <= 1
    def run(S,tl=1e9):
        eps=1e-6
        st=[([],[])]; t0=time.time(); worst=9.
        while st:
            rows,rhs=st.pop(); v,x=S.lp(rows,rhs)
            if v>eps: S.lv+=1; worst=min(worst,v); continue
            if time.time()-t0>tl: return ('TIME',S.nl)
            val=np.minimum.reduceat(S.big@x+S.bc,S.st); j=int(np.argmax(val))
            if val[j]<=eps: return ('STUCK',round(float(val[j]),5),S.O[j][0],{k:round(float(x[S.ix[k]]),3) for k in S.V if not isinstance(k,tuple)})
            S.used[S.O[j][0]]=S.used.get(S.O[j][0],0)+1; M,c=S.C[j]
            for i in range(len(c)):
                r=M[i].copy(); r[-1]-=1; st.append((rows+[r[None,:]],rhs+[-c[i]]))
        return ('CLOSED',S.nl,S.lv,len(S.used),float('%.2g'%(worst/e)),float('%.1g'%max(S.rc,S.gap)),S.ni,float('%.2g'%(S.ms/e)))
def stretch(p,q): # nodes between two cuts: o<=2r+1, r<=2o+1
    r,o=q[0]-p[0],q[1]-p[1]; return [2*r+1-o,2*o+1-r]
XX=(var('XR'),var('XO')); Rt=var('Rt'); Yh=(Rt-XX[0]-1,var('YO')); ZERO=(E(),E())
def short_problem(k):
    seenH={};seenG={}
    def H(i,s):
        if (i,s)==(0,0): return ZERO
        if (i,s) not in seenH: th=atom(-1,0) if i%N else E(); seenH[i,s]=((const(1)-XX[0] if s else E())+const(i*d)+th,var(('H',i,s)))
        return seenH[i,s]
    def G(i):
        if i not in seenG: seenG[i]=(const(i*d)+atom(-1,0),var(('G',i)))
        return seenG[i]
    O=shorts(k,H,G,XX,Yh); lo,hi=k*d,(k+1)*d; mid=lo+d/2
    h=[XX[0]-const(lo),const(hi)-XX[0],2*XX[0]+1-XX[1],2*XX[1]+1-XX[0],Rt-const(LAM)-1,XX[0]+XX[1]+Yh[0]+Yh[1]+2-const(NU)]
    P=[ZERO]+[seenH[q] for q in sorted(seenH,key=lambda q:q[0]*d+(1-mid if q[1] else 0))]
    for p,q in zip(P,P[1:]): h+=stretch(p,q)
    for q in sorted(seenH):
        pos=q[0]*d+((1-lo) if q[1] else 0)
        if pos<=LAM-(lo if q[1] else hi)+1e-9: h+=stretch(seenH[q],Yh)
    P=[ZERO]+[seenG[i] for i in sorted(seenG)]+[XX]
    for p,q in zip(P,P[1:]): h+=stretch(p,q)
    return Problem(O,h)
def run_long(xl,xh,yl,yh,tl):
    """both sides long: xl t <= X_R <= xh t, yl t <= Y_R <= yh t, all bounds at least .95; 99 = no upper bound. Bounds below 1 end at 1. Above 1 the cut with t nodes on R exists; below 1 it does not, and I (or L0) with M on that side is not offered."""
    G1=(const(1),var('G1')); H1=(const(1),var('H1')); h=[Rt-const(LAM)-1,XX[0]+XX[1]+Yh[0]+Yh[1]+2-const(NU)]
    def side(P,A1,lo,hi,n):
        sg=lo>=1; r=[2*P[0]+1-P[1],2*P[1]+1-P[0],P[0]-const(lo)]+([const(hi)-P[0]] if hi<99 else []); ak=[]; s=[]
        for j,kp in enumerate(KAPS): fl=const(kp)+atom(-1,0); s.append((const(1)-fl,var((n,'s',j)))); ak.append((P[0]-fl,var((n,'k',j))) if kp<=.95 or sg else None)
        for ch in (s,ak):
            c0=[ZERO]+[q for q in ch if q]+([A1] if sg and ch is s else [])+[P]
            for p,q in zip(c0,c0[1:]): r+=stretch(p,q)
        if sg:                                                              # the cut at t among the cuts X_R - kappa t: neighbours only
            below=[j for j,kp in enumerate(KAPS) if hi<=1+kp]; above=[j for j,kp in enumerate(KAPS) if lo>=1+kp+1/T0]
            if below: r+=stretch(ak[max(below)],A1)
            if above: r+=stretch(A1,ak[min(above)])
        return r,ak,s
    hx,Gk,Gs=side(XX,G1,xl,xh,'G'); hy,Hk,Hs=side(Yh,H1,yl,yh,'H')
    O=[o for o in longs(XX,Yh,G1,Gk,Gs,H1,Hk,Hs) if not (o[0][0]=='I' and (yl if o[0][1]=="'" else xl)<1) and not (o[0][0]=='L' and (xl if o[0][1]=="'" else yl)<1)]
    return Problem(O,h+hx+hy).run(tl=tl)
def split(j):
    """halve the longer of the two ranges of a long case; an open range [a,99) with a < 4 is cut at a + 1; None if everything is short enough"""
    xl,xh,yl,yh=j[1]; w=lambda l,h: h-l if h<99 else (5. if l<4 else 0.); wx,wy=w(xl,xh),w(yl,yh)
    if max(wx,wy)<.03: return None
    cut=lambda l,h: round((l+h)/2,6) if h<99 else l+1
    if wx>=wy: c=cut(xl,xh); return [('long',(xl,c,yl,yh)),('long',(c,xh,yl,yh))]
    c=cut(yl,yh); return [('long',(xl,xh,yl,c)),('long',(xl,xh,c,yh))]
def setN(n):
    global N,d
    N=n; d=1.0/n
def job(j):
    """one problem: ('long',case) or ('short',n,k): slab k/n <= X_R/t <= (k+1)/n on a grid of step t/n"""
    t=time.time(); tl=float(sys.argv[1])
    if j[0]=='long': r=run_long(*j[1],min(tl,8) if split(j) else tl)      # short limit while the case can still be halved
    else: setN(j[1]); r=short_problem(j[2]).run(tl=tl)
    return j,r,round(time.time()-t,1)
if __name__=="__main__":
    import concurrent.futures as cf
    nmax=int(sys.argv[2]); t0=time.time(); bad=lps=ni=0; least=ms=9e9; err=0.
    rg=[(.95,1.),(1.,1.9),(1.9,99)]; todo=[('long',a+b) for a in rg for b in rg if (a[0]>=1 or b[0]>=1)]+[('short',20,k) for k in range(19)]
    if len(sys.argv)>3: todo=[j for j in todo if j[0]==sys.argv[3]]
    with cf.ProcessPoolExecutor(int(os.environ.get('P','4'))) as p:
        run={p.submit(job,j) for j in todo}
        while run:
            done,run=cf.wait(run,return_when=cf.FIRST_COMPLETED)
            for f in done:
                j,r,t=f.result()
                if r[0]=='CLOSED': lps+=r[1]; least=min(least,r[4]); err=max(err,r[5]); ni+=r[6]; ms=min(ms,r[7]); print(j[0],j[1] if j[0]=='long' else 'X_R/t %.5f to %.5f'%(j[2]/j[1],(j[2]+1)/j[1]),r,t,'s',flush=True)
                elif j[0]=='short' and 2*j[1]<=nmax: run|={p.submit(job,('short',2*j[1],2*j[2]+q)) for q in (0,1)}       # grid too coarse: halve the slab and the grid
                elif j[0]=='long' and split(j): run|={p.submit(job,q) for q in split(j)}
                else: bad+=1; print('OPEN',j,r,t,'s',flush=True)
    print('T0 %g NU %g LAM %g W %d BS %d: linear programs in closed trees %d, least closing value %g nodes, largest dual error %g, leaves without any solution %d (least slack %g nodes), %s, %d s'%(T0,NU,LAM,W,BS,lps,least,err,ni,ms,'ALL CLOSED' if not bad else '%d OPEN'%bad,time.time()-t0))
