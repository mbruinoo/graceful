"""Referee A: offset identity and bound on every graceful labelling of every tree with 2..10 nodes. Standard library only; own tree generator."""
import itertools, random
def canon(n, E):
    a=[[] for _ in range(n)]
    for u,v in E: a[u].append(v); a[v].append(u)
    enc=lambda v,p:'('+''.join(sorted(enc(w,v) for w in a[v] if w!=p))+')'
    return min(enc(r,-1) for r in range(n))
def trees(maxn):
    T={2:[[(0,1)]]}
    for n in range(3,maxn+1):
        seen={}
        for E in T[n-1]:
            for v in range(n-1):
                F=E+[(v,n-1)]; seen.setdefault(canon(n,F),F)
        T[n]=list(seen.values())
    return T
def labels(n,E):
    par={w:u for u,w in E}; f=[0]*n; N=n-1
    def go(v,used,lens):
        if v==n: yield f; return
        for x in range(n):
            if x in used: continue
            if v:
                l=abs(x-f[par[v]])
                if l in lens: continue
            f[v]=x
            yield from go(v+1,used|{x},lens|{l} if v else lens)
    yield from go(0,set(),set())
for n,ts in trees(10).items():
    N=n-1; tot=0; bad=0; badb=0; gap=10**9; mx={}
    for E in ts:
        d=[0]*n
        for u,v in E: d[u]+=1; d[v]+=1
        L=d.count(1); path=max(d)<=2
        for f in labels(n,E):
            tot+=1
            S=sum((f[u]+f[v]-N)**2 for u,v in E)
            lhs=sum((2-d[v])*f[v]*(N-f[v]) for v in range(n))
            bad+= 4*lhs!=N*(N-1)+2*S
            b=L*N*N-N*(N-1)          # twice the bound
            badb+= 2*S>b; gap=min(gap,b-2*S)
            if path: mx['S']=max(mx.get('S',0),S); mx['c']=mx.get('c',0)+1
    print(n,'nodes',len(ts),'trees',tot,'labellings; identity fails',bad,'; bound fails',badb,'; min slack',gap/2,'; path: max S',mx.get('S'),'count',mx.get('c'),flush=True)
# controls: random bijective but NOT graceful labellings must break the identity / bound
rng=random.Random(1); T=trees(9)[9]; br=ng=bb=0
for _ in range(20000):
    E=rng.choice(T); f=list(range(9)); rng.shuffle(f)
    if len({abs(f[u]-f[v]) for u,v in E})==8: continue
    d=[0]*9
    for u,v in E: d[u]+=1; d[v]+=1
    S=sum((f[u]+f[v]-8)**2 for u,v in E); ng+=1
    br+=4*sum((2-d[v])*f[v]*(8-f[v]) for v in range(9))!=56+2*S
    bb+=2*S>d.count(1)*64-56
print('control: non-graceful labellings',ng,'; identity broken on',br,'; bound broken on',bb)
