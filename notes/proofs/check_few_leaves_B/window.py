"""Builds the window of few_leaves_B.md (sections 3 to 5) for random clusters, with numbers of 3t+2 digits in base 3, and checks it.
Only changed edges are stored.  Usage: window.py seed count t [maxnodes]     env CONTROL=sum|hole: must be refused; LAW=1: only sections 2 to 4, fast
The exchange (digits, carries) is that of ../check_leafy_ends_B/small.py.  Wider than the page: T and U in shares 0.1 to 0.44, longer ladder steps."""
import sys,random,os
from collections import Counter,deque
from fractions import Fraction as Fr
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','check_leafy_ends_B'))
from small import rule,step,cleanrule,P as PP
seed,count,t=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); MAXN=int(sys.argv[4]) if len(sys.argv)>4 else 9
CONTROL=os.environ.get('CONTROL'); rnd=random.Random(seed); K=3*t+2; w=3**K; q=(w-1)//2; TOP=27**t; H5=5
FIX=PP[4]; FIXi=tuple(FIX.index(i) for i in range(9)); HATi=tuple(next(x for x in range(9) if x+FIX[x]==4+p) for p in range(9))
def cells(x):
    o=[]
    for _ in range(t): x,c=divmod(x,27); o.append((c%9,c//9))
    return o,x
def num(c,top):
    x=top
    for a,b in reversed(c): x=27*x+a+9*b
    return x
def mark(x): return tuple(b for a,b in cells(x)[0])
def th(x): c,top=cells(x); return num([(FIX[a],(b+1)%3) for a,b in c],FIX[top])
def ph(y): c,top=cells(y); return num([(FIXi[a],(b+2)%3) for a,b in c],FIXi[top])
def byhat(h): c,top=cells(h); return num([(HATi[a],-b%3) for a,b in c],HATi[top])
def down(x): return th(x)%TOP+(8-x//TOP)*TOP         # ladders: top digits add up to 8
def up(y): return ph(y)%TOP+(8-y//TOP)*TOP
def isbase(x,y):
    if not(0<=x<w and 0<=y<w): return False
    c,a=cells(x); d,b=cells(y)
    return 4<=a+b<=12 and all((v[1]-u[1])%3==1 and 4<=u[0]+v[0]<=12 for u,v in zip(c,d))
def near(share,width=0.004): return int((share+rnd.uniform(-width,width))*10**12)*w//10**12+rnd.randrange(w//10**9)
def xs(p): return range(max(0,p-4),min(8,p+4)+1)
def exchange(A,B,H):                                   # as in ../check_leafy_ends_B/window.py
    G=B+H-A; da,db,dh=[cells(v) for v in (A,B,H)]; inc=(0,)*5; E=[[] for _ in range(6)]; ends=[[] for _ in range(6)]
    SPL={0:(0,1),1:(2,0),2:(1,2)}
    for i in range(t+1):
        top=i==t; d=tuple((u[1] if top else u[0][i][0]) for u in (da,db,dh)); ch=None
        if top:
            ch=cleanrule(d,inc)
            if not ch or step(d,inc,ch)!=0: return None
        else:
            if rnd.random()<.8:
                want=rnd.randrange(3)
                for _ in range(60):
                    y=rnd.randrange(9);oy=rnd.choice((0,0,-1,1)); T=d[1]+d[2]+inc[0]+inc[1]-y-9*oy
                    m,om=T%9,T//9; s=rnd.randrange(9); os_=rnd.choice((0,0,-1,1)); or_=(oy+os_-om)%3; or_=or_ if or_<2 else -1
                    c=(y,m,s,rnd.randrange(9),oy,om,or_,os_)
                    if abs(om)>1: continue
                    oA=step(d,inc,c)
                    if oA is not None and (oy!=om if want==0 else or_!=oA if want==1 else True): ch=c;break
            if not ch: ch=rule(d,inc)
        oA=step(d,inc,ch); assert oA is not None
        y,m,s,r,oy,om,or_,os_=ch; ky,km,kA,kr,ks=inc
        def split(p,pp,raw):
            dd=raw-pp; x=rnd.choice([x for x in xs(p) if x-dd in xs(pp)]); z=x-dd
            return (x,p+4-x),(z,pp+4-z)
        e=[None]*6; e[0],e[1]=split(d[1],d[2],y+9*oy-ky); Rr=r+9*or_-kr
        e[2],e[3]=split(y,s,y+s-Rr); e[4],e[5]=split(r,m,s+9*os_-ks)
        for j in range(6): E[j].append(e[j])
        inc=(oy,om,oA,or_,os_)
        if top:
            if inc!=(0,)*5: return None
            break
        a,b,h=da[0][i][1],db[0][i][1],dh[0][i][1]; ky,km,kA,kr,ks=inc
        y=(-b-h+ky)%3; m=(-b-h+km)%3; s=(-a-y+kA)%3; r=(-y-s+kr)%3; assert (-r-m+ks-s)%3==0
        dg=[b,h,y,s,r,m]
        for j in range(6): ends[j].append(SPL[dg[j]])
        u=lambda j:SPL[dg[j]][0]
        v=lambda j:SPL[dg[j]][1]-1
        raw=[u(0)+v(1)+ky-y,u(1)+v(0)+km-m,u(2)+v(3)+kA-a,u(3)+v(2)+kr-r,u(4)+v(5)+ks-s]
        assert all(z%3==0 for z in raw); inc=tuple(z//3 for z in raw)
    ed=[(num([(E[j][i][0],ends[j][i][0]) for i in range(t)],E[j][t][0]),num([(E[j][i][1],ends[j][i][1]) for i in range(t)],E[j][t][1])) for j in range(6)]
    eB,eH,ey,es,er,em=ed
    ins=[(eB[0],eH[1]),(eH[0],eB[1]),(ey[0],es[1]),(es[0],ey[1]),(er[0],em[1]),(em[0],er[1])]; S=lambda z:z[0]+z[1]-q
    assert S(eB)==B and S(eH)==H and S(ins[2])==A and S(ins[5])==G and S(ins[0])==S(ey) and S(ins[1])==S(em) and S(ins[3])==S(er) and S(ins[4])==S(es)
    return ed,ins,G
# ---------------------------------------------------------------- clusters: list of dicts  adj, ext, big
def randF():
    while True:
        k=rnd.randint(1,4); F=[]
        for _ in range(k):
            n=rnd.randint(1,MAXN); adj=[[] for _ in range(n)]
            star=rnd.random()<.4
            for v in range(1,n):
                u=0 if star and rnd.random()<.8 else rnd.randrange(v); adj[u].append(v);adj[v].append(u)
            F.append(dict(adj=adj,ext=[0]*n,big=[rnd.random()<.5 for _ in range(n)]))
        # sum(2-out)=1 : total out = 2k-1, each cluster at least one
        out=[1]*k
        for _ in range(k-1): out[rnd.randrange(k)]+=1
        for D,o in zip(F,out):
            for _ in range(o): D['ext'][rnd.randrange(len(D['adj']))]+=1
        return F
def rows(F):
    """section 2: numbers of rows for all nodes, or None if every cluster is a path"""
    def bfs(D,s,stop=()):
        d={s:0};p={s:None};Q=deque([s])
        while Q:
            x=Q.popleft()
            for y in D['adj'][x]:
                if y not in d: d[y]=d[x]+1;p[y]=x;Q.append(y)
        return d,p
    EX=[sum(D['ext'])-2 for D in F]; rel=[rnd.randrange(2) for _ in F]
    def e(D,v): return len(D['adj'][v])+D['ext'][v]-2
    def below(D,path):      # nodes off the path: one row below their neighbour nearer to the path
        f=dict(path); Q=deque(f); n=0
        while Q:
            x=Q.popleft()
            for y in D['adj'][x]:
                if y not in f: f[y]=f[x]-1;Q.append(y);n+=1
        return f,n
    def path(D,a,b):
        d,p=bfs(D,a); P=[b]
        while P[-1]!=a: P.append(p[P[-1]])
        return P[::-1]
    lay=[None]*len(F); star=rnd.choice([i for i,x in enumerate(EX) if x==-1])
    if max(EX)>0:
        for i,D in enumerate(F):
            d,_=bfs(D,0); lay[i]={v:d[v]%2 for v in d}
            if rnd.random()<.5: lay[i]={v:1-x for v,x in lay[i].items()}
        for a in (0,1):                                  # parity of the fan's start
            f=[]
            for i,D in enumerate(F):
                r=rnd.randint(1,3); r+= (r+lay[i][0]+rel[i]+a)%2
                f.append({v:x+r for v,x in lay[i].items()})
            pos=[i for i in range(len(F)) if EX[i]>0]
            while True:
                S=sum(e(D,v)*f[i][v] for i,D in enumerate(F) for v in f[i] if i!=star)
                So=sum(e(F[star],v)*lay[star][v] for v in lay[star]); r=So+S
                if r>=1: break
                i=rnd.choice(pos); f[i]={v:x+2 for v,x in f[i].items()}
            if (r+lay[star][0]+rel[star]+a)%2: continue
            f[star]={v:x+r for v,x in lay[star].items()}; return f
        raise AssertionError('parity')
    tot=0
    for i,D in enumerate(F):
        if i==star: continue
        ex=[v for v,x in enumerate(D['ext']) for _ in range(x)]; P=path(D,ex[0],ex[1])
        lay[i],n=below(D,{v:j%2 for j,v in enumerate(P)}); tot+=n
    D=F[star]; p=D['ext'].index(1); br=[v for v in range(len(D['adj'])) if e(D,v)>0]
    if br: b=rnd.choice(br); lay[star],n=below(D,{v:j for j,v in enumerate(path(D,b,p))}); r=n+tot
    else:
        u0=next(v for v in range(len(D['adj'])) if e(D,v)==-1); lay[star]={v:x for v,x in bfs(D,u0)[0].items()}; r=tot
        if r==0: return None
    f=[None]*len(F); f[star]={v:x+r for v,x in lay[star].items()}; a=(f[star][0]+rel[star])%2
    for i in range(len(F)):
        if i!=star:
            s=1-min(lay[i].values())+rnd.randint(0,2); s+=(s+lay[i][0]+rel[i]+a)%2; f[i]={v:x+s for v,x in lay[i].items()}
    return f
def window(F):
    f=rows(F)
    if f is None: return 'only paths'
    N=[];ids={}
    for i,D in enumerate(F):
        for v in range(len(D['adj'])): ids[i,v]=len(N); N.append(dict(row=f[i][v],e=len(D['adj'][v])+D['ext'][v]-2,ext=D['ext'][v],big=D['big'][v],cl=i,dn=[],up=[]))
    for i,D in enumerate(F):
        for v,a in enumerate(D['adj']):
            for u in a:
                assert abs(f[i][u]-f[i][v])==1
                (N[ids[i,v]]['dn'] if f[i][u]>f[i][v] else N[ids[i,v]]['up']).append(ids[i,u])
    assert min(n['row'] for n in N)>=1 and sum(n['e']*n['row'] for n in N)==0 and sum(n['e'] for n in N)==-1
    M=max(n['row'] for n in N)+3
    er=[0]*(M+1)
    for n in N: er[n['row']]+=n['e']
    eps=[];c=0
    for i in range(M): c+=er[i]; eps.append(c)
    v=[1+x for x in eps]; assert sum(v)==0
    # places relative to the split point
    for tries in range(10**5):
        rg=12+tries//50
        for i in range(M+1):
            R=[n for n in N if n['row']==i]; b=[n for n in R if n['big']]; rnd.shuffle(b); g=0
            for j,n in enumerate(b):
                n['g']=g; g+=rnd.randint(H5,H5+rg//4)
            for n in R:
                if not n['big']: n['g']=(rnd.randint(0,rg) if n['e']<=0 else -rnd.randint(0,rg))
        if any(len({n['g'] for n in N if n['row']==i})<sum(n['row']==i for n in N) for i in range(M+1)): continue
        good=True
        for i in range(M):
            s=[n['g']+N[k]['g'] for n in N if n['row']==i for k in n['dn']]
            if len(set(s))<len(s): good=False;break
        if good: break
    else: return 'no places'
    bl=[sorted((n for n in N if n['row']==i and n['big']),key=lambda n:n['g']) for i in range(M+1)]
    uu=[b[-1]['g'] if b else 0 for b in bl]
    # borders: t's with sum tau
    bord=[[] for _ in range(M+1)]; G=sum(n['e']*n['g'] for n in N)
    ve=[eps[i-1] if i else 0 for i in range(M+1)]
    for i in range(M):
        G+=uu[i]*(uu[i]-1-eps[i])
        for a,b in zip(bl[i],bl[i][1:]):
            h=b['g']-a['g']; T=[near(rnd.choice((-.02,.02,-.01,.01)),.002) for _ in range(h-1)]
            while abs(sum(T))>.03*w: T=[near(rnd.choice((-.02,.02,-.01,.01)),.002) for _ in range(h-1)]
            T.append(-sum(T)); nu=sum(x<=0 for x in T); bord[i].append((a,b,h,T))
            G-=2*h*a['g']+h*(h-1)//2+h*nu
    tau=0
    # numbers of edges
    dl=[1]+[abs(v[i])+(0 if v[i] else 2*rnd.randrange(2)) for i in range(1,M)]; dl[M-1]=0; assert v[M-1]==0
    cur=sum(a*b for a,b in zip(v,dl)); free=[i for i in range(1,M-1) if v[i]]
    if not any(v[i]>0 for i in free) and 2*G>cur:
        bs=[x for b in bord for x in b]
        if not bs: return 'G>0: choose signs'          # does not happen with the signs above
        x=bs[0]; add=G-cur//2; x[3][-1]+=add; G-=add; tau=add   # sum of the t of one border = add
    need=(2*G-cur)//2; assert (2*G-cur)%2==0
    L=abs(need)+2*max(map(abs,v))+2; pr={0:None};Q=deque([0])
    while Q and need not in pr:
        x=Q.popleft()
        for i in free:
            y=x+v[i]
            if abs(y)<=L and y not in pr: pr[y]=(x,i);Q.append(y)
    x=need
    while pr[x]: x,i=pr[x]; dl[i]+=2
    assert sum(a*b for a,b in zip(v,dl))==2*G
    D=[w+x for x in dl]; Dm=[w-1]+D
    o=[(Dm[i]+ve[i]) for i in range(M+1)]; assert all(x%2==0 for x in o); o=[x//2 for x in o]
    assert all((Dm[i]+Dm[i+1]-er[i])%2==0 for i in range(M)); W=[(Dm[i]+Dm[i+1]-er[i])//2+uu[i] for i in range(M)]+[w]
    sg=[o[i]+uu[i] for i in range(M)]; assert W[0]==w and o[0]==q==o[M]
    for i in range(M): assert sg[i]>=q and W[i]-(sg[i]-q)>=w and W[i]>=w
    for n in N: n['p']=o[n['row']]+n['g']
    # zones: leaves of big nodes; symbolic blocks with real (huge) numbers of leaves. Z[i]= ordinary nodes of row i used up
    Z=[[] for _ in range(M+1)]; zU=[]; zl=[0]*(M+1); zs=[0]*(M+1)
    for i in range(M):
        B=bl[i]
        if not B: continue
        cs=[rnd.randrange(w,w*w) for _ in B]; rem=[0]*len(B)
        for j,(a,b,h,T) in enumerate(bord[i]):
            for x in T: rem[j if x>0 else j+1]+=1
        bb=[0]
        for c_,r in zip(cs,rem): bb.append(bb[-1]+c_+r)
        holes=[];gaps=[];us=[]
        for j,(a,b,h,T) in enumerate(bord[i]):
            bo=bb[j+1]; ys=[bo-x for x in T]; assert all(bb[j]<=y<bb[j+2] for y in ys) and len(set(ys))==h
            own=[y+(a['p'] if x>0 else b['p']) for y,x in zip(ys,T)]; gp=[bo+a['p']+k for k in range(h)]
            holes+=own;gaps+=gp
            for k in range(h):
                s1,s2=gp[k],own[(k+1)%h]; us.append((ys[k],s1-ys[k],s2-ys[k]))
        if CONTROL=='hole' and us: y,x1,x2=us[0]; us[0]=(y,x1+1,x2)
        # sums used: intervals of the blocks without the holes, plus those of the U's
        iv=[(bb[j]+n['p'],bb[j+1]+n['p']) for j,n in enumerate(B)]
        assert iv[0][0]==o[i] and all(iv[j+1][0]-iv[j][1]==bord[i][j][2] for j in range(len(B)-1))
        got=Counter(y+x for y,x1,x2 in us for x in(x1,x2)); assert got==Counter(holes+gaps),'zone sums'
        zl[i]=bb[-1]; zs[i]=iv[-1][1]-o[i]; assert zl[i]==sum(cs)+len(us) and zs[i]==sum(cs)+2*len(us) and len(us)==uu[i]
        for y,x1,x2 in us: Z[i]+=[x1,x2]; zU.append((i,y,x1,x2))
    # counted from the start: F, first numbers of the two sides
    Fq,A,A2=2*q*(q+1),q*q,q*(q+1)
    for i in range(M):
        assert Fq-A-A2==o[i],'split point'
        # after the zone of row i+1, sums of the main part are counted with its first main place = 0
        assert Fq+zs[i]-A-(A2+zl[i])==sg[i]
        Fq+=zs[i]+D[i]; A,A2=A2+zl[i],A+W[i]
    assert Fq-A-A2==q
    # T and U
    TT=[[] for _ in range(M+1)];UU=[[] for _ in range(M+1)]
    S=w*(w-1)//2+q                                          # edges down of row 0, by places
    Sdn=S
    for i in range(M):
        up_=D[i]*sg[i]+D[i]*(D[i]-1)//2-Sdn                 # wanted sum of (edges up)*(place) in row i+1
        j=i+1; sp=[n for n in N if n['row']==j]; tot=W[j]*(W[j]-1)//2
        X=tot-up_-sum((1-len(n['up']))*n['p'] for n in sp); k=W[j]-D[i]-sum(1-len(n['up']) for n in sp)
        if j==M: assert X==0 and k==0,'balance law'; break
        n_=8;x=X/w;done=False
        while not done:
            nt,nu=n_+max(k,0),n_+max(-k,0)
            for _ in range(200):
                us_=rnd.uniform(.12,.42); ta=(x+nu*us_)/nt
                if .12<=ta<=.42: done=True;break
            n_+=2
        wd=.03/(nt+nu); T=[near(ta,wd) for _ in range(nt)]; U=[near(us_,wd) for _ in range(nu-1)]; U.append(sum(T)-sum(U)-X); assert .08*w<U[-1]<.45*w
        al=T+U+[n['p'] for n in sp]+Z[j]; assert len(set(al))==len(al)
        TT[j],UU[j]=T,U
        Sdn=tot+sum(T)-sum(U)+sum((len(n['dn'])+n['ext']-1)*n['p'] for n in sp)-sum(Z[j])
    if os.environ.get('LAW'): return 'right: law'          # rows, places, zones, balance only
    stages=[];total=0
    for i in range(M):
        sh=sg[i]-q; R=[n for n in N if n['row']==i]; R1=[n for n in N if n['row']==i+1]
        gu=[x-sh for x in TT[i]]+[-j for j in range(1,sh+1)]+list(range(w,W[i]-sh)); lu=[x-sh for x in UU[i]+Z[i]]
        if i==0: gu.append(q)
        gl=UU[i+1]+list(range(w,W[i+1])); ll=list(TT[i+1])+[n['p'] for n in R1]
        out,ins,extra=[],[],[]
        for n in R:
            x=n['p']-sh; gu+=[x]*(n['ext']-1)
            if n['ext']==0: lu.append(x)
            for k in n['dn']:
                y=N[k]['p']; a=byhat(x+y-q); b=th(a); assert a+b==x+y
                ins.append((x,y)); out.append((a,b)); gu.append(a); gl.append(b)
        want=Counter(gu);want.subtract(lu);wl=Counter(gl);wl.subtract(ll)
        for x,y in ins: want[x]+=1;wl[y]+=1
        for a,b in out: want[a]-=1;wl[b]-=1
        assert len(gu)-len(lu)==len(gl)-len(ll)==dl[i],(len(gu)-len(lu),len(gl)-len(ll),dl[i])
        for j in range(1,dl[i]+1): x=near(.75); y=3*q+j-x; ins.append((x,y)); extra.append(3*q+j); lu.append(x); ll.append(y)
        A_,Bb=[],[]
        def ladder(a,b,lower):
            n=max(3,int(abs(a-b)/(.055*w))+1); z=[a]+[near(float(Fr(a,w)+Fr(b-a,w)*Fr(j,n))) for j in range(1,n)]+[b]
            for p,pn in zip(z,z[1:]):
                if lower: x=up(p); out.append((x,p)); ins.append((x,pn)); A_.append(x+p);Bb.append(x+pn)
                else: y=down(p); out.append((p,y)); ins.append((pn,y)); A_.append(p+y);Bb.append(pn+y)
        for a,b in zip(sorted(lu),sorted(gu)): ladder(a,b,False)
        for a,b in zip(sorted(ll),sorted(gl)): ladder(a,b,True)
        assert sum(A_)==sum(Bb)
        pairs=[(a-q,b-q) for a,b in zip(A_,Bb)]; pos=[p for p in pairs if p[1]>=p[0]];neg=[p for p in pairs if p[1]<p[0]]; order=[];s=0
        while pos or neg: p=(neg if (s>0 and neg) or not pos else pos).pop(); order.append(p); s+=p[1]-p[0]
        z=[a+rnd.randrange(w//10**7) for a,b in order]; J=[(a,zz) for (a,b),zz in zip(order,z)]+[(zz,b) for (a,b),zz in zip(order,z)]
        ws=[near(.5,.003) for _ in J]; be=z0=near(.5,.003)
        for j,(a,h) in enumerate(J):
            for AA,HH in ((a,h),(ws[j],ws[j-1])):
                e=exchange(AA,be,HH)
                if e is None: return 'range'
                out+=e[0]; ins+=e[1]; be=e[2]
        assert be==z0
        if CONTROL=='sum' and i==1: del out[-6:],ins[-6:]
        assert all(isbase(*e) for e in out) and len(set(out))==len(out)
        mk={}
        for x,y in out: mk.setdefault(mark(x),[]).append((x,y))
        for m,L_ in mk.items():
            if len(L_)>1 and any(y!=th(x) for x,y in L_): return 'equal marks'
        cu=Counter(x for x,y in ins); cu.subtract(x for x,y in out); cl=Counter(y for x,y in ins); cl.subtract(y for x,y in out)
        cs=Counter(x+y for x,y in ins); cs.subtract(x+y for x,y in out); nz=lambda c:{k:v for k,v in c.items() if v}
        assert nz(cu)==nz(want) and nz(cl)==nz(wl),'ends'
        assert nz(cs)=={s:1 for s in extra},'sums'
        stages.append((sh,mk,ins)); total+=len(out)
    dn=[];upn=[]
    for sh,mk,ins in stages:
        a,b={},{}
        for x,y in ins: a.setdefault(x+sh,[]).append(y); b.setdefault(y,[]).append(x+sh)
        dn.append(a);upn.append(b)
    for i,y,x1,x2 in zU:
        for x in(x1,x2): dn[i].setdefault(x,[]).append(('z',i,y))
    for i in range(M):                                      # the Z's base edge down was taken out by a ladder
        for x in Z[i]: assert dn[i][x]==[a for a in dn[i][x] if isinstance(a,tuple)] and len(dn[i][x])==1
    def keep(mk,m,x,y):
        """is the base edge (x,y) of the default rule there?"""
        if m in mk:
            if (x,y) in mk[m]: return False
            if any(b!=th(a) for a,b in mk[m]): raise AssertionError('path runs into a prescribed class')
        return True
    Pp=lambda x:sum(((x//3**j)%3+1)%3*3**j for j in range(K)); Pi=lambda x:sum(((x//3**j)%3+2)%3*3**j for j in range(K)); zd={('z',i,y):(x1,x2) for i,y,x1,x2 in zU}
    def nb(node):
        if node[0]=='z': return [(node[1],x) for x in zd[node]]
        i,p=node; res=[]
        if i<M:
            sh,mk,ins=stages[i]; x=p-sh; res+=[y if isinstance(y,tuple) else (i+1,y) for y in dn[i].get(p,[])]
            if 0<=x<w:
                m=mark(x)
                if not(m in mk and any(a==x for a,b in mk[m])):
                    y=th(x)
                    if keep(mk,m,x,y): res.append((i+1,y))
        if i>0:
            sh,mk,ins=stages[i-1]; res+=[(i-1,x) for x in upn[i-1].get(p,[])]
            if 0<=p<w:
                m=tuple((b+2)%3 for b in mark(p))
                if not(m in mk and any(b==p for a,b in mk[m])):
                    x=ph(p)
                    if keep(mk,m,x,p): res.append((i-1,x+sh))
        elif p!=q: res.append((0,Pi(w-2-Pp(p))))
        return res
    spn={(n['row'],n['p']):n for n in N}; assert len(spn)==len(N)
    def comp(s):
        seen={s};todo=[s];deg=0
        while todo:
            n=todo.pop(); z=nb(n); deg+=len(z); want=2+(spn[n]['e'] if n in spn else 0)-(n[0]==M); assert len(z)==want,('degree',n[0],len(z),want)
            for y in z:
                if y not in seen: seen.add(y);todo.append(y)
            assert len(seen)<50000
        assert deg==2*(len(seen)-1),'cycle'
        return seen
    for c_ in range(len(F)):
        me={(n['row'],n['p']) for n in N if n['cl']==c_}; c=comp(next(iter(me)))
        assert {n for n in c if n in spn}==me,'clusters meet'
        assert sum(n[0]==M for n in c)==sum(F[c_]['ext'])
        for n in N:
            if n['cl']==c_: assert all((n['row']+1,N[k]['p']) in nb((n['row'],n['p'])) for k in n['dn'])
    for s in [(i,p) for i in range(1,M) for p in UU[i]+TT[i]]+list(zd):
        c=comp(s); assert not any(n in spn for n in c),'cluster with T or U'
        assert sum(n[0]==M for n in c)==2
    mb=max(len(b) for b in bl)
    return 'right: %d clusters of %s nodes, %d big nodes (up to %d in one row), M=%d, %d zone nodes, %d edges changed'%(len(F),[len(D['adj']) for D in F],sum(n['big'] for n in N),mb,M,len(zU),total)
good=0;done=0
while done<count:
    F=randF()
    try: x=window(F)
    except AssertionError as e:
        if not CONTROL: raise
        import traceback; x='refused: %s'%(str(e) or traceback.extract_tb(e.__traceback__)[-1].line[:60])
    if x=='only paths': continue
    if CONTROL=='hole' and x.startswith('right') and ', 0 zone' in x: continue
    if not os.environ.get('LAW'): print(x,flush=True)
    good+=x.startswith('right'); done+=1
print('t=%d: %d of %d right'%(t,good,count))
