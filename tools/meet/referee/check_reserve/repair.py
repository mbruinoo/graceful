"""The reserve, carried out (notes/proofs/reserve.md, our own code). The marks are drawn lazily: whether an entry is offered is a fixed
pseudo-random function of the entry, so M can be 10^13 and more. Random missing and added entries; the repair of section 4 is run to the
end, and the final rows are compared with the entries one by one.    python3 repair.py"""
import itertools, math, random
from array import array
import numpy as np
MASK=(1<<64)-1
def mix(*a):
    h=0x9E3779B97F4A7C15
    for x in a:
        h=(h^(x&MASK))*0xBF58476D1CE4E5B9&MASK; h^=h>>29; h=h*0x94D049BB133111EB&MASK; h^=h>>32
    return h
def even(p): return sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))%2==0
KIND={'A':1,'P':2,'D':3}
class Bag:
    """a multiset of entries, kept as 64-bit codes (so that millions fit in memory)"""
    def __init__(s): s.a=array('Q'); s.bad=0
    def add(s,objs): s.a.extend([mix(KIND[o[0]],*o[1:]) for o in objs])
    def sorted(s): return np.sort(np.frombuffer(s.a,dtype=np.uint64)) if len(s.a) else np.zeros(0,np.uint64)
def same(x,y):
    x,y=x.sorted(),y.sorted(); return len(x)==len(y) and bool((x==y).all()),bool((x[1:]==x[:-1]).any())
class Reserve:
    def __init__(s,kind,M,K,centres,W,V,S,gap,pd=.5,pp=.93,seed=1):
        s.kind,s.M,s.K,s.W,s.V,s.S,s.gap,s.pd,s.pp,s.seed=kind,M,K,W,V,S,gap,pd,pp,seed
        s.cols=[(1,0),(2,0),(2,1)] if kind=='leaf' else [(1,0),(2,0),(3,0),(2,1),(3,2),(1,3)]
        s.h=len(s.cols); s.C=[0]+centres; s.len=[2] if kind=='leaf' else [3,4,5]; s.n=3 if kind=='leaf' else 4
        if kind=='leaf': s.cen=[s.C[1],s.C[2],s.C[2]-s.C[1]]
        else: s.g=s.C[4]-s.C[1]; s.cen=[s.C[1],s.C[2],s.C[3],s.C[2]-s.C[1],s.C[3]-s.C[2],s.C[4]-s.C[3]]
        s.perms=[p for p in itertools.permutations(range(s.n)) if kind=='leaf' or even(p)]; assert len(s.perms)==2*s.h
        s.rng=random.Random(seed); s.final=Bag(); s.nrows=0; s.badrows=0; s.need=Bag(); s.used=set(); s.port_used=set(); s.J=8*M//10
    def disp(s,p): return [p[a]-p[b] for a,b in s.cols]
    def objs(s,p):
        d=[x+c for x,c in zip(s.disp(p),s.cen)]
        return [('A',d[0]),('P',d[1]),('D',abs(d[2]))] if s.kind=='leaf' else [('A',d[0],d[0]+s.g),('P',d[1]),('P',d[2])]+[('D',abs(x)) for x in d[3:]]
    def valid(s,p):
        o=s.objs(p); num=[x for y in o if y[0]!='D' for x in y[1:]]; ln=[y[1] for y in o if y[0]=='D']; lo=1 if s.kind=='leaf' else 0
        return all(lo<=x<=s.M for x in num) and all(1<=x<=s.J for x in ln) and len(set(num))==len(num) and len(set(ln))==len(ln) and (s.kind!='leaf' or not set(num)&set(ln))
    def complete(s,c,t,rnd):
        """a row through displacement t in column c by the rule of section 2.3"""
        a,b=s.cols[c]; q=s.K//100; p=[None]*s.n; p[b]=0; p[a]=t; rest=[i for i in range(s.n) if p[i] is None]
        if s.kind=='leaf' or abs(t)<=7*s.M//100 or c==4: base=t//2
        else: e=min(x for x in (a,b) if x in (0,1)); o=a+b-e; base=p[e]+(p[o]-p[e])//15
        for i in rest: p[i]=base+rnd.randint(-q,q)
        return tuple(x-p[0] for x in p)
    def made(s,p): s.final.add(s.objs(p)); s.nrows+=1; s.badrows+=not s.valid(p)
    def designated(s,c,t):
        """the selected row that has t designated in column c, or None"""
        if mix(s.seed,1,c,t)>=s.pd*2**64: return None
        r=random.Random(mix(s.seed,2,c,t))
        while True:
            p=s.complete(c,t,r)
            if s.valid(p): return p
    def port(s,c,t): return abs(t)<=6*s.K and mix(s.seed,3,c,t)<s.pp*2**64 and (c,t) not in s.port_used
    def okopen(s,c,t): return (c,t) not in s.used and not(c in s.len and s.kind=='path' and t+s.cen[c]==s.g) and s.designated(c,t) is not None
    def open(s,c,t): r=s.designated(c,t); s.used.add((c,t)); s.need.add(s.objs(r)); return r
    def through(s,c,t,ports=False):
        for _ in range(10**6):
            p=s.complete(c,t,s.rng)
            if not s.valid(p): continue
            d=s.disp(p); oth=[i for i in range(s.h) if i!=c]
            if all((s.port if ports else s.okopen)(i,d[i]) for i in oth): s.made(p); return [(i,d[i]) for i in oth]
        raise RuntimeError
    def repair(s,A,P,L):
        s.need.add([('A',)+(a if isinstance(a,tuple) else (a,)) for a in A]+[('P',v) for v in P]+[('D',v) for v in L]); h=s.h; T=[]                                                     # terminals (column, displacement)
        def replace(ent):
            for i,u in ent: r=s.open(i,u); T.extend((j,x) for j,x in enumerate(s.disp(r)) if j!=i)
        for v in P: replace(s.through(1,v-s.cen[1]))
        for v in L: replace(s.through(s.len[0] if s.kind=='leaf' else 4,v-(s.cen[2] if s.kind=='leaf' else s.cen[4])))
        for a in A:
            if s.kind=='leaf': replace(s.through(0,a-s.cen[0])); continue
            while True:                                                  # a pair (a,b) with any gap
                x=40*s.M//100+s.rng.randint(-s.M//100,s.M//100); y=60*s.M//100+s.rng.randint(-s.M//100,s.M//100); val=[x,y,x-a[0],y-x,a[1]-y]
                e=[(i+1,w-s.cen[i+1]) for i,w in enumerate(val)]
                if len(set(map(abs,val[2:])))==3 and all(s.okopen(*z) for z in e): break
            s.final.add([('A',)+a,('P',x),('P',y)]+[('D',abs(w)) for w in val[2:]]); s.nrows+=1; replace(e)
        # columns anew: numbers in turn, lengths in turn and positive
        anc=[x for c,x in T if c==0]; num=[x+s.cen[c] for c,x in T if 0<c and c not in s.len]; ln=[abs(x+s.cen[c]) for c,x in T if c in s.len]
        lab=[c for c in range(1,h) if c not in s.len]; n=len(anc); assert len(num)==n*len(lab) and len(ln)==n*len(s.len)
        col=[[] for _ in range(h)]; col[0]=anc
        for k,v in enumerate(num): c=lab[k%len(lab)]; col[c].append(v-s.cen[c])
        for k,v in enumerate(ln): c=s.len[k%len(s.len)]; col[c].append(v-s.cen[c])
        def err(c):
            a,b=s.cols[c]; f=lambda i:sum(col[i-1]) if i else 0        # column i-1 holds potential i minus potential 0
            return sum(col[c])-f(a)+f(b)
        def add(r,swap=None,flip=None):
            d=s.disp(r)
            for c in range(h):
                x=d[c]
                if c==flip: x=-(x+s.cen[c])-s.cen[c]
                to=c
                if swap and c in swap: to=sum(swap)-c; x=x+s.cen[c]-s.cen[to]
                col[to].append(x)
        odd=[c for c in s.len if err(c)%2]; assert len(odd) in (0,2)
        if odd:
            c=[x for x in s.len if x not in odd][0]
            while True:
                v=s.rng.randint(2*s.M//100,3*s.M//100)
                if (v-s.g)%2 and s.okopen(c,v-s.cen[c]): break
            add(s.open(c,v-s.cen[c]),swap=odd)
        for c in s.len:
            w=err(c); assert w%2==0; w//=2; k=-(-abs(w)*100//s.M) or 1
            for i in range(k):
                v=(i+1)*w//k-i*w//k
                if v==0: continue
                while True:
                    r=s.rng.randint(2*s.M//100,3*s.M//100); e=[(c,r-s.cen[c]),(c,v-r-s.cen[c])]
                    if all(s.okopen(*z) for z in e): break
                for z in e: add(s.open(*z),flip=c)
            assert err(c)==0
        st=[len(x) for x in col]; assert len(set(st))==1; return n,col
    def entries(s,col):
        return [('A',x+s.cen[0]) if s.kind=='leaf' else ('A',x+s.cen[0],x+s.cen[0]+s.g) for x in col[0]]+[(('D',abs(x+s.cen[c])) if c in s.len else ('P',x+s.cen[c])) for c in range(1,s.h) for x in col[c]]
    def finish(s,col):
        h=s.h
        # contraction
        small=[[] for _ in range(h)]; stack=[(c,x) for c in range(h) for x in col[c]]; steps=0; shrink=0
        while stack:
            c,t=stack.pop()
            if abs(t)<=s.K: small[c].append(t); continue
            steps+=1
            for i,u in s.through(c,t):
                r=s.open(i,u)
                for j,x in enumerate(s.disp(r)):
                    if j!=i: stack.append((j,x)); assert abs(x)<=max(s.K,.934*.934*abs(t)+2)
        # last rows with ports, then the rotation
        req=[[] for _ in range(h)]
        for c in range(h):
            for t in small[c]:
                for i,u in s.through(c,t,ports=True): s.port_used.add((i,u)); req[i].append(u)
        m=len(req[0]); assert all(len(x)==m for x in req); s.rotation(req)
        return steps,sum(map(len,small)),m
    def release(s,row):
        """give up the packets of one port per column (row = potentials), put all back but this row"""
        P=100*s.K if s.spread is None else s.spread; d=s.disp(row); Wd=s.disp(s.W); U=[P*w+x for w,x in zip(s.W,row)]
        for c in range(s.h):
            e=P*Wd[c]+d[c]
            for p in s.perms: q=[e*s.V[p[i]]-P*s.W[i] for i in range(s.n)]; s.need.add(s.objs(tuple(x-q[0] for x in q)))
        for z in s.S:
            for p in s.perms:
                if z==1 and p==tuple(range(s.n)): continue
                q=[z*U[p[i]]-P*s.W[i] for i in range(s.n)]; s.made(tuple(x-q[0] for x in q))
    spread=None
    def rotation(s,req):
        K,h,n=s.K,s.h,s.n; pad=[]
        if len(req[0])<3:
            for _ in range(3):
                while True:
                    p=(0,)+tuple(s.rng.randint(-K//3,K//3) for _ in range(n-1)); d=s.disp(p)
                    if all(s.port(c,d[c]) for c in range(h)): break
                pad.append(p)
                for c in range(h): s.port_used.add((c,d[c])); req[c].append(d[c])
        m=len(req[0]); S=[0]*n
        for i in range(1,n): S[i]=sum(req[i-1])
        for c,(a,b) in enumerate(s.cols): assert sum(req[c])==S[a]-S[b]
        X=[]
        for c,(a,b) in enumerate(s.cols):                                # order with partial sums near the line
            tot=S[a]-S[b]; up=sorted(x for x in req[c] if x*m>=tot); dn=sorted(x for x in req[c] if x*m<tot); e=0; o=[]
            while up or dn:
                x=(dn if (e>0 and dn) or not up else up).pop(); o.append(x); e+=x*m-tot; assert abs(e)<=2*K*m
            X.append(o)
        Pre=[[0]+list(itertools.accumulate(o)) for o in X]; Z=[[0]*n for _ in range(m+1)]; F=lambda i:[i*S[k]//m+Z[i][k] for k in range(n)]
        # which auxiliary ports hang on which scalars: generate them, each once all its scalars are chosen
        def ports_for(i,k):                                              # ports that become fixed when Z[i][k] is chosen (order i, then k)
            return [f for f in allp.get((i,k),[])]
        allp={}
        def reg(c,fn,sc): last=max((i%m,k) for i,k in sc if k); allp.setdefault(last,[]).append((c,fn))
        def L(a,b,i): G=F(i); return G[a]-G[b]
        col_of={}
        for c,(a,b) in enumerate(s.cols): col_of[a,b]=(c,1); col_of[b,a]=(c,-1)
        rows=[]                                                          # functions giving the rows of ports to release
        for i in range(m):
            rows.append(lambda i=i:tuple((lambda A,B:[x-y-(A[0]-B[0]) for x,y in zip(A,B)])(F(i+1),F(i))))
            for c,(a,b) in enumerate(s.cols): reg(c,lambda a=a,b=b,i=i:L(a,b,i+1)-L(a,b,i),[(i+1,a),(i+1,b),(i,a),(i,b)])
        put=[]
        for c,(a,b) in enumerate(s.cols):
            rest=[k for k in range(n) if k not in (a,b)]; r=rest[0]; t=rest[1] if n==4 else None
            Ti=lambda i,a=a,b=b,c=c:L(a,b,i)-Pre[c][i]
            for i in range(m):
                def pot(i=i,a=a,b=b,r=r,t=t,Ti=Ti,c=c,new=False):
                    p=[0]*n; x=X[c][i]; p[b]=-x; p[r]=-Ti(i)            # potential a at 0
                    if t is not None: p[t]=Ti(i+1)
                    if new: p[a]=L(a,b,i+1)-L(a,b,i)-x
                    return tuple(z-p[0] for z in p)
                rows.append(pot); put.append(lambda f=pot:f(new=True))
                for cc,(u,v) in enumerate(s.cols):
                    if cc==c: continue
                    sc=[]
                    if r in (u,v): sc+=[(i,a),(i,b)]
                    if t is not None and t in (u,v): sc+=[(i+1,a),(i+1,b)]
                    reg(cc,lambda f=pot,u=u,v=v:f()[u]-f()[v],sc)
        s.maxports=max(map(len,allp.values())); assert s.maxports<=(24 if n==4 else 8); tries=0
        for i in range(m):
            for k in range(1,n):
                fs=allp.get((i,k),[])
                while True:
                    tries+=1; Z[i][k]=s.rng.randint(-K//10,K//10)
                    if i==0: Z[m][k]=Z[0][k]
                    e=[(c,f()) for c,f in fs]
                    if len(set(e))==len(e) and all(s.port(*x) for x in e): break
                s.port_used.update(e)
        for f in rows: s.release(f())
        for f in put: s.made(f())
        for p in pad: s.made(p)
        s.tries=tries/(m*(n-1))
def new(kind,seed):
    if kind=='path': M=3*10**17; return Reserve('path',M,M//(3*10**7),[c*M//1000 for c in (500,501,503,499)],(0,2,13,18),(0,1,3,7),(1,2,3,4,6,7),None,seed=seed)
    # leaf windows: a test layout with centres .40, .65, .25, so that K can be M/11000 and a full contraction fits in memory
    M=11*10**12; R=Reserve('leaf',M,M//11000,[40*M//100,65*M//100],(0,1,5),(0,1,3),(1,2,3),None,seed=seed); R.spread=40*R.K; return R
def report(R,what):
    eq,twice=same(R.need,R.final); print('%s windows, %s; rows %d, not valid %d; entries of the rows = entries to be covered: %s; an entry twice: %s'%(R.kind,what,R.nrows,R.badrows,eq,twice),flush=True)
    assert eq and not twice and not R.badrows
def start(kind,seed,nA=3):
    """arbitrary new anchors, numbers and lengths, up to the point where all columns have equal counts and right sums"""
    R=new(kind,seed); M=R.M; r=R.rng; lf=kind=='leaf'
    A=[r.randint(1,M) if lf else tuple(r.sample(range(45*M//100,55*M//100),2)) for _ in range(nA)]; P=[r.randint(1,M) for _ in range(nA if lf else 2*nA)]
    while True:
        L=[r.randint(1,R.J) for _ in range(nA if lf else 3*nA)]
        if (sum(L)-(sum(A)+sum(P) if lf else sum(map(sum,A))))%2==0: break
    n,col=R.repair(A,P,L); R.final.add(R.entries(col)); far=max(abs(x)/M for c in col for x in c)
    report(R,'beginning, seed %d: %d, then %d entries a column, displacements up to %.3f M, sums right'%(seed,n,len(col[0]),far)); assert lf or far<=.49
def end(kind,seed,far,rows=2):
    """from lists of displacements up to about far*K (equal counts, right sums) to the end"""
    R=new(kind,seed); K=R.K; col=[[] for _ in range(R.h)]
    for _ in range(rows):
        for c,x in enumerate(R.disp((0,)+tuple(R.rng.randint(-far*K//3,far*K//3) for _ in range(R.n-1)))): col[c].append(x)
    for c in col:
        for i in range(rows-1): d=R.rng.randint(-far*K//4,far*K//4); c[i]+=d; c[i+1]-=d
    R.need.add(R.entries(col)); st,sm,m=R.finish(col)
    report(R,'from %d K to the end, seed %d: %d contractions, %d small, rotation s = %d (%.1f tries a scalar, at most %d ports each)'%(far,seed,st,sm,m,R.tries,R.maxports))
if __name__=='__main__':
    for s in (1,2,3): start('path',s); start('leaf',s)
    end('path',1,1); end('path',2,3); end('path',3,3); end('leaf',1,1); end('leaf',2,100); end('leaf',3,2500)
