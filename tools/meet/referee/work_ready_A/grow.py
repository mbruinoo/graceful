"""End to end: random leaf numbers for a random skeleton (v's and p's own leaves too), a stored line whose cone holds them, the doublings carried out one by one
in random order, then every claim checked on the finished tree.  grow.py TESTS MAXNODES SEED"""
from base import *
import sys,random
from multiprocessing import Pool
from functools import lru_cache
def prep():
    out={}
    for s in range(2,6):
        S=skeletons(s); by={c:[] for c in S}
        for f,Q,q,lv,pos,edges,own,named in load(s):
            lf=[x for x in own if own[x] not in (0,q)]; D={}
            for d in [d for k in (1,2) for d in itertools.combinations(lf,k) if clean(pos,edges,set(d))]+named:
                D.setdefault(tuple(sum(own[x]==u for x in d) for u in range(s)),d)
            by[canon(Q,q)].append((Q,q,lv,pos,edges,own,D))
        for c in S: out[c]=(S[c],by[c])
    return out
def path(t,G):
    """multiplicities m with sum m_g g = t, or None (memoised descent)"""
    G=sorted(G,key=lambda g:-sum(g)); dead=set()
    def f(t,i):
        if not any(t): return []
        if i==len(G) or (t,i) in dead: return None
        g=G[i]; m=min(a//b for a,b in zip(t,g) if b)
        for k in range(m,-1,-1):
            r=f(tuple(a-k*b for a,b in zip(t,g)),i+1)
            if r is not None: return [g]*k+r
        dead.add((t,i)); return None
    return f(t,0)
def run(a):
    seed,T,M=a; R=random.Random(seed); W=prep(); K=sorted(W,key=str); big=0;dbl=0;hist=[0]*4
    for _ in range(T):
        c=R.choice(K[:]) if R.random()<.2 else R.choice([k for k in K if len(W[k][0][0])==5]); (P,p),L=W[c]; n=len(P); lo=least(P,p); nodes=R.randint(20,M); extra=nodes-n-sum(lo)
        w=[R.random()**3 for _ in range(n)]; t=lo[:]
        for _ in range(extra): t[R.choices(range(n),w)[0]]+=1
        cand=[(l,m) for l in L for m in isos(P,p,l[0],l[1])]; R.shuffle(cand); hit=None
        for (Q,q,lv,pos,E,own,D),m in cand:
            want=[0]*n
            for u in range(n): want[m[u]]=t[u]
            d=tuple(0 if u in (0,q) else want[u]-lv[u] for u in range(n))
            if min(d)<0: continue
            x=path(d,D)
            if x is not None: hit=x; break
        assert hit is not None,(c,t)
        ops=[D[g] for g in hit]+['p']*(want[q]-lv[q])+['v']*(want[0]-lv[0]); R.shuffle(ops); pos=dict(pos);E=list(E)
        for i,o in enumerate(ops):
            if o=='v': pos['v',i]=len(pos); E.append((0,('v',i)))
            else: pos,E=double(pos,E,{'y'} if o=='p' else set(o),i)
            dbl+=1
        assert is_line(pos,E) and pos[0]==0 and clean(pos,E,{'y'})
        a,b=remove(pos,E,{'y'}); assert is_line(a,b) and a[0]==0 and len(a)==nodes
        deg={}
        for e in b:
            for z in e: deg[z]=deg.get(z,0)+1
        cnt=[0]*n; inner=[]
        for e in b:
            if deg[e[0]]>1 and deg[e[1]]>1: inner.append(e)
            for z,u in (e,e[::-1]):
                if deg[z]==1: cnt[u]+=1
        assert cnt==want and sorted(inner)==sorted((Q[u],u) for u in range(1,n)) and deg[0]>=3 and deg[q]>1
        big=max(big,nodes); hist[min(3,nodes//40)]+=1
    return T,big,dbl,hist
if __name__=='__main__':
    T,M,S=map(int,sys.argv[1:])
    with Pool(4) as po: r=po.map(run,[(S+i,T//4,M) for i in range(4)])
    print('random trees',sum(x[0] for x in r),'0 wrong, largest T\'',max(x[1] for x in r),'nodes, doublings and leaves put in',sum(x[2] for x in r),'by size under 40/80/120/more',[sum(x[3][i] for x in r) for i in range(4)])
