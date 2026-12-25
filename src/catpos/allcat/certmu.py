"""Referee A on INNER4, section 5: own size certificate, exact leaves. Shares no code with src/catpos/inner4 (layout conditions re-derived from the joining rule).
Everything is a number of NODES: a linear form  a*t + sum a_v v + const + noise, the noise being bounded integers. A true condition is an integer >= 0; if it fails it is <= -1.
Divide by t >= T: failing gives  a + sum a_v v/t + min(least noise + 1, 0)/T <= 0; a hypothesis gives  a + sum a_v v/t + max(greatest noise, 0)/T >= 0.
A leaf is closed ONLY if multipliers >= 0, exact rationals, combine hypotheses and failed conditions into: every coefficient <= 0, constant < 0 (Farkas). Floating point only proposes them.
usage: cert.py T UP N0MIN SECONDS [NMAX]    t in [T,UP) (UP=0: no end), n >= N0MIN"""
import sys,os,time
from fractions import Fraction as Q
import numpy as np, highspy, flint
T=int(sys.argv[1]); UP=int(sys.argv[2]); NMIN=int(sys.argv[3]); LIM=float(sys.argv[4]); NMAX=int(sys.argv[5]) if len(sys.argv)>5 else 320
EPS=Q(1,T); NU=Q(NMIN,UP) if UP else Q(3); OO=1; RR=0
#        steps before v's step, after it, nodes on R, nodes on O
BOX=dict(I=(14,14,19,23),S=(14,14,19,23),L6=(14,14,19,23),L7=(14,14,19,23),L1=(13,13,15,23),L4=(13,13,15,23),L2=(17,17,19,29),W=(17,17,19,29),R2=(16,16,20,28),L0=(11,18,15,21))
class Lin:
    __slots__=('d',)
    def __init__(s,d): s.d=d
    def __add__(s,o):
        r=dict(s.d); o=o.d if isinstance(o,Lin) else {'n':Q(o)}
        for k,c in o.items(): r[k]=r.get(k,0)+c
        return Lin(r)
    __radd__=__add__
    def __neg__(s): return Lin({k:-c for k,c in s.d.items()})
    def __sub__(s,o): return s+(-o)
    def __rsub__(s,o): return (-s)+o
    def mul(s,c): return Lin({k:c*x for k,x in s.d.items()})
def V(k): return Lin({k:Q(1)})
def tt(c): return Lin({'t':Q(c)})
RNG={}; CNT=[0]
def noise(lo,hi):
    CNT[0]+=1; k='~%d'%CNT[0]; RNG[k]=(lo,hi); return Lin({k:Q(1)})
def least(x):
    """(t-coefficient, {variable: coefficient}, least value of const + noise)"""
    a=Q(0); lp={}; m=Q(0); grp={}
    for k,c in x.d.items():
        if c==0: continue
        if k=='t': a+=c
        elif k=='n': m+=c
        elif k[0]=='~': lo,hi=RNG[k]; m+=min(c*lo,c*hi)
        elif k[0]=='#': grp.setdefault((k[1],k[2]),{})[k[3]]=c
        else: lp[k]=c
    for (lay,s),co in grp.items():      # g before, h after v's step, own node w of that step on this side (R: exactly 1; O: 0 or 1); g+h+w <= size of B on the side
        A,Z,r,o=BOX[lay]; best=None
        for w in ((1,) if s==RR else (0,1)):
            cap=(r if s==RR else o)-w
            for g,h in ((0,0),(min(A,cap),0),(0,min(Z,cap)),(min(A,cap),min(Z,cap-min(A,cap))),(min(A,cap-min(Z,cap)),min(Z,cap))):
                v=co.get('g',0)*g+co.get('h',0)*h+co.get('w',0)*w
                if best is None or v<best: best=v
        m+=best
    return a,lp,m
def failed(x): a,lp,m=least(x); return lp,a+min(m+1,0)*EPS                 # lp + const <= 0
def true(x): a,lp,m=least(-x); return {k:-c for k,c in lp.items()},-a+max(-m,0)*EPS     # lp + const >= 0
P0=(Lin({}),Lin({}))
def sub(p,q): return (p[0]-q[0],p[1]-q[1])
def add(*ps):
    r=ps[0]
    for p in ps[1:]: r=(r[0]+p[0],r[1]+p[1])
    return r
def B(lay):
    f=lambda ch: tuple(Lin({('#',lay,s,ch):Q(1)}) for s in (0,1)); g,h,w=f('g'),f('h'),f('w'); return g,h,add(g,w,h),(noise(0,BOX[lay][2]-1),noise(0,BOX[lay][3]-1))
def rng(x): _,_,lo=least(x); _,_,hi=least(-x); return lo,-hi
def move(P,dr):
    """a cut with (R-count of P)+dr nodes on R; P is the FIRST cut with its R-count. |dr| = j further nodes on R bring between 0 and 2j+1 nodes on O"""
    lo,hi=rng(dr); dn=-(2*(-lo)+1) if lo<0 else 0; up=2*hi+1 if hi>=0 else 0; return (P[0]+dr,P[1]+noise(dn,up))
MUS=Q(int(os.environ.get('MU','26')),100); MUK=int(os.environ.get('MUK','-3'))
def mu(m): return (m[0]+m[1]).mul(MUS)+MUK          # MU: slope in percent, MUK: constant (MU=0 MUK=4: every place from 4 on)
LONGR=int(os.environ.get('LONGR','18'))
def LONG(m): return m[0]-LONGR          # 22 at slope 0.22, 20 at 0.24: then slope*m-3 >= 4, the least threshold that is true
def END(p): return p[0]-13
# last long piece. D = depth demanded of its first step (side q); None: 0 or 1. up = nodes above M and below Y
def tail(M,q,D,y,up,ways):
    m=mu(M)
    for l in (0,1):
        if 'e' in ways: yield 'e%d'%l,[LONG(M),END(y),M[l]-3-m,y[1-l]-2-m-up[l]]
        if 'd' in ways: yield 'd%d'%l,[LONG(M),END(y),D-m,M[q]-2-D,y[1-l]-2-up[l]]
        if 'p' in ways: yield 'p%d'%l,[LONG(M),END(y),D-1,M[q]-1-m-D,y[1-l]-M[l]-up[l]]
def anyplace(x,be): return [END(x),x[1]-1-be[0],x[0]-1-be[1]]     # X X-end on side other than e; takes place or depth of e, up to be
def lay_L0(x,b,be,M,y): yield from tail(M,None,None,y,add(b,x),'e')
def lay_S(x,b,be,M,y):
    for s in (0,1):
        for n,c in tail(M,None,None,y,b,'e'): yield 's%d'%s+n,[END(x),x[1-s]-1-M[s]-be[s]]+c
def lay_L1(x,b,be,M,y):
    for r in (0,1):
        for n,c in tail(M,1-r,be[r]+x[r],y,add(x,b),'dp'): yield 'r%d'%r+n,anyplace(x,be)+c
def lay_L2(x,b,be,M2,M3,y):
    up=add(x,b,M2); m2=mu(M2); m3=mu(M3)
    for s in (0,1):                    # s: side of M2's last step; M3's first is on 1-s. D = x_s+b_s+p, mu2 <= p <= m2_s-2
        lo=x[s]+b[s]+m2; hi=x[s]+b[s]+M2[s]-2; q=M3[1-s]; base=anyplace(x,be)+[LONG(M2),LONG(M3),END(y),hi-lo-1]
        for l in (0,1):
            yield 'd%d%d'%(s,l),base+[hi-m3-1,q-2-lo-1,q-2-m3-1,y[1-l]-2-up[l]]
            yield 'p%d%d'%(s,l),base+[q-1-m3-lo-1,y[1-l]-M3[l]-up[l]]
def lay_L4(x,b,be,M2,M3,y):
    up=add(x,b,M2); m2=mu(M2)
    for r in (0,1):
        D2=be[r]+x[r]; f=M2[1-r]
        for s in (0,1):
            for n,c in tail(M3,1-s,M2[s]-1-noise(0,1),y,up,'dp'): yield 'far%d%d'%(r,s)+n,anyplace(x,be)+[LONG(M2),D2-m2,f-2-D2]+c
        for n,c in tail(M3,None,None,y,up,'e'): yield 'near%d'%r+n,anyplace(x,be)+[LONG(M2),D2-1,f-1-m2-D2]+c
def lay_L6(x,b,be,M2,M3,y):
    up=add(x,b,M2); m2=mu(M2); m3=mu(M3)
    for s in (0,1):
        hi=M2[s]-1-m2; q=M3[1-s]; base=anyplace(x,be)+[LONG(M2),LONG(M3),END(y),hi-1]
        for l in (0,1): yield 'd%d%d'%(s,l),base+[hi-m3-1,q-2-m3-1,y[1-l]-2-up[l]]
        for n,c in tail(M3,None,None,y,up,'e'): yield 'e%d'%s+n,base+c
def lay_L7(x,b,be,M2,M3,y):
    up=add(x,b,M2); m2=mu(M2); m3=mu(M3)
    for e in (0,1):
        for s in (0,1):
            lo=x[s]+1; hi=x[s]+M2[s]-1-m2; q=M3[1-s]; base=[END(x),x[1-e]-1-M2[e]-be[e],LONG(M2),LONG(M3),END(y),hi-lo-1]      # places 1, 2, .. of M2's last step
            for l in (0,1):
                yield 'd%d%d%d'%(e,s,l),base+[hi-m3-1,q-2-lo-1,q-2-m3-1,y[1-l]-2-up[l]]
                yield 'p%d%d%d'%(e,s,l),base+[q-1-m3-lo-1,y[1-l]-M3[l]-up[l]]
def lay_W(x,M1,b,be,M2,y):
    m=mu(M1)
    for q in (0,1):
        for r in (0,1):
            for n,c in tail(M2,1-r,be[r]+x[r],y,add(x,b,M1),'dp'): yield '%d%d'%(q,r)+n,[END(x),LONG(M1),M1[q]-3-m,x[1-q]-2-m-b[q]]+c
def lay_R2(x,M1,b,be,M2,y):
    m=mu(M1)
    for q in (0,1):
        for n,c in tail(M2,None,None,y,add(b,M1),'e'): yield '%d'%q+n,[END(x),LONG(M1),M1[q]-3-m,x[1-q]-2-m-b[q]-M2[q]]+c
def lay_I(x,M,b,be,y):
    m=mu(M)
    for q in (0,1):
        for r in (0,1): yield '%d%d'%(q,r),[END(x),LONG(M),END(y),M[q]-3-m,x[1-q]-2-m-b[q],y[1-r]-1-be[r]-x[r]]
C=lambda: noise(7,10)
XX=(V('XR'),V('XO')); Rt=V('Rt'); YY=(Rt-V('XR')-1,V('YO'))
def stretch(p,q): r,o=sub(q,p); return [r.mul(2)+1-o,o.mul(2)+1-r]
BASE=[*stretch(P0,XX),*stretch(P0,YY),Rt-tt(2)-1,XX[0]+XX[1]+YY[0]+YY[1]+2-tt(NU)]
class Prob:
    """chains: lists of (variable of the O-count, cut, position in units of t as f(XR), tied to the end?) outward from v, with the end point"""
    def __init__(s,hyp,opts,chains,cross=()):
        s.names=[n for n,_ in opts]; s.chains=chains; ix=s.ix={}
        def row(d): return {ix.setdefault(k,len(ix)):c for k,c in d.items()}
        s.hyp=[(row(a),c) for a,c in map(true,hyp)]
        for ch,_ in chains:
            for q in ch: ix.setdefault(q[0],len(ix))
        s.fr=[]; s.st=[0]
        for _,cs in opts:
            for c in cs: a,k=failed(c); s.fr.append((row(a),k))
            s.st.append(len(s.fr))
        nv=len(ix); s.nv=nv; import scipy.sparse as sp
        I=[];J=[];D=[]
        for i,(a,_) in enumerate(s.fr):
            for k,c in a.items(): I.append(i);J.append(k);D.append(float(c))
        s.M=sp.csr_matrix((D,(I,J)),shape=(len(s.fr),nv)); s.k=np.array([float(c) for _,c in s.fr]); s.pair={}
        s.cross=[(ix[a],ix[b],[(row(r),c) for r,c in map(true,rows)]) for a,b,rows in cross]       # further "Sizes" rows, used only if both cuts are named
        s.h=highspy.Highs(); s.h.setOptionValue('output_flag',False); s.h.setOptionValue('threads',1); s.h.setOptionValue('presolve','off'); s.h.setOptionValue('solver','simplex'); s.nlp=0; s.leaves=0; s.weak=0; s.used={}; s.least=9.
    def rows(s,named):
        out=list(s.hyp)
        for ci,(ch,end) in enumerate(s.chains):
            u=[i for i,q in enumerate(ch) if s.ix[q[0]] in named]
            for a,i in enumerate([-1]+u):
                for j in u[a:]: out+=s.pr(ci,i,j)
                if i>=0 and ch[i][3]: out+=s.pr(ci,i,None)
        for a,b,rw in s.cross:
            if a in named and b in named: out+=rw
        return out
    def pr(s,c,i,j):
        key=(c,i,j)
        if key not in s.pair:
            ch,end=s.chains[c]; p=P0 if i<0 else ch[i][1]; q=end if j is None else ch[j][1]; s.pair[key]=[({s.ix[k]:v for k,v in a.items()},co) for a,co in map(true,stretch(p,q))]
        return s.pair[key]
    def solve(s,H,F,elastic):
        """min rho: h>=0 (or >= -rho if elastic), f<=rho"""
        s.nlp+=1; cols=sorted({k for a,_ in H for k in a}|{k for a,_ in F for k in a}); at={k:i for i,k in enumerate(cols)}; n=len(cols); inf=highspy.kHighsInf
        st=[0];ind=[];val=[];lo=[];up=[]
        for a,c in H:
            for k,v in a.items(): ind.append(at[k]); val.append(float(v))
            if elastic: ind.append(n); val.append(1.)
            st.append(len(ind)); lo.append(-float(c)); up.append(inf)
        for a,c in F:
            for k,v in a.items(): ind.append(at[k]); val.append(float(v))
            ind.append(n); val.append(-1.); st.append(len(ind)); lo.append(-inf); up.append(-float(c))
        lp=highspy.HighsLp(); lp.num_col_=n+1; lp.num_row_=len(lo); lp.col_cost_=np.array([0.]*n+[1.]); lp.col_lower_=np.array([0.]*n+[-1.]); lp.col_upper_=np.array([inf]*n+[5.]); lp.row_lower_=np.array(lo); lp.row_upper_=np.array(up)
        lp.a_matrix_.format_=highspy.MatrixFormat.kRowwise; lp.a_matrix_.start_=np.array(st); lp.a_matrix_.index_=np.array(ind); lp.a_matrix_.value_=np.array(val); s.h.passModel(lp); s.h.run()
        ms=s.h.getModelStatus()
        if ms==highspy.HighsModelStatus.kInfeasible: return None
        assert ms==highspy.HighsModelStatus.kOptimal,ms
        so=s.h.getSolution(); x=np.zeros(s.nv); x[cols]=so.col_value[:n]; return so.col_value[n],x,np.abs(np.array(so.row_dual)),cols
    def exact(s,H,F,y,cols):
        """rational multipliers near y: combination  sum y h - sum z f  with every coefficient <= 0 and constant < 0"""
        rows=[(a,c) for a,c in H]+[({k:-v for k,v in a.items()},-c) for a,c in F]; sup=[i for i in range(len(rows)) if y[i]>1e-11]
        def test(w):
            if min(w)<0: return False
            co={}; k=Q(0)
            for i,wi in zip(sup,w):
                k+=wi*rows[i][1]
                for v,c in rows[i][0].items(): co[v]=co.get(v,0)+wi*c
            return k<0 and all(c<=0 for c in co.values())
        red={}
        for i in sup:
            for v,c in rows[i][0].items(): red[v]=red.get(v,0.)+y[i]*float(c)
        tight=[v for v,c in red.items() if abs(c)<1e-9]; n=len(sup); y0=[Q(float(y[i])).limit_denominator(10**7) for i in sup]
        if not tight: return test(y0)
        A=flint.fmpq_mat([[flint.fmpq(rows[i][0].get(v,Q(0)).numerator if v in rows[i][0] else 0,rows[i][0][v].denominator if v in rows[i][0] else 1) for i in sup] for v in tight]); R,rk=A.rref(); w=list(y0); piv=[]
        for r in range(rk):
            j=next(j for j in range(n) if R[r,j]!=0); piv.append(j)
        ps=set(piv)
        for r,j in enumerate(piv):
            sm=flint.fmpq(0)
            for k in range(n):
                if k not in ps and R[r,k]!=0: sm-=R[r,k]*flint.fmpq(w[k].numerator,w[k].denominator)
            w[j]=Q(int(sm.p),int(sm.q))
        return test(w)
    def values(s,x,named):
        x=x.copy(); xr=x[s.ix['XR']]; yr=x[s.ix['Rt']]-xr
        for ch,end in s.chains:
            e=[sum(float(c)*(x[s.ix[k]] if k in s.ix else 0) for k,c in p.d.items() if k in s.ix) for p in end]
            u=[(q[2](xr,yr),x[s.ix[q[0]]]) for q in ch if s.ix[q[0]] in named]; pts=[(0.,0.)]+[p for p in u if p[0]<e[0]]+[(e[0],e[1])]; xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
            for q in ch:
                if s.ix[q[0]] not in named: p=q[2](xr,yr); x[s.ix[q[0]]]=np.interp(p,xs,ys)+max(0,p-e[0])
        return x
    def run(s,lim):
        t0=time.time(); stack=[((),frozenset())]; cutv={s.ix[q[0]] for ch,_ in s.chains for q in ch}
        while stack:
            if time.time()-t0>lim: return 'TIME'
            br,extra=stack.pop(); F=[s.fr[i] for i in br]; named=({k for a,_ in F for k in a}&cutv)|extra; H=s.rows(named); r=s.solve(H,F,False); el=False
            if r is None: el=True; r=s.solve(H,F,True)
            rho,x,y,cols=r
            if rho>1e-7:
                if s.exact(H,F,y,cols): s.leaves+=1; s.least=min(s.least,rho); continue
                s.weak+=1; return 'NOTEXACT %g'%rho
            if el: return 'ODD'
            xx=s.values(x,named); val=np.minimum.reduceat(s.M@xx+s.k,s.st[:-1]); j=int(val.argmax())
            if val[j]<=1e-7:
                new=frozenset(int(q) for i in np.argsort(-val)[:5] for q in s.M[s.st[i]:s.st[i+1]].indices if int(q) in cutv)|extra
                if new-named: stack.append((br,new)); continue
                return 'STUCK %.4f %s'%(val[j],{k:round(float(x[i]),3) for k,i in s.ix.items() if isinstance(k,str)})
            s.used[s.names[j][:2]]=1
            for i in range(s.st[j],s.st[j+1]): stack.append((br+(i,),extra))
        return 'CLOSED'
def slab(N,k):
    """k/N <= XR/t <= (k+1)/N"""
    CNT[0]=0; RNG.clear(); H={};G={}
    fl=lambda i: tt(Q(i,N))-(noise(0,1) if i%N else 0)
    def h(i,s):
        if (i,s)==(0,0): return P0
        if (i,s) not in H: H[i,s]=(fl(i)+(tt(1)-XX[0] if s else 0),V('H%d,%d'%(i,s)))
        return H[i,s]
    def g(i):
        if i not in G: G[i]=(fl(i),V('G%d'%i))
        return G[i]
    O=[]
    def put(lay,tag,*pc):
        for n,c in globals()['lay_'+lay](*pc): O.append((lay+' '+tag+n,c))
    for lay in ('S','L1'):
        gg,hh,b,be=B(lay); q=move(h(0,1),gg[0]+hh[0]-C()); put(lay,'',sub(XX,gg),b,be,sub(q,hh),sub(YY,q))
    gg,hh,b,be=B('L0'); q=move(h(N,0),hh[0]-C()); put('L0','',sub(XX,gg),b,be,sub(q,hh),sub(YY,q))
    for i in range(1,N+k):
        gg,hh,b,be=B('L2'); d=noise(0,6); z=move(h(i,0),d); q=move(h(i,1),d+gg[0]-C()); put('L2','%d'%i,sub(XX,gg),b,be,sub(z,hh),sub(q,z),sub(YY,q))
    for i in range(1,N):
        for lay in ('L4','L7','L6'):
            if lay!='L6' and i>=N-k-1: continue
            gg,hh,b,be=B(lay); z=move(h(i,0),noise(0,6)); q=move(h(N,0),hh[0]-C()) if lay=='L6' else move(h(0,1),gg[0]+hh[0]-C()); put(lay,'%d'%i,sub(XX,gg),b,be,sub(z,hh),sub(q,z),sub(YY,q))
    for i in range(1,k+1):
        gg,hh,b,be=B('W'); d=noise(0,6); z=move(g(i),d); q=move(h(i,1),d+hh[0]-C()); put('W','%d'%i,sub(XX,z),sub(z,gg),b,be,sub(q,hh),sub(YY,q))
    lo,hi=Q(k,N),Q(k+1,N); mid=(lo+hi)/2
    cH=sorted((float(Q(i,N)+(1-mid if s else 0)),i,s) for i,s in H); chH=[('H%d,%d'%(i,s),H[i,s],(lambda xr,yr,i=i,s=s:i/N+(1-xr if s else 0)),(Q(i,N)<=1 if s else Q(i,N)<=2-hi)) for _,i,s in cH]
    chG=[('G%d'%i,G[i],(lambda xr,yr,i=i:i/N),True) for i in sorted(G)]
    return Prob(BASE+[XX[0]-tt(lo),tt(hi)-XX[0]],O,[(chH,YY),(chG,XX)])
KAP=[Q(a,100) for a in (98,96,95,90,85,80,75,70,60,50,40,30)]
def both(xl,xh,yl,yh):
    """xl t <= XR <= xh t, yl t <= YR <= yh t (None: no upper bound)"""
    CNT[0]=0; RNG.clear(); hyp=list(BASE); sides=[]; chains=[]; cross=[]
    for P,lo,hi,nm in ((XX,xl,xh,'G'),(YY,yl,yh,'H')):
        hyp.append(P[0]-tt(lo)); 
        if hi is not None: hyp.append(tt(hi)-P[0])
        one=(tt(1),V(nm+'1')); s=[];a=[]
        for j,kp in enumerate(KAP):
            keep=tt(kp)-noise(0,1); s.append((tt(1)-keep,V('%ss%d'%(nm,j)))); a.append((P[0]-keep,V('%sk%d'%(nm,j))) if kp<=lo else None)
        # orders that are certain: s_0 < s_1 < ... < one < end; a_0 < a_1 < ... < end; one against a_j by the bounds
        ex=lo>=1; w=nm=='H'
        cs=[('%ss%d'%(nm,j),q,(lambda xr,yr,k=float(KAP[j]):1-k),True) for j,q in enumerate(s)]+([(nm+'1',one,(lambda xr,yr:1.),True)] if ex else [])
        ca=[('%sk%d'%(nm,j),q,(lambda xr,yr,k=float(KAP[j]),w=w:(yr if w else xr)-k),True) for j,q in enumerate(a) if q]
        chains+=[(cs,P),(ca,P)]
        if ex:
            for j,kp in enumerate(KAP):
                if a[j] is None: continue
                if hi is not None and hi<=1+kp: cross.append(('%sk%d'%(nm,j),nm+'1',stretch(a[j],one)))
                if lo>=1+kp+EPS: cross.append(('%sk%d'%(nm,j),nm+'1',stretch(one,a[j])))
        sides.append((P,one if ex else None,s,a))
    O=[]
    for w,(L,Rr) in enumerate(((sides[0],sides[1]),(sides[1],sides[0]))):
        X,oL,sL,aL=L; Y,oR,sR,aR=Rr
        def put(lay,tag,*pc):
            for n,c in globals()['lay_'+lay](*pc): O.append((lay+"'"*w+' '+tag+n,c))
        if oL: gg,hh,b,be=B('I'); z=move(oL,gg[0]-C()); put('I','',sub(X,z),sub(z,gg),b,be,sub(Y,hh))
        if oR: gg,hh,b,be=B('L0'); q=move(oR,hh[0]-C()); put('L0','',sub(X,gg),b,be,sub(q,hh),sub(Y,q))
        for j in range(len(KAP)):
            if aL[j] is None: continue
            for lay in ('R2','W'): gg,hh,b,be=B(lay); d=noise(0,6); z=move(aL[j],-d); q=move(sR[j],hh[0]-C()-d); put(lay,'%d'%j,sub(X,z),sub(z,gg),b,be,sub(q,hh),sub(Y,q))
    return Prob(hyp,O,chains,cross)
def job(j):
    t0=time.time(); p=slab(*j[1:]) if j[0]=='s' else both(*j[1:]); r=p.run(LIM); return j,r,p.nlp,p.leaves,p.least,time.time()-t0
def halves(j):
    if j[0]=='s': N,k=j[1:]; return [('s',2*N,2*k),('s',2*N,2*k+1)] if 2*N<=NMAX else []
    _,a,b,c,d=j; wx=b-a if b is not None else (5 if a<4 else 0); wy=d-c if d is not None else (5 if c<4 else 0)
    if max(wx,wy)<Q(1,50): return []
    cut=lambda l,h: (l+h)/2 if h is not None else l+1
    if wx>=wy: m=cut(a,b); return [('b',a,m,c,d),('b',m,b,c,d)]
    m=cut(c,d); return [('b',a,b,c,m),('b',a,b,m,d)]
if __name__=='__main__':
    import concurrent.futures as cf
    r=[(Q(19,20),Q(1)),(Q(1),Q(19,10)),(Q(19,10),None)]; only=os.environ.get('ONLY','sb'); todo=[('s',20,k) for k in range(19) if 's' in only]+[('b',)+a+b for a in r for b in r if 'b' in only and (a[0]>=1 or b[0]>=1)]; t0=time.time(); tot=lv=op=0; least_=9.
    with cf.ProcessPoolExecutor(int(os.environ.get('P','2'))) as ex:
        run={ex.submit(job,j) for j in todo}
        while run:
            done,run=cf.wait(run,return_when=cf.FIRST_COMPLETED)
            for f in done:
                j,res,n,l,w,s=f.result(); tot+=n
                if res=='CLOSED': lv+=l; least_=min(least_,w)
                else:
                    h=halves(j)
                    if h and not res.startswith('NOTEXACT'): run|={ex.submit(job,q) for q in h}
                    else: op+=1
                    if os.environ.get('V') or not h or res[:3] in('NOT','ODD'): print('  ' if h else 'OPEN',j[0],*[str(q) for q in j[1:]],res,n,'%.0fs'%s,flush=True)
    print('t %d to %s, n >= %d: %d programs, %d leaves closed with exact multipliers, least float value %.2g nodes, %s, %.0f s'%(T,UP or 'no end',NMIN,tot,lv,least_*T,'ALL CLOSED' if not op else '%d OPEN'%op,time.time()-t0),flush=True)
