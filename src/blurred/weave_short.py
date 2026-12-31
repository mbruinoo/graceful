"""WEAVE_SHORT.md, sections 2-4: puts a random forest of small clusters into two rows, w = 3^k with k of any size (numbers of k digits; only the changed edges are stored).
Final check (independent of the construction): every edge taken out is an edge of the base stage; ends and sums change exactly as wanted; around all special nodes the graph is followed: no cycle, one cluster in each piece, right degrees.
usage: weave_short.py k forests seed"""
import random,sys,time
from collections import Counter,defaultdict
from functools import lru_cache
class Fail(Exception):pass
@lru_cache(None)
def neg(cx,cy,a,b,M):
    o=[]
    for p in ((1,) if M else (1,2)):
        for r in ((1,) if M else (1,2)):
            c=(a+p)%3;d=(b-r)%3;u=d+b-c+cx;v=a-d+c+cy
            if (v-u)%3==0 or (M and (v-u)%3!=1): continue
            o.append((c,d,u%3,v%3,u//3,v//3))
    return o
@lru_cache(None)
def step(st,a,b,h,M):
    r1,r2,r3,cx,cy,dx,dy=st;o=[]
    for x1 in range(3):
        t=b-x1-r1;y2=t%3;n1=-(t//3);t=a-x1-r2;y1=t%3;n2=-(t//3);t=h-y1-r3;x2=t%3;n3=-(t//3)
        for A in neg(cx,cy,x1,y2,M):
            for B in neg(dx,dy,x2,y1,M): o.append(((n1,n2,n3)+A[4:]+B[4:],(x1,y1,x2,y2)+A[:4]+B[:4]))
    return o
class Stage:
    def __init__(s,k,R):
        s.k=k;s.w=3**k;s.q=s.w//2;s.R=R;s.M=[j for j in range(2,k-5,3)];s.isM=[j in set(s.M) for j in range(k)];s.fib={};s.rem=[];s.add=[]
    def d(s,x): return [x//3**j%3 for j in range(s.k)]
    def part(s,x): D=s.d(x);return tuple(D[j] for j in s.M)
    def reg(s,x,y):
        a,b=s.d(x),s.d(y);D=[(v-u)%3 for u,v in zip(a,b)]
        if 0 in D or any(D[j]!=1 for j in s.M): raise ValueError('not a base edge')
        p=tuple(a[j] for j in s.M)
        if p in s.fib: raise Fail
        s.fib[p]=D
    def theta(s,x,inv=False):
        a=s.d(x);p=tuple((a[j]-(1 if inv else 0))%3 for j in s.M);D=s.fib.get(p,[1]*s.k)
        return sum((u+(-e if inv else e))%3*3**j for j,(u,e) in enumerate(zip(a,D)))
    def pick(s,z,inv,ok):
        """a base edge at z (x-end, or y-end if inv) whose other end t fulfils ok(t); reserves it; returns t"""
        a=s.d(z)
        for _ in range(400):
            D=[1]*s.k
            for j in range(s.k-5,s.k): D[j]=s.R.choice((1,2))
            t=sum((u+(-e if inv else e))%3*3**j for j,(u,e) in enumerate(zip(a,D)))
            if ok(t): s.reg(*((t,z) if inv else (z,t)));return t
        raise Fail
    def op(s,a,g,b,h):
        """sums a,g added, b,h taken out; ends unchanged"""
        assert a+g==b+h;k=s.k;w=s.w;A,B,H=s.d(a),s.d(b),s.d(h);end=(b//w,a//w,h//w,0,0,0,0)
        F=[{(0,)*7}]
        for j in range(k): F.append({t for z in F[-1] for t,_ in step(z,A[j],B[j],H[j],s.isM[j])})
        if end not in F[-1]: raise Fail
        G=[None]*k+[{end}]
        for j in range(k-1,-1,-1): G[j]={z for z in F[j] if any(t in G[j+1] for t,_ in step(z,A[j],B[j],H[j],s.isM[j]))}
        for _ in range(200):
            z=(0,)*7;N=[0]*12
            for j in range(k):
                z,D=s.R.choice([o for o in step(z,A[j],B[j],H[j],s.isM[j]) if o[0] in G[j+1]])
                for i,v in enumerate(D): N[i]+=v*3**j
            x1,y1,x2,y2,c,d,u,v,c2,d2,u2,v2=N;E=[(x1,c),(d,y2),(u,v),(x2,c2),(d2,y1),(u2,v2)]
            P=[s.part(e[0]) for e in E]
            if len(set(P))==6 and not any(p in s.fib for p in P): break
        else: raise Fail
        for e in E: s.reg(*e)
        s.rem+=E;s.add+=[(d,v),(u,c),(d2,v2),(u2,c2),(x1,y1),(x2,y2)]
    def fix(s,want,have):
        """sums 'want' are missing, sums 'have' are there once too often"""
        c=Counter(want);c.subtract(Counter(have));P=[z for z in c for _ in range(c[z])];Q=[z for z in c for _ in range(-c[z])]
        assert len(P)==len(Q) and sum(P)==sum(Q);w=s.w;R=s.R;T=[]
        for a,b in zip(P,Q):
            n=1+int(abs(a-b)*5//w)
            z=[a]+[a+(b-a)*i//n+R.randrange(w//50) for i in range(1,n)]+[b];T+=list(zip(z,z[1:]))
        g0=g=w+R.randrange(w//50)
        while T:
            T.sort(key=lambda t:(t[0]-t[1]>0)==(g>g0));f,t=T.pop(0);h=g+f-t
            s.op(f,g,t,h);g=h
        assert g==g0
    def verify(s,X,Y,S):
        ps=[s.part(x) for x,_ in s.rem];assert len(set(ps))==len(ps)
        for x,y in s.rem: assert 0<=x<s.w and s.theta(x)==y and all((v-u)%3 for u,v in zip(s.d(x),s.d(y)))
        for i,W in ((0,X),(1,Y)):
            c=Counter(e[i] for e in s.add);c.subtract(Counter(e[i] for e in s.rem));assert {z:v for z,v in c.items() if v}=={z:v for z,v in W.items() if v},'ends'
        c=Counter(map(sum,s.add));c.subtract(Counter(map(sum,s.rem)));assert {z:v for z,v in c.items() if v}=={z:v for z,v in S.items() if v},'sums'
        assert len(set(s.add))==len(s.add)
        for x,y in s.add: assert not(0<=x<s.w and 0<=y<s.w and s.theta(x)==y) or (x,y) in s.rem
    def finish(s): s.gx=defaultdict(list);s.gy=defaultdict(list);[(s.gx[x].append(y),s.gy[y].append(x)) for x,y in s.add];s.rs=set(s.rem)
    def nx(s,x): r=list(s.gx.get(x,[]));t=s.theta(x) if 0<=x<s.w else None;return r+([t] if t is not None and (x,t) not in s.rs else [])
    def ny(s,y): r=list(s.gy.get(y,[]));t=s.theta(y,True) if 0<=y<s.w else None;return r+([t] if t is not None and (t,y) not in s.rs else [])
def cluster(R,size,mx=5):
    par=[None];deg=[0]
    for i in range(1,size): p=R.choice([j for j in range(i) if deg[j]<mx]);par.append(p);deg[p]+=1;deg.append(1)
    return par
def forest(R):
    while 1:
        m=R.randint(1,4);outs=[1]*m;F=[]
        for i in range(1,m): outs[R.randrange(i)]+=1
        for o in outs:
            P=cluster(R,R.choice([1,1,2,3,4,6,9]));ext=[0]*len(P)
            for _ in range(o): ext[R.randrange(len(P))]+=1
            F.append((P,ext))
        d=[sum(q==i for q in P)+(P[i] is not None)+e[i] for P,e in F for i in range(len(P))]
        if max(d)>2: return F
def build(k,F,R):
    w=3**k;q=w//2;adj=defaultdict(list);side={};ext={};nodes=[];fl=[R.randrange(2) for _ in F]
    for c,(P,ex) in enumerate(F):
        for i,p in enumerate(P):
            v=(c,i);nodes.append(v);ext[v]=ex[i];side[v]=fl[c] if p is None else 1-side[(c,p)]
            if p is not None: adj[v].append((c,p));adj[(c,p)].append(v)
    dD={v:len(adj[v]) for v in nodes};deg={v:dD[v]+ext[v] for v in nodes};assert sum(deg[v]-2 for v in nodes)==-1
    for s0 in R.sample((0,1),2):
        X=[v for v in nodes if side[v]==s0];Y=[v for v in nodes if side[v]!=s0];be=sum(deg[v]-2 for v in X)+1
        if X and be>=0: break
    f=w+be;de=sum(dD[v] for v in Y)
    # coarse positions (shares of w)
    r={};eta=.1;SY=[v for v in Y if deg[v]>2];cY=sum(deg[v]-2 for v in SY);cX=sum(deg[v]-2 for v in X if deg[v]>2);lX=sum(deg[v]==1 for v in X)
    for v in Y:r[v]=eta
    if be>=2:
        for v in X:r[v]=.5+be*eta/(be-1)
    elif be==1:
        for v in X:r[v]=.8-(eta/lX if lX and deg[v]==1 else 0)
        if not lX:
            for v in Y:
                if deg[v]==1:r[v]=eta*cY/(1+cY)
    else:
        for v in X:r[v]=.8 if deg[v]!=1 else .5+.3*cX/(1+cX)
    nT=be+sum(ext[v]==0 for v in X)+4;nU=len(X)+nT-1;rT=.3;rU=(sum(r[v] for v in X)+nT*rT-.5)/nU
    z=de-len(Y);RR=sum((deg[v]-1)*r[v] for v in X)-nU*rU+nT*rT+sum((dD[v]-1)*r[v] for v in Y)-be/2
    n2=len(Y)+be+sum(ext.values())+de+4
    while 1:
        rho=(RR-z/2)/(2*n2+z)
        if abs(rho)<.09: break
        n2+=1
    # intervals of w/3^c, c so large that the computed positions stay near their places
    co=2*sum(abs(deg[v]-2)+deg[v]+dD[v]+2 for v in nodes)+4*(nT+nU+2*n2+abs(z));c=7
    while 3**c<1000*co: c+=1
    assert k-c>=20,'k too small'
    kk=3**(k-c);g=lambda t:int(t*3**c)*kk+R.randrange(kk)
    pos={v:g(r[v]) for v in nodes};T1=[g(rT) for _ in range(nT)];U1=[g(rU) for _ in range(nU)];T2=[g(.5+rho) for _ in range(n2+z)];U2=[g(.5-rho) for _ in range(n2)]
    lf=R.choice([v for v in nodes if deg[v]==1])
    pos[lf]+=sum((deg[v]-2)*(pos[v]-q) for v in X)+sum((deg[v]-2)*pos[v] for v in Y)+be*(be-1)//2
    U1[0]+=sum(pos[v] for v in X)+sum(T1)-sum(U1)-q
    T2[0]+=sum((deg[v]-1)*pos[v] for v in X)-sum(U1)+sum(T1)+sum((dD[v]-1)*pos[v] for v in Y)+sum(U2)-sum(T2)-be*q
    A=[pos[v] for v in X]+T1+U1;B=[pos[v] for v in Y]+T2+U2;assert len(set(A))==len(A) and len(set(B))==len(B) and all(w/50<t<w*49/50 for t in A+B)
    ins=lambda t:5*w<9*t<13*w-9      # interior
    mid=lambda t:w<10*t<9*w
    # ---- stage 2 swaps (first, stage 1 has to leave some places alone)
    s2=Stage(k,R);want=[3*q+1+i for i in range(be)];have=[];keep=[]
    def sw(s,xm,xp):          # base edge at xm goes to xp
        y=s.pick(xm,False,lambda y:ins(xp+y));s.rem.append((xm,y));s.add.append((xp,y));want.append(xm+y);have.append(xp+y);return y
    for i in range(be): s2.add.append((T1[i],w+i));have.append(T1[i]+w+i)
    for v in Y:
        for u in adj[v]: s2.add.append((pos[u],pos[v]));have.append(pos[u]+pos[v])
    fT=T1[be:];fU=U1[:]
    for v in X:
        if ext[v]==0: sw(s2,pos[v],fT.pop())
        for _ in range(ext[v]-1): sw(s2,fU.pop(),pos[v])
    while fT: sw(s2,fU.pop(),fT.pop())
    assert len(fU)==de;free=[]
    for u in fU: y=s2.pick(u,False,mid);s2.rem.append((u,y));want.append(u+y);free.append(y)
    gU=U2[:];gT=T2[:]
    def sy(ym,yp):
        x=s2.pick(ym,True,lambda x:ins(x+yp));s2.rem.append((x,ym));s2.add.append((x,yp));want.append(x+ym);have.append(x+yp);keep.append(x)
    for v in Y: sy(pos[v],gU.pop())
    while gU: sy(gT.pop(),gU.pop())
    assert len(gT)==de
    while gT: sy(gT.pop(),free.pop())
    for p in U2: x=s2.theta(p,True);s2.reg(x,p);keep.append(x)
    s2.fix(want,have)
    # ---- stage 1
    s1=Stage(k,R);want=[];have=[];s1.reg(q,w-1);s1.rem.append((q,w-1))
    fT=T1[:];fU=U1[:]
    for x in set(keep)|set(U1): s1.reg(x,s1.theta(x))
    sw(s1,fT.pop(),q)
    for v in X: sw(s1,pos[v],fU.pop())
    while fT: sw(s1,fT.pop(),fU.pop())
    assert not fU;s1.fix(want,have)
    # ---- stage 3, position p is called p-be
    s3=Stage(k,R);want=[];have=[];gT=T2[:];gU=U2[:]
    for i in range(1,be+1): sw(s3,gU.pop()-be,-i)
    for v in Y:
        if ext[v]==0: sw(s3,pos[v]-be,gT.pop()-be)
        for _ in range(ext[v]-1): sw(s3,gU.pop()-be,pos[v]-be)
    while gT: sw(s3,gU.pop()-be,gT.pop()-be)
    assert not gU;s3.fix(want,have)
    # ================= check: wanted degrees written down from the definition
    up1=Counter();dn1=Counter();up2=Counter();dn2=Counter()
    for v in X: up1[pos[v]]=-1;dn1[pos[v]]=deg[v]-1
    for v in Y: up2[pos[v]]=dD[v]-1;dn2[pos[v]]=ext[v]-1
    for t in T1: up1[t]=-1;dn1[t]=1
    for t in U1: up1[t]=1;dn1[t]=-1
    for t in T2: up2[t]=-1;dn2[t]=1
    for t in U2: up2[t]=1;dn2[t]=-1
    for i in range(be): up2[w+i]+=1
    s1.verify(up1,Counter({w-1:-1}),Counter({3*q:-1}))
    s2.verify(dn1,up2,Counter({3*q+1+i:1 for i in range(be)}))
    s3.verify(Counter({**{p-be:c for p,c in dn2.items()},**{-i:1 for i in range(1,be+1)}}),Counter(),Counter())
    for s in(s1,s2,s3): s.finish()
    def nb(a):
        r,x=a
        if r==0: return ([(0,w-2-x)] if x!=w-2-x else [])+[(1,t) for t in s1.ny(x)]
        if r==1: return [(0,t) for t in s1.nx(x)]+[(2,t) for t in s2.nx(x)]
        if r==2: return [(1,t) for t in s2.ny(x)]+[(3,t) for t in s3.nx(x-be)]
        return [(2,t+be) for t in s3.ny(x)]
    nm={(1,pos[v]):v for v in X};nm.update({(2,pos[v]):v for v in Y});seen=set()
    for v in nodes: assert sorted(nm[b] for b in nb((1 if v in X else 2,pos[v])) if b in nm)==sorted(adj[v]),'cluster edges'
    sp=[(1,t) for t in A]+[(2,t) for t in B]
    for a in sp:
        if a in seen: continue
        C=[a];st=[a];seen.add(a);D=0
        while st:
            b=st.pop();N=nb(b);D+=len(N);assert len(N)==(deg[nm[b]] if b in nm else 1 if b[0]==3 else 2),(b[0],len(N))
            for c in N:
                assert b in nb(c)
                if c not in seen: seen.add(c);st.append(c);C.append(c)
        if D//2!=len(C)-1: raise Fail
        cl={nm[c][0] for c in C if c in nm};e=sum(c[0]==3 for c in C)
        if len(cl)>1: raise Fail
        assert e==(sum(F[next(iter(cl))][1]) if cl else 2)
    return be,len(nodes),max(deg.values()),sum(len(s.rem) for s in(s1,s2,s3))
if __name__=='__main__':
    k,n,seed=map(int,sys.argv[1:]);R=random.Random(seed);assert k%3==2;C=Counter();tr=Counter();big=0;mr=0;md=0;t=time.time()
    for _ in range(n):
        F=forest(R)
        for a in range(30):
            try: r=build(k,F,R);break
            except Fail: pass
        else: C['not found']+=1;print('not found',F,flush=True);continue
        C['right']+=1;tr[a+1]+=1;C['extra width %d'%r[0]]+=1;big=max(big,r[1]);md=max(md,r[2]);mr=max(mr,r[3])
    print('k=%d: %s; attempts needed %s; at most %d cluster nodes, degree <= %d, <= %d edges changed; %.0f s'%(k,dict(C),dict(sorted(tr.items())),big,md,mr,time.time()-t))
