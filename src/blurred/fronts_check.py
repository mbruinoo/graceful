"""FRONTS.md: independent check of the blocks in fronts_blocks.txt.  For each: shape from its name, start and block from the definition, then the front of K levels for K = 0..5 built edge by edge:
places exactly 0..Z-1 (Z = m 3^K) plus Z+odd below Z+3^K, all numbers different on each side.  Then the density numbers of section 2."""
import re,os,math
here=os.path.dirname(os.path.abspath(__file__))
def edges(sh,k,m):
    E=[];n=[0]
    def new(p):
        v=n[0];n[0]+=1
        if p is not None: E.append((p,v))
        return v
    p=None;d={'comb':1,'two':2,'fork':0}.get(sh) if sh[0]!='d' else int(sh[1:])
    for i in range(k):
        p=new(p)
        for _ in range(d): new(p)
        if sh=='fork': f=new(p);new(f);new(f)
    nb=n[0];Eb=list(E);E.clear();p=new(None);j=0;per=max(d,1)
    while len(E)<m:
        if j: p=new(p)
        for _ in range(per):
            if len(E)<m: new(p)
        j+=1
    return nb,Eb,n[0],list(E)
for line in open(os.path.join(here,'fronts_blocks.txt')):
    if not line.startswith('FOUND'): continue
    _,sh,k,m,rest=line.split(None,4);k=int(k[2:]);m=int(m[2:]);T=[(x[0],int(x[1:])) for x in re.findall(r'[LH]\d+',rest)]
    nb,Eb,n,Es=edges(sh,k,m);assert len(T)==n and len(Eb)==2*m+1 and len(Es)==m
    assert all(T[a][0]!=T[b][0] for a,b in Eb+Es)
    for K in range(6):
        used={'L':set(),'H':set()};pl=[]
        def use(s,x): assert x not in used[s],(sh,k,K,s,x);used[s].add(x)
        for v in range(nb,n): use(*T[v])
        pl+=[T[a][1]+T[b][1] for a,b in Es]
        for l in range(K):
            q=3**l
            for r in range(q):
                for v in range(nb): use(T[v][0],T[v][1]*q+r)
                pl+=[(T[a][1]+T[b][1])*q+2*r for a,b in Eb]
        Q=3**K;assert sorted(pl)==sorted(list(range(m*Q))+[m*Q+j for j in range(1,Q,2)])
    print('%-5s spine %2d: block of %d edges, start of %d edges, largest numbers low %d high %d: front right for K = 0..5 (%d longest lengths at K = 5)'%(sh,k,2*m+1,m,max(x for s,x in T if s=='L'),max(x for s,x in T if s=='H'),m*243))
kap=3-2*math.sqrt(2);y=1+math.sqrt(2);print('kappa = 3-2 sqrt 2 = %.4f, best leaf distance %.4f; fork: cost minus supply %.4f; leaves needed by one piece: more than %.3f'%(kap,y,.5-2*kap,1/kap))
# section 1: the inequality on random graceful labellings of random trees (found by a random search), all Z <= N/2
import random
R=random.Random(3);bad=cnt=0;worst=-9
def labelled(n):
    N=n-1;used={0,N};E=[(0,N)]                                   # longest first, one new number per edge
    for l in range(N-1,0,-1):
        O=[(x,y) for x in used for y in(x-l,x+l) if 0<=y<=N and y not in used]
        if not O: return None
        e=R.choice(O);used.add(e[1]);E.append(e)
    return E
while cnt<3000:
    n=R.randint(6,60);E=labelled(n)
    if not E: continue
    cnt+=1;N=n-1;nb=[[] for _ in range(n)]
    for a,b in E: nb[a].append(b);nb[b].append(a)
    for Z in range(1,N//2+1):
        s=0
        for v in range(n):
            t=min(v,N-v)
            if t<Z and len(nb[v])>1:
                l=sum(len(nb[w])==1 for w in nb[v]);s+=(1-(len(nb[v])-l)/2-kap*l)/(t+1)
        worst=max(worst,s);bad+=s>2-2/(Z+1)+1e-9
print('inequality of section 1:',cnt,'random graceful trees, failures',bad,', largest left side %.3f (bound 2)'%worst)
