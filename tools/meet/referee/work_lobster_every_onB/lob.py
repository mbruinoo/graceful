# Trees, the count mod 2, an alpha-labeller (SAT for short pieces, joins for long ones). Written from the text.
import random,os
from functools import lru_cache
from pysat.solvers import Solver

NN=(1,2,3,4)
class Tree:
    """word of letters; node list per letter; colour of spine node i is i%2"""
    def __init__(s,w):
        s.w=list(w); s.col=[]; s.edges=[]; s.let=[]; s.sp=[]
        def new(c):
            s.col.append(c); return len(s.col)-1
        for i,a in enumerate(w):
            c=i&1; first=len(s.col); x=new(c); s.sp.append(x)
            if i: s.edges.append((s.sp[i-1],x))
            if a>=1:
                y=new(1-c); s.edges.append((x,y))
            if a>=2:
                z=new(c); s.edges.append((y,z))
            if a==3:
                z=new(c); s.edges.append((y,z))
            s.let.append(list(range(first,len(s.col))))
    def nodes(s,i,j): return [u for k in range(i,j) for u in s.let[k]]

def nn(w): return sum(NN[a] for a in w)
def classD(w): return all(w[i] or w[i+1] or w[i+2] for i in range(len(w)-2))

def excluded(w,p,ptop,q,qtop):
    L=len(w); sz=[0,0]; two=[0,0]; odd=[0,0]
    for i,a in enumerate(w):
        c=i&1; d=1-c; end=i in (0,L-1)
        if a==0:
            sz[c]+=1
            if end: odd[c]+=1
            else: two[c]+=1
            continue
        sz[c]+=1
        if end: two[c]+=1
        else: odd[c]+=1
        sz[d]+=1
        if a==1: odd[d]+=1
        elif a==2: two[d]+=1; sz[c]+=1; odd[c]+=1
        else: odd[d]+=1; sz[c]+=2; odd[c]+=2
    isTwo=lambda i: (w[i]!=0) if i in (0,L-1) else (w[i]==0)
    known={}
    for i,v,top,st in ((0,p,ptop,1),(L-1,q,qtop,-1)):
        c=i&1; pl=sz[c]-1-v if top else v
        known.setdefault(i,pl)
        if w[i]==0 and pl in (0,sz[c]-1) and L>2:
            hi=pl!=0; j=i+st
            known.setdefault(j,sz[j&1]-1 if hi else 0)
            if isTwo(j): m=j+st; known.setdefault(m,sz[m&1]-2 if hi else 1)
    total=0
    for s in (0,1):
        t=[pl for i,pl in known.items() if i&1==s and isTwo(i)]
        o=[pl for i,pl in known.items() if i&1==s and not isTwo(i)]
        if len(t)==two[s]: total+=sum(t)
        elif len(o)==odd[s]: total+=sz[s]*(sz[s]-1)//2-sum(o)
        else: return False
    return (total-(sz[0]-1)*(sz[1]-1))%2!=0

def sat_label(col,edges,fixed,sizes,nsums,extra=(),budget=200000):
    """places 0..sizes[c]-1 bijective per colour; edge sums distinct in 0..nsums-1"""
    nodes=list(range(len(col))); top=[0]
    def nv():
        top[0]+=1; return top[0]
    x=[[nv() for _ in range(sizes[col[u]])] for u in nodes]
    cl=[]
    def amo(lits):
        if len(lits)<6:
            for a in range(len(lits)):
                for b in range(a): cl.append([-lits[a],-lits[b]])
            return
        r=[nv() for _ in lits]
        for i,l in enumerate(lits):
            cl.append([-l,r[i]])
            if i: cl.append([-r[i-1],r[i]]); cl.append([-l,-r[i-1]])
    for u in nodes: cl.append(x[u][:]); amo(x[u])
    for c in (0,1):
        us=[u for u in nodes if col[u]==c]
        assert len(us)==sizes[c]
        for p in range(sizes[c]): cl.append([x[u][p] for u in us]); amo([x[u][p] for u in us])
    y=[[nv() for _ in range(nsums)] for _ in edges]
    for k,(a,b) in enumerate(edges):
        cl.append(y[k][:])
        for i in range(sizes[col[a]]):
            for j in range(sizes[col[b]]):
                if i+j<nsums: cl.append([-x[a][i],-x[b][j],y[k][i+j]])
                else: cl.append([-x[a][i],-x[b][j]])
    for s in range(nsums): amo([y[k][s] for k in range(len(edges))])
    for u,p in fixed:
        if not 0<=p<sizes[col[u]]: return None
        cl.append([x[u][p]])
    for f in extra: cl.extend(f(x))
    with Solver(name='cd153',bootstrap_with=cl) as S:
        S.conf_budget(budget)
        if S.solve_limited() is not True: return None
        M=set(l for l in S.get_model() if l>0)
        return [next(p for p,v in enumerate(x[u]) if v in M) for u in nodes]

import ctypes
_L=ctypes.CDLL(os.environ['LSLIB'])   # built from ls.cpp by run.sh
_L.label.restype=ctypes.c_int
def ls_label(col,edges,fixed,sizes,nsums,small=(),budget=200000,seed=1):
    """places bijective per colour, edge sums distinct and = 0..ne-1 (nsums = number of edges). small: nodes that must be at depth <=5"""
    n=len(col); assert nsums==len(edges)
    allow=[(1<<sizes[c])-1 for c in col]
    for u in small: allow[u]&=~((1<<max(0,sizes[col[u]]-6))-1)
    for u,p in fixed:
        if not 0<=p<sizes[col[u]]: return None
        allow[u]&=1<<p
        for v in range(n):
            if v!=u and col[v]==col[u]: allow[v]&=~(1<<p)
    if not all(allow): return None
    I=ctypes.c_int*n; E=ctypes.c_int*len(edges); out=I()
    r=_L.label(n,I(*col),len(edges),E(*[a for a,b in edges]),E(*[b for a,b in edges]),(ctypes.c_uint64*n)(*allow),out,ctypes.c_long(budget),seed)
    return list(out) if r else None

def sides(T,ns):
    a=sum(1 for u in ns if T.col[u]==0); return [a,len(ns)-a]

class Labeller:
    """alpha-labelling of the stretch of spine letters i..j-1 with its two end spine nodes on asked places.
    Returns {node: place within the stretch} or None."""
    SMALL=56
    def __init__(s): s.cache={}; s.rng=random.Random(5); s.calls=0
    def solve(s,T,i,j,a,b,depth=0):
        """a,b = (value, fromTop) for spine i and spine j-1"""
        w=T.w[i:j]; par=i&1
        ns=T.nodes(i,j); sz=sides(T,ns)
        def abspl(end,v,top): c=T.col[T.sp[end]]; return sz[c]-1-v if top else v
        pa=abspl(i,*a); pb=abspl(j-1,*b)
        if not(0<=pa<sz[T.col[T.sp[i]]] and 0<=pb<sz[T.col[T.sp[j-1]]]): return None
        if i&1==(j-1)&1 and pa==pb and j-i>1: return None
        key=(tuple(w),par,pa,pb)
        if key in s.cache:
            r=s.cache[key]
            return None if r is None else dict(zip(ns,r))
        r=s._solve(T,i,j,pa,pb,ns,sz,depth)
        s.cache[key]=None if r is None else [r[u] for u in ns]
        return r
    def _solve(s,T,i,j,pa,pb,ns,sz,depth):
        n=len(ns); w=T.w[i:j]
        ci=T.col[T.sp[i]]; cj=T.col[T.sp[j-1]]
        if pa+pb > (sz[ci]-1-pa)+(sz[cj]-1-pb):     # work turned inside out
            r=s.solve(T,i,j,(sz[ci]-1-pa,False),(sz[cj]-1-pb,False),depth)
            return None if r is None else {u:sz[T.col[u]]-1-p for u,p in r.items()}
        if j-i>=7 and excluded(w,pa if i&1==0 else pa,False,pb,False) and False: pass
        if n<=s.SMALL:
            s.calls+=1
            idx={u:k for k,u in enumerate(ns)}
            col=[T.col[u] for u in ns]
            E=[(idx[x],idx[y]) for x,y in T.edges if x in idx and y in idx]
            r=ls_label(col,E,[(idx[T.sp[i]],pa),(idx[T.sp[j-1]],pb)],sz,n-1,budget=60000,seed=s.rng.randrange(1,10**9))
            return None if r is None else dict(zip(ns,r))
        # join: a short piece at one end, the rest above or below it
        for tries in range(8):
            front=[True,False]
            for fr in front:
                r=s.join(T,i,j,pa,pb,sz,fr,depth)
                if r is not None: return r
            r=s.block(T,i,j,pa,pb,sz,depth)
            if r is not None: return r
        return None
    def join(s,T,i,j,pa,pb,sz,fr,depth):
        """Kotzig: short end piece x (holding one end) below the rest, or above it (same by depth)."""
        end_x=i if fr else j-1; end_y=j-1 if fr else i
        px=pa if fr else pb; py=pb if fr else pa
        L=s.rng.choice([s.rng.randint(2,8),s.rng.randint(9,16)])
        if fr: xi,xj,yi,yj=i,i+L,i+L,j; jx,jy=i+L-1,i+L
        else:  xi,xj,yi,yj=j-L,j,i,j-L; jx,jy=j-L,j-L-1
        if yj-yi<7 or xj-xi<1: return None
        xs=T.nodes(xi,xj); ys=T.nodes(yi,yj); szx=sides(T,xs); szy=sides(T,ys)
        for low in (True,False):   # low: x below y
            cy_end=T.col[T.sp[end_y]]; cx_end=T.col[T.sp[end_x]]
            if low:
                qy=py-szx[cy_end]; qx=px
                if not(0<=qy<szy[cy_end] and qx<szx[cx_end]): continue
            else:
                qx=px-szy[cx_end]; qy=py
                if not(0<=qx<szx[cx_end] and qy<szy[cy_end]): continue
            ds=[1,2,3,4]; s.rng.shuffle(ds)
            for d in ds:
                # depth(lower end of the joint edge) = place(upper end)
                ex=(d,low); ey=(d,not low)
                if fr: Y=(yi,yj,ey,(qy,False)); X=(xi,xj,(qx,False),ex)
                else:  Y=(yi,yj,(qy,False),ey); X=(xi,xj,ex,(qx,False))
                yw=T.w[yi:yj]
                if excluded(yw,Y[2][0],Y[2][1],Y[3][0],Y[3][1]): continue
                rx=s.solve(T,*X,depth=depth+1)
                if rx is None: continue
                ry=s.solve(T,*Y,depth=depth+1)
                if ry is None: continue
                return stack(T,[(rx,xs),(ry,ys)] if low else [(ry,ys),(rx,xs)])
        return None
    def block(s,T,i,j,pa,pb,sz,depth):
        need=max(pa,pb)
        for Lx,Ly in [(s.rng.randint(2,8),s.rng.randint(2,8)) if need<6 else ((s.rng.randint(need//2,need+6),s.rng.randint(2,6)) if pa>=pb else (s.rng.randint(2,6),s.rng.randint(need//2,need+6))) for _ in range(8)]:
            mi,mj=i+Lx,j-Ly
            if mj-mi<7: continue
            bs=T.nodes(i,mi)+T.nodes(mj,j); k=len(bs)
            sb=sides(T,bs); ms=T.nodes(mi,mj)
            if max(sb)>64: continue
            idx={u:t for t,u in enumerate(bs)}
            col=[T.col[u] for u in bs]
            E=[(idx[x],idx[y]) for x,y in T.edges if x in idx and y in idx]
            ca=T.col[T.sp[i]]; cb=T.col[T.sp[j-1]]
            if pa>=sb[ca] or pb>=sb[cb]: continue
            u1=idx[T.sp[mi-1]]; u2=idx[T.sp[mj]]
            r=ls_label(col,E,[(idx[T.sp[i]],pa),(idx[T.sp[j-1]],pb)],sb,k-2,small=(u1,u2),budget=20000,seed=s.rng.randrange(1,10**9))
            if r is None: continue
            a=sb[col[u1]]-1-r[u1]; b=sb[col[u2]]-1-r[u2]
            for P,Q in ((a-1,b),(a,b-1)):
                if P<0 or Q<0: continue
                if excluded(T.w[mi:mj],P,False,Q,False): continue
                rm=s.solve(T,mi,mj,(P,False),(Q,False),depth=depth+1)
                if rm is not None:
                    return stack(T,[(dict(zip(bs,r)),bs),(rm,ms)])
        return None

def stack(T,pieces):
    out={}; base=[0,0]
    for lab,ns in pieces:
        for u in ns: out[u]=lab[u]+base[T.col[u]]
        for u in ns: pass
        sz=sides(T,ns); base=[base[0]+sz[0],base[1]+sz[1]]
    return out

def verify(T,lab):
    n=len(T.col)
    if len(lab)!=n: return False
    for c in (0,1):
        v=sorted(lab[u] for u in range(n) if T.col[u]==c)
        if v!=list(range(len(v))): return False
    return sorted(lab[a]+lab[b] for a,b in T.edges)==list(range(n-1))
