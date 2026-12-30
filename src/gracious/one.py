# the tree(s) with no piece at a given centroid size, each then labelled gracious (hence k-gracious for every k)
import pickle, sys, random
allst, allty, plants, joins = pickle.load(open(sys.argv[1],'rb')); n=int(sys.argv[2]); s=(n+1)//2
def split(f):
    out=[];d=0;a=0
    for p,ch in enumerate(f):
        d+=1 if ch=='(' else -1
        if d==0: out.append(f[a:p+1]); a=p+1
    return out
step={(i,j):m for i,j,m in joins}; T=[dict() for _ in allst]; T[0][0]={''}
for sz in range(1,s+1):
    c={}
    for i,j in plants.items():
        for t in T[i].get(sz-1,()): c.setdefault(j,set()).add('('+t+')')
    for j,codes in c.items():
        for code in sorted(codes):
            for i,d in [(i,{a:set(b) for a,b in T[i].items()}) for i in range(len(T)) if T[i]]:
                st=i
                for m in range(1,n//sz+1):
                    st=step.get((st,j))
                    if st is None: break
                    for e,ts in d.items():
                        if e+m*sz<=n: T[st].setdefault(e+m*sz,set()).update(''.join(sorted(split(t)+[code]*m)) for t in ts)

trees=set().union(*[T[i].get(n,set()) for i in range(len(T))])
for t in trees:
    par=[-1]; st=[0]
    for ch in t:
        if ch=='(': par.append(st[-1]); st.append(len(par)-1)
        else: st.pop()
    nn=len(par); adj=[[] for _ in par]
    for v in range(1,nn): adj[v].append(par[v]); adj[par[v]].append(v)
    col=[0]*nn
    for v in range(1,nn): col[v]=col[par[v]]^1
    # local search on graceful labellings with every up node above its down neighbours
    E=[(v,par[v]) if col[v] else (par[v],v) for v in range(1,nn)]
    def score(l): return (nn-1)-len({l[u]-l[d] for u,d in E if l[u]>l[d]})
    best=None; rng=random.Random(1)
    while best is None:
        l=list(range(nn)); rng.shuffle(l); cur=score(l); tabu=[0]*nn
        for it in range(20000):
            if cur==0: best=l; break
            a=rng.randrange(nn); cand=[]
            for b in range(nn):
                if b!=a:
                    l[a],l[b]=l[b],l[a]; cand.append((score(l),rng.random(),b)); l[a],l[b]=l[b],l[a]
            v,_,b=min(cand)
            if v<=cur or rng.random()<0.02: l[a],l[b]=l[b],l[a]; cur=v
    lengths=sorted(best[u]-best[d] for u,d in E)
    assert sorted(best)==list(range(nn)) and lengths==list(range(1,nn))
    print(n,"edges, tree",t); print("parents",par[1:]); print("gracious labelling",best)
