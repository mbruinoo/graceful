"""Referee A: own constructor, verifier and inequality derivation. Reads cert files as data only."""
import glob, os, math
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'../../../..'))
TWELVE=[(1,2,2),(2,2,2),(2,2,3),(2,2,4),(2,2,6),(2,3,3),(2,4,4),(3,3,3),(3,4,4),(4,4,4),(4,4,5),(4,4,6)]

# ---- certificates (data) ----
def read_certs():
    out=[];points=[]
    for f in sorted(glob.glob(ROOT+'/src/largetrees/cert/*.txt')+glob.glob(ROOT+'/src/largetrees/cert/short/*.txt')):
        for line in open(f):
            line=line.strip()
            if not line: continue
            if line.startswith('point'):
                points.append(tuple(map(int,line.split('|')[1].split())));continue
            head,tri,cuts=line.split('|')
            w=head.split()
            ks=tuple(map(int,w[1:4])); k=sum(ks)
            order=[divmod(int(s),10) for s in w[5:5+k]]
            bd=tuple(map(int,w[6+k:6+2*k]))
            out.append((ks,order,bd,tuple(map(int,tri.split())),tuple(map(int,cuts.split())),f))
    return out,points

# ---- linear forms: [const, c1, c2, ...] ----
NV=6
def K(c): return (c,)+(0,)*NV
def var(i,coef=1,c=0): l=[0]*(NV+1); l[0]=c; l[i+1]=coef; return tuple(l)
def add(*a): return tuple(map(sum,zip(*a)))
def neg(a): return tuple(-x for x in a)
def sub(a,b): return add(a,neg(b))
def par(a):
    assert all(x%2==0 for x in a[1:]); return a[0]%2
def half(a):  # floor(a/2) when parity is constant
    p=par(a); return tuple([(a[0]-p)//2]+[x//2 for x in a[1:]])
def up(a): return half(add(a,K(1)))

def solve(ks,order,bd,pieces):
    """pieces[(leg,i)] = length (linear form), piece 0 next to the centre.  Stack in 'order' bottom to top,
    centre on top.  bd[b] = which cut edge serves boundary b (cut edges numbered leg by leg, inner first).
    Returns x[(leg,i)] = place of the inner end of each block, offsets."""
    start={}
    for j in range(3):
        d=1
        for i in range(ks[j]):
            start[(j,i)]=par(d) if isinstance(d,tuple) else d%2
            d=add(pieces[(j,i)], d if isinstance(d,tuple) else K(d))
    off={}; low=[K(0),K(0)]; M=[]; tot=K(0)
    for blk in order:
        m=pieces[blk]; off[blk]=tuple(low)
        s=start[blk]
        low[s]=add(low[s],up(m)); low[1-s]=add(low[1-s],half(m))
        tot=add(tot,m); M.append(tot)
    off['u']=tuple(low)
    cuts=[(j,i) for j in range(3) for i in range(ks[j])]
    bof={cuts[c]:b for b,c in enumerate(bd)}
    x={}
    for j in range(3):
        for i in range(ks[j]):
            blk=(j,i); s=start[blk]
            if i==0: up_place=off['u'][0]; ucol=0
            else:
                pr=(j,i-1); pm=pieces[pr]
                ucol=(start[pr]+par(pm)-1)%2   # colour of far end of previous block
                up_place=add(off[pr][ucol], sub(half(sub(pm,K(1))),x[pr]))
            assert ucol!=s
            x[blk]=sub(sub(sub(M[bof[blk]],K(1)),up_place),off[blk][s])
    return x,off,start

# ---- path alpha-labelling in places with first node on place s (own code for reader B sec.3) ----
def path(m,s):
    assert 0<=s<=(m-1)//2 and not (s>=1 and m==4*s+1),(m,s)
    out=None
    stack=[]
    def zig(n): return [i//2 for i in range(n)]
    def rec(n,s):
        if s==0: return zig(n)
        if n==2*s+1: return zig(n)[::-1]
        if n==2*s+2: return zig(n)[::-1] if zig(n)[::-1][0]==s else fail()
        if n<=4*s:
            s2=(n-1)//2-s
            q=rec(n,s2)
            cnt=[(n+1)//2,n//2]
            return [cnt[i%2]-1-v for i,v in enumerate(q)]
        if n==4*s+2: return join(rec(2*s+1,s),rec(2*s+1,s))
        m1=2*s+1
        if n-m1==4*s+1: m1=2*s+2
        return join(rec(m1,s),rec(n-m1,s))
    def join(p,q):
        a=len(p); c=[(a+1)//2,a//2]
        return p+[v+c[(a+i)%2] for i,v in enumerate(q)]
    def fail(): raise AssertionError('zig')
    return rec(m,s)

def check_places(edges,pl,colour,n,centre=0):
    for c in (0,1):
        vs=sorted(pl[v] for v in range(n) if colour[v]==c)
        if vs!=list(range(len(vs))): return False
    return sorted(pl[u]+pl[v] for u,v in edges)==list(range(n-1))

def spider(legs):
    edges=[];colour=[0];legn=[]
    for L in legs:
        prev=0;ns=[]
        for d in range(1,L+1):
            v=len(colour);colour.append(d%2);edges.append((prev,v));ns.append(v);prev=v
        legn.append(ns)
    return edges,colour,legn

def labels_from_places(pl,colour):
    n=len(pl);lowsize=colour.count(0)
    return [pl[v] if colour[v]==0 else n-1-pl[v] for v in range(n)]

def graceful(edges,f):
    n=len(f)
    return sorted(f)==list(range(n)) and sorted(abs(f[u]-f[v]) for u,v in edges)==list(range(1,n))
def is_alpha(edges,f):
    lo=max(min(f[u],f[v]) for u,v in edges); hi=min(max(f[u],f[v]) for u,v in edges)
    return lo<hi

def build(legs,ks,order,bd,lengths):
    """lengths[(leg,i)] ints.  Returns graceful alpha labelling with centre 0, verified, or None."""
    pieces={k:K(v) for k,v in lengths.items()}
    for j in range(3):
        if sum(lengths[(j,i)] for i in range(ks[j]))!=legs[j] or any(lengths[(j,i)]<1 for i in range(ks[j])): return None
    x,off,start=solve(ks,order,bd,pieces)
    for blk,m in lengths.items():
        s=x[blk][0]
        if not(0<=s<=(m-1)//2) or (s>=1 and m==4*s+1): return None
    edges,colour,legn=spider(legs); n=len(colour)
    pl=[None]*n; pl[0]=off['u'][0][0]
    for j in range(3):
        d=0
        for i in range(ks[j]):
            blk=(j,i); m=lengths[blk]
            q=path(m,x[blk][0])
            for t in range(m):
                v=legn[j][d+t]; assert colour[v]==(start[blk]+t)%2
                pl[v]=q[t]+off[blk][colour[v]][0]
            d+=m
    if not check_places(edges,pl,colour,n): return None
    f=labels_from_places(pl,colour)
    # centre is on the top place of colour 0: turn inside out so that it is on place 0
    cnt=[colour.count(0),colour.count(1)]
    f=labels_from_places([cnt[colour[v]]-1-pl[v] for v in range(n)],colour)
    assert graceful(edges,f) and is_alpha(edges,f) and f[0]==0,(legs,ks,order,bd,lengths,f)
    return f
