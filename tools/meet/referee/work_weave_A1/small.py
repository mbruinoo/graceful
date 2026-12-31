import itertools,sys
sys.path.insert(0,__file__.rsplit('/',1)[0])
from build import fan_edges, Ctx
# ---- Lemma 3: every branch-degree list with L<=8, every colouring, every z1,z2, every distribution, every choice
def parts(n,mx):
    if n==0: yield []; return
    for x in range(min(n,mx),0,-1):
        for r in parts(n-x,x): yield [x]+r
tot=0; kinds={}
for L in range(3,9):
    for pt in parts(L-2,L-2):
        br=len(pt)
        for bc in itertools.product((0,1),repeat=br):
            for n1 in range(L+1):            # leaves of colour 1 (leaves are interchangeable up to colour)
                leafcol=[1]*n1+[0]*(L-n1)
                seen=set()
                def rec_states():
                    for z1 in (0,1):
                        for z2 in (0,1):
                            cnt=[n1,L-n1]   # colour1, colour0
                            def take(c): return 0 if c==1 else 1
                            c=cnt[:]; c[take(z1)]-=1; c[take(z2)]-=1
                            if min(c)<0: continue
                            def dist(i,left1):
                                if i==br: yield (); return
                                total_left=sum(pt[i:])
                                for h1 in range(max(0,left1-(total_left-pt[i])),min(pt[i],left1)+1):
                                    for r in dist(i+1,left1-h1): yield (h1,)+r
                            for h in dist(0,c[0]): yield (z1,z2,h)
                def num(h,i,colour): return h[i] if colour==1 else pt[i]-h[i]
                def moves(st):
                    z1,z2,h=st
                    own=[num(h,i,bc[i]) for i in range(br)]
                    odd=[i for i in range(br) if own[i]%2]
                    out=[]
                    diff=[(u,v) for u in odd for v in odd if bc[u]!=bc[v]]
                    def shift(h,u,cu,v,cv):
                        # u gives a leaf of colour cu to v, v gives a leaf of colour cv to u
                        h=list(h); h[u]+=(cv==1)-(cu==1); h[v]+=(cu==1)-(cv==1); return tuple(h)
                    if diff:
                        return [(z1,z2,shift(h,u,bc[u],v,bc[v])) for u,v in diff]
                    for u in odd:
                        for v in odd:
                            if u!=v and bc[u]==bc[v] and pt[u]-own[u]>0:
                                out.append((z1,z2,shift(h,u,1-bc[u],v,bc[v])))
                    return out
                stack=list(rec_states())
                while stack:
                    st=stack.pop()
                    if st in seen: continue
                    seen.add(st)
                    nx=moves(st)
                    if nx: stack+=nx; continue
                    z1,z2,h=st
                    own=[num(h,i,bc[i]) for i in range(br)]
                    odd=[i for i in range(br) if own[i]%2]
                    # pairing: odd ones left over (same side, own only) or a single one
                    if len(odd)>=2:
                        assert len({bc[i] for i in odd})==1 and all(own[i]==pt[i] for i in odd),("pairing",pt,bc,st)
                    singles=[None] if len(odd)%2==0 else odd
                    for v in singles:
                        tot+=1
                        if v is None:
                            for p in odd: assert pt[p]%2   # d=p+2 odd
                            kinds['nov']=kinds.get('nov',0)+1; continue
                        c=bc[v]
                        if z1!=c or z2!=c:
                            assert own[v]>=1
                            kinds['zswap']=kinds.get('zswap',0)+1   # own-1 even, z' (own side) becomes the z
                            assert (own[v]-1)%2==0
                        elif pt[v]-own[v]>0:
                            assert (own[v]+1)%2==0; kinds['othswap']=kinds.get('othswap',0)+1
                        else:
                            assert own[v]==pt[v] and (pt[v]+1)%2==0; kinds['centre']=kinds.get('centre',0)+1
print("Lemma 3: end states",tot,kinds)
# ---- 2: fan, new last stage, caps
for q in [1,4,13,40,121,364,1093]:
    w=2*q+1
    E,start=fan_edges(q)
    off=[0]
    for i in range(2*q+1): off.append(off[-1]+i+1)
    def comps(upto):
        par=list(range(off[upto+1]))
        def f(a):
            while par[a]!=a: par[a]=par[par[a]]; a=par[a]
            return a
        for i,p,p2 in E:
            if i<upto:
                a,b=f(off[i]+p),f(off[i+1]+p2); assert a!=b; par[a]=b
        d={}
        for x in range(upto+1): d.setdefault(f(off[upto]+x),[]).append(x)
        return sorted(d.values())
    if q<=364:
        assert comps(2*q-1)==[[y,w-2-y] for y in range(q)]
        assert comps(2*q)==sorted([[q]]+[[q-i,q+i] for i in range(1,q+1)])
    pl=sorted(start[i]+p+start[i+1]+p2 for i,p,p2 in E)
    assert pl==list(range(2*q*(q+1)))
    k=0
    while 3**k<w:k+=1
    if 3**k==w:
        P=lambda p: sum(((p//3**j%3+1)%3)*3**j for j in range(k))
        assert P(q)==w-1 and sorted(x+P(x) for x in range(w) if x!=q)==list(range(q,3*q))
print("fan ok")
# ---- 3.2: every pair of odd degrees 3..2k-1
for k in range(3,9):
    w=3**k; q=(w-1)//2
    P=lambda p: sum(((p//3**j%3+1)%3)*3**j for j in range(k))
    for d1 in range(3,2*k,2):
        for d2 in range(3,2*k,2):
            r1,r2=q-4,q-1
            assert [r1//3%3,r1%3]==[0,0] and [r2//3%3,r2%3]==[1,0]
            ed={p:p for p in range(w)}; ed[r1+1]=r1; ed[r1+2]=r2
            lv=[r1+1,r1+2]
            for d,r in ((d1,r1),(d2,r2)):
                for j in range(2,2+(d-3)//2):
                    assert j<=k-1
                    for e in (-1,1): ed[r+e*3**j]=r; lv.append(r+e*3**j)
            assert len(set(lv))==len(lv) and r1 not in lv and r2 not in lv and len(lv)==d1+d2-4
            assert sorted(src+P(p) for p,src in ed.items())==list(range(q,3*q+1))
            deg={}
            for p,src in ed.items(): deg[src]=deg.get(src,0)+1
            assert deg[r1]==d1-1 and deg[r2]==d2-1 and all(l not in deg for l in lv)
print("3.2 ok")
