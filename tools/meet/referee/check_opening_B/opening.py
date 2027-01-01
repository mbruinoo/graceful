"""Lemma O2 on real trees: the three routes, rebuilt from notes/proofs/opening_B.md only, then checked from the tree's own edges.
Small constants: L=32, site step 8, LAM=3 (true 64*LAM branch nodes per path in route C).  Then the order of the finish (part 2).
Usage: python3 opening.py"""
import random, bisect
from collections import deque
L=32; STEP=8; LAM=3

class Tree:
    def __init__(s): s.adj=[[]]
    def add(s,u): s.adj.append([u]); s.adj[u].append(len(s.adj)-1); return len(s.adj)-1

def base(rng,n,odd):
    """random tree; odd: all degrees 1 or 3"""
    t=Tree(); leaves=[t.add(0) for _ in range(3)]
    while len(t.adj)<n:
        i=rng.randrange(len(leaves)); u=leaves[i]; leaves[i]=leaves[-1]; leaves.pop()
        k=2 if odd else rng.choice((1,2,2,3))
        leaves+=[t.add(u) for _ in range(k)]
    return t,leaves

def hubs(rng,t,leaves,sizes,kind):
    out=[]
    for m in sizes:
        u=leaves.pop(rng.randrange(len(leaves))); out.append(u)
        for _ in range(m):
            c=t.add(u)
            if kind=='rich': t.add(c); t.add(c)
            if kind=='far':                       # neighbour c, then z (a centre), then bushes: many balls around one node
                t.add(c); z=t.add(c)
                for _ in range(2):
                    y=t.add(z); t.add(y); t.add(y)
    return out

def near(adj,src,r,busy):
    d={v:0 for v in src}; q=deque(src)
    while q:
        v=q.popleft()
        if d[v]==r: continue
        for w in adj[v]:
            if w not in d and w not in busy: d[w]=d[v]+1; q.append(w)
    return d

def put_sites(adj,chosen):
    """number of each site, in units of STEP"""
    num={}; lens=set(); cnt={}
    def put(v):
        nb=[num[w] for w in adj[v] if w in num]; i=len(num); a=0; u=set(num.values())
        while a in u or any(abs(a-b) in lens for b in nb) or (len(nb)==2 and abs(a-nb[0])==abs(a-nb[1])): a+=1
        assert len(nb)<=2 and a<=max(0,5*i-3)
        for b in nb: lens.add(abs(a-b))
        num[v]=a
        for w in adj[v]: cnt[w]=cnt.get(w,0)+1
    forced=0
    for v in chosen:
        if v in num: continue
        put(v); todo=[v]
        while todo:
            for w in adj[todo.pop()]:
                if w not in num and cnt[w]>=2:
                    assert cnt[w]==2; put(w); todo.append(w); forced+=1
    assert forced<max(1,len(num)-forced)
    return num

def alternate(F,E):
    out=[]
    for r in range(max(len(F),len(E))): out+=F[r:r+1]+E[r:r+1]
    return out

class Placed:
    def __init__(s,N): s.N=N; s.pos={}; s.used={}
    def left(s,v,a):
        assert v not in s.pos and a not in s.used and 0<=a<=s.N,(v,a); s.pos[v]=a; s.used[a]=v
    def right(s,v,b): s.left(v,s.N-b)

def components(adj,out):
    comp=[-1]*len(adj); C=[]
    for v in range(len(adj)):
        if comp[v]>=0 or v in out: continue
        comp[v]=len(C); q=[v]
        for a in q:
            for b in adj[a]:
                if comp[b]<0 and b not in out: comp[b]=len(C); q.append(b)
        C.append(q)
    return comp,C

def route_AB(rng,adj,g,S,E,route,even,K1,nf):
    n=len(adj); N=n-1; busy={v for v in range(n) if len(adj[v])>g}
    comp,C=components(adj,busy); out=[0]*len(C)
    for b in busy:
        for w in adj[b]:
            if w not in busy: out[comp[w]]+=1
    touching={w for b in busy for w in adj[b] if w not in busy}
    goods={w for w in touching if out[comp[w]]==1}
    nonfeed={comp[v] for v in E if v not in busy}|{c for c in range(len(C)) if len(C[c])>K1}
    centres=[]
    if route=='B':
        W=[v for v in range(n) if len(adj[v])>1 and v not in busy and v not in touching]
        W0=[v for v in W if not any(w in touching for w in adj[v])]; rng.shuffle(W0); taken=set()
        for v in W0:
            if v in taken: continue
            centres.append(v); taken.update(near(adj,[v],9,busy))
            if len(centres)>=S//8: break
        nc={comp[c] for c in centres}
        usable=lambda b:[w for w in adj[b] if w in goods and comp[w] not in nonfeed and comp[w] not in nc]
    else:
        usable=lambda b:[w for w in adj[b] if w in goods and comp[w] not in nonfeed and len(adj[w])>1 and len(adj[w])**3<=g]
    us={b:usable(b) for b in nf}; F=[]; tot=0
    for b in sorted(nf,key=lambda b:rng.random()):
        F.append(b); tot+=len(us[b])
        if tot>=(3*S if route=='A' else 1.3*S): break
    assert tot>=1.2*S,(tot,S)
    num=put_sites(adj,alternate(F,E)); site=set(num)
    F.sort(key=lambda b:num[b])
    for r,b in enumerate(F): assert num[b]<=20*r
    balls=[]; P=Placed(N); fedcomps=set()
    if route=='B':
        nb=[v for v in site if v not in busy]
        bad=near(adj,nb,4,busy); centres=[c for c in centres if c not in bad]
        far=near(adj,centres+nb,12,busy); start=None
        W1={v for v in W0 if v not in far}
        for v in range(n):
            z=[w for w in adj[v] if w in W1]
            if len(z)>=2:
                q3=v; q2,q4=z[:2]; q1=[w for w in adj[q2] if w!=q3][0]; r=[w for w in adj[q4] if w!=q3]
                if even: assert len(r)>=2
                start=True; break
        assert start,'no start'
        for b in F: us[b]=[w for w in us[b] if comp[w]!=comp[q3]]
        if even:
            X=2; P.left(q1,3); P.right(q2,0); P.left(q3,0); P.right(q4,1); P.left(r[0],1); sp=[r[1]]; n0=q4; core={q1,q2,q3,q4,r[0],r[1]}
        else:
            X=1; P.right(q2,1); P.left(q3,0); P.right(q4,0); P.left(r[0],2); sp=[q1]; n0=q2; core={q1,q2,q3,q4,r[0]}
        balls.append((core|{w for c in core for w in adj[c]},core)); v0=2
        vs=[1]; spare=[sp]; node=[n0]
    else: X=0; v0=0
    Y=S-X
    for v in site: P.left(v,X+STEP*num[v])
    bounds=[]; y=v0
    for b in F: bounds.append(y); y+=len(us[b])
    assert y>=Y
    who=lambda y:bisect.bisect_right(bounds,y)-1
    p=lambda y:X+STEP*num[F[who(y)]]
    jumps=[]; fresh={}; rich={}; usedj=set(); cen=centres[:]
    def newcentre(v,y): P.right(v,y); balls.append((set(near(adj,[v],2,busy)),{v}|set(adj[v])))
    it=[iter(us[b]) for b in F]; prev=p(v0); stop=False; nj=0
    for y in range(v0,Y):
        r=who(y); py=p(y)
        if route=='B' and y%L==0 and not stop:
            i=y//L; win=range(y,y+L//4)
            if win[-1]>=Y or any(v+p(v)>=S for v in win): stop=True
            else:
                vj=vs[3*i//4]; ok=[v for v in win if v+p(v)-vj not in P.used]
                assert len(ok)>=L//4-7; v=rng.choice(ok); P.left(spare[3*i//4].pop(),v+p(v)-vj)
                c=cen.pop(); vs.append(v); spare.append(adj[c][:2]); node.append(c); fresh[v]=c
        for h in range(y+prev,min(S,y+py)):                    # jump
            nj+=1; done=False
            if route=='B':
                top=bisect.bisect_right(vs,y//2)-1; I=[i for i in range(1,top+1) if i%3 and i not in usedj]; rng.shuffle(I)
                for i in I:
                    a=h-vs[i]; q=bisect.bisect_left(jumps,a-L+1)
                    if a in P.used or (q<len(jumps) and jumps[q]<a+L): continue
                    usedj.add(i); P.left(spare[i].pop(),a); bisect.insort(jumps,a); done=True; break
            else:
                for _ in range(5000):
                    u=rng.randint(0,y//2)
                    if u in usedj or h-u in P.used: continue
                    usedj.add(u); c=rich[u]; P.left([w for w in adj[c] if w!=F[who(u)]][0],h-u); done=True; break
            assert done,('no payer',y,h)
        prev=py
        if y+py>=S:                                             # filler
            if route=='B': newcentre(cen.pop(),y)
            else:
                c=next(it[-1]); P.right([w for w in adj[c] if w!=F[-1]][0],y); fedcomps.add(comp[c])
        elif y in fresh: newcentre(fresh[y],y)
        else:
            c=next(it[r]); P.right(c,y); fedcomps.add(comp[c]); rich[y]=c
    if route=='B': offers=[(node[i],spare[i][-1]) for i in range(1,len(vs)) if i%3 and vs[i]<S/5 and i not in usedj]
    else: offers=[(rich[u],[w for w in adj[rich[u]] if w!=F[who(u)]][0]) for u in range(S//5) if u not in usedj]
    return P,X,Y,num,balls,[set(C[c]) for c in fedcomps],offers,busy,nj

def route_C(rng,adj,ell,t,E):
    """no busy node: F is the whole tree here"""
    n=len(adj); N=n-1; num=put_sites(adj,E); site=set(num)
    par=[-1]*n; order=[0]; seen=[False]*n; seen[0]=True
    for v in order:
        for w in adj[v]:
            if not seen[w]: seen[w]=True; par[w]=v; order.append(w)
    bad=set(near(adj,list(site),4,())); paths=[]; B=64*LAM
    cand=[v for v in range(n) if len(adj[v])>2]; rng.shuffle(cand)
    for a in cand:
        up=[a]
        while len(up)<ell+2 and par[up[-1]]>=0: up.append(par[up[-1]])
        if len(up)<ell+2: continue
        for s in (0,1):
            path=up[s:s+ell]; br=[i for i in range(0,ell//20,2) if len(adj[path[i]])>2][:B]
            if len(br)>=B: break
        else: continue
        if any(v in bad for v in path): continue
        paths.append((path,br)); bad.update(near(adj,path,9,()))
        if len(paths)==t: break
    assert len(paths)==t,len(paths)
    lam=ell//2; X=lam*t; P=Placed(N); spare={}
    for i,(path,br) in enumerate(paths):
        on=set(path)
        for s in br: spare[lam*i+s//2]=(path[s],[w for w in adj[path[s]] if w not in on][0])
    pool=sorted(spare); free=set(pool)
    for v in site: P.left(v,X+STEP*num[v])
    tg=[]; U=0; right=set(); x=y=0; P.left(paths[0][0][0],0)
    def sep(h):
        nonlocal U
        assert h>=ell-1 and U<=4*h/ell
        I=[u for u in pool if u<=h/4 and u in free]; rng.shuffle(I)
        for u in I:
            r=h-u; q=bisect.bisect_left(tg,r-LAM+1)
            if q<len(tg) and tg[q]<r+LAM: continue
            assert r>y and r not in right and u<=x; free.discard(u); right.add(r); bisect.insort(tg,r); P.right(spare[u][1],r); U+=1; return
        raise AssertionError('no choice')
    while True:
        i,s=divmod(x,lam)
        if y in right: sep(x+y); y+=1; continue
        right.add(y); P.right(paths[i][0][2*s+1],y)
        if x==X-1: break
        if s==lam-1: P.left(paths[i+1][0][0],x+1); sep(x+1+y)
        else: P.left(paths[i][0][2*s+2],x+1)
        x+=1; y+=1
    Y=y; S=X+Y; assert (ell-1)*t<=S<=1.1*ell*t
    balls=[(set(near(adj,p,2,())),set(p)|{w for v in p for w in adj[v]}) for p,_ in paths]
    return P,X,Y,num,balls,[],[spare[u] for u in free if u<S/5],set(),U

def check(name,adj,res,E,even,C=12):
    P,X,Y,num,balls,fed,offers,busy,nj=res
    n=len(adj); N=n-1; S=X+Y; pos=P.pos; site=set(num); M=N-S; used=P.used
    assert all(a in used for a in range(X)) and all(N-b in used for b in range(Y))                     # 1
    longs=[]; low=[]
    for v in pos:
        for w in adj[v]:
            if w in pos and w>v:
                (low if v in site and w in site else longs).append(abs(pos[v]-pos[w]))
    assert sorted(longs)==list(range(N-S+1,N+1)) and len(set(low))==len(low) and all(d<S for d in low)  # 2
    il=sorted(a-X for a in used if X<=a<=N//2); ir=sorted(M-(a-X) for a in used if N//2<a<=N-Y)
    slope=[max([(k+1-C)/(a+1) for k,a in enumerate(q)]+[0]) for q in (il,ir)]
    assert slope[0]<=5/L+1/STEP and slope[1]<=1/LAM                                                    # 3
    assert len({v for v,_ in offers})==len(offers)
    rng=random.Random(1); worst=1
    for v,s in offers: assert s not in pos and [w for w in adj[s] if w in pos]==[v]
    for j in [0,1,S//10]+[rng.randint(0,S//10) for _ in range(60)]:
        k=0; d=N-S-j
        for v,s in offers:
            a=pos[v]; k+=(a-d if a>N//2 else a+d) not in used
        worst=min(worst,k/len(offers))
    assert worst>=.5                                                                                     # 4
    assert all(pos[v]==X+STEP*num[v] for v in site) and 0 in num.values() and set(E)<=site               # 5
    for j,v in enumerate(E,1): assert num[v]<=20*j                                                       # 6
    if even: assert all(pos[v]%2==0 for v in site) and all(len(adj[v])%2 or v in site for v in range(n)) # 7
    own={}                                                                                               # 8
    for i,(b,core) in enumerate(balls):
        for v in b: assert v not in own and v not in busy and v not in site; own[v]=i
    for i,(b,core) in enumerate(balls):
        for v in b:
            for w in adj[v]: assert w in b or (v not in core and own.get(w,i)==i)
            if v in pos: assert v in core
    infed={v:i for i,f in enumerate(fed) for v in f}
    for f in fed:
        e=[w for v in f for w in adj[v] if w not in f]; assert len(e)==1 and e[0] in site and not f&site
    assert all(v in site or (v in own) != (v in infed) for v in pos)
    assert all(v in site or sum(w in site for w in adj[v])<=1 for v in range(n))
    print(f'{name}: n={n} S={S} X={X} sites {len(site)} jumps/separate {nj} balls {len(balls)} fed {len(fed)} Q={len(offers)} worst share {worst:.2f} slopes {slope[0]:.3f} {slope[1]:.3f}: items 1-8 ok',flush=True)
    return own,infed

def finish(rng,adj,res,own,infed):
    """part 2, section 8: random missed pieces, saved node, D, and what each step sees."""
    P,X,Y,num,balls,fed,offers,busy,nj=res; n=len(adj); site=set(num); placed=set(P.pos)
    rest=set(own)|set(infed)|site; comp,Cm=components(adj,rest); miss={i for i in range(len(Cm)) if rng.random()<.5}
    big=max(range(len(Cm)),key=lambda i:len(Cm[i])); miss.add(big)                 # the piece with many balls around
    s=rng.choice(rng.choice(Cm)); miss.add(comp[s]); U={v for i in miss for v in Cm[i]}-{s}
    placed|={v for i,c in enumerate(Cm) if i not in miss for v in c}
    for v,w in rng.sample(offers,len(offers)//10):                                 # step 1
        assert [u for u in adj[w] if u in placed]==[v]; placed.add(w)
    cnt={}; D=set(); q=list(own)
    while q:
        for w in adj[q.pop()]:
            if w in U:
                cnt[w]=cnt.get(w,0)+1
                if cnt[w]==2: D.add(w); q.append(w)
    danger=max([sum(u in own for u in adj[v]) for v in U]+[0])
    assert len(D)<max(1,len(balls)); w_=[0]*4
    def grow(A,k):
        A=set(A)
        while A:
            q=[A.pop()]
            for v in q:
                w_[k]=max(w_[k],sum(u in placed for u in adj[v])); placed.add(v)
                for u in adj[v]:
                    if u in A: A.discard(u); q.append(u)
    grow(D,0); grow([v for v in own if v not in placed],1); grow(U-D,2)
    for f in fed:                                                                  # from the node at the feeder
        r=[v for v in f if any(w in site for w in adj[v])][0]; q=[r]; seen={r}
        for v in q:
            if v not in placed: w_[3]=max(w_[3],sum(u in placed for u in adj[v])); placed.add(v)
            for u in adj[v]:
                if u in f and u not in seen: seen.add(u); q.append(u)
    assert w_[0]<=2 and w_[2]<=3 and w_[3]<=3 and n-len(placed)==1 and all(u in placed for u in adj[s])
    return (len(D),danger,*w_)

def many(rng,n,k): return [rng.randrange(n) for _ in range(k)]

if __name__=='__main__':
    H='   finish (|D|, ball nodes next to one missed node, most placed seen by: D, balls, other unplaced, fed):'
    for seed in range(3):
        rng=random.Random(seed)
        for even in (False,True):
            t,lv=base(rng,150000,even); S=30000
            F=hubs(rng,t,lv,[13000,13500,13700,14001],'leaf'); big=hubs(rng,t,lv,[16000],'leaf'); hubs(rng,t,lv,[80]*40,'far')
            n=len(t.adj); adj=t.adj
            E=[v for v in range(n) if len(adj[v])%2==0]+big if even else big+many(rng,150000,6)
            E=sorted(set(E),key=lambda v:-len(adj[v]))
            res=route_AB(rng,adj,60,S,E,'B',even,200,F)
            o=check(f'B start {2 if even else 1}',adj,res,E,even)
            print(H,[finish(rng,adj,res,*o) for _ in range(3)],flush=True)
        t,lv=base(rng,40000,False); F=hubs(rng,t,lv,[7000+300*i for i in range(9)],'rich'); big=hubs(rng,t,lv,[24000,23000,22000],'leaf')
        adj=t.adj; E=sorted(set(big+many(rng,40000,5)),key=lambda v:-len(adj[v]))
        res=route_AB(rng,adj,60,20000,E,'A',False,200,F); o=check('A',adj,res,E,False)
        print(H,[finish(rng,adj,res,*o) for _ in range(2)],flush=True)
        t=Tree(); cur=0; ell=20*(2*64*LAM+2)*2
        for _ in range(ell*16):                                                    # route C: a long comb
            cur=t.add(cur)
            for _ in range(rng.choice((1,1,1,2))): t.add(cur)
        adj=t.adj; E=sorted(set(many(rng,len(adj),5)),key=lambda v:-len(adj[v]))
        res=route_C(rng,adj,ell,8,E); o=check('C',adj,res,E,False)
        print(H,[finish(rng,adj,res,*o) for _ in range(2)],flush=True)
