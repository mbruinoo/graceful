"""Referee A: the whole reserve of SWITCHES section 3 (three pieces) on a small case, built from the definition.
For EVERY way to take h elements of F away in each part, check an exact matching by plain bookkeeping."""
import random, itertools, sys
def hopcroft(adj,nr):
    mt=[-1]*nr
    def aug(u,seen):
        for v in adj[u]:
            if v in seen: continue
            seen.add(v)
            if mt[v]<0 or aug(mt[v],seen): mt[v]=u; return True
        return False
    for u in range(len(adj)):
        if not aug(u,set()): return None
    return {mt[v]:v for v in range(nr) if mt[v]>=0}
def template(h,rng,deg):
    # X=3h ; right side 0..2h-1 = Y*, 2h..4h-1 = Z
    while True:
        adj=[rng.sample(range(4*h),deg) for _ in range(3*h)]; good=True
        for R in itertools.combinations(range(2*h,4*h),h):
            if hopcroft([[v for v in a if v not in R] for a in adj],4*h) is None: good=False;break
        if good: return adj
def run(h,N,den,deg,seed):
    rng=random.Random(seed)
    S=[{v for v in range(N+1) if rng.random()<den} for _ in range(2)]+[{l for l in range(1,N//2+1) if rng.random()<den}]
    ev=[[v for v in s if v%2==0] for s in S]
    used=[set(),set(),set()]
    def take(p,v): assert v in S[p] and v not in used[p]; used[p].add(v)
    F=[[],[],[]]
    for p in range(3):
        for v in rng.sample(ev[p],2*h): take(p,v);F[p].append(v)
    pieces=[]
    for p in range(3):
        adj=template(h,rng,deg); right=[]
        for v in rng.sample([v for v in ev[p] if v not in used[p]],2*h): take(p,v);right.append(v)
        right+=F[p]; xs=[]; sw={}
        o=[q for q in range(3) if q!=p]
        for x,nb in enumerate(adj):
            while True:
                b=[None]*3
                for q in o: b[q]=rng.choice(ev[q])
                if any(b[q] in used[q] for q in o): continue
                new=[{b[q]} if q!=p else set() for q in range(3)]; ok=True; trip=[]
                for r in nb:
                    b2=list(b);b2[p]=right[r];a,y,z=b2
                    a1=(a+y-z)//2;y2=(a+y+z)//2
                    if a1==a or y2==y or a1 not in S[0] or y2 not in S[1] or a1 in used[0] or y2 in used[1] or a1 in new[0] or y2 in new[1]: ok=False;break
                    new[0].add(a1);new[1].add(y2);trip.append((r,a,y,z,a1,y2))
                if ok: break
            for q in range(3):
                for v in new[q]: take(q,v)
            xs.append(b)
            for (r,a,y,z,a1,y2) in trip:
                while True:
                    t=rng.randint(-N,N); y1=a1-t;a2=y-t;l1=abs(t);l2=abs((z-y+a)//2+t)
                    if l1!=l2 and y1 in S[1] and a2 in S[0] and l1 in S[2] and l2 in S[2] and y1 not in used[1] and a2 not in used[0] and l1 not in used[2] and l2 not in used[2]: break
                take(1,y1);take(0,a2);take(2,l1);take(2,l2)
                sw[x,r]=([(a1,y1),(a2,y2)],[(a,y1),(a2,y),(a1,y2)])
        pieces.append((adj,xs,sw,right))
    assert len({len(u) for u in used})==1
    assert sum(map(sum,used))%2==0
    n=0; combos=list(itertools.combinations(range(2*h),h))
    for R in itertools.product(combos,repeat=3):
        M=[]
        for p in range(3):
            adj,xs,sw,right=pieces[p]; gone={2*h+i for i in R[p]}
            m=hopcroft([[v for v in a if v not in gone] for a in adj],4*h)
            for (x,r),(wo,wi) in sw.items(): M+= wi if m[x]==r else wo
        rest=[used[p]-{F[p][i] for i in R[p]} for p in range(3)]
        got=[sorted(a for a,y in M),sorted(y for a,y in M),sorted(abs(a-y) for a,y in M)]
        assert got==[sorted(r) for r in rest]; n+=1
    print("h",h,"N",N,"degree",deg,"reserve per part",len(used[0]),": all",n,"removals finish exactly")
run(1,4000,.8,3,1);run(2,20000,.8,4,2);run(3,40000,.8,4,3)
