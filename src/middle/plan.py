"""The joined page (notes/proofs/middle_case.md) carried out on one tree, small constants. Written from the page's text
(and opening_B.md sections 3, 5, 6 for the opening).  usage: plan.py family n seed [key=value ...]"""
import random, sys, time, heapq, subprocess, os, bisect
from collections import deque
from check import check

# ---------- constants (small and free) ----------
C=dict(alpha=0,     # S is about alpha*n (0: 0.05 with hubs, 0.02 on paths)
         # S is about alpha*n
       step=2,       # Lambda': sites on every step-th local number
       K0=200,        # largest piece (cuts)
       Dstar=40,     # degree above which a node is a site
       ell=32, lam=1,# route C: path length; distance between separate numbers
       g=40,         # busy: degree above g
       tau=0.12,     # windows at most tau*H
       R=0.03,       # common shift, as a share of H
       mid=0.4,           # marks: share of the reserve rows whose number is put in the middle fifth
       low=0.6, 
       extraA=1.25,        # rows of the reserve per window (the spare anchors give parents a choice)
                # marks: share of the numbers up to 1.2S marked for the offers of step 1
       tries=60, passes=6, J1=1.0, longfirst=1, limit=200, reopen=0)   # J1: step 1 repairs j < J1*S/10

class Stuck(Exception): pass
def log(*a): print(*a,flush=True)

# ---------- trees ----------
def tree_random(n,rng):
    seq=[rng.randrange(n) for _ in range(n-2)]; deg=[1]*n
    for v in seq: deg[v]+=1
    h=[v for v in range(n) if deg[v]==1]; heapq.heapify(h); E=[]
    for v in seq:
        u=heapq.heappop(h); E.append((u,v)); deg[v]-=1
        if deg[v]==1: heapq.heappush(h,v)
    E.append((heapq.heappop(h),heapq.heappop(h))); return n,E
def tree_hublegs(n,rng):           # one hub, legs of 2 and 3 nodes and some leaves
    E=[]; v=1
    while v<n:
        k=min(rng.choice((1,2,2,3)),n-v); p=0
        for _ in range(k): E.append((p,v)); p=v; v+=1
    return n,E
def tree_even(n,rng):              # exactly one node of even degree: a hub whose branches are stars with 2 leaves (7-node shape)
    k=(n-1)//3
    if (k%2): k-=1
    E=[]; v=1
    for _ in range(k): E+=[(0,v),(v,v+1),(v,v+2)]; v+=3
    return v,E
def tree_binary(n,rng):            # exactly one node of even degree: a random tree with degrees 3 and 1 below a root of degree 2
    E=[(0,1),(0,2)]; leaves=[1,2]; v=3
    while v+2<=n:
        i=rng.randrange(len(leaves)); u=leaves[i]; leaves[i]=v; leaves.append(v+1); E+=[(u,v),(u,v+1)]; v+=2
    return v,E
def tree_fewhubs(n,rng,k=12):      # k hubs of middling share with legs of 2, hung on a random background tree
    m=n//2; _,E=tree_random(m,rng); E=list(E); v=m
    hubs=rng.sample(range(m),k); i=0
    while v+1<n: h=hubs[i%k]; E+=[(h,v),(v,v+1)]; v+=2; i+=1
    return v,E
FAM=dict(random=tree_random,hublegs=tree_hublegs,even=tree_even,binary=tree_binary,fewhubs=tree_fewhubs)

def ball(adj,src,r):
    d={v:0 for v in src}; q=deque(src)
    while q:
        v=q.popleft()
        if d[v]<r:
            for w in adj[v]:
                if w not in d: d[w]=d[v]+1; q.append(w)
    return d

# ---------- E, the sites ----------
def choose_E(adj,even):
    n=len(adj); E={v for v in range(n) if len(adj[v])>C['Dstar']}
    if even: E|={v for v in range(n) if len(adj[v])%2==0}
    par=[-1]*n; order=[0]; par[0]=0
    for v in order:
        for w in adj[v]:
            if w!=par[v]: par[w]=v; order.append(w)
    size=[1]*n; cuts=0
    for v in reversed(order):
        if v in E: size[v]=0
        elif size[v]>C['K0']: E.add(v); size[v]=0; cuts+=1
        if v: size[par[v]]+=size[v]
    if not E: E={0}
    return sorted(E,key=lambda v:-len(adj[v])),cuts

def put_sites(adj,chosen):
    """closure: a node with two site neighbours is a site. number = first unused multiple giving new lengths"""
    num={}; used=set(); lens=set(); cnt={}; low=0; forced=0
    for c in chosen:
        todo=[c]
        while todo:
            v=todo.pop()
            if v in num: continue
            if v!=c: forced+=1
            nb=[num[w] for w in adj[v] if w in num]; a=low
            while a in used or any(abs(a-b) in lens for b in nb) or len({abs(a-b) for b in nb})<len(nb): a+=1
            num[v]=a; used.add(a); lens.update(abs(a-b) for b in nb)
            while low in used: low+=1
            for w in adj[v]:
                cnt[w]=cnt.get(w,0)+1
                if cnt[w]>=2 and w not in num: todo.append(w)
    return num,forced

# ---------- the state ----------
class St:
    def __init__(s,adj):
        s.adj=adj; s.n=len(adj); s.N=s.n-1; s.pos=[None]*s.n; s.U=bytearray(s.n); s.Ln=bytearray(s.n)
    def lengths(s,v,a):
        """the lengths v would make on a, or None if a number or length is taken"""
        if a<0 or a>s.N or s.U[a]: return None
        out=[]
        for w in s.adj[v]:
            b=s.pos[w]
            if b is not None:
                d=abs(a-b)
                if s.Ln[d] or d in out: return None
                out.append(d)
        return out
    def put(s,v,a):
        assert s.pos[v] is None
        d=s.lengths(v,a); assert d is not None,(v,a)
        s.pos[v]=a; s.U[a]=1
        for x in d: s.Ln[x]=1
    def unput(s,v):
        a=s.pos[v]; s.pos[v]=None; s.U[a]=0
        for w in s.adj[v]:
            if s.pos[w] is not None: s.Ln[abs(a-s.pos[w])]=0

# ---------- openings ----------
def route_C(st,rng,num,S_target):
    adj=st.adj; n=st.n; ell=C['ell']; half=ell//2; site=set(num)
    size=[1]*n; par=[-1]*n; order=[0]; par[0]=0
    for v in order:
        for w in adj[v]:
            if w!=par[v]: par[w]=v; order.append(w)
    for v in reversed(order[1:]): size[par[v]]+=size[v]
    blocked=bytearray(n)
    for v in ball(adj,list(site),2): blocked[v]=1
    t=max(2,S_target//ell); t-=t%2; paths=[]
    cand=[v for v in range(n) if len(adj[v])>1 and not blocked[v]]
    for attempt in range(300000):
        if len(paths)==t: break
        p=deque([rng.choice(cand)]); on={p[0]}
        if blocked[p[0]]: continue
        for end in (1,0):                                                  # a walk in both directions
            while len(p)<ell:
                v=p[-1] if end else p[0]
                J=[w for w in adj[v] if w not in on and not blocked[w] and len(adj[w])>1]
                if not J: break
                w=rng.choices(J,[(size[w] if par[w]==v else n-size[v])**0.5 for w in J])[0]; on.add(w); p.append(w) if end else p.appendleft(w)
        if len(p)<ell: continue
        p=list(p)
        br=[i for i in range(0,ell,2) if any(w not in on for w in adj[p[i]])]
        if len(br)<ell//5 or (not paths and (0 not in br or 2 not in br)): continue
        b=ball(adj,p,2)
        if any(blocked[v]==2 or v in site for v in b): continue
        paths.append((p,br,b))
        for v in ball(adj,p,5): blocked[v]=2
    if len(paths)<t: raise Stuck(f'route C: only {len(paths)} of {t} paths')
    lam=half; X=lam*t; spare={}
    for i,(p,br,_) in enumerate(paths):
        on=set(p)
        for s in br: spare[lam*i+s//2]=(p[s],next(w for w in adj[p[s]] if w not in on))
    for v in site: st.put(v,X+C['step']*num[v])
    right=set(); sepn=[]; free=set(spare); st_={'sep':0,'far':0}; x=y=0
    st.put(paths[0][0][0],0)
    def sep(h):
        I=[u for u in free if u<=h/4]
        rng.shuffle(I)
        def ok(u):
            r=h-u; q=bisect.bisect_left(sepn,r-C['lam']+1)
            return r>y and r not in right and u<=x and not (q<len(sepn) and sepn[q]<r+C['lam']) and st.lengths(spare[u][1],st.N-r) is not None
        J=[u for u in I if ok(u)]
        if not J:
            J=[u for u in free if ok(u)]; st_['far']+=1
        if not J: raise Stuck(f'route C: no spare pays place {h}')
        u=rng.choice(J); r=h-u; free.discard(u); right.add(r); bisect.insort(sepn,r); st.put(spare[u][1],st.N-r); st_['sep']+=1
    while True:
        i,s=divmod(x,lam)
        if y in right: sep(x+y); y+=1; continue
        right.add(y); st.put(paths[i][0][2*s+1],st.N-y)
        if x==X-1: break
        if s==lam-1: st.put(paths[i+1][0][0],x+1); sep(x+1+y)
        else: st.put(paths[i][0][2*s+2],x+1)
        x+=1; y+=1
    S=X+y
    balls=set()
    for p,br,b in paths: balls|=set(b)
    offers=[(spare[u][0],spare[u][1]) for u in sorted(free)]
    log(f'  opening C: {t} paths of {ell}; X={X} Y={y} S={S}; {st_["sep"]} separate payments ({st_["far"]} needed a spare beyond h/4), spares left {len(free)} of {len(spare)}')
    return X,y,balls,set(),offers

def route_A(st,rng,num,S,adj_busy):
    adj=st.adj; N=st.N; site=set(num); busy=adj_busy
    feeders=sorted((b for b in busy if b in site),key=lambda b:num[b])
    comp={}
    def component(c,h):
        q=[c]; seen={c}
        for v in q:
            for w in adj[v]:
                if w not in seen and w!=h:
                    if w in site or w in busy or len(q)>60: return None
                    seen.add(w); q.append(w)
        return q
    taken=set(); lists={}; total=0; used_f=[]
    for h in feeders:
        L=[]
        for c in adj[h]:
            if c in site or c in busy or len(adj[c])<2 or len(adj[c])>4: continue
            K=component(c,h)
            if K is None or taken&set(K): continue
            taken|=set(K); L.append((c,K))
        rng.shuffle(L); lists[h]=L; used_f.append(h); total+=len(L)
        if total>=3*S: break
    if total<1.3*S: raise Stuck(f'route A: only {total} rich neighbours for S={S}')
    for v in site: st.put(v,C['step']*num[v])
    fed=set(); rich={}; usedu=set(); r=0; k=0; prev=C['step']*num[used_f[0]]; jumps=0; fill=0; y=0
    while y<S:
        while k>=len(lists[used_f[r]]): r+=1; k=0
        h=used_f[r]; p=C['step']*num[h]
        for pl in range(y+prev,min(S,y+p)):
            J=[u for u in rich if u<=y/2 and u not in usedu]; rng.shuffle(J)
            for u in J:
                c=rich[u]; w=next(w for w in adj[c] if st.pos[w] is None) if any(st.pos[w] is None for w in adj[c]) else None
                if w is not None and st.lengths(w,pl-u) is not None: st.put(w,pl-u); usedu.add(u); jumps+=1; break
            else: raise Stuck(f'route A: no node pays jumped place {pl}')
        prev=p
        if y+p>=S:
            cands=[(h2,c,K) for h2 in used_f[r:] for c,K in lists[h2][(k if h2==h else 0):]]
            c,K=next((c,K) for _,c,K in cands if not fed&set(K))
            w=next(w for w in adj[c] if w in K and w!=h and w not in used_f)
            st.put(w,N-y); fed|=set(K); fill+=1; k+=1
        else:
            c,K=lists[h][k]; k+=1
            if fed&set(K): continue
            st.put(c,N-y); fed|=set(K); rich[y]=c
        y+=1
    offers=[(c,next(w for w in adj[c] if st.pos[w] is None)) for u,c in sorted(rich.items()) if u<S/5 and u not in usedu and any(st.pos[w] is None for w in adj[c])]
    log(f'  opening A: {len(used_f)} feeder(s), {total} rich neighbours, X=0 Y=S={S}; jumps paid {jumps}, fillers {fill}')
    return 0,S,set(),fed,offers

# ---------- the run ----------
def run(fam,n,seed,exe,outdir,small=False):
    rng=random.Random(seed); n,edges=FAM[fam](n,rng); t0=time.time()
    adj=[[] for _ in range(n)]
    for u,v in edges: adj[u].append(v); adj[v].append(u)
    nleaf=sum(len(a)==1 for a in adj); neven=sum(len(a)%2==0 for a in adj); N=n-1
    busy={v for v in range(n) if len(adj[v])>C['g']}
    even=neven<=max(1,n//200)
    log(f'\n== {fam} n={n} seed={seed}: leaves {nleaf}, nodes of even degree {neven} ({"even case" if even else "saved node"}), busy {len(busy)}')
    E,cuts=choose_E(adj,even); num,forced=put_sites(adj,E)
    a_star=C['step']*max(num.values())
    log(f'  sites {len(num)} (cuts {cuts}, forced {forced}), largest local number of a site {a_star}')
    st=St(adj); S=max(4,int((C['alpha'] or (0.03 if busy else 0.02))*n))
    if busy:
        X,Y,balls,fed,offers=route_A(st,rng,num,S,busy)
    else:
        X,Y,balls,fed,offers=route_C(st,rng,num,S)
    S=X+Y; M=N-S; H=M+1; site=set(num)
    assert all(st.Ln[N-h] for h in range(S)),'a place below S is not paid'
    assert all(st.U[a] for a in range(X)) and all(st.U[N-b] for b in range(Y))
    # saved node, chosen before the selection
    saved=None
    if not even:
        saved=next((v for v in rng.sample(range(n),n) if len(adj[v])==2 and st.pos[v] is None and v not in balls and v not in fed
                    and not any(len(adj[w])==1 for w in adj[v])),None)
        if saved is None: raise Stuck('no node to save for parity')
    left=lambda v: st.pos[v] is None and v not in balls and v not in fed
    # windows: leaf windows, no two adjacent, parent mobile
    win={}; inwin=bytearray(n); elig=0
    for v in rng.sample(range(n),n):
        if not left(v) or v==saved or any(inwin[w] for w in adj[v]) or any(w in balls for w in adj[v]): continue
        lv=[w for w in adj[v] if len(adj[w])==1 and left(w) and w!=saved]
        if not lv: continue
        elig+=1
        if len(win)<C['tau']*H: win[v]=lv[0]; inwin[v]=1
    leafset=set(win.values())
    log(f'  windows: {len(win)} leaf windows taken of {elig} eligible (H={H}); in balls {len(balls)-len([v for v in balls if st.pos[v] is not None])} unplaced nodes')
    # pieces: (node, parent in the piece, colour), root first
    pick=lambda v: left(v) and v not in leafset and v!=saved
    seen=bytearray(n); pieces=[]
    for v in range(n):
        if seen[v] or not pick(v): continue
        seen[v]=1; q=[v]
        for a in q:
            for b in adj[a]:
                if not seen[b] and pick(b): seen[b]=1; q.append(b)
        root=next((a for a in q if any(w in site for w in adj[a])),q[0])
        pc=[(root,None,0)]; vis={root}
        for a,_,c in pc:
            for b in adj[a]:
                if b not in vis and pick(b): vis.add(b); pc.append((b,a,c^1))
        pieces.append(pc)
    # marks: the entries of disjoint window rows (a, x, |x-a|), one row for each window, as the reserve marks them;
    # window parents take numbers of A, the selection uses no number of P and no length of D
    hi=int(0.8*M); markA=bytearray(H); markP=bytearray(H); markD=bytearray(N+1); rows=[]; taken=bytearray(H)
    for x in range(H):
        if st.U[x+X]: taken[x]=1
    mid=(int(0.4*M),int(0.6*M))
    for row in range(int(C['extraA']*len(win))):
        for _ in range(200):
            x=rng.randrange(*mid) if rng.random()<C['mid'] else rng.randrange(1,H); a=rng.randrange(1,H); d=abs(x-a)
            if 0<d<=hi and a!=x and not (taken[a] or taken[x] or st.Ln[d] or markD[d] or markA[d] or markD[a]) and d!=a:
                taken[a]=1; markA[a]=1
                if row<len(win): taken[x]=1; markP[x]=markD[d]=1; rows.append((a,x))
                break
    J1=int(C['J1']*S/10)
    near_={st.pos[v]-X+sg*(M-j) for v,_ in offers for j in range(J1) for sg in (-1,1)}    # list 1: numbers a spare would take
    for x in near_:
        if 0<=x<H and not taken[x] and rng.random()<C['low']: markP[x]=1
    Anums=[a for a in range(H) if markA[a]]
    R=max(2,int(C['R']*H)); nodes=sum(map(len,pieces))
    log(f'  selection: {len(pieces)} pieces, {nodes} nodes, largest {max(map(len,pieces),default=0)}; shift R={R}; rows of the reserve {len(rows)}: marked A {sum(markA)}, P {sum(markP)}, D {sum(markD)}')
    def try_put(v,a):
        x=a-X
        if x<0 or x>M or markP[x] or (v in win)!=bool(markA[x]): return False
        d=st.lengths(v,a)
        if d is None or any(l<=M and markD[l] for l in d): return False
        st.put(v,a); return True
    changed=0; split=0
    def place(pc,z,e0):
        """the nodes of pc not yet placed, parent first; returns the parts that found no number"""
        nonlocal changed,split
        bad=set(); parts={}
        for v,par,c in pc:
            if st.pos[v] is not None: continue
            if par in bad: bad.add(v); r=parts[par]; r[1].append((v,par,c)); parts[v]=r; continue
            nb=next((st.pos[w]-X for w in adj[v] if w not in site and st.pos[w] is not None and 0<=st.pos[w]-X<=M),None)
            base=((M-z if c else z) if nb is None else M-nb+rng.randrange(R+1))-e0
            if v in win:                                                 # the parent of a window takes a number of A
                lo=bisect.bisect_left(Anums,base); J=[a for a in Anums[lo:bisect.bisect_right(Anums,base+R)] if not st.U[a+X]]
                rng.shuffle(J)
                if any(try_put(v,X+a) for a in J[:C['tries']]): continue
                if any(try_put(v,X+rng.choice(Anums)) for _ in range(3*C['tries'])): changed+=1; continue
                bad.add(v); r=[v,[(v,None,0)]]; parts[v]=r; continue
            for _ in range(C['tries']):
                if try_put(v,X+base+rng.randrange(R+1)): break
            else:
                for _ in range(C['tries']):                              # 4.3: a new number in the middle third
                    if try_put(v,X+rng.randrange(M//3,2*M//3)): changed+=1; break
                else:
                    bad.add(v); r=[v,[(v,None,0)]]; parts[v]=r
        out=[r[1] for v,r in parts.items() if r[0]==v]
        split+=len(out); return out
    todo=pieces[:]; rng.shuffle(todo)
    # the longest lengths first (above 0.8M): an edge of that length anywhere among the pieces, then the law
    pool=[v for pc in todo for v,_,_ in pc]; inpool=bytearray(n)
    for v in pool: inpool[v]=1
    top=0; topmiss=0
    for l in range(M,hi,-1):
        if st.Ln[l] or not C['longfirst']: continue
        for attempt in range(80):
            u=rng.choice(pool)
            if st.pos[u] is not None: continue
            s_=next((w for w in adj[u] if st.pos[w] is not None),None)
            if s_ is not None:
                if any(try_put(u,a) for a in (st.pos[s_]+l,st.pos[s_]-l)): top+=1; break
                continue
            J=[w for w in adj[u] if inpool[w] and st.pos[w] is None]
            if not J: continue
            w=rng.choice(J); x=rng.randrange(0,M-l+1); x,y=(x,x+l) if rng.random()<.5 else (x+l,x)
            if try_put(u,X+x):
                if try_put(w,X+y): top+=1; break
                st.unput(u)
        else: topmiss+=1
    for pas in range(C['passes']):
        rest=[]
        for pc in todo: rest+=place(pc,rng.randrange(H),rng.randrange(R+1))
        todo=rest
        if not todo: break
    log(f'  longest first: {top} lengths above 0.8M={hi} made by a piece, {topmiss} not')
    un=sum(map(len,todo))
    freeD=[l for l in range(1,M+1) if not st.Ln[l]]
    log(f'  selected: {nodes-un} nodes placed, {len(todo)} pieces ({un} nodes) missed after {pas+1} passes; {changed} new numbers (4.3), {split} times a part of a piece drawn again')
    log(f'  free now: {len(freeD)} lengths, of them {sum(l>hi for l in freeD)} above 0.8M={hi}')
    # ----- step 1
    need=[M-j for j in range(J1) if not st.Ln[M-j]]; usedoff=set(); worst=10**9
    for d in need:
        J=[]
        for i,(v,w) in enumerate(offers):
            if i in usedoff or st.pos[w] is not None: continue
            for b in (st.pos[v]-d,st.pos[v]+d):
                if st.lengths(w,b) is not None: J.append((i,w,b))
        worst=min(worst,len(J))
        if not J: raise Stuck(f'step 1: no offer for length M-{M-d}; offers {len(offers)}, used {len(usedoff)}')
        i,w,b=rng.choice(J); usedoff.add(i); st.put(w,b)
    log(f'  step 1: {len(need)} missing lengths M-j, j<{J1}; offers {len(offers)}, fewest able to pay one: {worst if need else "-"}')
    # ----- greedy steps
    stat={}
    def greedy(v,tag,parity=None):
        s=stat.setdefault(tag,dict(k=0,unmarked=0,wide=0,nb=0,fewest=10**9))
        s['k']+=1; s['nb']=max(s['nb'],sum(st.pos[w] is not None for w in adj[v]))
        def cands(lo,h,marked):
            out=[]
            for x in range(lo,h):
                a=x+X
                if st.U[a] or (marked and not markP[x]) or (parity is not None and a%2!=parity): continue
                d=st.lengths(v,a)
                if d is None or (marked and any(l<=M and not markD[l] for l in d)): continue
                out.append(a)
            return out
        for _ in range(4000):                                             # the page's list: marked x, marked lengths
            x=rng.randrange(*mid); a=x+X
            if markP[x] and not st.U[a] and (parity is None or a%2==parity):
                d=st.lengths(v,a)
                if d is not None and all(l>M or markD[l] for l in d): st.put(v,a); break
        else:
            J=cands(*mid,True)
            if not J:
                J=cands(*mid,False); s['unmarked']+=1
            if not J: J=cands(0,H,False); s['wide']+=1
            if not J: raise Stuck(f'{tag}: node with {s["nb"]} placed neighbours has no number')
            st.put(v,rng.choice(J))
        if s['k']%max(1,s['k']//8)==1 or s['k']<5: s['fewest']=min(s['fewest'],len(cands(*mid,True)))
    def report(tag):
        s=stat.get(tag,dict(k=0,unmarked=0,wide=0,nb=0,fewest=0))
        free_mid=sum(markP[x] and not st.U[x+X] for x in range(*mid))
        log(f'  {tag}: {s["k"]} nodes, at most {s["nb"]} placed neighbours; on the page\'s list (sampled fewest) {s["fewest"] if s["k"] else "-"}; '
            f'needed an unmarked middle number {s["unmarked"]}, a number outside the middle {s["wide"]}; marked middle numbers still free {free_mid}')
    unpl=lambda v: st.pos[v] is None and v not in leafset and v!=saved
    # ----- step 2: D
    U={v for pc in todo for v,_,_ in pc}; cnt={}; D=[]; Dset=set(); q=list(balls)
    while q:
        v=q.pop()
        for w in adj[v]:
            if w in U:
                cnt[w]=cnt.get(w,0)+1
                if cnt[w]==2: Dset.add(w); q.append(w); D.append(w)
    for v in D:
        if st.pos[v] is None: greedy(v,'step 2')
    report('step 2')
    # ----- step 3: balls
    for v in sorted(balls):
        if unpl(v): greedy(v,'step 3')
    report('step 3')
    # ----- step 4: long lengths into open windows
    anchors=sorted((st.pos[v]-X,v) for v in win if st.pos[v] is not None); keys=[a for a,_ in anchors]
    isopen={v for _,v in anchors}
    long_=[l for l in range(M,hi,-1) if not st.Ln[l]]; wide=0; unm=0; fewest=10**9
    for d in long_:
        j=M-d
        def fits(lo,h,sign):
            out=[]
            for i in range(bisect.bisect_left(keys,lo),bisect.bisect_right(keys,h)):
                x,v=anchors[i]
                if v in isopen:
                    y=x+sign*d
                    if 0<=y<=M and not st.U[y+X]: out.append((v,y))
            return out
        J=fits(int(0.4*j),int(0.6*j)+1,1); fewest=min(fewest,len(J))
        if J:
            K=[(v,y) for v,y in J if markP[y]]
            if K: J=K
            else: unm+=1
        else:
            J=fits(0,j,1)+fits(M-j,M,-1); wide+=1
        if not J: raise Stuck(f'step 4: no open window takes length M-{j} (M={M}, open {len(isopen)})')
        v,y=rng.choice(J); st.put(win[v],y+X); isopen.discard(v)
    log(f'  step 4: {len(long_)} missing lengths above 0.8M into open windows; open windows {len(anchors)}; fewest on the page\'s list {fewest if long_ else "-"}; '
        f'{wide} needed a window outside x in [0.4j,0.6j], {unm} an unmarked y')
    # ----- step 5: the rest, each piece from a root; fed components from the feeder
    rest5={v for v in range(n) if unpl(v)}
    q=deque(v for v in rest5 if any(st.pos[w] is not None for w in adj[v]))
    while rest5:
        if not q: q.append(next(iter(rest5)))
        v=q.popleft()
        if v not in rest5: continue
        rest5.discard(v); greedy(v,'step 5')
        q.extend(w for w in adj[v] if w in rest5)
    report('step 5')
    # windows whose parent was placed only now (missed pieces) are open too
    isopen|={v for v in win if st.pos[win[v]] is None}
    # ----- step 6: the saved node, parity
    def parity_ok():
        A=[st.pos[v]-X for v in isopen]
        P=[a-X for a in range(st.n) if not st.U[a]]
        Dl=[l for l in range(1,n) if not st.Ln[l]]
        return A,P,Dl,(sum(Dl)-sum(A)-sum(P))%2==0
    if saved is not None:
        want=sum(st.pos[v] for v in range(n) if st.pos[v] is not None and len(adj[v])%2==0)%2
        greedy(saved,'step 6',parity=want); report('step 6')
    rowleaf={v:win[v] for v in isopen}; held={}
    if C['reopen']:                       # OFF THE PAGE: leaves placed earlier are taken up again as rows of the last step
        for v in range(n):
            if v in isopen or v in site or v==saved or st.pos[v] is None or not 0<=st.pos[v]-X<=M: continue
            for w in adj[v]:
                if len(adj[w])==1 and w!=saved and w not in site and w not in balls and st.pos[w] is not None and 0<=st.pos[w]-X<=M and abs(st.pos[w]-st.pos[v])<=M:
                    held[v]=st.pos[w]-X; st.unput(w); rowleaf[v]=w; isopen.add(v); break
        log(f'  step 7 takes up {len(rowleaf)-len([v for v in rowleaf if rowleaf[v]==win.get(v)])} placed leaves again (off the page)')
    A,P,Dl,ok=parity_ok()
    log(f'  before step 7: rows {len(A)} = free numbers {len(P)} = free lengths {len(Dl)}; longest free {max(Dl)} (M={M}); parity {"right" if ok else "WRONG"}')
    assert len(A)==len(P)==len(Dl) and ok and max(Dl)<=M
    # ----- step 7
    par_=sorted(isopen,key=lambda v:st.pos[v])
    mate=dict(rows); freeP=set(P); first=[None]*len(par_)
    for i,v in enumerate(par_):
        x=held.get(v)
        if x in freeP: first[i]=x; freeP.discard(x)
    for i,v in enumerate(par_):
        if first[i] is not None: continue
        x=mate.get(st.pos[v]-X)
        if x in freeP: first[i]=x; freeP.discard(x)
    log(f'  step 7 starts: {sum(x is not None for x in first)} of {len(par_)} windows keep the number of their row')
    it_=iter(rng.sample(sorted(freeP),len(freeP))); P=[x if x is not None else next(it_) for x in first]
    inp=f'{len(par_)} {seed} {C["limit"]}\n'+' '.join(str(st.pos[v]-X) for v in par_)+'\n'+' '.join(map(str,P))+'\n'+' '.join(map(str,Dl))+'\n'
    if os.environ.get('DUMP'): open(os.environ['DUMP'],'w').write(inp)
    r=subprocess.run([exe],input=inp,capture_output=True,text=True)
    out=r.stdout.split(); log('  step 7:',r.stderr.strip())
    if int(out[0]): raise Stuck(f'step 7: {out[0]} of {len(par_)} lengths missing after the time limit')
    xs=[int(q) for q in out[1:]]
    assert sorted(xs)==sorted(P)
    for v,x in zip(par_,xs): st.put(rowleaf[v],x+X)
    check(n,edges,st.pos)
    f=os.path.join(outdir,f'{fam}_{n}_{seed}.txt')
    open(f,'w').write(f'{n}\n'+''.join(f'{u} {v}\n' for u,v in edges)+' '.join(map(str,st.pos))+'\n')
    log(f'  GRACEFUL, checked ({time.time()-t0:.1f} s); written {f}')
    return dict(n=n,edges=edges,pos=st.pos,X=X,S=S,site=site,balls=balls,fed=fed,leafset=leafset,win=win)

if __name__=='__main__':
    fam=sys.argv[1]; n=int(sys.argv[2]); seed=int(sys.argv[3])
    for a in sys.argv[4:]:
        k,v=a.split('='); C[k]=float(v) if '.' in v else int(v)
    exe=os.environ.get('MATCH','/tmp/match'); out=os.environ.get('OUT','/tmp')
    try: run(fam,n,seed,exe,out)
    except Stuck as e: log('  STUCK at',e)
