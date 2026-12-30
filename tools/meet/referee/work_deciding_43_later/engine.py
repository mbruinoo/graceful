"""Own engine for the deciding read. A labelling is (order of blocks, cut edges with the boundary each owns).
Free points are NOT carried or repaired: they are solved from the final geometry (2*boundary - pinned point) and tested there.
Root positions are interval sets, computed row by row; every built labelling is verified from scratch."""
from fractions import Fraction as Q
import random, itertools
class E:                       # end stretch
    def __init__(s,n): s.n=Q(n); s.kids=[]
class J:                       # junction, parent stretch w; marked: kids=(S,B)
    def __init__(s,w,a,b,marked=False):
        s.w=Q(w); s.kids=[a,b]; s.marked=marked; s.n=a.n+b.n+s.w
def setm(N,m,r=Q(0),big=None):
    N.m=m; N.r=r; N.big=big; N.R={}
    if isinstance(N,J):
        for i,k in enumerate(N.kids):
            if N.marked and i==1: setm(k,m+N.w,r+N.kids[0].n+N.w,N.w)
            else: setm(k,m+N.w,r if not N.marked else Q(0))
            k.par=N.w
def norm(iv):
    iv=sorted((a,b) for a,b in iv if a<=b); out=[]
    for a,b in iv:
        if out and a<=out[-1][1]: out[-1][1]=max(b,out[-1][1])
        else: out.append([a,b])
    return [tuple(x) for x in out]
def inter(A,B): return norm([(max(a,c),min(b,d)) for a,b in A for c,d in B])
def shift(A,k): return [(a+k,b+k) for a,b in A]
def refl(A,k): return norm([(k-b,k-a) for a,b in A])
def size(A): return sum(b-a for a,b in A)
MODE=dict(Mfac=None,rows='all',mid=False,high=True,extra15=False,shapes3=True)
def Mof(N):
    if MODE['Mfac'] is None: return N.m
    if N.big is not None: return MODE['Mfac']*8*N.big
    return MODE['Mfac']*N.par
def shapes(N,r):
    s,M=N.n,Mof(N); L=[('low',(M,(s-r-M)/2))]
    if MODE['shapes3']: L.append(('three',(3*M+r,s-2*M-r)))
    if MODE['high']: L.append(('high',((s+M)/2,s-M-r)))
    if r==0: L.append(('whole',(s,s)))
    return L
def rows(N,r):
    """list of (name, z-set, function z -> labelling)"""
    if (r) in N.R: return N.R[r]
    out=[]
    if isinstance(N,E):
        for nm,iv in shapes(N,r): out.append((nm,norm([iv]),(lambda z,nm=nm:mkend(N,nm,z))))
    elif N.marked:
        S,B=N.kids; w=N.w; sg=S.n+w
        v=B.w if isinstance(B,J) else 8*w
        out.append(('inside',shift(pos(B,r+sg),v/2+w),lambda z:inside(build(B,z-v/2-w,r+sg),S,w,v)))
        if r==0 and isinstance(B,J) and not MODE['extra15']:
            out.append(('upside',refl(pos(B,sg),B.n+S.n+w),lambda z:upside(build(B,B.n+S.n+w-z,sg),S,w)))
        if MODE['extra15'] and r==0: out+=join(N,r,[(B,S,'above'),(S,B,'below')])
    else:
        a,b=N.kids; out=join(N,r,[(a,b,'above'),(a,b,'below'),(b,a,'above'),(b,a,'below')])
    N.R[r]=out; return out
def join(N,r,opts):
    out=[]; w=N.w
    for P,F,wh in opts:
        if wh=='above':
            if r>0 and isinstance(F,J): continue
            X=free(F,r); T=inter(pos(P,r),refl(X,P.n+w)); k=w
            f=lambda z,P=P,F=F:glue(build(P,z-w,r),mkfree(F,P.n+w-(z-w)),w,True)
        else:
            X=free(F,Q(0)); T=inter(pos(P,r),refl(X,F.n)); k=F.n+w
            f=lambda z,P=P,F=F:glue(build(P,z-w-F.n,r),mkfree(F,F.n-(z-w-F.n)),w,False)
        out.append((wh,shift(T,k),f))
    return out
def pos(N,r): return norm([i for _,z,_ in rows(N,r) for i in z])
def free(F,r):
    if isinstance(F,E): return norm([(F.m,F.n-F.m-r)])
    P=pos(F,Q(0)); w=F.w
    if MODE['mid']: return [(max(Q(0),a-w/2),b-w/2) for a,b in P]
    return norm([(a-w+F.m,b-F.m) for a,b in P])
def build(N,z,r=Q(0)):
    c=[f for _,s,f in rows(N,r) if any(a<=z<=b for a,b in s)]
    return random.choice(c)(z)
# labelling: dict(order=[ids], len={id:len}, edges=[dict(bd=id below, p=(id,rim), f=id | q=(id,rim))], root=id, kind)
ctr=itertools.count()
def new(l): i=next(ctr); return i,Q(l)
class Lab: pass
def L0(order,ln,edges,root):
    x=Lab(); x.o=order; x.l=ln; x.e=edges; x.root=root; x.rootx=None; return x
def mkend(N,nm,t):
    s=N.n
    if nm=='whole': i,l=new(s); return L0([i],{i:l},[],i)
    if nm in('low','high'):
        a,la=new(t); c,lc=new(s-t)
        e=dict(bd=a,p=(a,0),f=c) if nm=='low' else dict(bd=a,p=(c,1),f=a)
        return L0([a,c],{a:la,c:lc},[e],a)
    M=Mof(N); a,la=new(M); b,lb=new(s-t); c,lc=new(t-M)
    return L0([c,a,b],{a:la,b:lb,c:lc},[dict(bd=a,p=(a,0),f=b),dict(bd=c,p=(b,0),f=c)],a)
def mkfree(F,x):
    if isinstance(F,E): i,l=new(F.n); L=L0([i],{i:l},[],i); L.rootx=x; return L
    w=F.w; P=pos(F,Q(0))
    if MODE['mid']: t=x+w/2
    else:
        W=inter(P,[(x+F.m,x+w-F.m)]); a,b=random.choice(W); t=random.choice([a,b,(a+b)/2])
    L=build(F,t); L.rootx=x; return L
def insert(L,after,blocks):
    """put blocks (ids) after block `after`; the boundary above `after` becomes the one above the last new block"""
    i=L.o.index(after); had=i<len(L.o)-1
    L.o[i+1:i+1]=blocks
    for e in L.e:
        if e['bd']==after: assert had; e['bd']=blocks[-1]
def glue(P,F,w,above):
    u,_=new(0); R,lw=new(w); A=P.root
    P.l[u]=Q(0); P.l[R]=lw; insert(P,A,[u,R])
    P.e+=[dict(bd=A,p=(A,1),q=(u,0)),dict(bd=u,p=(u,0),q=(R,0))]
    e=dict(p=(u,0),f=F.root,want=F.rootx)
    if above: e['bd']=P.o[-1]; o=P.o+F.o
    else: e['bd']=F.o[-1]; o=F.o+P.o
    ln=dict(P.l); ln.update(F.l); return L0(o,ln,P.e+F.e+[e],R)
def inside(B,S,w,v):
    a,la=new(v/2); c,lc=new(S.n-v/2); u,_=new(0); R,lw=new(w); rb=B.root
    B.l.update({a:la,c:lc,u:Q(0),R:lw}); insert(B,rb,[a,u,R,c])
    B.e+=[dict(bd=rb,p=(u,0),f=rb),dict(bd=a,p=(a,1),q=(u,0)),dict(bd=u,p=(u,0),q=(R,0)),dict(bd=R,p=(a,0),f=c)]
    B.root=R; return B
def upside(B,S,w):
    o=B.o; below={o[i+1]:o[i] for i in range(len(o)-1)}
    up={o[i]:o[i+1] for i in range(len(o)-1)}
    for e in B.e:                                  # mirror: boundary (x|y) -> (y|x)
        e['bd']=up[e['bd']]
        for k in('p','q'):
            if k in e and B.l[e[k][0]]>0: e[k]=(e[k][0],1-e[k][1])
    B.o=o[::-1]; rb=B.root
    s,ls=new(S.n); u,_=new(0); R,lw=new(w); B.l.update({s:ls,u:Q(0),R:lw})
    i=B.o.index(rb); B.o[i:i]=[s,u,R]              # boundary below R_B stays 'above the block below' = below s
    B.e+=[dict(bd=s,p=(s,1),q=(u,0)),dict(bd=u,p=(u,0),q=(R,0)),dict(bd=R,p=(u,0),f=rb)]
    B.root=R; return B
def topnode(P,F2,F3):
    u,_=new(0); A=P.root; P.l[u]=Q(0); insert(P,A,[u])
    P.e.append(dict(bd=A,p=(A,1),q=(u,0)))
    P.e+=[dict(bd=F3.o[-1],p=(u,0),f=F3.root),dict(bd=P.o[-1],p=(u,0),f=F2.root)]
    ln=dict(P.l); ln.update(F2.l); ln.update(F3.l)
    return L0(F3.o+P.o+F2.o,ln,P.e+F2.e+F3.e,None)
def verify(L,mu,z=None,total=None):
    """everything from scratch; returns None or a complaint. Fills L.free (edge -> depth from both rims)"""
    lo={};x=Q(0);idx={}
    for i,b in enumerate(L.o): lo[b]=x; idx[b]=i; x+=L.l[b]
    if total is not None and x!=total: return 'length'
    bds=[e['bd'] for e in L.e]
    if sorted(bds)!=sorted(L.o[:-1]) : return 'boundaries not used once each'
    pt=lambda p:lo[p[0]]+p[1]*L.l[p[0]]
    use={}
    for e in L.e:
        b=lo[e['bd']]+L.l[e['bd']]; i=idx[e['bd']]
        o2=e.get('f') if 'f' in e else e['q'][0]
        a,c=sorted((idx[e['p'][0]],idx[o2]))
        if not a<=i<c: return 'does not cross'
        if 'q' in e:
            if pt(e['p'])+pt(e['q'])!=2*b: return 'pinned pair off'
            if c!=a+1: return '(b) not neighbours'
            if (L.l[e['p'][0]]==0)==(L.l[e['q'][0]]==0): return '(b) not junction-piece'
        else:
            f=2*b-pt(e['p']); d1=f-lo[o2]; d2=lo[o2]+L.l[o2]-f
            if min(d1,d2)<mu: return '(d) free point %s %s < %s'%(float(d1),float(d2),float(mu))
            use.setdefault(o2,[]).append('free')
        for k in('p','q'):
            if k in e and L.l[e[k][0]]>0: use.setdefault(e[k][0],[]).append(e[k][1])
        if L.root is not None:
            r=idx[L.root]
            if a<=r<c and 'q' in e: return '(a)'
    if L.root is not None:
        use.setdefault(L.root,[]).append(1)
        if z is not None and lo[L.root]+L.l[L.root]!=z: return 'root place'
    for b in L.o:
        if L.l[b]==0: continue
        if L.l[b]<mu: return 'short piece'
        u=use.get(b,[])
        if len(u)>2 or not u or u.count('free')>1 or (len(u)==2 and u[0]==u[1]): return '(c) %s'%u
    # the tree: connected, one edge fewer than blocks
    par={b:b for b in L.o}
    def fd(a):
        while par[a]!=a: a=par[a]
        return a
    for e in L.e: par[fd(e['p'][0])]=fd(e.get('f',e.get('q',(None,))[0]))
    if len({fd(b) for b in L.o})!=1: return 'not a tree'
    return None
def real(L,e,wrongcolour=False):
    """round to nodes with adversarial cut errors and colour differences; solve each free end's place from the
    edge-sum condition; return (least place or depth, any pinned pair wrong)"""
    n={};d={};col={};sg=random.choice([1,-1,0])
    K=len(L.o)
    for b in L.o:
        if L.l[b]==0: n[b]=1; col[b]=random.randint(0,1); d[b]=1-2*col[b]
        else:
            n[b]=int(L.l[b])+random.choice([-3,-2,2,3,4]) if L.l[b].denominator!=1 else int(L.l[b])+random.choice([-2,2,4,-4])
            t=2*e*sg if sg else random.randint(-2*e,2*e)
            if (t-n[b])%2: t+= -1 if t>0 else 1
            d[b]=t
    N=0;c0=0;below={};up=0
    for b in L.o:
        below[b]=(N,c0); N+=n[b]; c0+=(n[b]+d[b])//2
    cnt=lambda b,c:(n[b]+d[b])//2 if c==0 else (n[b]-d[b])//2
    low=lambda b,c:below[b][1] if c==0 else below[b][0]-below[b][1]
    least=10**99;bad=0
    for x in L.e:
        M=below[x['bd']][0]+n[x['bd']]
        p,r=x['p']; oth=x['f'] if 'f' in x else x['q'][0]
        cp=col[p] if p in col else (1-col[oth] if oth in col else random.randint(0,1))
        cq=1-cp
        if 'q' in x:
            fp=low(p,cp)+(0 if r==0 or n[p]==1 else cnt(p,cp)-1)
            fq=low(oth,cq)+(0 if x['q'][1]==0 or n[oth]==1 else cnt(oth,cq)-1)
            bad+= fp+fq!=M-1
        else:
            loc=0 if n[p]==1 else (1 if r==0 else cnt(p,cp)-2)
            q=M-1-low(p,cp)-loc-low(oth,cq)
            least=min(least,q,cnt(oth,cq)-1-q)
    return least,bad
