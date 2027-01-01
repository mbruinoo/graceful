"""Section 5/6: (a) Lemma 4 with its true constant: omitted branches and suppressed nodes put back;
(b) three columns with varying spacing, holes repaired, margins filled, with small mu and S."""
import random
from collections import Counter, defaultdict

def restore(rng,nold,I,I0):
    """old nodes: coordinates 4Z, |p|<=I/2, ends of shortened edges at b, others at a or b. returns number of restored nodes"""
    coord={}; ref={}; ch=defaultdict(list); new=[]; cnt=[0]
    vals=rng.sample([x for x in range(-I//2//4,I//2//4+1) if x],nold)
    for i,x in enumerate(vals): coord[i]=4*x; ref[i]='b' if i%4<2 else rng.choice('ab')
    coord[nold]=0; ref[nold]=rng.choice('ab'); nid=[nold+1]
    def branch(size):
        """random rooted branch: list of parents, root has parent None"""
        return [None]+[rng.randrange(max(0,i-rng.choice((1,3,9))),i) for i in range(1,size)]
    def hang(v):
        B=branch(rng.randrange(1,25)); ids=[]
        for p in B: ids.append(nid[0]); nid[0]+=1; ch[v if p is None else ids[p]].append(ids[-1])
    short=[]
    for i in range(0,nold-1,4): short.append((i,i+1,rng.randrange(1,4)))
    chains=[]
    for a,b,m in short:
        C=[nid[0]+i for i in range(12*m)]; nid[0]+=12*m; chains.append((a,b,C))
        for c in C:
            if rng.random()<.3: hang(c)
    def height(v): return 1+max((height(c) for c in ch[v]),default=-1)
    for v in range(nold+1):
        for _ in range(rng.randrange(0,4)): hang(v)
        if len(ch[v])%2 and coord[v]:
            c=next((c for c in ch[v] if height(c)<=1),None)
            if c is not None:                       # kept in the smaller tree, so removed here
                ch[v].remove(c); st=[c]
                while st: K=ch.pop(st.pop(),[]); st+=K
    n=sum(len(C) for _,_,C in chains)+sum(len(K) for K in ch.values()); Z=10**7*(n+I+1)
    forb=set(rng.randrange(I,Z) for _ in range(I//2))|set(range(I,I+I//2)); free=[]; depths=set(); lens=[]
    fset=set(); bad=set()
    for f in forb: bad|={f,2*f,4*f}
    def ok(F):
        A=[abs(x) for x in F]
        if any(not 4*I<a<=Z or a in bad for a in A): return False
        for i,a in enumerate(A):
            for b in(a,2*a,4*a): 
                if b in fset or b in A[:i]: return False
            for k in(2,4):
                if a%k==0 and (a//k in fset or a//k in A[:i]): return False
        fset.update(A); return True
    def pick(sgn,forms):
        for _ in range(1000):
            s=sgn*4*rng.randrange(1,Z//256)
            if ok(forms(s)): return s
        raise RuntimeError
    def put(v,x): assert x and abs(x)<=Z and abs(x)>=I and abs(x) not in depths and abs(x) not in forb; coord[v]=x; depths.add(abs(x)); ref[v]='a' if x>0 else 'b'
    sg=lambda p:1 if p>0 else -1
    lab=lambda v,Q:(Q if ref[v]=='b' else 0)+coord[v]
    edges=[]; restored=[]
    for a,b,C in chains:
        L=[a]+C+[b]; lo,hi=0,len(L)-1; old=abs(coord[a]-coord[b])
        while hi-lo>1:
            U,V=coord[L[lo]],coord[L[hi]]
            s=pick(sg(U),lambda s:[s,U-s,U-2*s,7*s,U-9*s,U-16*s,3*s,V-3*s,V-6*s,5*s,V-11*s,V-16*s])
            for k,x in enumerate([s,U-s,U-2*s,7*s,U-9*s,U-16*s]): put(L[lo+1+k],x)
            for k,x in enumerate([3*s,V-3*s,V-6*s,5*s,V-11*s,V-16*s]): put(L[hi-1-k],x)
            lo+=6; hi-=6
        edges+=list(zip(L,L[1:])); restored.append((L[lo],L[hi],old))
    todo=[v for v in coord]
    while todo:
        v=todo.pop(); K=list(ch[v]); p=coord[v]
        edges+=[(v,c) for c in K]; todo_new=list(K)
        if p==0:
            for c in K: put(c,pick(rng.choice((1,-1)),lambda x:[x]))
        else:
            if len(K)%2:
                c=max(K,key=height); K.remove(c)
                if height(c)>=2:
                    d=max(ch[c],key=height); e=ch[d][0]; 
                    x=pick(sg(p),lambda x:[x,p-x,p-2*x]); put(c,x); put(d,p-x); put(e,p-2*x)
                    ch[c].remove(d); ch[d].remove(e); edges+=[(c,d),(d,e)]; todo_new+=[d,e]
                else: assert p%2==0; put(c,p//2)
            for i in range(0,len(K),2):
                x=pick(sg(p),lambda x:[x,p-x]); put(K[i],x); put(K[i+1],p-x)
        todo+=todo_new
    Q=4*(Z+7); allL=Counter(abs(lab(u,Q)-lab(v,Q)) for u,v in edges)
    for u,v,old in restored: assert abs(lab(u,Q)-lab(v,Q))==old; allL[old]-=1
    allL=+allL; assert len(depths)==n and max(allL.values())==1
    assert sorted(min(x,Q-x) for x in allL)==sorted(depths)
    return n

def columns(rng,S,mu,I,Zlen,spread):
    """one residue, v-coordinates (S here is S/4 of the text). places (side, v), v in [I,V]; d=1 mod 12"""
    d0=12*rng.randrange(S//400,S//300)+1; Z=I+Zlen; V=Z+S
    bases=[v for v in range(I,Z+1) if v%3==0]; ds=sorted(rng.choice(range(d0,d0+spread,12)) for _ in bases)
    T=[(v,v+d,v+2*d) for v,d in zip(bases,ds)]; flat=[x for t in T for x in t]; cov=set(flat); assert len(cov)==len(flat) and max(cov)<=V
    holes=[y for y in range(I+2*S,V-2*S) if y not in cov]; lent={}; dist=set()
    for y in holes:
        k=next(k for k,(x,_,_) in enumerate(T) if y<=x<=y+mu and k not in lent and x-y not in dist)
        lent[k]=y; dist.add(T[k][0]-y)
    forb=set(holes)|{x for k in lent for x in T[k]}
    free={v:(['L','H'] if v in forb or rng.random()<.6 else None) for v in range(I,V+1)}
    fin={v:f or [rng.choice('LH')] for v,f in free.items()}; fou={v:f or [rng.choice('LH')] for v,f in free.items()}
    ui=set(); uo=set(); don=Counter(); grp=defaultdict(Counter)
    def leaf(a,b,who):
        (sa,j),(sb,l)=a,b; assert sa in fin[j] and sb in fou[l] and a not in ui and b not in uo
        ui.add(a); uo.add(b); who['low' if sa==sb else 'high', j-l if sa=='L' else l-j]+=1
    for k,(a,b,c) in enumerate(T):
        d=ds[k]; g=Counter()
        if k in lent:
            y=lent[k]
            for s in 'LH':
                leaf((s,y),(s,a),don); leaf((s,a),(s,y),don); leaf((s,b),(s,c),g); leaf((s,c),(s,b),g)
        else:
            X=[(s,v) for v in(a,b,c) for s in fin[v]]; Y=[(s,v) for v in(a,b,c) for s in fou[v]]; M=max(len(fin[v]) for v in(a,b,c))
            for i,x in enumerate(X): leaf(x,Y[(i+M)%len(Y)],g)
        assert sum(g.values())<=6 and all(abs(o) in(d,2*d) for _,o in g)
    assert all(v<=2 for v in don.values()) and all(abs(o)<=mu for _,o in don)
    iv=0
    for A,B in((I,I+2*S),(V-2*S,V+1)):
        for s in range(A,B,mu+1):
            R=range(s,min(s+mu+1,B)); X=[(c,v) for v in R for c in fin[v] if (c,v) not in ui]; Y=[(c,v) for v in R for c in fou[v] if (c,v) not in uo]
            assert len(X)==len(Y); u=Counter(); iv+=1
            for x,y in zip(X,reversed(Y)): leaf(x,y,u)
            assert all(c<=2 for c in u.values()) and all(abs(o)<=mu for _,o in u)
    assert all((s,v) in ui for v in fin for s in fin[v]) and all((s,v) in uo for v in fou for s in fou[v])
    return len(holes)
if __name__=='__main__':
    rng=random.Random(4)
    print("restored nodes in 150 runs:",sum(restore(rng,rng.randrange(2,14),8*rng.randrange(20,90),0) for _ in range(150)))
    print("holes repaired in the three columns:",[columns(rng,6000,900,5000,40000,sp) for sp in(1,25,61,121)])
