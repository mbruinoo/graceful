"""Own check (fresh reader): rows of weave_B 3-5, Lemmas T2 and S of spread_B. Written from the text only."""
import random, itertools
def dig(p,k): return [(p//3**j)%3 for j in range(k)]
def und(d): return sum(x*3**j for j,x in enumerate(d))
def P(k): return [und([(x+1)%3 for x in dig(p,k)]) for p in range(3**k)]
def ok(th):
    w=len(th); q=(w-1)//2
    return sorted(th)==list(range(w)) and sorted(p+t for p,t in enumerate(th))==list(range(q,3*q+1))
def stage(k,eps,j=None,dj=None):
    """directions eps; in direction j the direction dj[key] chosen for each line (key = position with digit j set to 0)"""
    out=[]
    for p in range(3**k):
        d=dig(p,k); e=list(eps)
        if j is not None: e[j]=dj[p-d[j]*3**j]
        out.append(und([(x+y)%3 for x,y in zip(d,e)]))
    return out
def translation(k,v,n):
    P1=stage(k,[1]*k); L=[P1]*(n-2)
    v=[(x-(n-2))%3 for x in v]
    a=[{0:1,1:-1,2:1}[x] for x in v]; b=[{0:-1,1:-1,2:1}[x] for x in v]
    return L+[stage(k,a),stage(k,b)]
def comp(L,w):
    r=list(range(w))
    for th in L: r=[th[x] for x in r]
    return r
def step(k,j,turn):
    """turn: dict line key -> 0,1,2. Two plain stages."""
    s=3**j; e1=[1]*k; e2=[-1]*k; d1={}; d2={}
    for p in range(3**k):
        if (p//s)%3: continue
        t=turn.get(p,0); a,b={0:(1,-1),1:(-1,-1),2:(1,1)}[t]
        d1[p]=a
        d=dig(p,k); p2=und([(x+1)%3 if i!=j else 0 for i,x in enumerate(d)])
        d2[p2]=b
    return [stage(k,e1,j,d1),stage(k,e2,j,d2)]
def matchings(adj,n):
    """3-regular bipartite multigraph, adj[y]=list of (y',strand); split in 3 perfect matchings"""
    adj=[list(a) for a in adj]; res=[]
    for _ in range(3):
        mr={}
        def aug(u,seen):
            for (v,s) in adj[u]:
                if v in seen: continue
                seen.add(v)
                if v not in mr or aug(mr[v][0],seen): mr[v]=(u,s); return True
            return False
        for u in range(n): assert aug(u,set())
        M={u:s for v,(u,s) in mr.items()}
        for u in range(n): adj[u]=[e for e in adj[u] if e[1]!=M[u]]
        res.append(M)
    return res
def layers(pi,k):
    """pi on 3^k -> list of (direction, permutation)"""
    if k==1: return [(0,list(pi))]
    w=3**k; n=w//3
    adj=[[] for _ in range(n)]
    for p in range(w): adj[p//3].append((pi[p]//3,p))
    col={}
    for c,M in enumerate(matchings(adj,n)):
        for y,s in M.items(): col[s]=c
    first=[p//3*3+col[p] for p in range(w)]
    sub=[]
    for c in range(3):
        m=[None]*n
        for p in range(w):
            if col[p]==c: m[p//3]=pi[p]//3
        sub.append(layers(m,k-1))
    mid=[]
    for t in range(len(sub[0])):
        assert len({sub[c][t][0] for c in range(3)})==1
        mid.append((sub[0][t][0]+1,[sub[p%3][t][1][p//3]*3+p%3 for p in range(w)]))
    last=[None]*w
    for p in range(w): last[pi[p]//3*3+col[p]]=pi[p]
    return [(0,first)]+mid+[(0,last)]
TAB=[('i',{2:1}),('j',{1:1}),('i',{1:1}),('j',{1:1}),('i',{1:2,2:2}),('j',{0:1})]
def three_cycle(k,x,y,z):
    """steps (j,turn) that carry x->y->z->x"""
    def key(p,j): return p-((p//3**j)%3)*3**j
    tok=[x,y,z]; g=[]
    def turn(i,j,to):
        t=(to-(tok[i]//3**j)%3)%3
        if t==0: return
        K=key(tok[i],j); g.append((j,{K:t}))
        for n in range(3):
            if key(tok[n],j)==K: tok[n]=K+(((tok[n]//3**j)%3+t)%3)*3**j
    d=[t%3 for t in tok]
    if len(set(d))==1: turn(1,0,(d[0]+1)%3); turn(2,0,(d[0]+2)%3)
    elif len(set(d))==2:
        a,b=[(a,b) for a,b in itertools.combinations(range(3),2) if d[a]==d[b]][0]; c=3-a-b
        i=a if key(tok[a],0)!=key(tok[c],0) else b
        turn(i,0,3-d[a]-d[c])
    assert len({t%3 for t in tok})==3
    for j in range(1,k):
        for i in (1,2): turn(i,j,(tok[0]//3**j)%3)
    K=key(tok[0],0); assert all(key(t,0)==K for t in tok)
    mid=[(0,{K:(tok[1]-tok[0])%3})]
    r=g+mid+[(j,{kk:(-t)%3 for kk,t in T.items()}) for j,T in reversed(g)]
    assert len(r)<=4*k+1
    return r
def sortS(pi,k):
    """Lemma S. returns list of plain stages, composed = pi (pi even)"""
    w=3**k; out=[]; cur=list(range(w))
    def do(j,T):
        nonlocal cur
        st=step(k,j,T); out.extend(st); cur=[st[1][st[0][x]] for x in cur]
    for j,pm in layers(pi,k):
        s=3**j; T={}; wait=set()
        for p in range(w):
            if (p//s)%3==0:
                im=[(pm[p+a*s]//s)%3 for a in range(3)]
                assert all(pm[p+a*s]-im[a]*s==p for a in range(3))
                for t in range(3):
                    r=[(a+t)%3 for a in range(3)]
                    if r==im: T[p]=t
                    if [{0:1,1:0,2:2}[x] for x in r]==im: T[p]=t; wait.add(p)
        do(j,T)
        for i in range(k):
            if i==j: continue
            u=3**i; shift={}
            for p in range(w):
                if (p//s)%3 or (p//u)%3: continue
                W=[b for b in range(3) if p+b*u in wait]
                if W==[] or W==[2]: continue
                if 0 in W and 1 in W: b0=0; tog=(0,1)
                elif 0 in W: b0=2; tog=(2,0)
                else: b0=1; tog=(1,2)
                shift[p]=b0
                for b in tog: wait^={p+b*u}
            for ty,am in TAB:
                T={}
                for p,b0 in shift.items():
                    for x,t in am.items():
                        if ty=='i': T[p+x*s]=t
                        else: T[p+((x+b0)%3)*u]=t
                do(i if ty=='i' else j,T)
        assert len(wait)<=1
    rho=[None]*w
    for p in range(w): rho[cur[p]]=pi[p]
    assert len([p for p in range(w) if rho[p]!=p])<=2*(2*k-1)
    n3=0
    while True:
        bad=[p for p in range(w) if rho[p]!=p]
        if not bad: break
        x=bad[0]; y=rho[x]; z=rho[y]
        if z==x: z=[p for p in bad if p not in(x,y)][0]
        for j,T in three_cycle(k,x,y,z): do(j,T)
        n3+=1
        c={x:y,y:z,z:x}; r2=[None]*w
        for p in range(w): r2[c.get(p,p)]=rho[p]
        rho=r2
    assert n3<=2*k-2 and cur==list(pi)
    assert len(out)<=40*k*k
    return out
def even(pi):
    seen=set(); s=0
    for p in range(len(pi)):
        c=0
        while p not in seen: seen.add(p); p=pi[p]; c+=1
        if c: s+=c-1
    return s%2==0
# --- special rows as edge lists: (here,below) per stage
def row51(k,a,b):
    w=3**k; q=(w-1)//2; p1=P(k); own={q+s*d for d in range(1,a//2+1) for s in(1,-1)}
    e1=[(q if p in own else p,p1[p]) for p in range(w)]+[(q,w+i) for i in range(b)]
    return [e1]+([[(p,p1[p-b]) for p in range(b,w+b)]] if b else [])
def row52(k,o1,o2):
    w=3**k; q=(w-1)//2; p1=P(k); r1,r2=q-4,q-1; g={q-3:r1,q-2:r2}
    for r,o in((r1,o1),(r2,o2)):
        for d in range(1,(o-1)//2+1):
            for s in(1,-1): assert r+s*9*d not in g; g[r+s*9*d]=r
    return [[(g.get(p,p),p1[p]) for p in range(w)]],g
def row53(k):
    w=3**k; q=(w-1)//2; p1=P(k)
    return [[(q,0)]+[(q+1+i,i) for i in range(q+1)]+[(i,q+2+i) for i in range(q)]+[(w,q+1)],[(p,p1[p-1]) for p in range(1,w+1)]]
UP=[(0,4),(0,5),(3,3),(3,7),(4,8),(5,6),(6,1),(7,2),(8,0)]
DN=[(1,3),(1,4),(2,5),(2,7),(4,8),(5,6),(6,0),(7,1),(8,2)]
def row54(k):
    w=3**k; q=(w-1)//2; p1=P(k)
    up=[(p,p1[p]) for p in range(9,w)]+[(a,q-4+h) for h,a in UP]
    dn=[(p,p1[p]) for p in range(w) if abs(p-q)>4]+[(q-4+h,w-9+b) for h,b in DN]
    return up,dn
def sums(e): return sorted(x+y for x,y in e)
if __name__=='__main__':
    random.seed(5)
    for k in(2,3,4,5):
        w=3**k; q=(w-1)//2; p1=P(k); assert ok(p1)
        for d in range(1,q+1): assert p1[q-d]-p1[q+d]==d
        n=m=0; lim=(3**(k-2)-1)//2
        for a in range(0,2*lim+1,2):
            for b in range(0,3**(k-2)):
                e=row51(k,a,b); n+=1
                assert sums(e[0])==list(range(q,3*q+b+1)) and sorted(y for _,y in e[0])==list(range(w+b))
                assert sum(x==q for x,_ in e[0])==1+a+b
                if b: assert sums(e[1])==list(range(q+b,3*q+b+1)) and all(y>=b for x,y in e[0] if x==q)
        if k>2:
            for o1 in range(1,2*lim+2,2):
                for o2 in range(1,2*lim+2,2):
                    (e,),g=row52(k,o1,o2); m+=1
                    assert sums(e)==list(range(q,3*q+1)) and len(g)==o1+o2
                    assert sum(x==q-4 for x,_ in e)==o1+1 and sum(x==q-1 for x,_ in e)==o2+1
        e=row53(k); assert sums(e[0])==list(range(q,3*q+3)); assert sums(e[1])==list(range(q+1,3*q+2))
        u,d=row54(k)
        for e in(u,d): assert sums(e)==list(range(q,3*q+1))
        assert sorted(x for x,_ in u)==list(range(w))==sorted(y for _,y in d)
        deg=[0]*w
        for _,y in u: deg[y]+=1
        for x,_ in d: deg[x]+=1
        assert deg==[2]*w
        T=0
        for v in (itertools.product(range(3),repeat=k) if k<5 else [[random.randrange(3) for _ in range(k)] for _ in range(20)]):
            for nn in(2,3,4,7):
                L=translation(k,list(v),nn); assert len(L)==nn and all(ok(t) for t in L)
                assert comp(L,w)==[und([(x+y)%3 for x,y in zip(dig(p,k),v)]) for p in range(w)]; T+=1
        mx=0; cnt={2:200,3:60,4:12,5:3}[k]
        for _ in range(cnt):
            pi=list(range(w)); random.shuffle(pi)
            if not even(pi): pi[0],pi[1]=pi[1],pi[0]
            L=sortS(pi,k); assert all(ok(t) for t in L) and comp(L,w)==pi; mx=max(mx,len(L))
        print(f"w={w}: digit identity all; rows 5.1 {n}, 5.2 {m}, 5.3, 5.4 right; translations {T}; Lemma S {cnt} permutations, most stages {mx} (bound {40*k*k})",flush=True)
