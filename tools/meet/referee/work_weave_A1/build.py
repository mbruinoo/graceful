# Referee A1: builder written from the text of WEAVE.md only.
import sys, random, collections, time
import numpy as np
from array import array

UP = [(0,4),(0,5),(3,3),(3,7),(4,8),(5,6),(6,1),(7,2),(8,0)]      # (this row, other row) in block
DOWN = [(1,3),(1,4),(2,5),(2,7),(4,8),(5,6),(6,0),(7,1),(8,2)]

class Ctx:
    def __init__(s, k):
        s.k=k; s.w=w=3**k; s.q=(w-1)//2
        s.P=[s.dmap(p,[1]*k) for p in range(w)]
        s.Pi=[s.dmap(p,[2]*k) for p in range(w)]
        s.lines=[]
        for j in range(k):
            for p in range(w):
                if p//3**j%3==0: s.lines.append((j,p))
        gens=[]; s.gname=[]
        for j,p in s.lines:
            for dr in (1,2):
                g=np.arange(w)
                for d in range(3): g[p+d*3**j]=p+(d+dr)%3*3**j
                gens.append(g); s.gname.append((j,p,dr))
        s.gens=gens
        # BFS over ordered triples, outwards from a fixed line
        t=(0,1,2); W=w
        par=np.full(W**3,-1,dtype=np.int32); gen=np.full(W**3,-1,dtype=np.int16)
        start=t[0]*W*W+t[1]*W+t[2]; par[start]=start
        front=np.array([start])
        while front.size:
            a,b,c=front//(W*W),front//W%W,front%W
            nxt=[]
            for gi,g in enumerate(gens):
                new=g[a]*W*W+g[b]*W+g[c]
                m=par[new]<0
                if m.any():
                    nn=new[m]; par[nn]=front[m]; gen[nn]=gi; nxt.append(nn)
            front=np.concatenate(nxt) if nxt else np.array([],dtype=np.int64)
        s.par=par; s.gen=gen; s.start=start
        s.cache={}
        s.stagecache={}
    def dmap(s,p,dirs):
        r=0
        for j in range(s.k):
            d=p//3**j%3; r+=(d+dirs[j])%3*3**j
        return r
    def word(s,a,b,c):
        """line 3-cycles (gen ids) whose product is the cycle a->b->c->a"""
        key=(a,b,c)
        if key not in s.cache:
            W=s.w; x=a*W*W+b*W+c; path=[]
            while x!=s.start:
                path.append(int(s.gen[x])); x=int(s.par[x])
            # path: gens g with g(parent)=child, listed from (a,b,c) back to the fixed line
            inv=lambda gi:gi^1
            h=[inv(g) for g in path]            # carries a,b,c to 0,1,2
            mid=s.gname.index((0,0,1))          # 0->1->2->0
            s.cache[key]=h+[mid]+[g for g in path[::-1]]
        return s.cache[key]
    def stage(s, base, line=None):
        key=(base,line)
        if key not in s.stagecache:
            th=list(s.P if base==1 else s.Pi)
            if line:
                j,p=line
                for d in range(3):
                    x=p+d*3**j
                    dirs=[base]*s.k; dirs[j]=3-base
                    th[x]=s.dmap(x,dirs)
            assert sorted(th)==list(range(s.w))
            assert sorted(i+th[i] for i in range(s.w))==list(range(s.q,3*s.q+1))
            s.stagecache[key]=th
        return s.stagecache[key]
    def stages_for(s, pi, n):
        """exactly n plain stages carrying p to pi[p] (pi even)"""
        w=s.w
        loc_goal={i:pi[i] for i in range(w)}   # strand now at location i has to reach goal
        at=list(pi)                            # at[loc]=goal of strand at loc
        where={g:i for i,g in enumerate(at)}
        cycles=[]
        for t in range(w):
            if at[t]==t: continue
            a=where[t]; c=at[t]
            if c==a:
                c=next(x for x in range(w) if x!=a and x!=t and at[x]!=x)
            # cycle a->t->c->a
            cycles.append((a,t,c))
            ga,gt,gc=at[a],at[t],at[c]
            at[t]=ga; at[c]=gt; at[a]=gc
            for x in (a,t,c): where[at[x]]=x
        assert at==list(range(w)), "odd permutation"
        out=[]
        for a,t,c in cycles:
            for gi in s.word(a,t,c):
                j,p,dr=s.gname[gi]
                base=1 if dr==1 else 2
                out.append(s.stage(base,(j,p))); out.append(s.stage(3-base))
        rest=n-len(out)
        assert rest>=2 or rest==0, ("K too small",len(out),n)
        if rest%2:
            out+= [s.stage(1)]*3; rest-=3
        for i in range(rest//2): out+=[s.stage(1),s.stage(2)]
        return out

def fan_edges(q):
    """fan of PATHLIKE Lemma 6: list of (row i, pos in row i, pos in row i+1); and row starts"""
    E=[]; start=[0]*(2*q+1)
    for h in range(1,q+1):
        a,b,c=(h-1)**2,h*(h-1),h*h
        start[2*h-2]=a; start[2*h-1]=b; start[2*h]=c
        for i in range(h):
            E.append((2*h-2,h-1+i,i)); E.append((2*h-2,i,h+i))
            E.append((2*h-1,i,h+1+i)); E.append((2*h-1,h+i,i))
    return E,start

# ---------- Lemma 3 ----------
def lemma3(deg, col, rng):
    """deg/col of nodes. returns (centre, z1, z2, owner{leaf:branch}, pairs)"""
    leaves=[v for v in deg if deg[v]==1]; br=[v for v in deg if deg[v]>=3]
    rng.shuffle(leaves); z1,z2=leaves[:2]; rest=leaves[2:]
    have={}; it=iter(rest)
    for v in br: have[v]=[next(it) for _ in range(deg[v]-2)]
    own=lambda v:[x for x in have[v] if col[x]==col[v]]
    oth=lambda v:[x for x in have[v] if col[x]!=col[v]]
    def swap(u,x,v,y):
        have[u].remove(x); have[v].remove(y); have[u].append(y); have[v].append(x)
    while True:
        odd=[v for v in br if len(own(v))%2]
        diff=[(u,v) for u in odd for v in odd if col[u]!=col[v]]
        if diff:
            u,v=rng.choice(diff); swap(u,rng.choice(own(u)),v,rng.choice(own(v))); continue
        cand=[(u,v) for u in odd for v in odd if u!=v and col[u]==col[v] and oth(u)]
        if cand:
            u,v=rng.choice(cand); swap(u,rng.choice(oth(u)),v,rng.choice(own(v))); continue
        break
    odd=[v for v in br if len(own(v))%2]
    rng.shuffle(odd)
    pairs=[]
    while len(odd)>=2: pairs.append((odd.pop(),odd.pop()))
    centre=None
    if odd:
        v=odd[0]
        zs=[z for z in (z1,z2) if col[z]!=col[v]]
        if zs:
            z=rng.choice(zs); x=rng.choice(own(v)); have[v].remove(x); have[v].append(z)
            if z==z1: z1=x
            else: z2=x
        elif oth(v):
            x=rng.choice(oth(v)); have[v].remove(x); have[v].append(z1); z1=x
        else:
            have[v].append(z1); z1=None; centre=v
    if centre is None: centre=z1
    owner={x:v for v in br for x in have[v]}
    return centre,z1,z2,owner,pairs,have

class Fail(Exception): pass

def build(ctx, sh, seed=0, shift=None, Ks=None, Ke=None, info=None):
    """sh: list of (u,v,length) of the reduced tree"""
    rng=random.Random(seed)
    w,q,k=ctx.w,ctx.q,ctx.k
    adj=collections.defaultdict(list)
    for i,(u,v,l) in enumerate(sh): adj[u].append((v,i)); adj[v].append((u,i))
    deg={v:len(adj[v]) for v in adj}; L=sum(deg[v]==1 for v in deg)
    colr={sh[0][0]:0}; st=[sh[0][0]]
    while st:
        x=st.pop()
        for y,i in adj[x]:
            if y not in colr: colr[y]=(colr[x]+sh[i][2])%2; st.append(y)
    centre,z1,z2,owner,pairs,have=lemma3(deg,colr,rng)
    col={v:colr[v]^colr[centre] for v in deg}       # centre is low
    N=sum(l for u,v,l in sh)
    br=[v for v in deg if deg[v]>=3]
    inpair={v for p in pairs for v in p}
    singles=[v for v in br if v!=centre and v not in inpair]
    for v in singles:
        a=sum(col[x]==col[v] for x in have[v]); b=len(have[v])-a
        assert a%2==0
        if not (a//2<=k-1 and b<w/9): raise Fail("3.1 bounds a=%d b=%d"%(a,b))
    bsum=sum(sum(col[x]!=col[v] for x in have[v]) for v in singles)
    Fm=2*q*(q+1)
    s33=((N-2*Fm-bsum)*pow(2,-1,w))%w
    # ----- graph -----
    eu=array('i'); ev=array('i'); side=bytearray(); num=array('i')
    free=[0,0]
    def new(sd):
        side.append(sd); num.append(free[sd]); free[sd]+=1
        return len(side)-1
    E,start=fan_edges(q)
    rows=[[new(i%2) for _ in range(i+1)] for i in range(2*q+1)]
    for i in range(2*q+1): assert num[rows[i][0]]==start[i]
    for i,p,p2 in E:
        if i<2*q-1: eu.append(rows[i][p]); ev.append(rows[i+1][p2])
    # last stage replaced: x of last row (x!=q) joined to y=P(x)
    for x in range(w):
        if x!=q: eu.append(rows[2*q-1][ctx.P[x]]); ev.append(rows[2*q][x])
    cur=rows[2*q]; sd=0
    # components of the fan
    parent=list(range(len(side)))
    def find(a):
        while parent[a]!=a: parent[a]=parent[parent[a]]; a=parent[a]
        return a
    for a,b in zip(eu,ev): parent[find(a)]=find(b)
    comp={}
    for x in range(w):
        if x!=q: comp.setdefault(find(cur[x]),[]).append(x)
    assert len(comp)==q and all(len(c)==2 for c in comp.values())
    for c in comp.values(): assert ctx.P[c[0]]+ctx.P[c[1]]==w-2
    # strands: own[pos]=piece id; pieces union-find
    pp=[]; special=[]
    def newpiece(sp=None):
        pp.append(len(pp)); special.append(sp); return len(pp)-1
    def pf(a):
        while pp[a]!=a: pp[a]=pp[pp[a]]; a=pp[a]
        return a
    own=[None]*w
    for c in comp.values():
        pc=newpiece()
        for x in c: own[x]=pc
    nodev={}       # tree node -> graph vertex
    def balanced():
        A=num[cur[0]]
        assert len(eu)==A+free[1-sd]+q and free[sd]==A+len(cur), "balance"
    def stage(edges, nnext):
        nonlocal cur,sd
        nxt=[new(1-sd) for _ in range(nnext)]
        base=num[cur[0]]+num[nxt[0]]
        F=len(eu)
        places=sorted(num[cur[p]]+num[nxt[p2]] for p,p2 in edges)
        assert places==list(range(F,F+len(edges))), ("places",places[:5],F)
        for p,p2 in edges: eu.append(cur[p]); ev.append(nxt[p2])
        cur=nxt; sd=1-sd
    def plain(th):
        nonlocal own,cur,sd
        o=[None]*w
        for p in range(w): o[th[p]]=own[p]
        a=num[cur[0]]; F=len(eu); b=free[1-sd]
        assert F==a+b+q
        base=len(side)
        side.extend(bytes([1-sd])*w); num.extend(range(b,b+w)); free[1-sd]+=w
        eu.extend(cur); ev.extend(base+t for t in th)
        cur=list(range(base,base+w)); sd=1-sd; own=o
    strandcount_log=[]
    def arcs():
        d={}
        for p in range(len(own)):
            r=pf(own[p])
            if special[r] is None: d.setdefault(r,[]).append(p)
        assert all(len(v)==2 for v in d.values())
        return d
    def route(want, n, tag=None):
        """want: {target position: current position}; n stages"""
        nonlocal own
        src=set(want.values()); assert len(src)==len(want)
        pi=[None]*w
        for t,c in want.items(): pi[c]=t
        freeT=set(range(w))-set(want)
        for c in range(w):
            if pi[c] is None and c in freeT: pi[c]=c; freeT.remove(c)
        rem=iter(sorted(freeT))
        for c in range(w):
            if pi[c] is None: pi[c]=next(rem)
        seen=[0]*w; par=0
        for i in range(w):
            if not seen[i]:
                j=i; n_=0
                while not seen[j]: seen[j]=1; j=pi[j]; n_+=1
                par^=(n_-1)&1
        if par:
            d={}
            for p in range(w): d.setdefault(pf(own[p]),[]).append(p)
            ok=[v for v in d.values() if len(v)==2 and special[pf(own[v[0]])] is None and not (set(v)&src)]
            if not ok:   # end of the construction: any arc, its two strands are interchangeable
                ok=[v for v in d.values() if len(v)==2 and special[pf(own[v[0]])] is None]
            a,b=rng.choice(ok); pi[a],pi[b]=pi[b],pi[a]
        for th in ctx.stages_for(pi,n): plain(th)
    Ks=Ks or ctx.Ks; Ke=Ke or ctx.Ke
    balanced()
    # ----- centre -----
    P=ctx.P
    if centre==z1:
        nodev[z1]=cur[q]
        o=[None]*w
        sp=newpiece(z1); own[q]=sp
        plain(ctx.stage(1))
    def row31(v, a_leaves, b_leaves, is_centre):
        nonlocal own
        a,b=len(a_leaves),len(b_leaves)
        leafpos=[]
        for j in range(a//2): leafpos+= [q-3**j,q+3**j]
        bsrc=[ctx.Pi[i] for i in range(b)]
        used=leafpos+bsrc+([] if is_centre else [q])
        assert len(set(used))==len(used) and q not in leafpos+bsrc
        pcs=[pf(own[p]) for p in used]
        assert len(set(pcs))==len(pcs) and all(special[r] is None for r in pcs), "3.1 pieces"
        nodev[v]=cur[q]
        edges=[]
        for p in range(w):
            if p in leafpos: edges.append((q,P[p]))
            elif p==q and is_centre: edges.append((q,P[q]))
            else: edges.append((p,P[p]))
        edges+=[(q,w+i) for i in range(b)]
        o=[None]*(w+b)
        for p in range(w):
            if p in leafpos: continue
            o[P[p]]=own[p]
        # node v's piece
        if is_centre:
            pc=newpiece(v)
        else:
            r=pf(own[q]); special[r]=v; pc=r
        for p in leafpos: o[P[p]]=pc
        if is_centre: o[P[q]]=pc
        for i in range(b): o[w+i]=pc
        for p,x in zip(leafpos,a_leaves):
            nodev[x]=cur[p]; special[pf(own[p])]=x
        stage(edges,w+b); own=o
        if b:
            for i,x in zip(range(b),b_leaves):
                nodev[x]=cur[i]; special[pf(own[i])]=x
            o=[None]*w
            for p in range(b,w+b): o[P[p-b]]=own[p]
            stage([(p,P[p-b]) for p in range(b,w+b)], w); own=o
        balanced()
    if centre!=z1:
        row31(centre, have[centre], [], True)
        assert len(have[centre])==deg[centre]-1
    def pick_arcs(n):
        d=list(arcs().values()); rng.shuffle(d); assert len(d)>=n,"not enough arcs"
        return [v[rng.randrange(2)] for v in d[:n]]
    def goto(colour, positions):
        K_=2*27*8
        n=K_ + (1 if (sd+K_)%2!=colour else 0)
        src=pick_arcs(len(positions))
        route(dict(zip(positions,src)),n)
        assert sd==colour
    for v in singles:
        al=[x for x in have[v] if col[x]==col[v]]; bl=[x for x in have[v] if col[x]!=col[v]]
        rng.shuffle(al); rng.shuffle(bl)
        pos=[q]+[q+e*3**j for j in range(len(al)//2) for e in (-1,1)]+[ctx.Pi[i] for i in range(len(bl))]
        goto(col[v],pos); row31(v,al,bl,False)
    for v1,v2 in pairs:
        assert col[v1]==col[v2] and deg[v1]%2 and deg[v2]%2
        base=q-4      # all digits 1 except last two
        r1,r2,l1,l2=base,base+3,base+1,base+2
        ls={v1:list(have[v1]),v2:list(have[v2])}
        for v in (v1,v2): assert all(col[x]==col[v] for x in ls[v]) and len(ls[v])==deg[v]-2
        assign={l1:ls[v1][0], l2:ls[v2][0]}
        extra={r1:[],r2:[]}
        for v,r in ((v1,r1),(v2,r2)):
            rest=ls[v][1:]
            for i in range(len(rest)//2):
                j=2+i; assert j<=k-1
                assign[r-3**j]=rest[2*i]; assign[r+3**j]=rest[2*i+1]; extra[r]+=[r-3**j,r+3**j]
        pos=[r1,r2]+list(assign); assert len(set(pos))==len(pos)
        goto(col[v1],pos)
        edges=[]
        for p in range(w):
            if p==l1: edges.append((r1,P[p]))
            elif p==l2: edges.append((r2,P[p]))
            elif p in extra[r1]: edges.append((r1,P[p]))
            elif p in extra[r2]: edges.append((r2,P[p]))
            else: edges.append((p,P[p]))
        o=[None]*w
        for src,dst in edges:
            pass
        for p in range(w):
            if p not in assign: o[P[p]]=own[p]
        for v,r,lf in ((v1,r1,l1),(v2,r2,l2)):
            rt=pf(own[r]); special[rt]=v; nodev[v]=cur[r]
            o[P[lf]]=rt
            for p in extra[r]: o[P[p]]=rt
        for p,x in assign.items():
            nodev[x]=cur[p]; special[pf(own[p])]=x
        stage(edges,w); own=o; balanced()
    for _ in range(s33):
        src=pick_arcs(2)
        route({q:src[0],q+1:src[1]},2*27*4)
        assert pf(own[q])!=pf(own[q+1])
        T=new(sd); cur.append(T)
        edges=[(q,0),(w,q+1)]+[(i,q+2+i) for i in range(q)]+[(q+1+i,i) for i in range(q+1)]
        o=[None]*(w+1)
        ra,rb=pf(own[q]),pf(own[q+1])
        newarc=newpiece()
        for p,p2 in edges:
            if p==w: o[p2]=newarc
            elif p not in (q,q+1): o[p2]=own[p]
        pp[rb]=ra; o[0]=ra
        stage(edges,w+1); own=o
        o=[None]*w
        for p in range(1,w+1): o[P[p-1]]=own[p]
        stage([(p,P[p-1]) for p in range(1,w+1)],w); own=o
        balanced()
    # ----- long part -----
    R,rem=divmod(N-len(eu)-Fm,w)
    assert rem==0, ("remainder",rem)
    if R<=0: raise Fail("too short")
    zs=next(i for i,(u,v,l) in enumerate(sh) if z2 in (u,v))
    order=[i for i in range(len(sh)) if i!=zs]; rng.shuffle(order); order.append(zs)
    m=len(order)
    lam=[sh[i][2] for i in order]
    C=[0]
    R1=N/w     # = R up to a bounded number
    for i in range(1,m): C.append(2*round(sum(lam[:i])/R1/2))
    C.append(w)
    c=[C[i+1]-C[i] for i in range(m)]
    # assign strands
    strand=[None]*w
    specpos=collections.defaultdict(list)
    for p in range(w):
        r=pf(own[p])
        if special[r] is not None: specpos[special[r]].append(p)
    for v in deg:
        if v==z2: assert v not in specpos; continue
        assert len(specpos[v])==deg[v], (v,len(specpos[v]),deg[v])
        ps=specpos[v][:]; rng.shuffle(ps)
        for p,(y,i) in zip(ps,adj[v]): strand[p]=order.index(i)
    al=list(arcs().values()); rng.shuffle(al)
    have_n=[sum(1 for p in range(w) if strand[p]==i) for i in range(m)]
    need=[c[i]-have_n[i] for i in range(m)]
    if not all(n>=0 and n%2==0 for n in need): raise Fail("c=%s have=%s"%(c,have_n))
    for i in range(m):
        for _ in range(need[i]//2):
            for p in al.pop(): strand[p]=i
    assert not al and None not in strand
    # strand->stretch is stored per piece position
    own=[(own[p],strand[p]) for p in range(w)]
    pcs=own
    own=[x for x,_ in pcs]; sof=[y for _,y in pcs]
    # plan exchange rows
    pairsx=[]   # (boundary i, difference D)
    for i in range(1,m):
        D=int(round((sum(lam[:i])-C[i]*R1)/2))
        D+= (shift or {}).get(i,0)
        if abs(D)<R//50:
            pairsx+=[(i,D+R//10,False),(i,-(R//10),True)]
        else: pairsx.append((i,D,True))
    # base places (independent of shift corrections)
    gap=Ks+3
    events=[]; taken=[]
    prng=random.Random(seed+5)
    for idx,(i,D,_) in enumerate(pairsx):
        Dbase=D-(shift or {}).get(i,0) if pairsx[idx][2] else D
        lo=max(int(.2*R),int(.2*R)+Dbase); hi=min(int(.8*R),int(.8*R)+Dbase)
        cands=list(range(lo,hi+1)); prng.shuffle(cands)
        for r0 in cands:
            r=r0+(D-Dbase); r2=r0-Dbase
            if all(abs(r-t)>gap and abs(r2-t)>gap for t in taken) and abs(r-r2)>gap: break
        else: raise Fail("cannot place exchange rows R=%d"%R)
        taken+= [r,r2]
        events.append((r,i-1,i)); events.append((r2,i,i-1))
    events.sort()
    begin=len(eu)
    row_i=0
    upper_rows=None
    minarcs=[10**9]
    def plain_s(th):
        nonlocal sof,row_i
        o=[None]*w
        for p in range(w): o[th[p]]=sof[p]
        plain(th); sof=o; row_i+=1
    def route_s(want,n):
        nonlocal sof,row_i,own
        # permute stretch labels along with the pieces
        tags=[(own[p],sof[p]) for p in range(w)]
        own=list(range(0))+[None]*w
        ids=[]
        base=len(pp)
        for p in range(w):
            ids.append(newpiece(special[pf(tags[p][0])]))
        own=ids
        for p in range(w): pp[ids[p]]=pf(tags[p][0])
        route(want,n)
        marker={ids[p]:tags[p][1] for p in range(w)}
        sof=[marker[x] for x in own]
        row_i+=n
    mset=w//9
    def hi_map(mm,dr):
        r=0
        for j in range(k-2): r+=((mm//3**j%3)+dr)%3*3**j
        return r
    for r,fr,to in events:
        n=(r-1)-row_i
        assert n>=Ks, ("events too close",n,row_i,r,R,[e[0] for e in events],gap)
        # choose four pieces of stretch fr
        d={}
        for p in range(w):
            if sof[p]==fr: d.setdefault(pf(own[p]),[]).append(p)
        minarcs[0]=min(minarcs[0],len(d))
        keys=list(d); prng.shuffle(keys)
        sel=None
        for _ in range(200):
            four=prng.sample(keys,4) if len(keys)>=4 else None
            if four is None: break
            sp=[special[x] is not None for x in four]
            if not (sp[0] and sp[1]) and not (sp[2] and sp[3]): sel=four; break
        if sel is None: raise Fail("cannot pick 4 pieces of stretch %d, has %d"%(fr,len(d)))
        four=[prng.choice(d[x]) for x in sel]
        mm=prng.randrange(mset)
        Ab=9*hi_map(mm,2); Be=9*hi_map(mm,1); B=9*mm
        route_s({Ab+4:four[0],Ab+5:four[1],Ab+3:four[2],Ab+7:four[3]},n)
        # upward stage
        th={}
        edges=[]
        for p in range(w):
            if not (Ab<=p<Ab+9): edges.append((p,P[p]))
        edges+=[(Ab+o,B+t) for t,o in UP]
        o=[None]*w; so=[None]*w
        for p,p2 in edges:
            if o[p2] is None: o[p2]=own[p]; so[p2]=sof[p]
        for u,(x,y) in ((0,(4,5)),(3,(3,7))):
            a,b=pf(own[Ab+x]),pf(own[Ab+y])
            assert a!=b and sof[Ab+x]==fr and sof[Ab+y]==fr
            sp=special[a] if special[a] is not None else special[b]
            pp[b]=a; special[a]=sp
        n1,n2=newpiece(),newpiece()
        stage(edges,w); own=o; sof=so; row_i+=1
        # downward stage
        edges=[(p,P[p]) for p in range(w) if not (B<=p<B+9)]
        edges+=[(B+t,Be+o) for t,o in DOWN]
        o=[None]*w; so=[None]*w
        for p,p2 in edges:
            if not (B<=p<B+9): o[p2]=own[p]; so[p2]=sof[p]
            else:
                l=p-B
                if l==1: o[p2]=n1; so[p2]=to
                elif l==2: o[p2]=n2; so[p2]=fr
                else: o[p2]=own[p]; so[p2]=sof[p]
        stage(edges,w); own=o; sof=so; row_i+=1
        balanced()
    # end: last Ke stages
    n=R-row_i-Ke
    assert n>=0, ("R too small for the end",R,row_i)
    for _ in range(n): plain_s(ctx.stage(1))
    spec=collections.defaultdict(list); arc=collections.defaultdict(dict)
    d={}
    for p in range(w): d.setdefault(pf(own[p]),[]).append(p)
    for r,ps in d.items():
        if special[r] is not None:
            for p in ps: spec[sof[p]].append(p)
        else:
            assert len(ps)==2 and sof[ps[0]]==sof[ps[1]]
            arc[sof[ps[0]]][r]=ps
    want={}; used=0
    idx=1
    def cap(x,y):
        nonlocal idx
        want[q-idx]=x; want[q+idx]=y; idx+=1
    for i in range(m):
        al=list(arc[i].values()); prng.shuffle(al)
        if i<m-1:
            assert len(spec[i])==2
            x=spec[i][0]
            for a,b in al: cap(x,a); x=b
            cap(x,spec[i][1])
        else:
            assert len(spec[i])==1
            x=spec[i][0]
            for a,b in al: cap(x,a); x=b
            want[q]=x
    assert idx==q+1
    route(want,Ke)
    balanced()
    # mirrored fan
    A=num[cur[0]]; Ap=free[1-sd]; base_sd=sd
    lowmap={}; himap={}
    for p in range(w): lowmap[q*q+p]=cur[2*q-p]
    def lo(x):
        if x not in lowmap:
            side.append(base_sd); num.append(A+q*q+2*q-x); lowmap[x]=len(side)-1
        return lowmap[x]
    def hi(y):
        if y not in himap:
            side.append(1-base_sd); num.append(Ap+q*q+q-1-y); himap[y]=len(side)-1
        return himap[y]
    for i,p,p2 in E:
        x=start[i]+p; y=start[i+1]+p2
        if i%2: x,y=y,x
        eu.append(lo(x)); ev.append(hi(y))
    nodev[z2]=cur[q]
    if info is not None: info.update(R=R,s=s33,minarcs=minarcs[0],c=c,centre_kind='v' if centre!=z1 else 'leaf',
        pairs=len(pairs),ab=[(sum(col[x]==col[v] for x in have[v]),sum(col[x]!=col[v] for x in have[v])) for v in singles],
        rows=len(events), z2side=side[cur[q]], z2col=col[z2])
    return dict(eu=eu,ev=ev,side=side,num=num,nodev=nodev,N=N,order=order,col=col)

# ---------- final check (does not use the construction) ----------
def canon(adj,root,parent):
    return tuple(sorted((l,canon(adj,y,root)) for y,l in adj[root] if y!=parent))
def treecanon(edges):
    adj=collections.defaultdict(list)
    for u,v,l in edges: adj[u].append((v,l)); adj[v].append((u,l))
    return min(canon(adj,r,None) for r in adj)
def final_check(G,sh):
    eu=np.frombuffer(G['eu'],dtype=np.int32); ev=np.frombuffer(G['ev'],dtype=np.int32)
    side=np.frombuffer(bytes(G['side']),dtype=np.uint8); num=np.array(G['num'],dtype=np.int64)
    N=sum(l for *_,l in sh); V=len(side)
    assert len(eu)==N, ("edges",len(eu),N); assert V==N+1, ("vertices",V,N+1)
    lab=np.where(side==0,num,N-num)
    assert np.array_equal(np.sort(lab),np.arange(N+1)), "labels"
    assert np.array_equal(np.sort(np.abs(lab[eu]-lab[ev])),np.arange(1,N+1)), "lengths"
    n0=int((side==0).sum())
    lu,lv=lab[eu],lab[ev]
    assert (np.minimum(lu,lv)<n0).all() and (np.maximum(lu,lv)>=n0).all(), "alpha"
    src=np.concatenate([eu,ev]); dst=np.concatenate([ev,eu])
    o=np.argsort(src,kind='stable'); dst=dst[o]
    deg=np.bincount(src,minlength=V); st=np.concatenate([[0],np.cumsum(deg)])
    dst=array('i',dst.tolist()); st=st.tolist(); deg=deg.tolist()
    seen=bytearray(V); found=[]
    special=[v for v in range(V) if deg[v]!=2]
    seen_first=set()
    nvis=len(special)
    for s in special:
        for j in range(st[s],st[s+1]):
            x=dst[j]
            if (s,x) in seen_first: continue
            prev=s; l=1
            while deg[x]==2:
                a=dst[st[x]]; nx=a if a!=prev else dst[st[x]+1]
                prev,x=x,nx; l+=1; nvis+=1
            seen_first.add((x,prev))
            found.append((s,x,l))
    assert len(found)==len(special)-1 and nvis==V, "not a tree / disconnected"
    par={v:v for v in special}
    def f(a):
        while par[a]!=a: a=par[a]
        return a
    for u,v,l in found:
        assert f(u)!=f(v), "cycle"; par[f(u)]=f(v)
    return found

def run(ctx,sh,seed=0,verbose=True):
    t=time.time(); info={}
    G=build(ctx,sh,seed,info=info)
    def lengths(G):
        found=final_check(G,sh)   # tree, labelling, alpha
        adj=collections.defaultdict(list)
        for u,v,l in found: adj[u].append((v,l)); adj[v].append((u,l))
        nodev=G['nodev']
        out=[]
        for u,v,l in sh:
            a,b=nodev[u],nodev[v]
            def walk(x,p):
                if x==b: return 0
                for y,ll in adj[x]:
                    if y!=p:
                        r=walk(y,x)
                        if r is not None: return r+ll
                return None
            out.append(walk(a,None))
        return found,out
    found,got=lengths(G)
    err=[got[i]-sh[i][2] for i in range(len(sh))]
    order=G['order']; shift={}; acc=0
    for i in range(1,len(sh)):
        acc+=err[order[i-1]]
        assert acc%2==0, ("odd partial error",acc)
        shift[i]=-acc//2
    info={}
    G=build(ctx,sh,seed,shift=shift,info=info)
    found,got2=lengths(G)
    ok = treecanon(found)==treecanon(sh) and got2==[l for *_,l in sh]
    if verbose: print("first-pass errors",err,"| final lengths",got2,"OK" if ok else "WRONG",info,"%.0fs"%(time.time()-t))
    return ok
