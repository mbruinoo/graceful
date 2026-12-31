"""LEAFY.md, section 2: as almost_law.py, but stars with 12 waiting leaves may be placed behind the front (their own edge to the rest is far away).
Per number: inner share c, star share s, leaf share l, c+s+l=1; inner edges 2c, leaf edges sent out e=r*c+12*s, r=lam/(1-lam).
Law behind the front, by linear program on cells of length U = 3^(K-1).
low number = x, high number = N-y, place = x+y.  Every density is constant on the triangles a+b<1 (tri 0), a+b>=1 (tri 1) of a cell pair (i,j), x=i+a, y=j+b.
All free high numbers are y>=21.  Free low numbers: [11,15),16,28,29,>=31 and a thin set P in [0,11) of measure 3 (what lower levels leave).
Slots at P are treated as one lump: density psi(place cell).  python3 almost_law.py T R lam_num lam_den -> writes the rounded solution"""
import sys,json,time,numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
import os
TAU=float(os.environ.get("TAU",".05"))
T,R=int(sys.argv[1]),int(sys.argv[2]); lam=float(sys.argv[3])/float(sys.argv[4]); Q=int(sys.argv[5]) if len(sys.argv)>5 else 3*10**6
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'leafy_law_%s_%s.json'%(sys.argv[3],sys.argv[4]))
Lfull=lambda i:i in(11,12,13,14,16,28,29) or i>=31
Hfull=lambda j:j>=21
Low=[4,15,30]+list(range(17,28))
def partial():
    "free measure m_i and first moment p_i of the thin set in cell i (exact as fractions)"
    from fractions import Fraction as Fr
    m=[Fr(1) if i!=4 else Fr(0) for i in range(11)];p=[Fr(1,2) if i!=4 else Fr(0) for i in range(11)]
    # self-similar: used set S = level-0 digits + S/3 ; compute by iteration to depth 40 (error < 3^-40)
    for lev in range(1,41):
        for x in Low:
            a,b=Fr(x,3**lev),Fr(x+1,3**lev);i=int(a)
            m[i]-=b-a;p[i]-=(b*b-a*a)/2-i*(b-a)
    return m,p
m,p=partial(); mf=[float(x) for x in m];pf=[float(x) for x in p]
beta=lambda s:0 if s<36 else .5 if s<39 else 1.
if __name__=='__main__':
    print('thin set: measures',[round(x,4) for x in mf],'total',sum(mf))
    idx={}
    def v(*k): return idx.setdefault(k,len(idx))
    def K(kind,tri,i,j):
        if not(Lfull(i) and Hfull(j)) or abs(i-j)>R or i+j+tri<36: return None
        return v(kind,'w%d'%tri,i-j) if i+j>=T else v(kind,tri,i,j)
    kinds=('I','1','2')
    er,ec,ed,eb=[],[],[],[]; ur,uc,ud,ub=[],[],[],[]
    names=[]
    def row(it,rhs,eq=True):
        if eq: import inspect; names.append((inspect.currentframe().f_back.f_lineno,cur[0]))
        r,c,d,b=(er,ec,ed,eb) if eq else (ur,uc,ud,ub)
        n=len(b)
        for k,x in it:
            if k is not None: r.append(n);c.append(k);d.append(x)
        b.append(rhs)
    mu=v('mu'); cur=[None]
    S1=T+4; PS=range(36,min(T-6,36+R+20))                     # place cells for psi
    psi=lambda k,s:v('psi',k,s) if s in PS else None
    for s in range(36,S1):
        for tri in(0,1):
            cur[0]=('place',s,tri)
            row([(K(k,tri,i,s-tri-i),1.) for i in range(11,s) for k in kinds]+[(psi(k,s),3.) for k in kinds],beta(s))
    rr=lam/(1-lam);stars=[]
    def bal(I,e,l,w=1.,side=1):
        row(e+[(k,12*x) for k,x in l]+[(k,(12-rr)/2*x) for k,x in I],12.)
        row([(k,x) for k,x in l]+[(k,x/2) for k,x in I],1.,False)          # s >= 0
        row([(k,-x) for k,x in l],-LMIN,False);row([(k,-x/2) for k,x in I],-.05,False)
        stars.append((w*(1 if len(stars) else 3),side,[(k,-x) for k,x in l]+[(k,-x/2) for k,x in I]))
    LMIN=.25*lam
    # thin set, rows
    D=[(psi(k,s),1.) for s in PS for k in kinds]
    bal([(psi('I',s),1.) for s in PS],[(psi('1',s),1.) for s in PS],[(psi('2',s),1.) for s in PS])
    tau=.03
    def rng(D,mark=1.):
        row([(k,-x) for k,x in D]+[(mu,tau/.001*0)],-(1+TAU),False); row(D,(2-lam)/(1-lam)-TAU,False)
    far=(T+R)//2+3
    for i in range(11,far):
        if Lfull(i):
            for tri in(0,1):
                cur[0]=('low',i,tri)
                D=[(K(k,tri,i,j),1.) for j in range(21,i+R+1) for k in kinds]
                bal(*[[(K(k,tri,i,j),1.) for j in range(21,i+R+1)] for k in kinds],w=.5)
    for j in range(21,far):
        g=lambda k:[(psi(k,i+j),mf[i]-pf[i]) for i in range(11)]+[(psi(k,i+j+1),pf[i]) for i in range(11)]
        for tri in(0,1):
            cur[0]=('high',j,tri)
            D=[(K(k,tri,i,j),1.) for i in range(11,j+R+1) for k in kinds]+[t for k in kinds for t in g(k)]
            q=lambda k:[(K(k,tri,i,j),1.) for i in range(11,j+R+1)]+g(k)
            bal(q('I'),q('2'),q('1'),w=.5,side=-1)
    for tri in(0,1):
        for k in('1','2'): row([(v(k,'w%d'%tri,z),1.) for z in range(-R,R+1)],lam)
    for tri in(0,1): row([(v(k,'w%d'%tri,z),float(z)) for k in kinds for z in range(-R,R+1)],0.)   # far strip centred on the mirror line
    for k in kinds:
        for s in range(50,81): row([(psi(k,s),-1.),(mu,1.)],0.,False)
    dl=.001                                                   # psi changes by at most dl from one place cell to the next
    for k in kinds:
        ss=[None]+list(PS)+[None]
        for a_,b_ in zip(ss,ss[1:]):
            qa=v('psi',k,a_) if a_ else None;qb=v('psi',k,b_) if b_ else None
            f=dl/2 if k!='I' else dl
            row([(qa,1.),(qb,-1.)],f,False);row([(qb,1.),(qa,-1.)],f,False)
    # margins: everything within |i-j|<=G is at least mu; psi changes slowly
    acc={};con=0.
    for w,sd,L in stars:                                       # as many stars at the low end as at the high end
        con+=w*sd
        for k,y in L:
            if k is not None: acc[k]=acc.get(k,0)+w*sd*y
    row(list(acc.items()),-con)
    G=int(.7*R)
    for k,q in list(idx.items()):
        if k[0] in kinds and ((str(k[1])[0]=='w' and abs(k[2])<=G) or (str(k[1])[0]!='w' and abs(k[2]-k[3])<=G)): row([(q,-1.),(mu,1.)],0.,False)
    n=len(idx)
    A=coo_matrix((ed,(er,ec)),shape=(len(eb),n)).tocsr();B=coo_matrix((ud,(ur,uc)),shape=(len(ub),n)).tocsr()
    c=np.zeros(n);c[mu]=-1;t0=time.time()
    res=linprog(c,A_ub=B,b_ub=ub,A_eq=A,b_eq=eb,method='highs-ipm',options=dict(time_limit=float(os.environ.get('LIM','165'))))
    print('T',T,'R',R,'lambda',lam,'unknowns',n,'status',res.status,res.message[:70],'time',round(time.time()-t0))
    if res.status!=0 and os.environ.get('ELASTIC'):
        from scipy.sparse import hstack,identity,csr_matrix
        M=len(eb);I=identity(M,format='csr');r2=linprog(np.r_[np.zeros(n),np.ones(2*M)],A_ub=hstack([B,csr_matrix((len(ub),2*M))]).tocsr(),b_ub=ub,A_eq=hstack([A,I,-I]).tocsr(),b_eq=eb,method='highs-ipm')
        print('elastic',r2.status,r2.fun)
        for q in range(M):
            e=r2.x[n+q]-r2.x[n+M+q]
            if abs(e)>1e-5: print(names[q],round(e,4))
    if res.status==0:
        x=res.x;print('margin mu*R %.4f, largest density %.3f'%(x[mu]*R,max(x)))
        ns=sum(w*(1+sum(y*x[k] for k,y in L if k is not None)) for w,_,L in stars)
        fl=[sum(z*x[idx[k,'w%d'%tri,z]] for z in range(-R,R+1)) for k in('1','2') for tri in(0,1)]
        print('stars used behind the front, in units U: %.3f; fluxes of the far leaf parts'%ns,[round(f,3) for f in fl])
        S={k:int(round(x[q]*Q)) for k,q in idx.items() if k[0]!='mu'}
        a_,b_=int(sys.argv[3]),int(sys.argv[4])
        if Q%b_==0:                                            # make the far, periodic part exact
            for tri in(0,1):
                w='w%d'%tri
                for kd in('1','2'): S[kd,w,0]+=Q*a_//b_-sum(S[kd,w,z] for z in range(-R,R+1))
                for par in(0,1): S['I',w,par]+=Q-sum(S[kd,w,z] for kd in kinds for z in range(-R,R+1) if (z-par)%2==0)
        if os.environ.get('SAVE'): json.dump(dict(T=T,R=R,G=G,Q=Q,lam=[a_,b_],sol=[[*k,z] for k,z in S.items() if z]),open(OUT,'w'),separators=(',',':'))
