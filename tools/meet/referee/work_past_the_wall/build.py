# Referee A's own builder of Theorem 15 (notes/proofs/unequal_B.md 6.2-6.5). First part of width w (u = w), no growing steps.
# Rows 5.1-5.4 from weave_B 5; routing by weave_B Lemma 2(b). Writes tree + labelled edges to stdout for final_check.
import sys, random, math, struct, collections
import numpy as np
class Fail(Exception): pass
BIG=1<<40
def setw(k):
    global K_, w, q, P, Pi, DIG, POW
    K_=k; w=3**k; q=(w-1)//2
    POW=3**np.arange(k)
    DIG=(np.arange(w)[:,None]//POW)%3
    P=((DIG+1)%3)@POW; Pi=((DIG-1)%3)@POW

# ---------- routing (Lemma 2) ----------
def dg(x,j): return (x//3**j)%3
def turn_pos(x,line,amt):
    j,b=line; p=3**j
    if x - dg(x,j)*p == b - dg(b,j)*p: return x+((dg(x,j)+amt)%3-dg(x,j))*p
    return x
def turn_stages(j,b,amt):
    p=3**j; on=((np.arange(w)-DIG[:,j]*p)==(b-dg(b,j)*p))
    if amt==2: base,back,rev=Pi,P,1      # off line -1 then +1; on line +1 then +1
    else:      base,back,rev=P,Pi,-1
    th=base.copy(); idx=np.nonzero(on)[0]
    d=DIG[idx,j]; old=(th[idx]//p)%3
    th[idx]=th[idx]+(((d+rev)%3)-old)*p
    return [th,back]
def three_cycle(x,y,z):
    tok=[x,y,z]; turns=[]
    def do(j,b,amt):
        turns.append((j,b,amt))
        for i in range(3): tok[i]=turn_pos(tok[i],(j,b),amt)
    d=[dg(t,0) for t in tok]
    if len(set(d))==1:
        for i,a in ((1,1),(2,2)): do(0,tok[i],a)
    elif len(set(d))==2:
        dd=[dg(t,0) for t in tok]
        pair=[i for i in range(3) if dd.count(dd[i])==2]; third=3-sum(pair)
        miss=3-sum(set(dd))
        # turn the line of a member of the pair not containing the third
        for i in pair:
            if tok[i]-dg(tok[i],0)!=tok[third]-dg(tok[third],0):
                do(0,tok[i],(miss-dg(tok[i],0))%3); break
    assert len(set(dg(t,0) for t in tok))==3
    for j in range(1,K_):
        for i in (1,2):
            df=(dg(tok[0],j)-dg(tok[i],j))%3
            if df: do(j,tok[i],df)
    # now one line in direction 0; token at x' must go to y'
    assert len(set(t-dg(t,0) for t in tok))==1
    amt=(dg(tok[1],0)-dg(tok[0],0))%3
    g=list(turns)
    turns.append((0,tok[0],amt))
    for (j,b,a) in reversed(g):
        turns.append((j,b,3-a))
    return turns
def route(moves):
    """moves: dict src->dst. returns list of stage maps, composite takes src to dst"""
    at={s:s for s in moves}   # original -> current
    stages=[]; settled=set()
    order=list(moves)
    for s in order:
        x=at[s]; p=moves[s]
        if x!=p:
            z=next(i for i in range(w) if i!=x and i!=p and i not in settled)
            for (j,b,a) in three_cycle(x,p,z):
                st=turn_stages(j,b,a); stages+=st
                for th in st:
                    for t in at: at[t]=int(th[at[t]])
        settled.add(p)
    for s in order: assert at[s]==moves[s],"route"
    return stages
def pad(stages,n):
    extra=n-len(stages); assert extra==0 or extra>=2
    if extra%2: stages=stages+[P,P,P]; extra-=3
    for i in range(extra//2): stages=stages+[P,Pi]
    return stages

class UF:
    def __init__(s): s.p=[]
    def new(s): s.p.append(len(s.p)); return len(s.p)-1
    def f(s,x):
        while s.p[x]!=x: s.p[x]=s.p[s.p[x]]; x=s.p[x]
        return x

# ---------- a part built as a sequence of rows ----------
class Part:
    def __init__(s,side,n,F=0):
        s.A=[0,0]; s.side=side; s.start=0; s.n=n; s.A[side]=n; s.F=F
        s.E=[]; s.uf=UF(); s.special=set(); s.size=collections.defaultdict(int)
        s.piece=np.full(n,-1,dtype=np.int64); s.nst=0
    def code(s,side,num): return side*BIG+num
    def root_arr(s):
        s.piece=np.array([s.uf.f(x) if x>=0 else -1 for x in s.piece.tolist()],dtype=np.int64)
    def join(s,a,b):
        a,b=s.uf.f(a),s.uf.f(b)
        if a==b: raise Fail("cycle in part")
        if a in s.special and b in s.special: raise Fail("two special pieces joined")
        s.uf.p[a]=b; s.size[b]+=s.size.pop(a,0)
        if a in s.special: s.special.add(b)
        return b
    def emit(s,p,pp,n2):
        s2=1-s.side; st2=s.A[s2]; s.A[s2]+=n2
        x=s.start+p; y=st2+pp
        places=np.sort(x+y)
        assert np.array_equal(places,np.arange(s.F,s.F+len(p))),("places",places[:5],s.F)
        s.F+=len(p)
        s.E.append(np.stack([s.side*BIG+x,s2*BIG+y],1))
        s.side,s.start,s.n=s2,st2,n2; s.nst+=1
    def plain(s,th):
        assert s.n==len(th) and (s.piece>=0).all()
        new=np.empty_like(s.piece); new[th]=s.piece
        s.emit(np.arange(len(th)),th,len(th)); s.piece=new
    def stage(s,edges,n2):
        pc=s.piece.tolist(); new=[-1]*n2
        for p,pp in edges:
            if pc[p]<0: pc[p]=s.uf.new()
            r=s.uf.f(pc[p]); s.size[r]+=1
            if new[pp]<0: new[pp]=r
            else:
                if s.uf.f(new[pp])!=r: new[pp]=s.join(new[pp],r)
                else: raise Fail("cycle")
        s.emit(np.array([e[0] for e in edges]),np.array([e[1] for e in edges]),n2)
        s.piece=np.array([s.uf.f(x) if x>=0 else -1 for x in new],dtype=np.int64)
    def sort_stages(s,stages):
        for th in stages:
            for r,c in zip(*np.unique(s.piece,return_counts=True)): s.size[int(r)]+=int(c)
            s.plain(th)
    def arcs(s):
        d=collections.defaultdict(list)
        for i,r in enumerate(s.piece.tolist()):
            if r>=0 and r not in s.special: d[r].append(i)
        return {r:v for r,v in d.items() if len(v)==2}
    def bring(s,targets,want_side,shortest=False):
        """strands of different arcs to the target positions; the row after sorting on want_side"""
        s.root_arr(); arcs=s.arcs()
        keys=list(arcs)
        if shortest: keys.sort(key=lambda r:s.size[r])
        else: random.shuffle(keys)
        if len(keys)<len(targets): raise Fail("no arcs")
        moves={}
        for t,r in zip(targets,keys): moves[random.choice(arcs[r])]=t
        st=route(moves)
        n=max(len(st),0)
        if n and n<len(st)+2: n=len(st)+2
        n=len(st)+2
        if (s.side+n)%2!=want_side: n+=1
        s.sort_stages(pad(st,n)); assert s.side==want_side
    def mark(s,pos):
        r=int(s.piece[pos])
        if r<0: r=s.uf.new(); s.piece[pos]=r
        r=s.uf.f(r)
        if r in s.special: raise Fail("needed strand already special")
        s.special.add(r)
    # rows of weave_B 5
    def row51(s,a,b,centre=False):
        deltas=range(1,a//2+1)
        own=[q-d for d in deltas]+[q+d for d in deltas]
        leafpos=[int(Pi[i]) for i in range(b)]
        pos=[q]+own+leafpos
        assert len(set(pos))==len(pos) and b<w/9 and a//2<3**(K_-2)/2
        # mark special
        if centre:
            s.mark(q)
            rs=set()
            for p in own:
                r=int(s.piece[p]); rs.add(r)
            if len(rs)!=len(own): raise Fail("centre arcs")
            for p in own: s.mark(p)
        else:
            rs=[int(s.piece[p]) for p in pos]
            if len(set(rs))!=len(rs): raise Fail("arcs not different")
            for p in pos: s.mark(p)
        ed=[(p,int(P[p])) for p in range(w) if p not in own]+[(q,int(P[p])) for p in own]
        ed+=[(q,w+i) for i in range(b)]
        # joining v with its own leaves/others is not allowed in the part: each special strand ends here
        s.special_join=True
        s.special_stage(ed,w+b)
        if b:
            s.special_stage([(p,int(P[p-b])) for p in range(b,w+b)],w)
    def special_stage(s,ed,n2):
        s.stage(ed,n2)
    def row52(s,d1,d2):
        r1,r2=q-4,q-1
        gone={q-3:r1,q-2:r2}
        for r,d in ((r1,d1),(r2,d2)):
            for k in range(1,(d-3)//2+1):
                for p in (r-9*k,r+9*k): assert 0<=p<w and p not in gone; gone[p]=r
        pos=[r1,r2]+list(gone)
        assert len(set(pos))==len(pos)
        rs=[int(s.piece[p]) for p in pos]
        if len(set(rs))!=len(rs): raise Fail("arcs 52")
        for p in pos: s.mark(p)
        ed=[(gone.get(p,p),int(P[p])) for p in range(w)]
        s.stage(ed,w)
    def row53(s):
        assert s.n==w
        s.A[s.side]+=1; s.n+=1; s.piece=np.append(s.piece,-1)
        ed=[(q,0)]+[(q+1+i,i) for i in range(q+1)]+[(i,q+2+i) for i in range(q)]+[(w,q+1)]
        s.stage(ed,w+1)
        s.stage([(p,int(P[p-1])) for p in range(1,w+1)],w)
    def fan(s):
        for h in range(1,q+1):
            assert s.n==2*h-1
            s.stage([(h-1+i,i) for i in range(h)]+[(i,h+i) for i in range(h)],2*h)
            if h<q:
                s.stage([(i,h+1+i) for i in range(h)]+[(h+i,i) for i in range(h)],2*h+1)
            else:
                s.stage([(int(P[x]),x) for x in range(w) if x!=q],w)

def components(s):
    """after a part: list of comps {pos:[final positions], special:(node,deg,strands{pos:(len,short)}) or None, edges}"""
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    E=np.concatenate(s.E)
    nodes,inv=np.unique(E,return_inverse=True); inv=inv.reshape(-1,2); n=len(nodes)
    deg=np.bincount(inv.ravel(),minlength=n)
    G=coo_matrix((np.ones(len(inv)),(inv[:,0],inv[:,1])),shape=(n,n))
    nc,lab=connected_components(G,directed=False)
    assert n-nc==len(inv),"cycle in part"
    ecount=np.bincount(lab[inv[:,0]],minlength=nc)
    final=s.side*BIG+s.start+np.arange(w)
    fi=np.searchsorted(nodes,final); assert np.array_equal(nodes[fi],final)
    assert (deg[fi]==1).all(),"final row degree"
    finalpos={int(v):i for i,v in enumerate(fi)}
    comps={}
    for i,v in enumerate(fi): comps.setdefault(int(lab[v]),{'pos':[],'special':None})['pos'].append(i)
    assert len(comps)==nc,"a component without strand"
    spec=np.nonzero(deg!=2)[0]
    spec=[int(v) for v in spec if int(v) not in finalpos]
    want=set(int(lab[v]) for v in spec)
    mask=np.isin(lab[inv[:,0]],list(want))
    adj=collections.defaultdict(list)
    for a,b in inv[mask].tolist(): adj[a].append(b); adj[b].append(a)
    for v in spec:
        c=comps[int(lab[v])]
        if c['special']: raise Fail("two special nodes in a piece")
        strands={}
        for u in adj[v]:
            prev,cur,ln,sh=v,u,1,int(nodes[v]//BIG==nodes[u]//BIG)
            while cur not in finalpos:
                assert len(adj[cur])==2
                nx=adj[cur][0] if adj[cur][0]!=prev else adj[cur][1]
                sh+=int(nodes[cur]//BIG==nodes[nx]//BIG); ln+=1; prev,cur=cur,nx
            strands[finalpos[cur]]=(ln,sh)
        assert len(strands)==deg[v] and sorted(strands)==sorted(c['pos'])
        c['special']=(int(nodes[v]//BIG),int(deg[v]),strands)
    for l,c in comps.items():
        c['edges']=int(ecount[l])
        if not c['special']: assert len(c['pos'])==2
    return list(comps.values())

# ---------- Lemma 3 ----------
def lemma3(branches,leaves):
    """branches: list (id,deg,colour); leaves: list of colours. returns centre, singles, pairs in terms of leaf colours"""
    br=list(branches); pool=list(leaves); random.shuffle(pool)
    give={b[0]:[pool.pop() for _ in range(b[1]-2)] for b in br}
    assert len(pool)==1; z=pool[0]
    col={b[0]:b[2] for b in br}
    own=lambda v:sum(1 for l in give[v] if l==col[v])
    while True:
        odd=[v for v in give if own(v)%2]
        done=True
        for v in odd:
            for u in odd:
                if u!=v and col[u]!=col[v]:
                    i=give[v].index(col[v]); j=give[u].index(col[u])
                    give[v][i],give[u][j]=give[u][j],give[v][i]; done=False; break
                if u!=v and any(l!=col[v] for l in give[v]):
                    i=next(i for i,l in enumerate(give[v]) if l!=col[v]); j=give[u].index(col[u])
                    give[v][i],give[u][j]=give[u][j],give[v][i]; done=False; break
            if not done: break
        if done: break
    odd=[v for v in give if own(v)%2]
    pairs=[]
    while len(odd)>=2:
        pairs.append((odd.pop(),odd.pop()))
    centre=('z',z)
    if odd:
        v=odd[0]
        if z!=col[v]:
            i=give[v].index(col[v]); give[v][i],z=z,give[v][i]; centre=('z',z)
        elif any(l!=col[v] for l in give[v]):
            i=next(i for i,l in enumerate(give[v]) if l!=col[v]); give[v][i],z=z,give[v][i]; centre=('z',z)
        else:
            give[v].append(z); centre=('v',v)
    return centre,give,pairs

# ---------- the tree ----------
def colours(nodes,stretches,ids,root):
    col={root:0}; st=[root]
    while st:
        u=st.pop()
        for a,b,l,*_ in stretches:
            for x,y in ((a,b),(b,a)):
                if x==u and y in ids and y not in col: col[y]=(col[u]+l)%2; st.append(y)
    return col

def build(seed,tree,k,out,gmax=3,Rmin=None,log=sys.stderr):
    random.seed(seed); setw(k)
    nodes,stretches,T1,T2,H=tree   # nodes: id->degree ; stretches: [u,v,len] ; H index
    m=len(stretches); N=sum(s[2] for s in stretches); D=max(nodes.values())
    col=colours(nodes,[s for i,s in enumerate(stretches) if i!=H],T1,next(iter(sorted(T1))))
    assert set(col)==set(T1)
    for v in T2: col[v]=1 if nodes[v]==1 else 0
    # ---- T1
    br=[(v,nodes[v],col[v]) for v in T1 if nodes[v]>=3]
    lv=[col[v] for v in T1 if nodes[v]==1]
    assert len(lv)==1+sum(d-2 for _,d,_ in br),"leaf equation T1"
    centre,give,pairs=lemma3(br,lv)
    ccol=centre[1] if centre[0]=='z' else col[centre[1]]
    A=Part(ccol,1); A.fan()
    assert A.side==ccol and A.n==w
    if centre[0]=='z':
        A.mark(q); A.stage([(p,int(P[p])) for p in range(w)],w)
    else:
        v=centre[1]; assert all(l==col[v] for l in give[v]) and len(give[v])==nodes[v]-1
        A.row51(len(give[v]),0,centre=True)
    paired=set(x for p in pairs for x in p)
    todo=[('s',v) for v,_,_ in br if v not in paired and not (centre[0]=='v' and v==centre[1])]+[('p',p) for p in pairs]
    random.shuffle(todo)
    for kind,x in todo:
        if kind=='s':
            a=sum(1 for l in give[x] if l==col[x]); b=len(give[x])-a
            assert a%2==0
            tg=[q]+[q-d for d in range(1,a//2+1)]+[q+d for d in range(1,a//2+1)]+[int(Pi[i]) for i in range(b)]
            A.bring(tg,col[x]); A.row51(a,b)
        else:
            u,v=x; assert col[u]==col[v] and all(l==col[u] for l in give[u]+give[v])
            d1,d2=nodes[u],nodes[v]
            tg=[q-4,q-1,q-3,q-2]
            for r,d in ((q-4,d1),(q-1,d2)):
                for j in range(1,(d-3)//2+1): tg+=[r-9*j,r+9*j]
            A.bring(tg,col[u]); A.row52(d1,d2)
    # ---- T2 : the Skolem row
    B=Part(1,w,F=q)
    s_=q//4
    if q%4==0:
        pr=[(4*s_+r-1,8*s_-r+1) for r in range(1,2*s_+1)]+[(r,4*s_-r-1) for r in range(1,s_-1)]+[(s_+r+1,3*s_-r) for r in range(1,s_-1)]+[(s_-1,3*s_),(s_,s_+1),(2*s_,4*s_-1),(2*s_+1,6*s_)]
    else:
        assert q%4==1
        pr=[(4*s_+r+1,8*s_-r+3) for r in range(1,2*s_+1)]+[(r,4*s_-r+1) for r in range(1,s_+1)]+[(s_+r+2,3*s_-r+1) for r in range(1,s_-1)]+[(s_+1,s_+2),(2*s_+1,6*s_+2),(2*s_+2,4*s_+1)]
    assert sorted(x for p in pr for x in p)==list(range(1,2*q+1)) and sorted(b-a for a,b in pr)==list(range(1,q+1)),"Skolem"
    for a,b in pr:
        r=B.uf.new(); B.piece[a-1]=r; B.piece[b-1]=r; B.size[r]=1
    B.E.append(np.array([[B.code(1,a-1),B.code(1,b-1)] for a,b in pr]))
    z=B.uf.new(); B.piece[2*q]=z; B.special.add(z)
    B.plain(P)
    for v in [v for v in T2 if nodes[v]>=3]:
        b=nodes[v]-2
        B.bring([q]+[int(Pi[i]) for i in range(b)],0); B.row51(0,b)
    # ---- lengths of T1, s, R
    stp=lambda: None
    U0=sum(len(e) for e in A.E)+sum(len(e) for e in B.E)
    sv=((N-U0)*pow(2,-1,w))%w
    for i in range(sv):
        A.bring([q,q+1],random.randrange(2),shortest=True); A.row53()
    U=sum(len(e) for e in A.E)+sum(len(e) for e in B.E)
    assert (N-U)%w==0
    R=(N-U)//w; h=A.nst
    print(f" w={w} m={m} N={N} R={R} h1={A.nst} h2={B.nst} s={sv}",file=log)
    if R<=0: raise Fail("R<=0")
    cA=components(A); cB=components(B)
    return longpart(A,B,cA,cB,col,tree,R,h,N,out,gmax,log)

def longpart(A,B,cA,cB,col,tree,R,h,N,out,gmax,log):
    nodes,stretches,T1,T2,H=tree; m=len(stretches)
    # give special pieces to tree nodes, strands to stretches
    E={}  # (stretch,node) -> (comp, pos)
    for comps,part,ids in ((cA,1,T1),(cB,2,T2)):
        sp=[c for c in comps if c['special']]
        assert len(sp)==len(ids)
        bag=collections.defaultdict(list)
        for c in sp: bag[(c['special'][0],c['special'][1])].append(c)
        for v in sorted(ids,key=lambda x:random.random()):
            key=(col[v],nodes[v])
            if not bag[key]: raise Fail(f"no special piece for {key} in part {part}")
            c=bag[key].pop(random.randrange(len(bag[key])))
            inc=[i for i,s in enumerate(stretches) if v in s[:2]]
            ps=list(c['pos']); random.shuffle(ps); assert len(ps)==len(inc)
            for i,p in zip(inc,ps): E[(i,v)]=(part,p,c['special'][2][p])
    arcs=[c for c in cA if not c['special']]; caps=[c for c in cB if not c['special']]
    random.shuffle(arcs); random.shuffle(caps)
    part_of=[0 if i==H else (1 if stretches[i][0] in T1 else 2) for i in range(m)]
    # families
    LTHR=12
    short=[i for i in range(m) if i!=H and stretches[i][2]<LTHR*R]
    lenders=[i for i in range(m) if i not in short]
    assert H in lenders
    cap_l={l:stretches[l][2]//(5*R) for l in lenders}
    fam={l:[l] for l in lenders}
    for i in random.sample(short,len(short)):
        c=[l for l in lenders if len(fam[l])-1<cap_l[l]]
        if not c: raise Fail("no lender room")
        fam[random.choice(c)].append(i)
    got={i:{'arcs':[],'caps':[]} for i in range(m)}
    def take(pool):
        if not pool: raise Fail("pool empty")
        return pool.pop()
    M={}; plan={}; sig={}
    for i in short:
        u,v,lam=stretches[i]; part=part_of[i]
        sh=E[(i,u)][2][1]+E[(i,v)][2][1]
        sig[i]=(lam-int(col[u]!=col[v])-sh)%2
        mu=lam/2; lim=mu/R-0.25
        if part==1:
            assert sig[i]==0 and sh==0,"T1 parity"
            p=int(lim//1); p-=p%2
            if p>=2:
                got[i]['caps']=[take(caps) for _ in range(p)]; got[i]['arcs']=[take(arcs) for _ in range(p-1)]
            else: p=0
            plan[i]=('T1',p)
        else:
            s=sig[i]
            if s+1<=lim:
                kap=s
                while kap+3<=lim: kap+=2
                got[i]['caps']=[take(caps) for _ in range(kap)]; got[i]['arcs']=[take(arcs) for _ in range(kap+1)]
                plan[i]=('T2',kap+1)
            else:
                got[i]['caps']=[take(caps) for _ in range(s)]; plan[i]=('T2',0)
    # lenders' first gifts
    for l in lenders:
        if part_of[l]==1: got[l]['caps'].append(take(caps))
        elif part_of[l]==2: got[l]['arcs'].append(take(arcs))
        for i in fam[l][1:]:
            if plan[i][1]==0:
                if part_of[i]==1: got[l]['caps'].append(take(caps))
                else:
                    for _ in range(sig[i]+1): got[l]['arcs'].append(take(arcs))
    def above(i):
        u,v=stretches[i][:2]
        n=sum(1 for x in (u,v) if E[(i,x)][0]==1)
        return n+2*len(got[i]['arcs'])
    def below(i):
        u,v=stretches[i][:2]
        n=sum(1 for x in (u,v) if E[(i,x)][0]==2)
        return n+2*len(got[i]['caps'])
    def own(i):
        u,v=stretches[i][:2]
        return E[(i,u)][2][0]+E[(i,v)][2][0]+sum(c['edges'] for c in got[i]['arcs']+got[i]['caps'])
    def famtot(l): return sum(own(i)+R*above(i) for i in fam[l])
    for l in lenders: assert sum(above(i) for i in fam[l])==sum(below(i) for i in fam[l]),"family balance"
    order=random.sample(lenders,len(lenders))
    Lam=0;Fc=0; e=[]
    for j,l in enumerate(order[:-1]):
        Lam+=sum(stretches[i][2] for i in fam[l])
        F=Fc+famtot(l)
        def give():
            got[l]['arcs'].append(take(arcs)); got[l]['caps'].append(take(caps))
        if (Lam-F)%2:
            before=famtot(l); give(); F+=famtot(l)-before
        while Lam-F>2*R+20*h:
            before=famtot(l); give(); give(); F+=famtot(l)-before
        if not (abs(Lam-F)<=2*R+20*h and (Lam-F)%2==0): raise Fail(f"share claim {(Lam-F)/R}")
        e.append((Lam-F)//2); Fc=F
    last=order[-1]
    got[last]['arcs']+=arcs; got[last]['caps']+=caps; arcs.clear(); caps.clear()
    assert sum(above(i) for i in range(m))==w==sum(below(i) for i in range(m))
    # ---- rows
    k=K_
    Kt=4*gmax*(8*k+2)+3; V=4*(Kt+3)
    Lfin=w*(8*k+2)+10
    top=R-Lfin-V
    used=collections.Counter()
    isopen=lambda r: r%V>=Kt+3 and V<=r<=top
    def okrow(r,per): return isopen(r) and r//V not in per and used[r//V]<gmax
    ex=[]  # (row, kind, S, donor)
    def put(r,kind,S,D,per):
        used[r//V]+=1; per.add(r//V); ex.append((r,kind,S,D))
    def trial(f):
        for t in range(4000):
            x=f()
            if x is not None: return x
        raise Fail("no rows")
    def ri(a,b):
        a=math.ceil(a); b=math.floor(b)
        if b<a: raise Fail("empty range")
        return random.randint(a,b)
    cases=collections.Counter()
    for l in lenders:
        for i in fam[l][1:]:
            u,v,lam=stretches[i]; c=own(i)
            assert (lam-c)%2==0,"parity c_S"
            M=(lam-c)//2; typ,p=plan[i]; mu=lam/2; per=set()
            below_=typ=='T2'
            to_top=(lambda r:R-r) if below_ else (lambda r:r)
            lo=lambda: max(2*V,Lfin+2*V) if below_ else 2*V
            def place_intervals(lens,limit,sofar):
                """intervals [a,a+len] with b<=limit (coordinates of the part)"""
                out=[]
                for L in lens:
                    def f():
                        a=ri(lo(),limit-L); b=a+L
                        ra,rb=to_top(a),to_top(b)
                        if okrow(ra,per|sofar) and okrow(rb,per|sofar) and ra//V!=rb//V: return a,b
                    a,b=trial(f); sofar|={to_top(a)//V,to_top(b)//V}; out.append((a,b))
                return out
            def split(total,n):
                base=total//n; ls=[base]*n
                for t in range(total-base*n): ls[t]+=1
                return ls
            def emit_int(a,b):
                if below_:
                    put(to_top(b),'a',i,l,per); put(to_top(a),'j',i,l,per)
                else:
                    put(a,'a',i,l,per); put(b,'b',i,l,per)
            mx=R-lo()-2*V
            if p>0:
                rest=M-p*R
                assert 0.05*R<=rest<=2.3*R,("M-pR",rest/R)
                ints=place_intervals(split(rest,6),top-V if not below_ else R-V,set())
                for a,b in ints: emit_int(a,b)
                cases[(typ,'p>0',sig[i])]+=1
            else:
                s=sig[i] if below_ else 0
                endk='a' if below_ else 'r'
                if not below_ or s==0:
                    one=mu<=0.75*R
                    if one:
                        def f():
                            d=ri(M/10,M/5); r=M-d
                            if okrow(to_top(r),set()): return r,d
                        r,d=trial(f)
                        tr=to_top(r)
                        [(a,b)]=place_intervals([d],r-V,{tr//V})
                        emit_int(a,b)
                    else:
                        def f():
                            r=ri(0.48*R,0.5*R)
                            if okrow(to_top(r),set()): return r
                        r=trial(f); tr=to_top(r)
                        for a,b in place_intervals(split(M-r,5),r-V,{tr//V}): emit_int(a,b)
                    put(to_top(r),endk,i,l,per)
                    cases[(typ,'p=0 s=0','one' if one else 'five')]+=1
                else:
                    one=mu<=0.75*R
                    if one:
                        def f():
                            r1=ri(M/10,M/5); r2=M-r1
                            if okrow(R-r1,set()) and okrow(R-r2,{(R-r1)//V}): return r1,r2
                        r1,r2=trial(f)
                        put(R-r2,'a',i,l,per); put(R-r1,'a',i,l,per)
                    else:
                        def f():
                            r2=ri(0.48*R,0.5*R)
                            ls=split(M-r2,5)
                            t=ri(-V,V); r1=ls[0]+t
                            if okrow(R-r2,set()) and okrow(R-r1,{(R-r2)//V}):
                                ls[0]=r1; d=-t
                                for j,x in enumerate(split(d,4)): ls[j+1]+=x
                                return r2,ls
                        r2,ls=trial(f); r1=ls[0]
                        assert r2+sum(ls)==M and r1<r2
                        occ={(R-r2)//V,(R-r1)//V}
                        ints=place_intervals(ls[1:],r2-V,set(occ))
                        put(R-r2,'a',i,l,per); put(R-r1,'a',i,l,per)
                        for a,b in ints: emit_int(a,b)
                    cases[(typ,'p=0 s=1','one' if one else 'five')]+=1
    # passing on
    for j in range(len(order)-1):
        Sj,Sn=order[j],order[j+1]
        e1=e[j]//2
        for half in (e1,e[j]-e1):
            x=(1 if half>=0 else -1)*math.ceil(R/10)
            for diff in (half+x,-x):
                def f():
                    r=ri(0.1*R,0.9*R); r2=r-diff
                    if 0.1*R<=r2<=0.9*R and isopen(r) and isopen(r2) and used[r//V]<gmax and used[r2//V]+(r2//V==r//V)<gmax: return r,r2
                r,r2=trial(f)
                used[r//V]+=1; used[r2//V]+=1
                ex.append((r,'x',Sn,Sj)); ex.append((r2,'x',Sj,Sn))
    print(f" shorts={len(short)} lenders={len(lenders)} exchange rows={len(ex)} cases={dict(cases)}",file=log)
    return rows(A,B,cA,cB,tree,E,got,fam,part_of,plan,ex,R,N,Kt,V,Lfin,order,out,log)

def rows(A,B,cA,cB,tree,E,got,fam,part_of,plan,ex,R,N,Kt,V,Lfin,order,out,log):
    nodes,stretches,T1,T2,H=tree; m=len(stretches)
    # long pieces: id per T1 final piece
    uf=UF(); owner={}; kind={}
    strand=np.full(w,-1,dtype=np.int64)
    for i in range(m):
        for x in stretches[i][:2]:
            part,p,_=E[(i,x)]
            if part==1:
                r=uf.new(); owner[r]=i; kind[r]=('E',x); strand[p]=r
        for c in got[i]['arcs']:
            r=uf.new(); owner[r]=i; kind[r]='arc'
            for p in c['pos']: assert strand[p]<0; strand[p]=r
    assert (strand>=0).all()
    s0=A.side; a0=A.start; b1=A.A[1-s0]
    def rowstart(i): return (s0, a0+w*(i//2)) if i%2==0 else (1-s0, b1+w*(i//2))
    sR=s0^(R&1); _,ARow=rowstart(R); Aother=rowstart(R-1)[1]+w
    ob=B.side; A2=B.start; A2o=B.A[1-B.side]
    # output
    def lab(side,num): return np.where(side==0,num,N-num)
    def wr(codes):
        side=codes//BIG; num=codes%BIG
        out.write(lab(side,num).astype(np.int32).tobytes())
    for e in A.E: wr(e)
    for e in B.E:
        side=e//BIG; num=e%BIG
        same=side==ob
        g=np.where(same, ARow+A2+w-1-num, Aother+A2o-1-num)
        gs=np.where(same,sR,1-sR)
        out.write(lab(gs,g).astype(np.int32).tobytes())
    byrow=collections.defaultdict(list)
    per=collections.defaultdict(list)
    for x in ex: per[x[0]//V].append(x)
    idx=np.arange(w); buf=[]
    def flush():
        if buf: out.write(np.concatenate(buf).astype(np.int32).tobytes()); buf.clear()
    row=[0]
    def emit(p,pp):
        i=row[0]; s,a=rowstart(i); s2,a2=rowstart(i+1)
        x=a+p; y=a2+pp
        buf.append(np.stack([x if s==0 else N-x, y if s2==0 else N-y],1))
        if len(buf)>4000: flush()
    def plain(th):
        nonlocal strand
        emit(idx,th); new=np.empty_like(strand); new[th]=strand; strand=new; row[0]+=1
    def find(x): return uf.f(x)
    Pm=lambda x,n: int(((DIG[x]+n)%3)@POW)
    up=[(0,4),(0,5),(3,3),(3,7),(4,8),(5,6),(6,1),(7,2),(8,0)]
    down=[(1,3),(1,4),(2,5),(2,7),(4,8),(5,6),(6,0),(7,1),(8,2)]
    periods=sorted(per)
    for t in periods:
        start=t*V
        while row[0]<start: plain(P)
        assert row[0]==start
        xs=sorted(per[t]); assert len(xs)<=w//9
        # choose strands at period start
        cur=[find(int(x)) for x in strand]
        where=collections.defaultdict(list)
        for p,r in enumerate(cur): where[r].append(p)
        taken=set(); moves={}; info=[]
        byown=collections.defaultdict(list)
        for r in where:
            byown[(owner[r],kind[r]=='arc')].append(r)
        def arc_of(S):
            c=[r for r in byown[(S,True)] if r not in taken]
            if not c: raise Fail("no free arc for "+str(S))
            r=random.choice(c); taken.add(r); return r
        def special_of(S):
            c=[r for r in byown[(S,False)] if r not in taken]
            if not c: raise Fail("no special strand")
            r=random.choice(c); taken.add(r); return r
        for gi,(r,kd,S,D) in enumerate(xs):
            if kd in ('a','x'):
                four=[arc_of(D) for _ in range(4)]
            elif kd=='b': four=[special_of(S),arc_of(S),arc_of(D),arc_of(D)]
            elif kd=='r': four=[special_of(S),special_of(S),arc_of(D),arc_of(D)]
            else: four=[arc_of(S),arc_of(S),arc_of(D),arc_of(D)]
            back=r-1-(start+Kt)
            assert back>=1
            for loc,rid in zip((4,5,3,7),four):
                tpos=Pm(9*gi,back)//9*9+loc          # block at row r-1
                src=random.choice(where[rid])
                assert src not in moves
                moves[src]=Pm(tpos,-back)
            info.append((r,kd,S,D,four,gi))
        st=route(moves)
        if len(st)+2>Kt: raise Fail("track sorting too long")
        for th in pad(st,Kt): plain(th)
        stagesx=collections.defaultdict(list)
        for it in info:
            stagesx[it[0]-1].append((it,'up')); stagesx[it[0]].append((it,'down'))
        lastx=max(x[0] for x in xs)
        newids={}
        while row[0]<=lastx:
            i=row[0]
            if i not in stagesx: plain(P); continue
            ps=idx.copy(); th=P.copy(); done=set()
            # edges of this stage
            eu=[]; ev=[]; skip=np.zeros(w,bool); skipd=np.zeros(w,bool)
            newstrand=np.empty_like(strand); newstrand[P]=strand
            for (r,kd,S,D,four,gi),dr in stagesx[i]:
                hi_up=Pm(9*gi,i-(start+Kt))//9*9; hi_dn=Pm(9*gi,i+1-(start+Kt))//9*9
                skip[hi_up:hi_up+9]=True
                if dr=='up':
                    for (here,ab) in up: eu.append(hi_up+ab); ev.append(hi_dn+here)
                else:
                    for (here,bl) in down: eu.append(hi_up+here); ev.append(hi_dn+bl)
            keep=~skip
            newstrand=np.full(w,-1,dtype=np.int64); newstrand[P[keep]]=strand[keep]
            for (r,kd,S,D,four,gi),dr in stagesx[i]:
                hi_up=Pm(9*gi,i-(start+Kt))//9*9; hi_dn=Pm(9*gi,i+1-(start+Kt))//9*9
                if dr=='up':
                    node={}
                    for (here,ab) in up:
                        rid=find(int(strand[hi_up+ab]))
                        if ab in (4,5,3,7): assert rid==find(four[(4,5,3,7).index(ab)]),"wrong strand arrived"
                        if here in node:
                            a,b=find(node[here]),rid
                            assert a!=b,"cycle"
                            ka,kb=kind[a],kind[b]
                            uf.p[a]=b
                            if ka!='arc' and kb!='arc': kind[b]='done'
                            elif ka!='arc': kind[b]=ka; owner[b]=owner[a]
                            node[here]=b
                        else: node[here]=rid
                    for here in (4,5,6,7,8): newstrand[hi_dn+here]=node[here]
                    for here in (0,3): newstrand[hi_dn+here]=node[here]
                else:
                    n1=uf.new(); n2=uf.new(); kind[n1]='arc'; kind[n2]='arc'
                    if kd in ('a','x'): owner[n1]=S; owner[n2]=D
                    else: owner[n1]=D; owner[n2]=D
                    for (here,bl) in down:
                        rid= n1 if here==1 else n2 if here==2 else int(strand[hi_up+here])
                        newstrand[hi_dn+bl]=rid
            m_=keep
            allu=np.concatenate([idx[keep],np.array(eu)]); allv=np.concatenate([P[keep],np.array(ev)])
            assert len(allu)==w and len(set(allv.tolist()))>=w-4
            emit(allu,allv)
            # positions 0,3 after an 'up' stage carry joined pieces that end here (no edge down)
            strand=newstrand; row[0]+=1
            assert (strand[[p for p in range(w)]]>=-1).all()
        # after the period's last exchange every position is a strand again
        assert (strand>=0).all()
    flush()
    finalstart=R-Lfin
    while row[0]<finalstart: plain(P)
    assert row[0]==finalstart
    cur=[find(int(x)) for x in strand]
    where=collections.defaultdict(list)
    for p,r in enumerate(cur): where[r].append(p)
    byS=collections.defaultdict(lambda:{'arc':[],'E':[]})
    for r,ps in where.items():
        if kind[r]=='arc': assert len(ps)==2; byS[owner[r]]['arc'].append(ps)
        else: assert kind[r]!='done' and len(ps)==1,(kind[r],ps); byS[owner[r]]['E'].append((kind[r][1],ps[0]))
    moves={}; Harcpair=None
    for i in range(m):
        u,v=stretches[i][:2]
        ar=byS[i]['arc']; es=[p for _,p in sorted(byS[i]['E'],key=lambda x:str(x[0]))]
        cp=[[w-1-p for p in c['pos']] for c in got[i]['caps']]
        be=[w-1-E[(i,x)][1] for x in (u,v) if E[(i,x)][0]==2]
        ab=[x for x in (u,v) if E[(i,x)][0]==1]
        if part_of[i]==1 and plan.get(i)==('T1',0):
            assert not ar and not es and not cp; continue
        random.shuffle(ar); random.shuffle(cp)
        if part_of[i]==1:
            assert len(es)==2 and len(cp)==len(ar)+1,("T1 order",len(es),len(cp),len(ar))
            x=es[0]
            for j,c in enumerate(cp):
                moves[x]=c[0]
                if j<len(ar): moves[ar[j][0]]=c[1]; x=ar[j][1]
                else: moves[es[1]]=c[1]
        elif part_of[i]==2:
            assert len(be)==2 and len(ar)==len(cp)+1,("T2 order",len(be),len(ar),len(cp),plan.get(i))
            t=be[0]
            for j,a in enumerate(ar):
                moves[a[0]]=t
                if j<len(cp): moves[a[1]]=cp[j][0]; t=cp[j][1]
                else: moves[a[1]]=be[1]
        else:
            assert len(es)==1 and len(be)==1 and len(ar)==len(cp),("H order",len(ar),len(cp))
            x=es[0]
            for a,c in zip(ar,cp):
                moves[x]=c[0]; moves[a[0]]=c[1]; x=a[1]
            moves[x]=be[0]
        if ar: Harcpair=ar[0]
    assert len(moves)==w and len(set(moves.values()))==w
    def parity(mv):
        seen=set(); par=0
        for s in mv:
            if s in seen: continue
            x=s; n=0
            while x not in seen: seen.add(x); x=mv[x]; n+=1
            par^=(n-1)&1
        return par
    if parity(moves):
        a,b=Harcpair; moves[a],moves[b]=moves[b],moves[a]
    keys=list(moves)[:w-2]
    st=route({s:moves[s] for s in keys})
    st=pad(st,Lfin)
    for th in st: plain(th)
    assert row[0]==R
    for s in moves: pass
    flush()
    return True
