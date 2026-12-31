"""Reader B's own check for switches_B_31dec.md. Written from the definitions; no code shared with
src/blurred/switches_check.py or tools/meet/referee/work_switches/. Checks only: no step of the proof rests on it.
Run: python3 check.py   (numpy; half a minute), or single parts side by side: python3 check.py 5 & python3 check.py 6"""
import itertools, random, collections
from fractions import Fraction as Fr
import numpy as np
random.seed(31); rng=np.random.default_rng(31)

def table(a,y,z,t):
    a1=(a+y-z)//2; y2=(a+y+z)//2; y1=a1-t; a2=y-t; g=(z-y+a)//2
    return a1,a2,y1,y2,g

# 1. the switch
def part1():
    c=0
    for a,y,z in itertools.product(range(-9,10),range(-9,10),range(1,12)):
        if (a+y+z)%2: continue
        for t in range(-12,13):
            a1,a2,y1,y2,g=table(a,y,z,t)
            assert abs(a1-y1)==abs(t) and abs(a2-y2)==abs(g+t)
            assert abs(a-y1)==abs(g+t) and abs(a2-y)==abs(t) and abs(a1-y2)==z
            assert (g==0)==(a1==a)
            c+=1
    print("1. switch: both columns of the table right in",c,"cases")

# 2. role counts of Lemma 2, step 1, with 0..3 leaves at a number; bounds n^2 (2n^2 for a1-y2)
def part2():
    out=[]
    for n in (14,20,26):
        while 1:
            mult=[random.randint(0,3) for _ in range(n)]
            if sum(mult)<=n: break
        rep=[x for x in range(n) if mult[x]]; R=set(rep)
        cnt=[collections.Counter() for _ in range(5)]
        for x in rep:
            for y in range(n):
                for z in range(1,n):
                    if (x+y+z)%2: continue
                    for t in range(-n,n+1):
                        if t==0: continue
                        a1,a2,y1,y2,g=table(x,y,z,t)
                        if a1 not in R or a2 not in R or not(0<=y1<n and 0<=y2<n) or g+t==0: continue
                        k=mult[x]
                        cnt[0][x,y1]+=1            # here the leaf a itself is fixed
                        cnt[1][a2,y]+=k; cnt[2][a1,y2]+=k; cnt[3][a1,y1]+=k; cnt[4][a2,y2]+=k
        r=[max(c.values())/n**2 for c in cnt]
        assert all(q<=(2 if i==2 else 1) for i,q in enumerate(r)); out.append(max(r))
    print("2. roles: largest count / n^2 =",[round(x,2) for x in out],"(allowed 1, and 2 for the edge a1-y2)")

# 3. (F-c): candidates <= 12h^2, one element spoils <= 16h
def others(kind,val,n):
    """all (partner1, partner2) of an element, each as (kind,value)"""
    if kind=='A': return [(('Y',y),('D',abs(val-y))) for y in range(n) if y!=val]
    if kind=='Y': return [(('A',a),('D',abs(val-a))) for a in range(n) if a!=val]
    return [(('A',a),('Y',y)) for a in range(n) for y in (a-val,a+val) if 0<=y<n]
def third(p,q,n):
    k={p[0]:p[1],q[0]:q[1]}
    if 'D' not in k: 
        return [('D',abs(k['A']-k['Y']))] if k['A']!=k['Y'] else []
    m='Y' if 'A' in k else 'A'; b=k['A'] if 'A' in k else k['Y']
    return [(m,x) for x in {b-k['D'],b+k['D']} if 0<=x<n]
def part3():
    n,h=400,6; w1=w2=0
    for trial in range(400):
        F=set()
        for K in 'AYD':
            # half of the trials: values packed together, to get near the bound
            lo=150 if K!='D' else 2; pool=range(lo,lo+30,2) if trial%2 else range(2,n,2)
            F|={(K,v) for v in random.sample(list(pool),h)}
        for K1,K2 in itertools.combinations_with_replacement('AYD',2):
            u,u2=[(K,random.randrange(1,n,2) if trial%2==0 or K=='D' else random.randrange(151,181,2)) for K in (K1,K2)]
            if u==u2: continue
            P={x if y in F else y for x,y in others(*u,n) if (x in F)!=(y in F)}
            Q={x if y in F else y for x,y in others(*u2,n) if (x in F)!=(y in F)}
            T={frozenset((p,q,e)) for p in P for q in Q if p[0]!=q[0] for e in third(p,q,n)}
            w1=max(w1,len(T)/h**2)
            if T: w2=max(w2,max(collections.Counter(x for t in T for x in t).values())/h)
    assert w1<=12 and w2<=16
    print("3. (F-c): most candidates %.1f h^2 (allowed 12), one element in at most %.1f h (allowed 16)"%(w1,w2))

# 4. exact correction of the weights, several leaves at one number, after deleting a random set
def part4():
    for n,dele in ((240,8),(480,16)):
        A=[x for x in range(n) for _ in range(random.choice((0,1,1,2)))][:n]
        Y=[x for x in range(n) if random.random()<.8]; D=[l for l in range(1,n//2) if random.random()<.9]
        for S in (A,Y,D): random.shuffle(S)
        m=min(map(len,(A,Y,D))); A,Y,D=(S[:m] for S in (A,Y,D))
        iY={y:m+i for i,y in enumerate(Y)}; iD={l:2*m+i for i,l in enumerate(D)}
        E=[(i,iY[y],iD[abs(a-y)]) for i,a in enumerate(A) for y in Y if abs(a-y) in iD]
        # scaling (Sinkhorn) gives a start weight with sums near 1: this stands in for (S1)
        E=np.array(E); w=np.ones(len(E))/n
        for _ in range(60):
            for c in range(3):
                s=np.bincount(E[:,c],w,3*m); w/=s[E[:,c]]
        gone=np.zeros(3*m,bool)
        for c in range(3): gone[c*m+rng.choice(m,dele,replace=False)]=True
        keep=~gone[E].any(1); E,w=E[keep],w[keep]
        L=np.zeros((3*m,3*m))
        for i in range(3):
            for j in range(3): np.add.at(L,(E[:,i],E[:,j]),w)
        ix=np.where(~gone)[0]; L=L[np.ix_(ix,ix)]; beta=1-np.diag(L)
        ev=np.linalg.eigvalsh(L); f=np.zeros(3*m); f[ix]=np.linalg.lstsq(L,beta,rcond=1e-9)[0]
        x=w*(1+f[E].sum(1)); tot=np.bincount(E.ravel(),np.repeat(x,3),3*m)[ix]
        assert abs(tot-1).max()<1e-9 and abs(ev[:2]).max()<1e-9 and ev[2]>.05
        print("4. weights: n=%d, m=%d, %d deleted per part: totals off by up to %.3f before, %.0e after; factor 1+s in [%.2f, %.2f]; third eigenvalue %.2f"
              %(n,m,dele,abs(beta).max(),abs(tot-1).max(),(x/w).min(),(x/w).max(),ev[2]))

# 5. Theorem 2: the law, and all ranges of section 6
def part5():
    for N in range(16,41):
        H=N//2; g=[sum(1 for y in range(N+1) if 1<=abs(x-y)<=H) for x in range(N+1)]
        for a in range(N+1): assert sum(Fr(1,g[a]) for y in range(N+1) if 1<=abs(a-y)<=H)==1
        for l in range(1,H+1): assert sum(1 for a in range(N+1) for y in (a-l,a+l) if 0<=y<=N)==2*(N+1-l)
    worst=[1,1,1]
    for N in (40,47,64,81):
        H=N//2; mid=[x for x in range(N+1) if 3*N<=8*x<=5*N]; sm=[z for z in range(1,N+1) if 8*z<=N]
        def ok(a,y,z,ts):
            if (a+y+z)%2: return
            a1,_,_,y2,g=table(a,y,z,0)
            assert 0<=a1<=N and 0<=y2<=N
            if a1==a: return
            for t in ts:
                _,a2,y1,_,_=table(a,y,z,t)
                assert 0<=a2<=N and 0<=y1<=N and abs(g+t)<=H and abs(t)<=H
        for a in mid:
            for y in mid:
                for z in range(1,H+1): ok(a,y,z,sm)
        for y in mid:
            for z in sm:
                for a in range(N+1): ok(a,y,z,sm)
        for a in mid:
            for z in sm:
                for y in range(N+1): ok(a,y,z,sm if 2*y>=N else [-t for t in sm])
    # (S3), the pairs (p,q) of the text: a random sample of 12 odd elements of each kind, plus the extreme ones.
    # (For small N the O(n) coincidences e = f etc. weigh too much, so N is taken in the hundreds.)
    for N in (300,401):
        H=N//2; mid=[x for x in range(N+1) if 3*N<=8*x<=5*N and x%2]; low=[q for q in range(1,N+1,2) if 8*q<=N]
        side=lambda u:[p for p in mid if (2*p<=N if 2*u<=N else 2*p>=N) and p!=u]
        def good(Ls,Ns):
            # Ls: the lengths among e,f,f' (must be in range, even, different); Ns: the slots/numbers among them
            return all(1<=l<=H and l%2==0 for l in Ls) and len(set(Ls))==len(Ls) and all(0<=v<=N and v%2==0 for v in Ns)
        pick=lambda r: sorted(set(random.sample(list(r),12))|{r[0],r[-1]}); nums=pick(range(1,N+1,2)); lens=pick(range(1,H+1,2)); w=[]
        for u in nums:
            for v in nums:
                if u!=v:
                    T=[(p,q) for p in side(u) for q in low]
                    assert all(good([abs(u-p)],[p+q, v+q if 2*v<=N else v-q]) for p,q in T); w.append(len(T))
                T=sum(good([abs(p-q),abs(u-p),abs(v-q)],[]) for p in side(u) for q in side(v)); w.append(T)
            for l in lens:
                w.append(sum(good([abs(p-q),abs(u-p)],[q+l if 2*q<=N else q-l]) for p in side(u) for q in mid))
        for l in lens:
            for k in lens:
                if l!=k: w.append(sum(good([abs(p-q)],[p+l if 2*p<=N else p-l,q+k if 2*q<=N else q-k]) for p in mid for q in mid))
        assert min(w)*600>=N*N
        print("5. (S3), N=%d: every sampled pair of odd elements has at least N^2/%d pairs (p,q)"%(N,-(-N*N//min(w))))
    print("5. law exact for N=16..40; all ranges of (S4) right for N=40,47,64,81")

# 6. the whole finish on random sets; greedy matching stands for Theorem EGJ, links of the left-overs are put into F1 by hand
def bip(adj,right):
    m={}
    def aug(x,seen):
        for z in adj[x]:
            if z in right and z not in seen:
                seen.add(z)
                if z not in m or aug(m[z],seen): m[z]=x; return True
        return False
    return {x:z for z,x in m.items()} if all(aug(x,set()) for x in range(len(adj))) else None
def pattern(h,deg):
    while 1:
        R=[random.sample(range(4*h),deg) for _ in range(3*h)]       # 0..2h-1 is Y*, 2h..4h-1 is Z
        res={}
        for keep in itertools.combinations(range(2*h,4*h),h):
            M=bip(R,set(range(2*h))|set(keep))
            if M is None: break
            res[keep]=M
        else: return R,res
def finish(n,dens,h,R,res,kinds,k):
    S={'A':{x for x in range(n) if random.random()<dens},'Y':{x for x in range(n) if random.random()<dens},
       'D':{x for x in range(1,n//2) if random.random()<dens}}
    inS=lambda x:x[1] in S[x[0]]
    used=set(); ev=lambda x:x[1]%2==0
    def take(*xs): assert len(set(xs))==len(xs) and not used&set(xs) and all(map(inS,xs)); used.update(xs)
    free=lambda *xs: len(set(xs))==len(xs) and all(inS(x) and x not in used for x in xs)
    # left-overs U: k in each part, exactly two odd, of the given kinds
    U=[]
    for K in 'AYD':
        for i in range(k):
            par=1 if i<kinds.count(K) else 0
            x=random.choice([(K,v) for v in S[K] if v%2==par and (K,v) not in used]); take(x); U.append(x)
    odd=[x for x in U if not ev(x)]; assert len(odd)==2
    plan=[]; broken=[]; F1=[]
    def cover(v):
        while 1:
            f,f2=random.choice(others(*v,n))
            if ev(f) and ev(f2) and free(f,f2): take(f,f2); F1.extend((f,f2)); plan.append((v,f,f2)); return
    u,u2=odd
    while 1:
        p,f=random.sample(random.choice(others(*u,n)),2); q,f2=random.sample(random.choice(others(*u2,n)),2)
        if ev(p) or ev(q) or not ev(f) or not ev(f2) or p[0]==q[0]: continue
        es=third(p,q,n)
        if not es: continue
        e=random.choice(es); assert ev(e)
        if free(p,q,e,f,f2): break
    take(p,q,e,f,f2); broken.append((p,q,e)); F1+=[f,f2]; plan+=[(u,p,f),(u2,q,f2)]; cover(e)
    for v in U:
        if ev(v): cover(v)
    c0=collections.Counter(x[0] for x in F1); assert len(set(c0.values()))==1 and c0['A']<h
    c0=c0['A']; usedF1=set(F1)
    for K in 'AYD':
        for _ in range(h-c0):
            x=random.choice([(K,v) for v in S[K] if v%2==0 and (K,v) not in used]); take(x); F1.append(x)
    F2=[]
    while len(F2)<h:
        a=('A',random.randrange(0,n,2)); y,l=random.choice(others(*a,n))
        if ev(y) and free(a,y,l): take(a,y,l); F2.append((a,y,l))
    F=F1+[x for t in F2 for x in t]
    # pieces
    pieces={}
    for K in 'AYD':
        Z=[x for x in F if x[0]==K]; Ys=random.sample([(K,v) for v in S[K] if v%2==0 and (K,v) not in used],2*h); take(*Ys)
        V=Ys+Z; X=[]
        for nb in R:
            while 1:
                if K=='D': pr=[('A',random.randrange(0,n,2)),('Y',random.randrange(0,n,2))]
                elif K=='A': pr=[('Y',random.randrange(0,n,2)),('D',random.randrange(2,n//2,2))]
                else: pr=[('A',random.randrange(0,n,2)),('D',random.randrange(2,n//2,2))]
                full=[dict([V[j]]+pr) for j in nb]
                forced=[]
                for d in full:
                    a1,_,_,y2,g=table(d['A'],d['Y'],d['D'],0); forced+=[('A',a1),('Y',y2)]
                if free(*pr,*forced): break
            take(*pr,*forced); sw={}
            for j,d in zip(nb,full):
                a,y,z=d['A'],d['Y'],d['D']
                while 1:
                    t=random.choice((-1,1))*random.randrange(1,n//2); a1,a2,y1,y2,g=table(a,y,z,t)
                    if free(('A',a2),('Y',y1),('D',abs(t)),('D',abs(g+t))): break
                take(('A',a2),('Y',y1),('D',abs(t)),('D',abs(g+t)))
                sw[j]=([(a1,y1),(a2,y2)],[(a,y1),(a2,y),(a1,y2)])
            X.append(sw)
        pieces[K]=(V,X)
    # main matching, greedy; what it misses is struck from the sets
    M=[]; avail={K:{v for v in S[K] if (K,v) not in used} for K in 'AYD'}
    for a in random.sample(sorted(avail['A']),len(avail['A'])):
        c=[y for y in avail['Y'] if abs(a-y) in avail['D']]
        if c: y=random.choice(c); avail['Y'].remove(y); avail['D'].remove(abs(a-y)); M.append((a,y)); take(('A',a),('Y',y),('D',abs(a-y)))
    parts={K:sorted(v for k2,v in used if k2==K) for K in 'AYD'}
    assert len(set(map(len,parts.values())))==1 and sum(map(sum,parts.values()))%2==0
    # finish: h-c0 triples of F2, then the pieces
    spent=set(usedF1); T=[]
    for tr in plan+random.sample(F2,h-c0): d=dict(tr); T.append((d['A'],d['Y'])); assert abs(d['A']-d['Y'])==d['D']
    chosen=0
    left=set(F)-spent
    for tr in F2:
        d=dict(tr)
        if (d['A'],d['Y']) in T: left-=set(tr); chosen+=1
    assert chosen==h-c0
    def run(rest):
        out=[]
        for K,(V,X) in pieces.items():
            keep=tuple(j for j in range(2*h,4*h) if V[j] in rest); mt=res[keep]
            for x,sw in enumerate(X):
                for j,(without,with_) in sw.items(): out+= with_ if mt[x]==j else without
        return out
    final=M+T+run(left)
    assert sorted(a for a,_ in final)==parts['A'] and sorted(y for _,y in final)==parts['Y'] and sorted(abs(a-y) for a,y in final)==parts['D']
    # the reserve alone, for random ways to take h of F away in each part
    for _ in range(20):
        rest=set().union(*(set(random.sample([x for x in F if x[0]==K],h)) for K in 'AYD')); r=run(rest)
        res_el=collections.Counter([('A',a) for a,_ in r]+[('Y',y) for _,y in r]+[('D',abs(a-y)) for a,y in r])
        want={x for V,X in pieces.values() for x in V[:2*h]}|rest
        assert max(res_el.values())==1 and want<=set(res_el) and not (set(F)-rest)&set(res_el)
    return len(parts['A']),c0
def part6():
    h=5; R,res=pattern(h,5); info=[]
    for kinds in ('AA','YY','DD','AY','AD','YD'):
        for _ in range(3): info.append(finish(6000,.8,h,R,res,kinds,2))
    print("6. whole finish: %d runs (all six kinds of odd pairs), h=%d, pattern right for all %d removals per piece; every slot, number and length used once; m from %d to %d, c0=%s"
          %(len(info),h,len(res),min(i[0] for i in info),max(i[0] for i in info),sorted({i[1] for i in info})))
import sys
for i in sys.argv[1:] or '123456': random.seed(31+int(i)); globals()['part'+i]()
