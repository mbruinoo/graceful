# fresh reader, 1 Jan 2027. Own program for Lemmas 7 and 12 of leafy_ends_B.md, with exact big numbers.
#   python3 window_fresh.py rule SEED CELLS      Lemma 7, r=2,3, with the page's rule for each cell
#   python3 window_fresh.py win SEED CELLS e:row e:row ...   a whole window, sizes of the page (0.40-0.44w, steps < 0.02w)
import sys, random, math
from functools import lru_cache
from collections import Counter
from small_fresh import S, perms, phi, tau, options, cond, inv
sys.set_int_max_str_digits(0)
k0=(0,)*5
@lru_cache(None)
def opt(A,B,H,k): return [o for o in options(A,B,H,k) if cond(o)]
@lru_cache(None)
def split(p,pp,raw):           # upper digits x of p, xx of pp with x+(lower of pp)-4 = raw
    return [(x,xx) for x in range(9) for xx in range(9) if 0<=4+p-x<=8 and 0<=4+pp-xx<=8 and pp+x-xx==raw]
PERM={}
for p in sorted(perms,key=lambda p:(p!=phi,p)):
    for i in range(9): PERM.setdefault((i,p[i]),p)
PI={p:inv(p) for p in perms}
AL="0123456789abcdefghijklmnopq"
class N:
    def __init__(s,t): s.t=t; s.w=3**(3*t+2); s.q=(s.w-1)//2; s.c=27**t
    def dig(s,x):
        o=[];
        def rec(x,n):
            if n==1: o.append((x%9,x//9)); return
            h=n//2; a,b=divmod(x,27**h); rec(b,h); rec(a,n-h)
        top,x=divmod(x,s.c); assert 0<=top<9; rec(x,s.t); return o,top
    def num(s,cs,top): return top*s.c+int("".join(AL[a+9*b] for a,b in reversed(cs)),27)
def clean(A,B,H,k): return next((o for o in opt(A,B,H,k) if not any(o[4:])),None)
def kG(c): return (c[3]+c[1]-(c[2]+9*c[8]))//9        # carries in = 0
DEM=[lambda c:c[4]!=c[5],lambda c:c[7]!=c[6],lambda c:c[8]!=kG(c)]
@lru_cache(None)
def demand(A,B,H,n): return next((o for o in opt(A,B,H,k0) if DEM[n](o)),None)
@lru_cache(None)
def dempat(n):                 # one pair (B,H) for each A, one (A,B) for each H: digits as in Lemma 6
    P=set()
    for A in range(9): P.add(next((A,B,H) for B in range(9) for H in range(9) if demand(A,B,H,n)))
    for H in range(9): P.add(next((A,B,H) for A in range(9) for B in range(9) if demand(A,B,H,n)))
    return P
def exchange(n,A,B,H,rule,rnd,stat=None):
    """returns six base edges (x,y) with hats B,H,y,s,r,m and the six new edges"""
    (a,at),(b,bt),(h,ht)=n.dig(A),n.dig(B),n.dig(H)
    X=[[] for _ in range(6)]; k=k0; eqprev=False
    for j in range(n.t+1):
        top=j==n.t
        A9,B9,H9=(at,bt,ht) if top else (a[j][0],b[j][0],h[j][0])
        if top: c=clean(A9,B9,H9,k); assert c
        elif rule:
            c=None
            if eqprev and (A9,B9,H9) in dempat(j%3): c=demand(A9,B9,H9,j%3); stat[j%3]+=1
            c=c or clean(A9,B9,H9,k) or opt(A9,B9,H9,k)[0]
        else: c=rnd.choice(opt(A9,B9,H9,k))
        y,m,s,r,cy,cm,cA,cr,cs=c; ch=rnd.choice
        xB,xH=ch(split(B9,H9,y+9*cy-k[0])); xy,xs=ch(split(y,s,A9+9*cA-k[2])); xr,xm=ch(split(r,m,s+9*cs-k[4]))
        nine=[(xB,B9),(xH,H9),(xy,y),(xs,s),(xr,r),(xm,m)]
        if top: tops=[(x,4+p-x) for x,p in nine]; break
        Am,Bm,Hm=a[j][1],b[j][1],h[j][1]
        ky,km,kA,kr,ks=c[4:]
        yM=(-Bm-Hm+ky)%3;mM=(-Bm-Hm+km)%3;sM=(-yM-Am+kA)%3;rM=(-yM-sM+kr)%3
        assert (-rM-mM+ks)%3==sM
        f=lambda p,pp:((-p)%3)+((1-pp)%3)-1
        k=tuple((v+c2-d)//3 for v,c2,d in((f(Bm,Hm),ky,yM),(f(Hm,Bm),km,mM),(f(yM,sM),kA,Am),(f(sM,yM),kr,rM),(f(rM,mM),ks,sM)))
        eqprev=not any(c[4:]) and Am==Bm==Hm
        for i,((x,p),pm) in enumerate(zip(nine,(Bm,Hm,yM,sM,rM,mM))): X[i].append(((x,(-pm)%3),(4+p-x,(1-pm)%3)))
    E=[(n.num([u for u,_ in X[i]],tops[i][0]),n.num([v for _,v in X[i]],tops[i][1])) for i in range(6)]
    h6=[x+y-n.q for x,y in E]
    assert h6[0]==B and h6[1]==H
    I=[(E[0][0],E[1][1]),(E[1][0],E[0][1]),(E[2][0],E[3][1]),(E[3][0],E[2][1]),(E[4][0],E[5][1]),(E[5][0],E[4][1])]
    i6=[x+y-n.q for x,y in I]
    assert i6==[h6[2],h6[5],A,h6[4],h6[3],B+H-A]
    assert all(0<=v<n.w for v in h6+i6)
    return E,I
def lemma7(n,a,b,rnd,rule=False,stat=None):
    """a,b: hats. All exchanges in the order of the page."""
    w,q=n.w,n.q; pr=list(zip(a,b)); pos=[p for p in pr if p[1]>=p[0]]; neg=[p for p in pr if p[1]<p[0]]; o=[];s=0
    while pos or neg:
        p=(neg if (s>0 and neg) or not pos else pos).pop(); o.append(p); s+=p[1]-p[0]; assert 100*abs(s)<=3*w
    r=len(o);R=2*r
    near=lambda c,d:c+rnd.randrange(-int(d*1000000)*w//1000000000,int(d*1000000)*w//1000000000)   # d in units of w/1000
    z=[near(x,1/(r)) for x,_ in o]; W=[near(q,1) for _ in range(R)]; beta=B=near(q,1); out=[];put=[]
    J=[(o[l][0],z[l]) for l in range(r)]+[(z[l],o[l][1]) for l in range(r)]
    for j in range(R):
        for A,H in (J[j],(W[j],W[j-1])):
            E,I=exchange(n,A,B,H,rule,rnd,stat); out+=E;put+=I;B=B+H-A
    assert B==beta
    return out,put
def mark(n,x): return tuple(m for _,m in n.dig(x)[0])
def rulemode(seed,t):
    rnd=random.Random(seed); n=N(t)
    for r in(2,3):
        for near in(False,True):
            st=Counter(); q=n.q;w=n.w
            a=[q+rnd.randrange(-w//100,w//100) for _ in range(r)]
            if near: a[1]=a[0]+5                     # two given a's with marks equal but for the lowest cells
            b=[q+rnd.randrange(-w//100,w//100) for _ in range(r-1)]; b.append(sum(a)-sum(b))
            out,put=lemma7(n,a,b,rnd,True,st)
            net=Counter(x+y-q for x,y in put); net.subtract(x+y-q for x,y in out)
            net={k:v for k,v in net.items() if v}; want=Counter(a); want.subtract(b); assert net=={k:v for k,v in want.items() if v}
            ms=[mark(n,x) for x,_ in out]; am=[mark(n,v) for v in a]
            hm=lambda m:tuple(-x%3 for x in m)
            clash=len(ms)-len(set(ms)); F={x for x in am}     # the edges with hats a_l are in F
            tF=sum(hm(m) in F for m in ms)
            eq=sorted(sum(x!=y for x,y in zip(ms[i],ms[j])) for i in range(len(ms)) for j in range(i))
            print("rule: r",r,"two a's near" if near else "a's far","edges",len(out),"equal marks",clash,"equal to an F mark",tF,
                  "fewest differing cells",eq[:3],"of",t,"demands met",dict(st),flush=True)
class Stage:
    def __init__(s,n,l,M): s.n=n;s.l=l;s.M=M;s.over={};s.out={};s.addx={};s.addy={};s.net=Counter();s.ex=Counter();s.ey=Counter();s.marks=set();s.added=[]
    def default(s,j): return tau if j%(s.M+1)==s.l else phi
    def th(s,x,top=None,back=False):
        c,tp=s.n.dig(x); d=1 if not back else -1
        mk=tuple((m if not back else (m-1)%3) for _,m in c); ov=s.over.get(mk)
        ps=ov if ov else None; r=[]
        for j,(a,m) in enumerate(c):
            p=ps[0][j] if ps else s.default(j)
            r.append(((PI[p] if back else p)[a],(m+d)%3))
        p=ps[1] if ps else phi
        return s.n.num(r,(PI[p] if back else p)[tp] if top is None else top)
    def take(s,x,y,F=False):
        c,tp=s.n.dig(x);cy,ty=s.n.dig(y); mk=tuple(m for _,m in c); assert mk not in s.marks,"two edges with one mark"; s.marks.add(mk)
        assert all((m+1)%3==m2 for (_,m),(_,m2) in zip(c,cy))
        if all(s.default(j)[a]==b for j,((a,_),(b,_)) in enumerate(zip(c,cy))): L=[s.default(j) for j in range(len(c))]
        else: L=[PERM[a,b] for (a,_),(b,_) in zip(c,cy)]
        s.over[mk]=(L,PERM[tp,ty]); assert s.th(x)==y and s.th(y,back=True)==x
        s.out[x]=y; s.net[x+y]-=1; s.ex[x]-=1; s.ey[y]-=1
    def put(s,x,y): s.addx.setdefault(x,[]).append(y); s.addy.setdefault(y,[]).append(x); s.net[x+y]+=1; s.ex[x]+=1; s.ey[y]+=1; s.added.append((x,y))
    def down(s,x):
        r=list(s.addx.get(x,()))
        if 0<=x<s.n.w and x not in s.out: r.append(s.th(x))
        return r
    def up(s,y):
        r=list(s.addy.get(y,()))
        if 0<=y<s.n.w:
            x=s.th(y,back=True)
            if x not in s.out: r.append(x)
        return r
def window(seed,t,spec,skip=False):
    rnd=random.Random(seed);n=N(t);w,q=n.w,n.q; exc=dict((r,e) for e,r in spec)
    assert sum(e for e,_ in spec)==-1 and sum(e*r for e,r in spec)==0 and len(exc)==len(spec) and min(exc)>=2
    M=max(exc)+3; r_=[exc.get(i,0) for i in range(M)]; eps=[];s=0
    for x in r_: s+=x;eps.append(s)
    v=[1+e for e in eps];C=max(map(abs,eps))+max(abs(e) for e,_ in spec)+2; C=C
    d=[C+((C-v[i])%2) for i in range(M)]; d[0]=1; d[-1]=0; tot=lambda:sum(a*b for a,b in zip(v,d)); ng=next(i for i in range(M) if v[i]<0)
    while tot()>0: d[ng]+=2
    while tot()<0: d[1]+=2
    assert tot()==0
    D=[w+x for x in d]; W=[((D[i-1] if i else w-1)+D[i]-r_[i]) for i in range(M)]; assert all(x%2==0 for x in W); W=[x//2 for x in W]+[w]
    o=[((D[i-1] if i else w-1)+(eps[i-1] if i else 0))//2 for i in range(M)]+[q]
    X=[q]
    for i in range(M): X.append(X[i]+(W[i]*(W[i]-1)+W[i+1]*(W[i+1]-1))//2+r_[i]*o[i]-D[i]*o[i]-D[i]*(D[i]-1)//2)
    assert X[M]==0
    T=[[]for _ in range(M+1)];U=[[]for _ in range(M+1)]
    for i in range(1,M):
        c=W[i]-D[i-1]; nu=5+max(0,-c)
        while abs(X[i]/w-.42*c)>.013*(2*nu+c): nu+=1
        nt=nu+c; dd=(X[i]-c*(42*w//100))//(nt+nu); j=lambda b:b+rnd.randrange(-w//400,w//400)
        T[i]=[j(42*w//100+dd) for _ in range(nt)]; U[i]=[j(42*w//100-dd) for _ in range(nu-1)]
        e=(sum(T[i])-sum(U[i])-X[i])-(42*w//100-dd)        # share the error out over the U's first
        for k in range(nu-1): U[i][k]+=e//nu
        U[i].append(sum(T[i])-sum(U[i])-X[i]); assert all(.395*w<p<.445*w for p in T[i]+U[i]); assert len(set(T[i]+U[i]))==nt+nu
    st=[];nex=0
    for i in range(M):
        sg=Stage(n,i,M);sh=o[i]-q; U_=[x-sh for x in U[i]];T_=[x-sh for x in T[i]]
        many=list(U_)+([q] if r_[i]==-1 else []); few=T_+[q]*(max(r_[i],0)+(i==0))+[x for x in range(-sh,0)]+list(range(w,W[i]-sh))
        my=list(T[i+1]); fy=list(U[i+1])+list(range(w,W[i+1]))
        for j in range(1,d[i]+1):
            x=3*w//4+rnd.randrange(-w//200,w//200); y=3*q+j-x; sg.put(x,y); many.append(x); my.append(y)
        assert len(many)==len(few) and len(my)==len(fy)
        a=[];b=[]
        for up,(Y,Z) in ((1,(many,few)),(0,(my,fy))):
            for x0,xn in zip(sorted(Y),sorted(Z)):
                k=max(3,math.ceil(abs(xn-x0)/w/.017)); assert k<=60
                P=[x0]+[x0+(xn-x0)*l//k+rnd.randrange(-w//2000,w//2000) for l in range(1,k)]+[xn]
                for l in range(k):
                    assert abs(P[l+1]-P[l])<=.02*w
                    if up: x=P[l];y=sg.th(x,8-n.dig(x)[1]); new=(P[l+1],y)
                    else: y=P[l];x=sg.th(y,8-n.dig(y)[1],True); new=(x,P[l+1])
                    sg.take(x,y); sg.put(*new); a.append(x+y-q); b.append(sum(new)-q)
        assert sum(a)==sum(b) and all(.41*w<h<.59*w for h in a+b)
        out,put=lemma7(n,a,b,rnd)
        if skip and i==1: out=out[:-6];put=put[:-6]
        for e in out: sg.take(*e)
        for e in put: sg.put(*e)
        nex+=len(out)
        assert {k:v for k,v in sg.net.items() if v}=={3*q+j:1 for j in range(1,d[i]+1)},"sums"
        wx=Counter(few);wx.subtract(U_);wx.subtract([q] if r_[i]==-1 else []); wy=Counter(fy);wy.subtract(T[i+1]); cl=lambda c:{k:v for k,v in c.items() if v}
        assert cl(sg.ex)==cl(wx) and cl(sg.ey)==cl(wy),"ends"
        st.append(sg)
    # pieces
    def nb(v):
        i,p=v;r=[]
        if i: r+=[(i-1,x+o[i-1]-q) for x in st[i-1].up(p)]
        elif p!=q:
            P=lambda x,d:n.num([((a//3+d)%3*3+(a+d)%3,(m+d)%3) for a,m in n.dig(x)[0]],(lambda a:(a//3+d)%3*3+(a+d)%3)(n.dig(x)[1]))
            r.append((0,P(w-2-P(p,1),-1)))
        if i<M: r+=[(i+1,y) for y in st[i].down(p-(o[i]-q))]
        return r
    sp={(r,o[r]):e for e,r in spec}; starts=list(sp)+[(0,q)]+[(i,p) for i in range(1,M) for p in T[i]+U[i]+list(range(3))+list(range(W[i]-3,W[i]))]
    for i in range(M):   # and ends of some changed edges
        starts+=[(i,x+o[i]-q) for x,_ in rnd.sample(st[i].added,min(150,len(st[i].added)))]
    seen={};sizes=0
    for s0 in starts:
        if s0 in seen: continue
        comp={s0:None};q_=[s0];edges=0
        while q_:
            u=q_.pop();nn=nb(u);edges+=len(nn); assert 0<=u[1]<W[u[0]]
            want=sp[u]+2 if u in sp else (1 if u[0]==M else 2)
            assert len(nn)==want,("degree",u[0],len(nn),want)
            if u in sp: assert sum(x[0]<u[0] for x in nn)==1
            for x in nn:
                if x not in comp: comp[x]=u;q_.append(x)
        assert edges==2*(len(comp)-1),"cycle"
        S_=[u for u in comp if u in sp]; assert len(S_)<=1,"two special nodes in a piece"
        ends=sum(u[0]==M for u in comp); assert ends==(sp[S_[0]]+2 if S_ else 2),"strands"
        seen.update(comp);sizes+=1
    print("window",spec,"rows",M+1,"w has",len(str(w)) if t<400 else '',"digits; delta",d,"; T,U",sum(map(len,T)),sum(map(len,U)),"; edges exchanged",nex,"; pieces followed whole",sizes,"ALL RIGHT",flush=True)
if __name__=="__main__":
    if sys.argv[1]=="rule": rulemode(int(sys.argv[2]),int(sys.argv[3]))
    else:
        spec=[tuple(map(int,a.split(":"))) for a in sys.argv[4:]]
        window(int(sys.argv[2]),int(sys.argv[3]),spec,skip=sys.argv[1]=="skip")
