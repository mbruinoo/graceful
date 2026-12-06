# Referee FF, part 1b: my own Theorem 22.8 core, Theorem B builder, and tree checker.
import gzip, json, itertools, random, collections, sys
GZ='/home/user/graceful/src/attack2/explore/unequal4b/gadgets_16.jsonl.gz'
GAD={}
for l in gzip.open(GZ,'rt'):
    r=json.loads(l); GAD[(r['kind'],tuple(r['O']))]=r['rho']

# ---------- Theorem 22.8 core, typed from README ----------
def even_leaf_partner(J):
    k=(J-1)//2; f=collections.defaultdict(list)
    if J%4==1:
        s=k//2
        for j in range(1,s+1): f[k+j].append(k+1-j)                 # A
        f[k+s+1].append(4*k+2-s)                                      # B
        for j in range(1,s+1): f[k+s+1+j].append(s+1-j)              # C
        f[2*k+2].append(3*k+2)                                        # D
        for j in range(1,s+1): f[2*k+2+j].append(4*k+3-j)            # E
        for j in range(1,s):   f[2*k+s+2+j].append(3*k+2+s-j)        # F
    else:
        s=(k-1)//2
        for h in range(k+1,k+s+2): f[h].append(2*k+1-h)              # A
        f[k+s+2].append(3*k+s+3)                                      # B
        for h in range(k+s+3,2*k+1): f[h].append(2*k+2-h)            # C
        f[2*k+1]+= [1,3*k+2]                                          # D
        for h in range(2*k+3,2*k+s+3): f[h].append(6*k+5-h)          # E
        for h in range(2*k+s+3,3*k+2): f[h].append(6*k+4-h)          # G
    return f
def odd_t(J,j):
    k=(J-1)//2
    if J%4==1: return [2*j] if j<=k else [2*j-J]
    if j<k: return [2*j+1]
    if j==k: return []
    if j==k+1: return [0,2]
    return [2*(j-k)]
def core(J):
    f=even_leaf_partner(J); out=[]
    for j in range(J):
        u1=J-1-j; b2=2*j+1; u3=2*J-1-j; b4=J+1+2*j; delta=3*J-j
        h=b4//2; assert b4%2==0 and h==(J+1)//2+j  # h=k+1+j
        leaves=[2*J+1+2*t for t in odd_t(J,j)]+[2*x for x in f[h]]
        out.append(((u1,b2,u3,b4),leaves,delta))
    return out
def check_core_hyp(J):
    """(T)(B)(S)(K)(P)(O) for the A=4,q=2 core, own implementation."""
    C=core(J); T=2*J; B=4*J; s=2*J; K=4*J
    tops=sorted([c[0][0] for c in C]+[c[0][2] for c in C]); assert tops==list(range(T))
    bots=sorted([c[0][1] for c in C]+[c[0][3] for c in C]+[x for c in C for x in c[1]]); assert bots==list(range(1,B+1)),(J)
    S=sorted(abs(c[0][3]-x) for c in C for x in c[1]); assert S==list(range(1,s+1))
    co=sorted([p[0] for p,_,_ in C]+[p[0]+p[1] for p,_,_ in C]+[p[1]+p[2] for p,_,_ in C]+[p[2]+p[3] for p,_,_ in C])
    assert co==list(range(K))
    d=sorted(c[2] for c in C); assert d==list(range(s+1,s+J+1))
    hh=sorted(c[0][3]+c[2] for c in C); assert hh==list(range(B+1,B+J+1))  # hub at bottom: [B+1,B+J]
    for p,_,_ in C: assert p[2]>p[0] and p[3]>p[1]
    assert all(len(c[1])==2 for c in C)
    return True

def place(J,sizes_by_stem,rho):
    """Lemma 22.17 placement. sizes_by_stem[j]=M_j. rho perm of [1,D], leaf x -> stem with half shift (rho(x)-x)/2."""
    k=(J-1)//2; C=core(J); D=len(rho); m=6*J+D
    extra=collections.defaultdict(list)
    for x in range(1,D+1):
        dj=rho[x-1]-x; assert dj%2==0
        extra[k+dj//2].append(4*J+rho[x-1])
    edges=[]
    for j,(path,leaves,_) in enumerate(C):
        prev=0
        for i,c in enumerate(path,1):
            v=m-c if i%2==1 else c
            edges.append((prev,v)); prev=v
        for c in leaves+extra[j]: edges.append((prev,c))
    return m,edges

# ---------- independent tree checker ----------
def check_tree(m,edges,J,sizes):
    """sizes: multiset (list) of hub sizes M_i. returns None if ok else string."""
    if len(edges)!=m: return 'edge count'
    labs=set(); 
    for a,b in edges: labs.add(a); labs.add(b)
    if labs!=set(range(m+1)): return 'labels not 0..m once'
    L=sorted(abs(a-b) for a,b in edges)
    if L!=list(range(1,m+1)): return 'lengths not 1..m once'
    adj=collections.defaultdict(list)
    for a,b in edges: adj[a].append(b); adj[b].append(a)
    # connected
    seen={0}; st=[0]
    while st:
        v=st.pop()
        for w in adj[v]:
            if w not in seen: seen.add(w); st.append(w)
    if len(seen)!=m+1: return 'not connected'
    # shape: centre 0 of degree J, J stems of 4 edges to hubs, hubs carry leaves
    if len(adj[0])!=J: return 'centre degree'
    got=[]
    for w1 in adj[0]:
        path=[0,w1]
        for step in range(3):
            if len(adj[path[-1]])!=2: return 'stem vertex degree'
            nxt=[x for x in adj[path[-1]] if x!=path[-2]]
            path.append(nxt[0])
        hub=path[-1]
        leaves=[x for x in adj[hub] if x!=path[-2]]
        if any(len(adj[x])!=1 for x in leaves): return 'leaf not leaf'
        got.append(len(leaves))
    if sorted(got)!=sorted(sizes): return 'hub sizes %s vs %s'%(sorted(got),sorted(sizes))
    # growth: longest first, exactly one foot used (first edge: none used)
    used=set(); 
    for a,b in sorted(edges,key=lambda e:-abs(e[0]-e[1])):
        n=(a in used)+(b in used)
        if used and n!=1: return 'growth fail at length %d'%abs(a-b)
        if not used and n!=0: return 'growth start'
        used.add(a); used.add(b)
    return None

# ---------- Theorem B builder ----------
def shuffle(b):  # P_b on [1,2b], 1-indexed list rho
    return [2*x if x<=b else 2*x-2*b-1 for x in range(1,2*b+1)]
def doubled_shuffle_pair(b):  # 2P_b + 2P_b on [1,4b]
    r=shuffle(b); out=[0]*(4*b)
    for i in range(1,2*b+1):
        out[2*i-2]=2*r[i-1]-1; out[2*i-1]=2*r[i-1]
    return out
def window(b): return [2*b+2-x for x in range(1,2*b+2)]   # R_{2b+1}
def analyse(J,sizes):
    """returns (c,z,Delta list,(O' list), pairs list) or None if not exactly one odd multiplicity"""
    k=(J-1)//2; cnt=collections.Counter(sizes)
    odd=[v for v,n in cnt.items() if n%2]
    if len(odd)!=1: return None
    c=odd[0]; rest=list(sizes); rest.remove(c)
    rest.sort(reverse=True); p=rest[0::2]; assert rest[0::2]==rest[1::2] and len(p)==k
    f=[x-2 for x in p]+[0]
    Delta=[f[a]-f[a+1] for a in range(k)]   # Delta_b for b=1..k
    return c,c-2,Delta,p
def build_perm(J,sizes):
    """returns ('excluded',..) or (rho, hubsizes_by_stem)"""
    k=(J-1)//2
    c,z,Delta,p=analyse(J,sizes)
    Op=[b for b in range(1,k+1) if Delta[b-1]%2]
    pairs=[b for b in range(1,k+1) for _ in range(Delta[b-1]//2)]
    blocks=[]   # list of rho blocks
    if len(Op)>=2:
        L=Op[:]; 
        if len(L)%2: 
            W=L[:3]; L=L[3:]; blocks.append(GAD[('W',tuple(W))])
        for i in range(0,len(L),2): blocks.append(GAD[('T',(L[i],L[i+1]))])
        for b in pairs: blocks.append(doubled_shuffle_pair(b))
        zl=z
    elif len(Op)==1:
        b=Op[0]
        if z>=1:
            blocks.append(window(b)); zl=z-1
            for q in pairs: blocks.append(doubled_shuffle_pair(q))
        else:
            cand=[q for q in pairs if (b,q)!=(1,1)]
            if not cand: return 'excluded'
            q=cand[0]; pairs.remove(q)
            blocks.append(GAD[('L',(b,q,q))])
            for q2 in pairs: blocks.append(doubled_shuffle_pair(q2))
            zl=0
    else:
        for b in pairs: blocks.append(doubled_shuffle_pair(b))
        zl=z
    for _ in range(zl): blocks.append([1])
    rho=[]; off=0
    for bl in blocks:
        rho+= [off+x for x in bl]; off+=len(bl)
    # hubs: c on stem k, p_a on stems k+-a
    M=[0]*J; M[k]=c
    for a in range(1,k+1): M[k+a]=p[a-1]; M[k-a]=p[a-1]
    return rho,M
def run(J,sizes):
    r=build_perm(J,sizes)
    if r=='excluded': return 'excluded'
    rho,M=r
    D=len(rho)
    if sorted(rho)!=list(range(1,D+1)): return 'BAD perm'
    # leaf counts per stem must equal M-2
    k=(J-1)//2; cnt=collections.Counter(k+(rho[x-1]-x)//2 for x in range(1,D+1))
    if any(cnt[j]!=M[j]-2 for j in range(J)): return 'BAD counts'
    m,edges=place(J,M,rho)
    e=check_tree(m,edges,J,sizes)
    return 'ok' if e is None else 'FAIL '+e
