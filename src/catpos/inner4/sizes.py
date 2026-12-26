"""INNER4, sizes. For t >= T0 every pair (v,t) has a layout all of whose size conditions hold.
All quantities are divided by t. A term that is only bounded (a node count of B, a rounding, a place 0 or 1) is an ATOM with a stated range, counted in nodes;
it enters with weight e = 1/t. The constraints and the conditions get easier as e falls, so a certificate at e = 1/T0 serves every t >= T0 (text, section 5).
Certificate: depth-first search. At a node the linear program asks for the least rho such that every condition list met so far has a condition with value <= rho.
Every condition is an inequality "whole number >= 0", so one that fails is <= -1 (functions fails and holds: how one run covers every t >= T0).
A node is closed if the least rho is above 1e-6. That bound is recomputed from the dual solution (class Problem, lp), so it does not depend on the tolerance of the solver. Otherwise the list with the best value at the LP solution is added, one child for each condition that may fail."""
import sys,os,time
import numpy as np
import scipy.sparse as sp
from scipy.optimize import linprog
from conds import F
N=int(os.environ.get('N','40')); d=1.0/N; T0=float(os.environ.get('T0','4000')); e=1/T0
# The short piece B, by layout: (most steps left of v's step, most steps right of it, most nodes on R, most nodes on O), as printed by lemma1 (uses A, B, D, E, F) and lemma2 (big, L0)
BOX={'I':(14,14,19,23),'S':(14,14,19,23),'L6':(14,14,19,23),'L7':(14,14,19,23),'L1':(13,13,15,23),'L4':(13,13,15,23),'L2':(17,17,19,29),'W':(17,17,19,29),'R2':(16,16,20,28),'L0':(11,18,15,21)}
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
        elif isinstance(k,tuple) and k[0]=='B': g.setdefault(k[1:3],{})[k[3]]=a
        elif k in RNG: lo,hi=RNG[k]; m0+=min(a*lo,a*hi)
        elif abs(a)>1e-15: lp[k]=a
    for (l,s),co in g.items():           # nodes g before and h after v's step on one side: 0<=g<=steps before, 0<=h<=steps after, and on R g+h <= (nodes of B on R)-1, since v is one of them; on O g+h <= nodes of B on O
        A,Z,r,o=BOX[l]; T=r-1 if s==0 else o; p,q=co.get('g',0),co.get('h',0)
        m0+=min(p*i+q*j for i,j in ((0,0),(min(A,T),0),(0,min(Z,T)),(min(A,T),min(Z,T-min(A,T))),(min(A,T-min(Z,T)),min(Z,T))))
    return lp,c,m0
def fails(x):
    """condition x >= 0 (a whole number). If it fails at some t >= T0, then lp + c + (m+1)/t <= 0, hence lp + c + min(m+1,0)/T0 <= 0. Returns (lp, c + min(m+1,0)/T0)."""
    lp,c,m=parts(x); return lp,c+e*min(m+1,0)
def holds(x):
    """hypothesis x >= 0 at some t >= T0, with best values: lp + c + m/t >= 0, hence lp + c + max(m,0)/T0 >= 0"""
    lp,c,m=parts(-x); return {k:-v for k,v in lp.items()},-c+e*max(-m,0)
U=(nodes(1),atom(0,1,'U')); C=atom(7,10,'c')
def box(l):
    """for layout l: nodes of B before v's step, after it, all of B, and a place in B, each as a pair (R, O)"""
    g=tuple(E({('B',l,s,'g'):1.0}) for s in (0,1)); h=tuple(E({('B',l,s,'h'):1.0}) for s in (0,1)); return g,h,tuple(g[s]+U[s]+h[s] for s in (0,1)),(atom(0,BOX[l][2]-1),atom(0,BOX[l][3]-1))
def rngs(x):
    """range of an expression made of atoms only"""
    return parts(x)[2],-parts(-x)[2]
def near(P,dr):
    """Base cuts (H, G, G1, H1, Gs, Gk, Hs, Hk) are always the FIRST cut from v outwards with the stated number of nodes on R, so equal numbers mean the same cut. This: a cut whose number of R-nodes is that of the base cut P plus dr (atoms): its O-nodes differ by at most 2|dr|+1"""
    lo,hi=rngs(dr); return (P[0]+dr, P[1]+atom(-(2*max(0,-lo)+1) if lo<0 else 0, 2*max(0,hi)+1 if hi>0 else (1 if hi==0 else 0)))
def free(P): return near(P,atom(0,6))    # the first cut after P on the wanted side, or two or four steps later
def mu(m): return SL*(m[0]+m[1])-3       # at least the threshold floor(26|M|/100)-3
def minus(p,q): return (p[0]-q[0],p[1]-q[1])
def plus(*ps): return (sum((p[0] for p in ps),E()),sum((p[1] for p in ps),E()))
def M27(m): return m[0]-18               # 18 nodes on R give 27 nodes
RO='RO'
def shorts(k,H,G,XX,Yh):
    """options for slab k (k d <= X_R/t <= (k+1) d). H(i,0): base cut right of v with floor(i d t) nodes on R; H(i,1): with t-X_R+floor(i d t). G(i): left of v. The conditions are those of conds.py."""
    O=[]; K=lambda lo,hi: atom(lo,hi)
    def put(l,tag,z=None,dz=None,cut='S'):
        g,h,bb,be=box(l); x=minus(XX,g)
        if cut=='S': q=near(H(0,1),h[0]+g[0]-C)                              # cut decided by t when X lies below v
        elif cut=='0': q=near(H(N,0),h[0]-C)                                 # and when it lies above
        else: q=near(cut,dz+(h[0] if l=='W' else g[0])-C)                    # L2, W: two pieces share the count
        y=minus(Yh,q)
        if l=='W': P=(minus(XX,z),minus(z,g),bb,minus(q,h),y)
        elif z is None: P=(x,bb,minus(q,h),y)
        else: P=(x,bb,minus(z,h),minus(q,z),y)
        O.extend((l+tag+n[len(l) if n.startswith(l) else 0:],c) for n,c in F[l](*P,be,mu,K))
    put('S',''); put('L0','',cut='0'); put('L1','')
    for i in range(1,N+k): z=free(H(i,0)); put('L2',str(i),z,z[0]-H(i,0)[0],H(i,1))
    for i in range(1,N-k-1): z=free(H(i,0)); put('L4',str(i),z); put('L7',str(i),z)
    for i in range(1,N-1): put('L6',str(i),free(H(i,0)),cut='0')
    for i in range(1,k+1): z=free(G(i)); put('W',str(i),z,z[0]-G(i)[0],H(i,1))
    return O
KAPS=(.98,.96,.95,.9,.8,.7,.6,.5,.4,.3)   # X' of R2 and W keeps floor(kappa t) nodes on R (long X); above .95 only if X_R >= t
def longs(XX,Yh,G1,Gk,Gs,H1,Hk,Hs):
    """both sides long. G1/H1: cut with t nodes on R. Gk[j]/Hk[j]: the cut that leaves the outer piece X' (Y') floor(kappa_j t) nodes on R, None if not offered; Gs[j]/Hs[j]: cut with t-floor(kappa_j t) nodes on R."""
    O=[]; K=lambda lo,hi: atom(lo,hi)
    def one(tag,X,Y,G1,H1,Gk,Hs):                                            # X is the side called left in the layout
        g,h,bb,be=box('I'); z=near(G1,g[0]-C); O.extend(('I'+tag+n[1:],c) for n,c in F['I'](minus(X,z),minus(z,g),bb,minus(Y,h),be,mu,K))
        g,h,bb,be=box('L0'); q=near(H1,h[0]-C); O.extend(('L'+tag+n[2:],c) for n,c in F['L0'](minus(X,g),bb,minus(q,h),minus(Y,q),be,mu,K))
        for j in range(len(KAPS)):
            if Gk[j] is None: continue
            for f in ('R2','W'):                                             # X' keeps -dz nodes more than floor(kappa t), M2 has as many fewer
                g,h,bb,be=box(f); dz=atom(-6,0); z=near(Gk[j],dz); q=near(Hs[j],h[0]-C+dz); O.extend((f[0]+tag+str(j)+n,c) for n,c in F[f](minus(X,z),minus(z,g),bb,minus(q,h),minus(Y,q),be,mu,K))
    one('',XX,Yh,G1,H1,Gk,Hs); one("'",Yh,XX,H1,G1,Hk,Gs); return O
class Problem:
    """opts: the options; hyps: the hypotheses that are always present; chains: [(cuts, last cut, tie)], cuts = [(name of its O-variable, cut, position(x) in units of t)] in the order of the word.
    Of a chain only the cuts named in the branch enter the linear program: "Sizes" between each and the next one, and between it and the last cut if tie(i). A branch uses few cuts, so the programs are small."""
    def __init__(S,opts,hyps,chains=()):
        S.O=opts; S.chains=chains; S.cache={}
        L=[holds(x) for x in hyps]; S.opt=[[fails(x) for x in l] for _,l in opts]
        V=set(); [V.update(a) for a,_ in L]; [V.update([n]) for ch in chains for n,_,_ in ch[0]]; [V.update(a) for l in S.opt for a,_ in l]
        S.V=sorted(V,key=str)+['rho']; S.ix={v:i for i,v in enumerate(S.V)}
        def matrix(L):
            I=[];J=[];D=[]
            for i,(a,_) in enumerate(L):
                for k,c in a.items(): I.append(i); J.append(S.ix[k]); D.append(c)
            return sp.csr_matrix((D,(I,J)),shape=(len(L),len(S.V)))
        S.A=-matrix(L); S.B=np.array([c for _,c in L])
        flat=[x for l in S.opt for x in l]; S.big=matrix(flat); S.bc=np.array([c for _,c in flat]); S.st=np.cumsum([0]+[len(l) for l in S.opt])      # all conditions stacked: option j has rows st[j] to st[j+1]-1
        r=np.zeros((1,len(S.V))); r[0,-1]=1; S.bigr=(S.big-sp.csr_matrix(np.ones((len(flat),1)))@sp.csr_matrix(r)).tocsr(); del S.opt       # condition - rho <= 0
        S.nl=S.lv=S.ni=0; S.ms=9.; S.rc=S.gap=0.; S.used={}; S.cert=[]
    def rowof(S,ch,i,j):
        """the two inequalities "Sizes" between cuts i and j of chain ch (-1: start, None: last cut)"""
        if (ch,i,j) not in S.cache:
            cuts,last,_=S.chains[ch]; p=ZERO if i<0 else cuts[i][1]; q=last if j is None else cuts[j][1]; S.cache[ch,i,j]=[holds(x) for x in stretch(p,q)]
        return S.cache[ch,i,j]
    def lp(S,rows,more=frozenset()):
        S.nl+=1; M=S.bigr[rows] if rows else None; named=(set(M.indices) if rows else set())|more; extra=[]; S.now=[]
        for ch,(cuts,last,tie) in enumerate(S.chains):
            u=[i for i,q in enumerate(cuts) if S.ix[q[0]] in named]; S.now.append(u)
            for i,j in zip([-1]+u,u): extra+=S.rowof(ch,i,j)
            for i in u:
                if tie(i): extra+=S.rowof(ch,i,None)
        use=sorted(named|set(S.A.indices)|{len(S.V)-1}); at={v:k for k,v in enumerate(use)}; S.use=use       # the variables that occur; rho is the last one
        E_=np.zeros((len(extra),len(use)))
        for i,(a,_) in enumerate(extra):
            for k,co in a.items(): E_[i,at[S.ix[k]]]-=co
        c=np.zeros(len(use)); c[-1]=1; A=np.vstack([S.A[:,use].toarray(),E_]+([M[:,use].toarray()] if rows else [])); B=np.concatenate([S.B,[co for _,co in extra],-S.bc[rows]] if rows else [S.B,[co for _,co in extra]])
        r=linprog(c,A_ub=A,b_ub=B,bounds=[(0,None)]*(len(use)-1)+[(-1,1)],method='highs')
        if r.status==2:                                                        # no solution at all: do not trust the solver, bound from below the least s with A x - s <= B, 0 <= s <= 9
            c1=np.append(0*c,1.); r=linprog(c1,A_ub=np.hstack([A,-np.ones((len(A),1))]),b_ub=B,bounds=[(0,None)]*(len(use)-1)+[(-1,1),(0,9)],method='highs'); assert r.status==0,r.message
            y=np.maximum(0,-r.ineqlin.marginals); red=A.T@y; lb=-(y@B)-abs(red[-1])+9*min(0,1-y.sum()); S.rc=max(S.rc,-red[:-1].min()); assert lb>1e-6,('infeasible not certified',lb)
            S.ni+=1; S.ms=min(S.ms,lb); return 9.,None
        assert r.status==0,r.message
        y=np.maximum(0,-r.ineqlin.marginals); red=c+A.T@y                      # weak duality: any feasible point has rho >= red.x - y.B, with red.x >= 0 up to rounding
        lb=-(y@B)-abs(red[-1]); S.rc=max(S.rc,-red[:-1].min()); S.gap=max(S.gap,abs(r.fun-lb)); return min(r.fun,lb),r.x      # |rho| <= 1
    def fill(S,x):
        """values for the cuts that were not in the program, on straight lines between those that were. Only used to choose the next option."""
        f=np.zeros(len(S.V)); f[S.use]=x
        for ch,(cuts,last,_) in enumerate(S.chains):
            pos=np.array([q[2](f[S.ix['XR']]) for q in cuts]); idx=np.array([S.ix[q[0]] for q in cuts],dtype=int); u=S.now[ch]; end=[sum(co*f[S.ix[k]] for k,co in last[s].v.items() if k in S.ix) for s in (0,1)]
            P=[0.]+[pos[i] for i in u if pos[i]<end[0]]+[end[0]]; O=[0.]+[f[idx[i]] for i in u if pos[i]<end[0]]+[end[1]]; g=np.interp(pos,P,O); keep=f[idx[u]].copy(); f[idx]=g; f[idx[u]]=keep
        return f
    def run(S,tl=1e9):
        eps=1e-6
        st=[([],frozenset())]; t0=time.time(); worst=9.
        while st:
            rows,more=st.pop(); v,x=S.lp(rows,more)
            if v>eps: S.lv+=1; worst=min(worst,v); continue
            if time.time()-t0>tl: return ('TIME',S.nl)
            x=S.fill(x); val=np.minimum.reduceat(S.big@x+S.bc,S.st[:-1]); j=int(np.argmax(val))
            if val[j]<=eps:                                                   # perhaps only the guessed values are bad: let the cuts of the five best options into the program and solve again
                new=frozenset(int(q) for i in np.argsort(-val)[:5] for q in S.big[S.st[i]:S.st[i+1]].indices)|more
                if new!=more: st.append((rows,new)); continue
                return ('STUCK',round(float(val[j]),5),S.O[j][0],{k:round(float(x[S.ix[k]]),3) for k in S.V if not isinstance(k,tuple)})
            S.used[S.O[j][0]]=S.used.get(S.O[j][0],0)+1; st+=[(rows+[i],more) for i in range(S.st[j],S.st[j+1])]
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
    h=stretch(ZERO,Yh)+[XX[0]-const(lo),const(hi)-XX[0],2*XX[0]+1-XX[1],2*XX[1]+1-XX[0],Rt-const(LAM)-1,XX[0]+XX[1]+Yh[0]+Yh[1]+2-const(NU)]
    qs=sorted(seenH,key=lambda q:q[0]*d+(1-mid if q[1] else 0)); tieH=lambda i: qs[i][0]*d+((1-lo) if qs[i][1] else 0)<=LAM-(lo if qs[i][1] else hi)+1e-9       # tie: the cut certainly comes before the end of the word
    cH=[(('H',)+q,seenH[q],(lambda xr,q=q: q[0]*d+(1-xr if q[1] else 0))) for q in qs]; cG=[(('G',i),seenG[i],(lambda xr,i=i: i*d)) for i in sorted(seenG)]
    return Problem(O,h,[(cH,Yh,tieH),(cG,XX,lambda i: True)])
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
    print('T0 %g NU %g LAM %g : linear programs in closed trees %d, least closing value %g nodes, largest dual error %g, leaves without any solution %d (least slack %g nodes), %s, %d s'%(T0,NU,LAM,lps,least,err,ni,ms,'ALL CLOSED' if not bad else '%d OPEN'%bad,time.time()-t0))
