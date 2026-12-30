# Builds the labelling of a six-leg spider by the rule of FEWLEAVES.md and checks it from the definition.
import random, sys, os, subprocess, itertools
sys.setrecursionlimit(10000)
from functools import lru_cache
def check_path(seq):
    n=len(seq); c=[(n+1)//2,n//2]
    return all(sorted(seq[k::2])==list(range(c[k])) for k in range(2 if n>1 else 1)) and sorted(seq[k]+seq[k+1] for k in range(n-1))==list(range(n-1))
_P=None
def brute(n,x):
    global _P
    if _P is None:
        d=os.path.dirname(os.path.abspath(__file__))
        if not os.path.exists(os.path.join(d,'pathsolve')):
            subprocess.run(['g++','-O2','-o',os.path.join(d,'pathsolve'),os.path.join(d,'pathsolve.cpp')],check=True)
        _P=subprocess.Popen([os.path.join(os.path.dirname(os.path.abspath(__file__)),'pathsolve')],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
    _P.stdin.write("%d %d\n"%(n,x)); _P.stdin.flush(); o=_P.stdout.readline().split()
    if o[0]=='none': return None
    seq=tuple(int(v) for v in o); assert seq[0]==x and check_path(seq)
    return seq
@lru_cache(maxsize=None)
def path_places(n,x):
    """alpha-labelling of the path on n nodes (sum form) with node 0 on place x. Short paths by search; long ones are
    two shorter paths stacked, the upper one above the lower, joined by the one edge of sum (nodes below)-1."""
    if n==1: return (0,) if x==0 else None
    if not 0<=x<=(n-1)//2: return None
    if n<=20: return brute(n,x)
    for k in (2,3,4):
        sizes=sorted(splits(n,k),key=lambda t:max(t)-min(t))
        for ns in sizes[:4000]:
            r=stacked(n,x,ns)
            if r: return r
    return None
def splits(n,k):
    if k==1: yield (n,); return
    step=1 if n<=80 else (2 if k==2 else max(1,n//40))
    for a in range(1,n-k+2,step):
        for r in splits(n-a,k-1): yield (a,)+r
def stacked(n,x,ns):
    """the path cut into segments of ns nodes, the segments stacked in some order, one cut edge per boundary."""
    k=len(ns); st=[sum(ns[:i]) for i in range(k)]
    cnt=[[ (m+1)//2 if s%2==c else m//2 for c in (0,1)] for s,m in zip(st,ns)]
    for order in itertools.permutations(range(k)):
        below=[None]*k; t=[0,0]; M=[]
        for i in order:
            below[i]=t[:]; t=[t[0]+cnt[i][0],t[1]+cnt[i][1]]; M.append(sum(t))
        pos={i:q for q,i in enumerate(order)}
        def rec(j,P,used,ends):          # node st[j] has global place P
            col=st[j]%2; loc=P-below[j][col]; m=ns[j]; half=(m-1)//2
            if not 0<=loc<=half or (m%4==1 and m>1 and loc==m//4): return None
            y=half-loc; ec=(st[j]+m-1)%2
            if not 0<=y<cnt[j][ec]: return None
            ends=ends+[loc]
            if j==k-1: return ends
            for b in range(min(pos[j],pos[j+1]),max(pos[j],pos[j+1])):
                if b in used: continue
                r=rec(j+1,M[b]-1-(y+below[j][ec]),used|{b},ends)
                if r: return r
            return None
        r=rec(0,x,frozenset(),[])
        if not r: continue
        seq=[]
        for j in range(k):
            sub=path_places(ns[j],r[j])
            if not sub: seq=None; break
            seq+= [sub[v]+below[j][(st[j]+v)%2] for v in range(ns[j])]
        if seq and check_path(seq): return tuple(seq)
    return None
def rule(a,b,c):
    al,be,bu,ga=a//2,b//2,(b+1)//2,(c+1)//2
    assert a<b and b+6<=c<=2*a-5
    Q=al+be+1-ga; P=ga-1
    if (b-2*Q)%4==1 and b-2*Q==4*(bu-1-al)+1: Q+=1; P-=1
    return 2*P,2*Q
def side(a,b,c):
    """alpha-labelling of S(a,b,c), centre on top: returns sum-form global places {(leg,j):P}, centre (0,0)."""
    p,q=rule(a,b,c)
    cuts=[('c',1,p),('b',1,q),('c',p+1,c-p),('b',q+1,b-q),('a',1,a),('u',0,1)]
    below=[]; t=[0,0]
    for leg,st,n in cuts:
        below.append(t[:]); k0=(n+1)//2 if st%2==0 else n//2; t=[t[0]+k0,t[1]+n-k0]
    M=[sum(below[i+1]) for i in range(5)]
    place={(0,0):below[5][0]}
    def fill(i,node,P):
        leg,st,n=cuts[i]; col=node%2; x=P-below[i][col]
        half=(n-1)//2
        assert 0<=x<=half, ('range',a,b,c,i,x,half)
        nodes=list(range(st,st+n))
        if node!=st: nodes.reverse()
        assert nodes[0]==node
        seq=path_places(n,x); assert seq, ('nopath',n,x)
        for v,s in zip(nodes,seq):
            place[(leg,v)]=below[i][v%2]+s
        return nodes[-1], place[(leg,nodes[-1])]
    Pu=place[(0,0)]
    for near,far,bu_,bf in ((0,2,2,0),(1,3,3,1)):
        end,Pe=fill(near,1,M[bu_]-1-Pu)
        fill(far,end+1,M[bf]-1-Pe)
    fill(4,1,M[4]-1-Pu)
    return place
def graceful(edges,f):
    m=len(edges)
    return len(set(f.values()))==len(f)==m+1 and set(f.values())==set(range(m+1)) and {abs(f[u]-f[v]) for u,v in edges}==set(range(1,m+1))
def spider(a,b,c,d,e,g):
    pl=[side(a,b,c),side(d,e,g)]; legs=[{'a':a,'b':b,'c':c},{'a':d,'b':e,'c':g}]
    F=[]; E=[]; ms=[]
    for s in (0,1):
        n=1+sum(legs[s].values())
        f={(k if k!=(0,0) else 'u'):(P if (k[1]%2==0) else n-1-P) for k,P in pl[s].items()}
        es=[((leg,j-1) if j>1 else 'u',(leg,j)) for leg,L in legs[s].items() for j in range(1,L+1)]
        assert graceful(es,f)
        F.append(f); E.append(es); ms.append(n-1)
    # gluing at the centre (Huang, Kotzig, Rosa 1982, Lemma 2.1)
    lam=F[0]['u']; lam2=F[1]['u']; m1,m2=ms
    g0={k:(lam2-x if x<=lam2 else m2+lam2+1-x) for k,x in F[1].items()}
    assert g0['u']==0
    out={k if k=='u' else (0,)+k:(x if x<=lam else x+m2) for k,x in F[0].items()}
    for k,x in g0.items():
        if k!='u': out[(1,)+k]=x+lam
    edges=[]
    for s in (0,1):
        for u,v in E[s]:
            edges.append((u if u=='u' else (s,)+u,(s,)+v))
    return graceful(edges,out), len(edges)+1
def rand_triple(rng,lo,hi):
    while True:
        a=rng.randint(lo,hi); b=rng.randint(a+1,2*a); c=rng.randint(b,2*a)
        if b+6<=c<=2*a-5: return a,b,c
if __name__=="__main__":
    rng=random.Random(int(sys.argv[1])); ok=0; big=0; fails=[]; exc=0
    import time; t=time.time()
    while ok<int(sys.argv[2]) and time.time()-t<float(sys.argv[3]):
        t1=rand_triple(rng,12,int(sys.argv[4])); t2=rand_triple(rng,12,int(sys.argv[4]))
        try: good,n=spider(*t1,*t2)
        except AssertionError as ex: fails.append((t1,t2,ex.args)); continue
        assert good; ok+=1; big=max(big,n)
    print("labelled and checked",ok,"spiders, largest",big,"nodes; failures",len(fails),fails[:4])
