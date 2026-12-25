"""INNER4, sizes. For t >= T0 every pair (v,t) has a layout all of whose size conditions hold.
All quantities are divided by t. A term that is only bounded (a node count of B, a rounding, a place 0 or 1) is an ATOM with a stated range, counted in nodes;
it enters with weight e = 1/t. The constraints and the conditions get easier as e falls, so a certificate at e = 1/T0 serves every t >= T0 (text, section 5).
Certificate: depth-first search. At a node the linear program asks for the least rho such that every condition list met so far has a condition with value <= rho.
If rho > 0 the node is closed. Otherwise the list with the best value at the LP solution is added, one child for each condition that may fail."""
import sys,os,time
import numpy as np
from scipy.optimize import linprog
N=int(os.environ.get('N','40')); d=1.0/N; T0=float(os.environ.get('T0','4000')); e=1/T0
W=int(os.environ.get('W','18')); BS=int(os.environ.get('BS','26'))   # Lemma 1: at most W steps of B on each side of v's step; at most BS nodes of B on each side of the tree
SL=0.26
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
def low(x):
    """replace atoms by their worst values: returns (LP part, constant in units of t)"""
    lp={}; c=0.0; g={}
    for k,a in x.v.items():
        if k=='1': c+=a
        elif k=='n': c+=a*e
        elif k in ('gR','gO','hR','hO'): g[k]=a
        elif k in RNG: lo,hi=RNG[k]; c+=e*min(a*lo,a*hi)
        elif abs(a)>1e-15: lp[k]=a
    for s in 'RO':                       # 0<=g,h<=W and g+h<=BS (one side)
        p,q=g.get('g'+s,0),g.get('h'+s,0); m=max(0,BS-W); c+=e*min(p*i+q*j for i,j in ((0,0),(W,0),(0,W),(W,min(W,m)),(min(W,m),W)))
    return lp,c
gg=(E({'gR':1.0}),E({'gO':1.0})); hh=(E({'hR':1.0}),E({'hO':1.0})); U=(nodes(1),atom(0,1,'U')); C=atom(7,10,'c')
bb=tuple(gg[s]+U[s]+hh[s] for s in (0,1))
def rngs(x):
    """range of an expression made of atoms only"""
    lo=low(x)[1]/e; hi=-low(-x)[1]/e; return lo,hi
def near(P,dr):
    """a cut whose number of R-nodes is that of the base cut P plus dr (atoms): its O-nodes differ by at most 2|dr|+1"""
    lo,hi=rngs(dr); return (P[0]+dr, P[1]+atom(-(2*max(0,-lo)+1) if lo<0 else 0, 2*max(0,hi)+1 if hi>0 else (1 if hi==0 else 0)))
def free(P): return near(P,atom(0,6))    # the first cut after P on the wanted side, or two or four steps later
def mu(m): return SL*(m[0]+m[1])-3       # at least the threshold floor(26|M|/100)-3
def minus(p,q): return (p[0]-q[0],p[1]-q[1])
def plus(*ps): return (sum((p[0] for p in ps),E()),sum((p[1] for p in ps),E()))
def M27(m): return m[0]-18               # 18 nodes on R give 27 nodes
RO='RO'
def last_wide(M): return [M27(M)]
def answers(name,pre,M,D,f,y,below):
    """last long piece M, lowest or with only `below` above its last step; first step at depth D on side f (None: depth 0 or 1). Y on top."""
    out=[]
    for l in (0,1):
        u=below[l]; m=mu(M)
        if D is None: out.append((name+'e'+RO[l],pre+[M27(M),M[l]-2-(m+1),y[1-l]-1-(m+1+u)]))
        else:
            out.append((name+'d'+RO[l],pre+[M27(M),D-m,M[f]-2-D,y[1-l]-1-(1+u)]))
            out.append((name+'p'+RO[l],pre+[M27(M),D-1,M[f]-1-m-D,y[1-l]-1-(M[l]-1+u)]))
    return out
def shorts(k,H,G,XX,Yh):
    """layouts for slab k (k d <= X_R/t <= (k+1) d). H(i,0): base cut right of v with floor(i d t) nodes on R; H(i,1): with t-X_R+floor(i d t). G(i): left of v."""
    O=[]; x=minus(XX,gg); big=[x[0]-13]
    rest=lambda q: minus(Yh,q)
    be=[atom(0,BS-1) for _ in (0,1)]     # place of e or f in B when only its parity is asked
    endS=near(H(0,1),hh[0]+gg[0]-C); M=minus(endS,hh); y=rest(endS); yo=[y[0]-13]
    for s in (0,1): O+=answers('S'+RO[s],big+yo+[x[1-s]-1-(M[s]+be[s])],M,None,None,y,bb)                     # S  X<M<B<Y
    q=near(H(N,0),hh[0]-C); O+=answers('L0',[rest(q)[0]-13],minus(q,hh),None,None,rest(q),plus(bb,x))            # L0 M<B<X<Y  (X may be small: Lemma 2)
    for s in (0,1): O+=answers('L1'+RO[s],big+yo+[x[1-s]-be[1-s]-1],M,be[s]+x[s],1-s,y,plus(bb,x))               # L1 M<X<B<Y
    for i in range(1,N+k):                                                                                       # L2 M3<X<B<M2<Y
        z=free(H(i,0)); q=(None,None); dz=z[0]-H(i,0)[0]; q=near(H(i,1),dz+gg[0]-C); m2=minus(z,hh); m3=minus(q,z); y2=rest(q); un=plus(x,bb,m2)
        for t in (0,1):
            lo=x[t]+bb[t]+mu(m2); hi=x[t]+bb[t]+m2[t]-2; f=m3[1-t]; pre=big+[y2[0]-13,M27(m2),M27(m3),hi-lo-1]+[x[s]-be[s]-1 for s in (0,1)]
            for l in (0,1):
                O.append((f'L2i{i}'+RO[t]+RO[l],pre+[hi-mu(m3)-1,f-2-lo-1,f-2-mu(m3)-1,y2[1-l]-1-(1+un[l])]))
                O.append((f'L2p{i}'+RO[t]+RO[l],pre+[f-1-mu(m3)-lo-1,y2[1-l]-1-(m3[l]-1+un[l])]))
    for i in range(1,N-k-1):                                                                                     # two long pieces with t-c-x_R nodes on R together
        z=free(H(i,0)); m2=minus(z,hh); m3=minus(endS,z); un=plus(x,bb,m2); pre0=big+yo+[M27(m2)]
        for s in (0,1):
            for t in (0,1):                                                                                      # L4 M3<M2<X<B<Y
                D=be[s]+x[s]; pr=pre0+[x[1-s]-be[1-s]-1]
                O+=answers(f'L4d{i}'+RO[s]+RO[t],pr+[D-mu(m2),m2[1-s]-2-D],m3,m2[t]-1-atom(0,1),1-t,y,un)
                O+=answers(f'L4p{i}'+RO[s]+RO[t],pr+[D-1,m2[1-s]-1-mu(m2)-D],m3,None,None,y,un)
                hi=x[t]+m2[t]-1-mu(m2); f=m3[1-t]; pr=pre0+[M27(m3),x[1-s]-1-(m2[s]+be[s]),m2[t]-1-mu(m2)-2]     # L7 M3<X<M2<B<Y
                for l in (0,1):
                    O.append((f'L7i{i}'+RO[s]+RO[t]+RO[l],pr+[f-2-(x[t]+1)-1,hi-mu(m3)-1,f-2-mu(m3)-1,y[1-l]-1-(1+un[l])]))
                    O.append((f'L7p{i}'+RO[s]+RO[t]+RO[l],pr+[f-1-mu(m3)-(x[t]+2),y[1-l]-1-(m3[l]-1+un[l])]))
    q=near(H(N,0),hh[0]-C); y3=rest(q)
    for i in range(1,N-1):                                                                                       # L6 M3<M2<B<X<Y
        z=free(H(i,0)); m2=minus(z,hh); m3=minus(q,z); un=plus(x,bb,m2)
        for t in (0,1):
            hi=m2[t]-1-mu(m2); f=m3[1-t]; pr=[y3[0]-13,M27(m2),M27(m3)]
            for l in (0,1):
                O.append((f'L6i{i}'+RO[t]+RO[l],pr+[hi-2,hi-mu(m3)-1,f-2-mu(m3)-1,y3[1-l]-1-(1+un[l])]))
                O.append((f'L6e{i}'+RO[t]+RO[l],pr+[hi-1,m3[l]-2-(mu(m3)+1),y3[1-l]-1-(mu(m3)+1+un[l])]))
    for i in range(1,k+1):                                                                                       # W  M2<X'<B<M1<Y
        z=free(G(i)); dz=z[0]-G(i)[0]; m1=minus(z,gg); xp=minus(XX,z); q=near(H(i,1),dz+hh[0]-C); m2=minus(q,hh); y2=rest(q)
        for t in (0,1):
            for s in (0,1): O+=answers(f'W{i}'+RO[t]+RO[s],[xp[0]-13,y2[0]-13,M27(m1),m1[1-t]-2-(mu(m1)+1),xp[t]-1-(mu(m1)+1+bb[t])],m2,be[s]+xp[s],1-s,y2,plus(xp,bb,m1))
    return O
KAP=.9
def longs(XX,Yh,G1,Gk,H1,Hk):
    """both sides long. G1/H1: cut with t nodes on R; Gk/Hk: base cuts for R2 or None: left cut leaving X' floor(.9t) nodes on R, right cut with t-floor(.9t)."""
    O=[]; be=[atom(0,BS-1) for _ in (0,1)]
    def one(tag,X,Y,g,h,G1,Gk,Hk):
        z=near(G1,g[0]-C); m=minus(z,g); xp=minus(X,z); y=minus(Y,h)                                             # I  M<B<X'<Y
        for t in (0,1):
            for s in (0,1): O.append((f'I{tag}'+RO[t]+RO[s],[M27(m),xp[0]-13,y[0]-13,m[1-t]-2-(mu(m)+1),xp[t]-1-(mu(m)+1+bb[t]),y[1-s]-1-(be[s]+xp[s])]))
        if Gk is not None:                                                                                       # R2 X'<M2<B<M1<Y
            dz=atom(-6,0); z=near(Gk,dz); m1=minus(z,g); xp=minus(X,z); q=near(Hk,h[0]-C+dz); m2=minus(q,h); y=minus(Y,q)
            for t in (0,1):
                for l in (0,1): O.append((f'R{tag}'+RO[t]+RO[l],[M27(m1),M27(m2),xp[0]-13,y[0]-13,m1[1-t]-2-(mu(m1)+1),xp[t]-1-(mu(m1)+1+bb[t]+m2[t]),m2[l]-2-(mu(m2)+1),y[1-l]-1-(mu(m2)+1+bb[l]+m1[l])]))
    one('',XX,Yh,gg,hh,G1,Gk[0],Hk[0]); one("'",Yh,XX,hh,gg,H1,Hk[1],Gk[1]); return O
class Problem:
    def __init__(S,opts,hyps):
        S.O=opts; ks=set(['1'])
        L=[low(x) for x in hyps]; S.opt=[[low(x) for x in l] for _,l in opts]
        V=set(); [V.update(a) for a,_ in L]; [V.update(a) for l in S.opt for a,_ in l]
        S.V=sorted(V,key=str)+['rho']; S.ix={v:i for i,v in enumerate(S.V)}
        def row(a): 
            r=np.zeros(len(S.V)); 
            for k,c in a.items(): r[S.ix[k]]=c
            return r
        S.A=np.array([-row(a) for a,_ in L]); S.B=np.array([c for _,c in L]); S.C=[(np.array([row(a) for a,_ in l]),np.array([c for _,c in l])) for l in S.opt]
        # all conditions stacked, for speed
        S.big=np.vstack([c[0] for c in S.C]); S.bc=np.concatenate([c[1] for c in S.C]); S.st=np.cumsum([0]+[len(c[1]) for c in S.C])[:-1]
        S.nl=S.lv=0; S.used={}; S.cert=[]
    def lp(S,rows,rhs):
        S.nl+=1; c=np.zeros(len(S.V)); c[-1]=1; A=np.vstack([S.A]+rows) if rows else S.A; B=np.concatenate([S.B,rhs]) if rows else S.B
        r=linprog(c,A_ub=A,b_ub=B,bounds=[(0,None)]*(len(S.V)-1)+[(-1,1)],method='highs')
        if r.status==2: return 9.,None
        assert r.status==0,r.message
        return r.fun,r.x
    def run(S,eps=1e-6,tl=1e9):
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
        return ('CLOSED',S.nl,S.lv,len(S.used),round(worst,5))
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
    h=[XX[0]-const(lo),const(hi)-XX[0],2*XX[0]+1-XX[1],2*XX[1]+1-XX[0],Rt-const(2)-1]
    P=[ZERO]+[seenH[q] for q in sorted(seenH,key=lambda q:q[0]*d+(1-mid if q[1] else 0))]
    for p,q in zip(P,P[1:]): h+=stretch(p,q)
    for q in sorted(seenH):
        pos=q[0]*d+((1-lo) if q[1] else 0)
        if pos<=2-(lo if q[1] else hi)+1e-9: h+=stretch(seenH[q],Yh)
    P=[ZERO]+[seenG[i] for i in sorted(seenG)]+[XX]
    for p,q in zip(P,P[1:]): h+=stretch(p,q)
    return Problem(O,h)
def long_problem(cx,cy):
    """cx=0: .95t<=X_R<=1.9t, cx=1: X_R>=1.9t; the same for Y"""
    G1=(const(1),var('G1')); H1=(const(1),var('H1')); h=[]; fl=const(KAP)+atom(-1,0)
    def side(P,A1,c,n):
        ak=(P[0]-fl,var(n+'k')); s=(const(1)-fl,var(n+'s')); r=[2*P[0]+1-P[1],2*P[1]+1-P[0]]
        if c==0: r+=[P[0]-const(.95),const(1.9)-P[0]]+stretch(ZERO,ak)+stretch(ak,P)+stretch(ZERO,s)+stretch(s,P)
        else: r+=[P[0]-const(1.9)]+stretch(ZERO,s)+stretch(s,A1)+stretch(A1,P)
        return r,(ak if c==0 else None),s
    # with X_R<1.9t the cut at t need not exist on that side when X_R<t: layout I is offered only if its first condition can hold, so A1 is tied by stretch only where it exists (case split)
    return G1,H1,side
def run_long(cx,cy,sx,sy,tl):
    G1,H1,side=long_problem(cx,cy); hx,Gk,Gs=side(XX,G1,cx,'G'); hy,Hk,Hs=side(Yh,H1,cy,'H'); h=hx+hy+[Rt-const(2)-1]
    # sx: X_R>=t (then the cut at t exists) or X_R<=t (then layout I is not offered)
    def tie(P,A1,s,ak,c,sg):
        r=[]
        if c: return r
        if sg: r+=[P[0]-const(1)]+stretch(A1,P)+stretch(s,A1)+stretch(ak,A1)
        else: r+=[const(1)-P[0]]
        return r
    h+=tie(XX,G1,Gs,Gk,cx,sx)+tie(Yh,H1,Hs,Hk,cy,sy)
    O=longs(XX,Yh,G1,(Gk,Gs),H1,(Hs,Hk)); O=[o for o in O if not (o[0][0]=='I' and ((o[0][1]!="'" and not sx) or (o[0][1]=="'" and not sy)))]
    O=[o for o in O if o is not None]; return Problem(O,h).run(tl=tl)
def setN(n):
    global N,d
    N=n; d=1.0/n
def short_slab(n,k,tl,nmax,out):
    """slab k/n <= X_R/t <= (k+1)/n; if the grid is too coarse, halve the slab and the grid"""
    setN(n); t=time.time(); r=short_problem(k).run(tl=tl)
    if r[0]!='CLOSED' and 2*n<=nmax: return short_slab(2*n,2*k,tl,nmax,out)&short_slab(2*n,2*k+1,tl,nmax,out)
    out.append((n,k,r,round(time.time()-t,1))); return r[0]=='CLOSED'
if __name__=="__main__":
    import multiprocessing as mp
    tl=float(sys.argv[1]); nmax=int(sys.argv[2]); n0=20; jobs=[('long',c) for c in [(0,0,1,1),(0,0,0,1),(0,0,1,0),(0,1,1,1),(0,1,0,1),(1,0,1,1),(1,0,1,0),(1,1,1,1)]]+[('short',k) for k in (2,3,4,1,5,6,7,8,9,10,0)+tuple(range(11,19))]
    if len(sys.argv)>3: jobs=[j for j in jobs if j[0]==sys.argv[3]]
    def go(j):
        out=[]; t=time.time()
        if j[0]=='short': ok=short_slab(n0,j[1],tl,nmax,out)
        else: r=run_long(*j[1],tl); ok=r[0]=='CLOSED'; out.append(('long',j[1],r,round(time.time()-t,1)))
        return j,ok,out
    mp.set_start_method('fork'); bad=0; lps=0; tm=time.time()
    with mp.Pool(4) as p:
        for j,ok,out in p.imap_unordered(go,jobs,chunksize=1):
            bad+=not ok
            for n,k,r,t in out: lps+=r[1] if r[0]=='CLOSED' else 0; print(n,k,'' if n=='long' else 'X_R/t from %.4f to %.4f'%(k/n,(k+1)/n),r,t,'s',flush=True)
    print('T0',T0,'W',W,'BS',BS,'linear programs',lps,'ALL CLOSED' if not bad else '%d OPEN'%bad,round(time.time()-tm),'s')
