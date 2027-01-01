"""Section 3: two parents with many leaves.  The construction of Lemma 2 on random small trees;
the seed of the reduced tree is found by search (E = its largest label), not by Lemma 1."""
import random
from collections import Counter

def small_seed(adj,root):
    order=[root]; par={root:None}
    for v in order:
        for w in adj[v]:
            if w not in par: par[w]=v; order.append(w)
    n=len(order)
    for M in range(n-1,6*n+6):
        lab={root:0}
        def rec(i,L,D):
            if i==n: return L==D
            if len(L^D)>2*(n-i): return False
            for x in range(1,M+1):
                d=abs(x-lab[par[order[i]]])
                if x in L or d in D: continue
                lab[order[i]]=x
                if rec(i+1,L|{x},D|{d}): return True
                del lab[order[i]]
            return False
        if rec(1,frozenset(),frozenset()): return lab
    raise RuntimeError

def run(rng):
    q=rng.randrange(2,7)
    adj={i:set() for i in range(q)}
    for i in range(1,q):
        p=rng.randrange(i); adj[i].add(p); adj[p].add(i)
    u,v=rng.sample(range(q),2)
    pile={w:rng.choice([0,0,1,2,3,4,7]) for w in range(q)}
    for w in range(q):
        if w not in(u,v) and len(adj[w])==1 and pile[w]==0: pile[w]=rng.randrange(1,6)
    nid=q; reps=Counter()
    for w in range(q):
        if w in(u,v) or pile[w]==0: continue
        r=1 if pile[w]%2 else 2
        for _ in range(r): adj[nid]={w}; adj[w].add(nid); nid+=1
        reps[w]=r
    def path(a,b):
        st=[(a,[a])]
        while st:
            x,P=st.pop()
            if x==b: return P
            st+=[(y,P+[y]) for y in adj[x] if y not in P]
    def contract(removed,ez=None):
        """drop the nodes/edges in removed, identify u,v (and e,z)"""
        nm={x:x for x in adj}; nm[v]=u
        if ez: nm[ez[0]]=ez[1]
        A={}
        for x in adj:
            if x in removed: continue
            A.setdefault(nm[x],set())
            for y in adj[x]:
                if y in removed or frozenset((x,y)) in removed: continue
                if nm[x]!=nm[y]: A[nm[x]].add(nm[y]); A.setdefault(nm[y],set()).add(nm[x])
        return A
    P_=path(u,v); e=z=w=None
    if len(P_)==2: case='adjacent'; A=contract({frozenset((u,v))})
    else:
        e=P_[1]; zs=[x for x in adj[e] if x not in(u,v)]
        if zs: case='e has z'; z=rng.choice(zs); A=contract({frozenset((u,e))},(e,z))
        else:
            w=e
            opts=[(a,x,y) for a in(u,v) for x in adj[a] if x!=w for y in adj[x] if y!=a]
            if not opts: case='u,w,v only'
            else:
                a,e,z=rng.choice(opts)
                if a==v: u,v=v,u
                case='w deleted'; A=contract({w},(e,z))
    if case=='u,w,v only': E=1
    else: sd=small_seed(A,u); E=max(1,max(sd.values()))
    pile[u]=10*E+rng.randrange(1,40); pile[v]=10*E+rng.randrange(1,40)
    N=q-1+sum(pile.values()); leaves=[]
    if case=='u,w,v only':
        j=pile[v]; lab={u:0,v:1,w:j+2}; leaves=[(v,x) for x in range(2,j+2)]+[(u,x) for x in range(j+3,N+1)]
    else:
        P=(N-E)//2*2; lab=dict(sd); lab[v]=P
        if z is not None: t=sd[z]; lab[e]=P+t
        if case=='w deleted': lab[w]=P-t
        left=Counter(pile)
        for x in reps: left[x]-=reps[x]
        L=set(lab.values()); assert len(L)==len(lab)==len(adj)
        Dl=[abs(lab[a]-lab[b]) for a in adj for b in adj[a] if a<b]; D=set(Dl); assert len(D)==len(Dl)
        S=set(sd.values())-{0}
        def put(p,x):
            l=abs(x-lab[p]); assert 0<=x<=N and x not in L and l not in D and l>0,(case,p,x,l)
            L.add(x); D.add(l); leaves.append((p,x)); left[p]-=1; assert left[p]>=0
        for i in sorted(S-D): put(v,P-i if P-i in D else P+i)
        assert L-{0}==D
        for x in list(range(1,E+1))+list(range(P-E,N+1)):
            if x not in L: put(u,x)
        lo=E+1
        def pairs(ps,fill):
            nonlocal lo
            k=len(ps)
            for i,(p,sh) in enumerate(ps):
                X=lo+i+sh; Y=P-(lo+i)
                for x in (X,Y): assert x not in L; L.add(x); leaves.append((p,x)); left[p]-=1
                D.update((abs(X-lab[p]),abs(Y-lab[p])))
            Wi=list(range(lo,lo+k+E)); Wi+=[P-x for x in Wi]; assert lo+k+E<P/2
            for x in Wi:
                if x not in L: put(fill,x)
            lo+=k+E; assert len(L)==len(D)+1
        if e is not None and left[e]:
            assert left[e]%2==0; pairs([(e,t)]*(left[e]//2),u)
        rest=sorted((lab[x],x) for x in range(q) if x not in(u,v) for _ in range(left[x]//2))
        assert all(1<=l<=E for l,_ in rest)
        pairs([(x,l) for l,x in rest],v)
        assert left[u]+left[v]==P-2*lo+1
        put(u if left[u]%2 else v,P//2)
        for x in range(lo,P//2):
            p=u if left[u] else v; put(p,x); put(p,P-x)
    cnt=Counter(p for p,_ in leaves)
    for a in adj:
        if a>=q: cnt[next(iter(adj[a]))]+=1
    assert all(cnt[x]==pile[x] for x in range(q)),(case,cnt,pile)
    alll=list(lab.values())+[x for _,x in leaves]
    ed=[abs(lab[a]-lab[b]) for a in adj for b in adj[a] if a<b]+[abs(lab[p]-x) for p,x in leaves]
    assert sorted(alll)==list(range(N+1)) and sorted(ed)==list(range(1,N+1)),case
    return case
if __name__=='__main__':
    rng=random.Random(5); print("two piles: graceful in every case:",dict(Counter(run(rng) for _ in range(1500))))
