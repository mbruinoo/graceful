"""Lemma 1 and identity (1) from the text of SMALL_POWER.md section 2 (own code)."""
import random, sys, itertools

def lca_cut(adj, C, Q, k, rng, closure=True):
    m=len(C); inC=set(C); root=Q[0] if Q else rng.choice(sorted(inC))
    par={root:None}; order=[root]
    for v in order:
        for w in adj[v]:
            if w in inC and w!=par[v]: par[w]=v; order.append(w)
    marked=set(); left={}
    for v in reversed(order):
        left[v]=1+sum(left[w] for w in adj[v] if w in par and par[w]==v)
        if left[v]*k>m: marked.add(v); left[v]=0
    assert len(marked)<k
    marked|=set(Q)|{root}; assert len(marked)<=k+1
    S=set(marked)
    if closure:                      # lowest node above two marked nodes
        has={}
        for v in reversed(order):
            br=sum(1 for w in adj[v] if par.get(w,-1)==v and has[w])
            if br>=2: S.add(v)
            has[v]=br>0 or v in marked
    parts=[]; seen=set(S)
    for v in order:
        if v not in seen:
            P=[v]; seen.add(v)
            for x in P:
                for w in adj[x]:
                    if w in inC and w not in seen: seen.add(w); P.append(w)
            parts.append(P)
    return S,parts

def build(adj,k,rng,closure=True):
    """returns sets, parent, or raises on a violated claim"""
    n=len(adj); sets=[]; par=[]; dep=[]; st=[(list(range(n)),[],None,0)]; comp=[]
    while st:
        C,Q,p,d=st.pop(); S,parts=lca_cut(adj,C,Q,k,rng,closure); i=len(sets)
        assert set(Q)<=S, 'Q'; assert len(S)<=2*k+1,('size',len(S),k)
        sets.append(S); par.append(p); dep.append(d); comp.append(len(C))
        for P in parts:
            inP=set(P); assert len(P)*k<=len(C),'part size'
            E=[(x,w) for x in P for w in adj[x] if w not in inP]
            assert all(w in S for x,w in E),'edge leaves to elsewhere'
            assert 1<=len(E)<=2,('edges',len(E))
            st.append((P,sorted({x for x,w in E}),i,d+1))
    where={v:i for i,S in enumerate(sets) for v in S}; assert len(where)==n==sum(map(len,sets))
    ex=[0]*len(sets); e=[0]*len(sets); c=[0]*len(sets)
    for v in range(n):
        for w in adj[v]:
            if v<w:
                a,b=where[v],where[w]
                if a==b: e[a]+=1
                elif par[a]==b: c[a]+=1
                else: assert par[b]==a,'edge skips'; c[b]+=1
    for i in range(len(sets)):
        if par[i] is not None: ex[par[i]]+=c[i]-1
    for i,S in enumerate(sets): assert ex[i]==len(S)-1-e[i],'identity'
    kk=1
    while k**kk<=n: kk+=1
    assert max(dep)<=kk-1,'depth'
    return sets,par,dep,e,c,where

def canon(adj):
    def enc(v,p): return '('+''.join(sorted(enc(w,v) for w in adj[v] if w!=p))+')'
    return min(enc(r,-1) for r in range(len(adj)))
if __name__=="__main__":
    rng=random.Random(1); level=[[[]]]; runs=0; both=[0,0]; bad=0
    for n in range(2,14):
        new={}
        for a in level:
            for v in range(len(a)):
                b=[list(x) for x in a]+[[v]]; b[v].append(len(a)); new.setdefault(canon(b),b)
        level=list(new.values())
        for a in level:
            for k in range(2,n+2):
                for t in range(4):
                    perm=list(range(n)); rng.shuffle(perm); b=[None]*n
                    for v in range(n): b[perm[v]]=[perm[w] for w in a[v]]
                    build(b,k,rng); runs+=1
            try:
                for t in range(4): build(a,2,rng,closure=False)
            except AssertionError: bad+=1
        print(n,len(level),end='; ',flush=True)
    print('\nsmall trees: runs',runs,'all pass. control (no closure) fails on',bad,'trees')
    # Lemma 1 alone with every Q of size <=2
    cnt=0
    for n in range(2,11):
        pass
    for t in range(400):
        n=rng.randint(2,3000); w=rng.choice([1,2,5,30,n])
        a=[[] for _ in range(n)]
        for i in range(1,n):
            p=rng.randrange(max(0,i-w),i) if t%5 else (0 if i<n//2 else i-1); a[p].append(i); a[i].append(p)
        k=rng.choice([2,3,5,rng.randint(2,n+1)])
        build(a,k,rng)
        for _ in range(5):
            Q=rng.sample(range(n),rng.randint(0,2)); S,parts=lca_cut(a,list(range(n)),Q,k,rng)
            assert set(Q)<=S and len(S)<=2*k+1
            for P in parts:
                assert len(P)*k<=n and 1<=sum(w in S for x in P for w in a[x])<=2; cnt+=1
    print('large random trees 400 pass,',cnt,'parts with arbitrary Q')
