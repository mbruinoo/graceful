"""PENDANT.md part 7 (three or more leafy ends): a window of many rows, one special node in a row, each at its split point.
Uses the stage engine of ../weave_short.py (Lemmas 9, 10, 10' there); numbers of k digits, only changed edges are stored.
usage: ends.py k groups seed [largest degree]"""
import os,sys,random,time
from collections import Counter,defaultdict
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from weave_short import Stage as Stage0,Fail
class Stage(Stage0):
    """base stage whose usual directions at the unmarked digits are random (one choice for the whole stage)"""
    def __init__(s,k,R): super().__init__(k,R);s.df=[1 if m else R.choice((1,2)) for m in s.isM]
    def theta(s,x,inv=False):
        a=s.d(x);p=tuple((a[j]-(1 if inv else 0))%3 for j in s.M);D=s.fib.get(p,s.df)
        return sum((u+(-e if inv else e))%3*3**j for j,(u,e) in enumerate(zip(a,D)))
def group(R,fan,emax):
    """specials (e = neighbours in T' minus 2, side): sum e = 0 (balanced start) or -1 (after the fan)"""
    while 1:
        br=[R.randint(1,emax) for _ in range(R.randint(1,3))]; n=sum(br)+(1 if fan else 0)
        S=[(e,R.randrange(2)) for e in br]+[(-1,R.randrange(2)) for _ in range(n)]
        ev=[sum(e for e,s in S if s==t) for t in(0,1)]
        if n<2: continue
        if fan: return S,(0 if ev[0]%2 else 1)
        if ev[0]%2==0: return S,R.randrange(2)
def levels(R,S,s0):
    """different rows, right parity, sum e*row = 0"""
    for top in range(4,400):
        for _ in range(300):
            L=[2*R.randrange(1,top)+(s!=s0) for _,s in S]; i,j=R.sample([a for a,(e,_) in enumerate(S) if e==-1],2)
            z=sum(e*l for (e,_),l in zip(S,L)); L[j]+=z
            if L[j]>=2 and L[j]<=2*top+2 and len(set(L))==len(L): return L
    raise ValueError
def build(k,S,s0,L,fan,R):
    w=3**k;q=w//2;at={l:e for (e,_),l in zip(S,L)};M=max(L)+3;r=[at.get(i,0) for i in range(M+1)]
    e0=0 if fan else -1;Dm=w-1 if fan else w;eps=[];t=e0
    for i in range(M): t+=r[i];eps.append(t)
    assert t==-1
    c=max(abs(v) for v in eps)+max(at.values())+2
    def plan(a):
        D=[]; p=Dm
        for i in range(M):
            if i==0: d=2*w+r[0]-Dm
            elif i==M-1: d=w
            else: d=w+c+2*a[i]; d+=(d-p-r[i])%2
            D.append(d);p=d
        o=[((D[i-1] if i else Dm)+(eps[i-1] if i else e0)) for i in range(M)]; assert all(x%2==0 for x in o); o=[x//2 for x in o]
        W=[((D[i-1] if i else Dm)+D[i]-r[i]) for i in range(M)]; assert all(x%2==0 for x in W); W=[x//2 for x in W]+[w]
        X=[0]
        for i in range(M):
            # downs of row i + ups of row i+1 = places
            s=W[i]*(W[i]-1)//2+(r[i]*o[i] if r[i] else 0)+X[i]
            if i==0 and fan: s+=q
            tot=D[i]*o[i]+D[i]*(D[i]-1)//2
            X.append(s+W[i+1]*(W[i+1]-1)//2-tot)         # sum up(row i+1) = all - X[i+1]
        assert -2*X[-1]==sum((1+x)*d for x,d in zip(eps,D)),'balance law'   # Lemma 5
        return D,o,W,X
    a=[0]*M; g=plan(a)[3][-1]; v=[1+x for x in eps]
    pos=[i for i in range(1,M-1) if v[i]>0]; neg=[i for i in range(1,M-1) if v[i]<0]
    def eff(i): a[i]+=1; z=plan(a)[3][-1]-g; a[i]-=1; return z
    E={i:eff(i) for i in pos+neg}; one=[i for i in E if abs(E[i])==1][0]; opp=[i for i in E if E[i]*E[one]<0][0]
    if g*E[one]>0: n=-(-abs(g)//abs(E[opp])); a[opp]+=n; g+=n*E[opp]
    a[one]+=-g*E[one]; D,o,W,X=plan(a); assert X[M]==0,'balance law'
    # T (no up, two down), U (two up, none down) in rows 1..M-1, all with share in [0.40,0.44]
    T=[[] for _ in range(M+1)];U=[[] for _ in range(M+1)]
    for i in range(1,M):
        tau=W[i]-D[i-1]; n=12+max(D[i-1],D[i])-w+c+abs(tau)+abs(40*X[i]-1680*tau*w//100)//w
        nT=n+max(tau,0);nU=nT-tau;f=3**(k-9)
        need=(X[i]-tau*42*w//100)          # shift T up / U down
        sh=need/(nT+nU)/w; assert abs(sh)<.015
        g_=lambda t:int(t*3**9)*f+R.randrange(f)
        T[i]=[g_(.42+sh) for _ in range(nT)];U[i]=[g_(.42-sh) for _ in range(nU)]
        d=X[i]-sum(T[i])+sum(U[i]); u=d//nT
        T[i]=[x+u for x in T[i]]; T[i][0]+=X[i]-sum(T[i])+sum(U[i])
        assert all(.40*w<x<.44*w for x in T[i]+U[i]) and len(set(T[i]+U[i]))==nT+nU
    ins=lambda t:5*w<9*t<13*w-9
    st=[None]*M;path=[]            # path: numbers in the present row whose way up must stay as it is
    ch=0
    for i in range(M-1,-1,-1):
        s=Stage(k,R);st[i]=s;kp=o[i]-q;assert kp>=0;want=[3*q+1+j for j in range(D[i]-w)];have=[]
        Ap=[x-kp for x in T[i]]+[-1-j for j in range(kp)]+list(range(w,W[i]-kp))+[q]*max(r[i],0)+([q] if i==0 and fan else [])
        Am=[x-kp for x in U[i]]+([q] if r[i]==-1 else [])
        assert W[i]-kp>=w and W[i+1]>=w
        Bp=list(U[i+1])+list(range(w,W[i+1]));Bm=list(T[i+1])
        assert len(Ap)-len(Am)==D[i]-w==len(Bp)-len(Bm)
        if i>0:
            Tl=[x-kp for x in T[i]];rest=Ap[len(Tl):]
            dirT=Tl[:D[i]-w];Ap=rest+Tl[D[i]-w:]
        else: dirT=Ap[:D[i]-w];Ap=Ap[D[i]-w:]
        Bu=list(U[i+1]);dirU=Bu[:D[i]-w];Bp=Bu[D[i]-w:]+Bp[len(Bu):]
        for x,y in zip(dirT,dirU): s.add.append((x,y));have.append(x+y);assert ins(x+y)
        if r[i]==-1: s.reg(q,w-1);assert ins(Ap[-1]+w-1);xp=Ap.pop();Am.pop();s.rem.append((q,w-1));s.add.append((xp,w-1));want.append(3*q);have.append(xp+w-1)
        for xm,xp in zip(Am,Ap): y=s.pick(xm,False,lambda y:ins(xp+y));s.rem.append((xm,y));s.add.append((xp,y));want.append(xm+y);have.append(xp+y)
        for ym,yp in zip(Bm,Bp): x=s.pick(ym,True,lambda x:ins(x+yp));s.rem.append((x,ym));s.add.append((x,yp));want.append(x+ym);have.append(x+yp)
        # protect the ways up of all U below
        now=set(path)|set(U[i+1]);up=[]
        A=defaultdict(list)
        for x,y in s.add: A[y].append(x)
        rm=set(s.rem)
        for y in now:
            for x in A.get(y,[]): up.append(x+kp)
            if 0<=y<w:
                x=s.theta(y,True)
                if (x,y) not in rm: s.reg(x,y);up.append(x+kp)
        path=up
        s.fix(want,have);ch+=len(s.rem)
        dn=Counter({**{x-kp:1 for x in T[i]},**{x-kp:-1 for x in U[i]},**{-1-j:1 for j in range(kp)},**{x:1 for x in range(w,W[i]-kp)}})
        if r[i]: dn[q]+=r[i]
        if i==0 and fan: dn[q]+=1
        upc=Counter({**{x:-1 for x in T[i+1]},**{x:1 for x in U[i+1]},**{x:1 for x in range(w,W[i+1])}})
        s.verify(dn,upc,Counter({3*q+1+j:1 for j in range(D[i]-w)}));s.finish()
    # pieces: follow the graph from every changed place
    P1i=lambda y:sum(((y//3**j)%3-1)%3*3**j for j in range(k))
    P1=lambda y:sum(((y//3**j)%3+1)%3*3**j for j in range(k))
    def nb(b):
        i,p=b;z=[]
        if i>0: kp=o[i-1]-q;z+=[(i-1,x+kp) for x in st[i-1].ny(p)]
        elif fan and p!=q: z.append((0,P1i(w-2-P1(p))))
        if i<M: kp=o[i]-q;z+=[(i+1,y) for y in st[i].nx(p-kp)]
        return z
    nm={(l,o[l]):j for j,l in enumerate(L)};seen=set()
    sp=list(nm)+[(i,x) for i in range(M) for x in T[i]+U[i]]+([(0,q)] if fan else [])
    for a_ in sp:
        if a_ in seen: continue
        C=[a_];Q=[a_];seen.add(a_);Dg=0
        while Q:
            b=Q.pop();N=nb(b);Dg+=len(N)
            wd=S[nm[b]][0]+2 if b in nm else 1 if b[0]==M or (b[0]==0 and not fan) else 2
            assert len(N)==wd,(b[0],len(N),wd)
            for x in N:
                if x not in seen: seen.add(x);Q.append(x);C.append(x)
        if Dg//2!=len(C)-1: raise Fail
        cl=[x for x in C if x in nm]
        if len(cl)>1: raise Fail
        ends=sum(x[0]==M for x in C); tops=sum(x[0]==0 for x in C)
        if fan: assert ends==(S[nm[cl[0]]][0]+2 if cl else 2)
        else: assert ends+tops==(S[nm[cl[0]]][0]+2 if cl else 2)
    return M,ch
if __name__=='__main__':
    k,n,seed=map(int,sys.argv[1:4]);em=int(sys.argv[4]) if len(sys.argv)>4 else 3;R=random.Random(seed);assert k%3==2;C=Counter();t=time.time();mm=mc=ms=0
    for g in range(n):
        fan=g%2==0;S,s0=group(R,fan,em);L=levels(R,S,s0)
        for a in range(20):
            try: m,c=build(k,S,s0,L,fan,R);break
            except Fail: C['new try']+=1
        else: C['not found']+=1;print('not found',S,L);continue
        C['right, after the fan' if fan else 'right, from a balanced row']+=1;mm=max(mm,m);mc=max(mc,c);ms=max(ms,len(S))
        if g<4: print('example:',[(e+2,'AB'[s],l) for (e,s),l in zip(S,L)],'(neighbours, side, row)',flush=True)
    print(f'k={k}: {dict(C)}; up to {ms} special nodes, {mm} rows, {mc} changed edges; {time.time()-t:.0f} s')
