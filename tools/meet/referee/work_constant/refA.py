#!/usr/bin/env python3
"""Referee A: independent run of src/gracious/CONSTANT.md sections 0-6 (check_constant.py not read).
Every success is recounted from the definition on the whole tree.
Departure from the text: in section 4 the value is chosen least-loaded (not merely below lambda), and s is small."""
import random, sys, math
from collections import defaultdict, Counter

class Fail(Exception): pass

# ---------- trees ----------
def ed(n, E):
    A=[[] for _ in range(n)]
    for a,b in E: A[a].append(b); A[b].append(a)
    return A
def path(n,r): return ed(n,[(i,i+1) for i in range(n-1)])
def caterpillar(n,r,l=1):
    E=[];c=1;prev=0
    while c<n:
        x=c;c+=1;E.append((prev,x))
        for _ in range(l):
            if c<n: E.append((x,c));c+=1
        prev=x
    return ed(c,E)
def cat3(n,r): return caterpillar(n,r,3)
def binary(n,r): return ed(n,[((i-1)//2,i) for i in range(1,n)])
def randdeg(n,r,D=4):
    E=[];deg=[0]*n;av=[0]
    for i in range(1,n):
        j=r.randrange(len(av));p=av[j];E.append((p,i));deg[p]+=1;deg[i]=1
        if deg[p]>=D: av[j]=av[-1];av.pop()
        av.append(i)
    return ed(n,E)
def subdiv(base,L):
    n=len(base);E=[];c=n
    for a in range(n):
        for b in base[a]:
            if a<b:
                p=a
                for _ in range(L-1): E.append((p,c));p=c;c+=1
                E.append((p,b))
    return ed(c,E)
def subbin_even(n,r): return subdiv(binary(n//12,r),12)   # even legs: all leaves one colour (mostly)
def subbin_odd(n,r): return subdiv(binary(n//11,r),11)
def spiderpaths(n,r,D=8):
    E=[];c=1;L=(n-1)//D
    for _ in range(D):
        p=0
        for _ in range(L): E.append((p,c));p=c;c+=1
    return ed(c,E)
def comb(n,r,L=12):   # spine with long teeth: few leaves
    E=[];c=1;prev=0
    while c<n:
        x=c;c+=1;E.append((prev,x));prev=x;p=x
        for _ in range(L):
            E.append((p,c));p=c;c+=1
    return ed(c,E)
def evenlegs(n,r):    # spine nodes at even distance, teeth of even length: every leaf one colour, degrees 3
    E=[];c=1;prev=0
    while c<n:
        p=prev
        for _ in range(2): E.append((p,c));p=c;c+=1
        prev=p
        for _ in range(12): E.append((p,c));p=c;c+=1
    return ed(c,E)

# ---------- helpers ----------
def lemmaA(k,i,e):
    if k%2: return i, 2*i%k
    eps=0 if i<k//2 else 1
    return i, (2*i+eps if e==0 else 2*i+1-eps)%k

def egz_blocks(k,items):     # items: list of (residue, node); total 0 mod k, size multiple of k
    B=defaultdict(list)
    for z,u in items: B[z].append(u)
    n=len(items);out=[]
    while n>0:
        full=[z for z in B if len(B[z])>=k]
        if full:
            z=full[0];blk=[(z,B[z].pop()) for _ in range(k)]
        elif n==k:
            blk=[(z,u) for z in B for u in B[z]];B.clear()
        else:
            pool=[]
            for z in sorted(B,key=lambda z:-len(B[z])):
                for u in B[z]:
                    if len(pool)<2*k-1: pool.append((z,u))
            dp=[dict() for _ in range(k+1)];dp[0][0]=()
            for idx,(z,u) in enumerate(pool):
                for j in range(min(k,idx+1),0,-1):
                    for s,t in dp[j-1].items():
                        dp[j].setdefault((s+z)%k,t+(idx,))
            blk=[pool[i] for i in dp[k][0]]
            for z,u in blk: B[z].remove(u)
        assert sum(z for z,u in blk)%k==0
        n-=k;out.append(blk)
    return out

def hall(k,c,r):
    assert len(c)==k and sum(c)%k==0
    for attempt in range(200):
        y=list(range(k));r.shuffle(y)
        used=Counter((y[i]-c[i])%k for i in range(k))
        bad=sum(v-1 for v in used.values() if v>1)
        for it in range(40*k*k):
            if not bad: return y
            i=r.choice([i for i in range(k) if used[(y[i]-c[i])%k]>1])
            best=None
            for j in range(k):
                if j==i: continue
                o=[(y[i]-c[i])%k,(y[j]-c[j])%k];nw=[(y[j]-c[i])%k,(y[i]-c[j])%k]
                d=0;touched=set(o+nw);before=sum(max(used[t]-1,0) for t in touched)
                for t in o: used[t]-=1
                for t in nw: used[t]+=1
                after=sum(max(used[t]-1,0) for t in touched)
                for t in nw: used[t]-=1
                for t in o: used[t]+=1
                key=(after-before,r.random())
                if best is None or key<best[0]: best=(key,j,o,nw)
            key,j,o,nw=best
            if key[0]>0 and r.random()<.9: j=r.randrange(k);o=[(y[i]-c[i])%k,(y[j]-c[j])%k];nw=[(y[j]-c[i])%k,(y[i]-c[j])%k]
            for t in o: used[t]-=1
            for t in nw: used[t]+=1
            y[i],y[j]=y[j],y[i]
            bad=sum(v-1 for v in used.values() if v>1)
    raise Fail("hall search")

def lemmaB(k,tops,hs,ys,reserved,K,r):
    d=len(tops);cnt=Counter(((ys[p]-tops[p])%k,hs[p]) for p in range(d))
    mem=defaultdict(set)
    for p in range(d): mem[((ys[p]-tops[p])%k,hs[p])].add(p)
    def pat(p): return ((ys[p]-tops[p])%k,hs[p])
    over=[z for z in mem if len(mem[z])>K]
    while over:
        z=over[-1]
        if len(mem[z])<=K: over.pop();continue
        p=next(p for p in mem[z] if p not in reserved)
        for t in range(20000):
            q=r.randrange(d)
            if q in reserved: continue
            a=((ys[q]-tops[p])%k,hs[p]);b=((ys[p]-tops[q])%k,hs[q])
            if len(mem[a])<K-1 and len(mem[b])<K-1: break
        else: raise Fail("lemma B: no good partner")
        for x in (p,q): mem[pat(x)].discard(x)
        ys[p],ys[q]=ys[q],ys[p]
        for x in (p,q): mem[pat(x)].add(x)

# ---------- the construction ----------
def run(T,k,s,seed=1,control=None):
    r=random.Random(seed);n=len(T);m=n-1;S=m*(m+1)//2
    col=[None]*n;col[0]=0;st=[0]
    while st:
        a=st.pop()
        for b in T[a]:
            if col[b] is None: col[b]=1-col[a];st.append(b)
    deg=[len(a) for a in T];Delta=max(deg)
    leaves=[v for v in range(n) if deg[v]==1]
    caseA=9*len(leaves)>=n
    if caseA:
        c=Counter(col[v] for v in leaves).most_common(1)[0][0]
        I=[v for v in leaves if col[v]==c];delta=1
    else:
        good=[v for v in range(n) if deg[v]==2 and all(deg[w]==2 for w in T[v])]
        c=Counter(col[v] for v in good).most_common(1)[0][0]
        blocked=set();I=[]
        for v in good:
            if col[v]!=c: continue
            nb=[v]+T[v]
            if any(x in blocked for x in nb): continue
            blocked.update(nb);I.append(v)
        delta=2
    assert 18*len(I)>=n
    top=[1 if col[v]==c else 0 for v in range(n)]
    q=len(I);Is=set(I)
    # core H
    hid=[None]*n;mem=[];isu={}
    hu={}
    if not caseA:
        n1=(q+3)//4;order=I[:];r.shuffle(order)
        for i,u in enumerate(order): hu[u]=1 if i<n1 else 0
        for u in I:
            v,w=T[u];hid[v]=hid[w]=len(mem);isu[len(mem)]=u;mem.append((v,w))
    for v in range(n):
        if v not in Is and hid[v] is None: hid[v]=len(mem);mem.append((v,))
    nh=len(mem)
    H=[[] for _ in range(nh)]
    for a in range(n):
        if a in Is: continue
        for b in T[a]:
            if b not in Is: H[hid[a]].append(hid[b])
    free_at=[[] for _ in range(nh)]
    for u in I:
        free_at[hid[T[u][0]]].append(u)
    offs=[]   # per core node: list of (T node, offset)
    for a in range(nh):
        if len(mem[a])==2:
            u=isu[a];v,w=mem[a];offs.append([(v,0),(w,hu[u])])
        else: offs.append([(mem[a][0],0)])
    coef=[sum((deg[x] if top[x] else -deg[x])-delta for x,_ in offs[a]) for a in range(nh)]
    const=sum(((deg[x] if top[x] else -deg[x])-delta)*o for a in range(nh) for x,o in offs[a])-(1-delta)*S
    if not caseA: assert all(coef[a]==-8 for a in isu)
    assert math.gcd(k,*coef)==1 or caseA
    byv=defaultdict(list)
    for a in range(nh):
        if coef[a]: byv[coef[a]].append(a)
    F=[];E=[]
    for v,l in byv.items():
        if len(l)>=2: F+=r.sample(l,2)
        else: E+=l
    g=math.gcd(k,*[coef[a] for a in F]);f=4*Delta+8
    assert F and len(F)+len(E)<=f
    # cut
    par=[-1]*nh;order=[0];par[0]=0
    for a in order:
        for b in H[a]:
            if b!=par[a]: par[b]=a;order.append(b)
    assert len(order)==nh
    Z=set(F)|set(E);size=[1]*nh
    for a in reversed(order):
        sz=1+sum(size[b] for b in H[a] if a==0 or b!=par[a])
        if sz>s: Z.add(a);size[a]=0
        else: size[a]=sz
    cid={}
    canon=[None]*nh;kids=[None]*nh
    for a in reversed(order):
        if a in Z: continue
        ch=[b for b in H[a] if (a==0 or b!=par[a]) and b not in Z]
        ch.sort(key=lambda b:canon[b])
        kids[a]=ch
        x=mem[a][0]
        lab=(len(mem[a]),top[x],deg[x],len(free_at[a]) if caseA else 0, hu[isu[a]] if len(mem[a])==2 else 0)
        canon[a]=cid.setdefault((lab,tuple(canon[b] for b in ch)),len(cid))
    shapes=defaultdict(list)
    for a in order:
        if a in Z or (a!=0 and par[a] not in Z): continue
        comp=[a];i=0
        while i<len(comp): comp+=kids[comp[i]];i+=1
        assert len(comp)<=s
        shapes[canon[a]].append(comp)
    z=[None]*nh;W=set(Z);grouped=[]
    for sh,cs in shapes.items():
        r.shuffle(cs);ng=len(cs)//(2*k)
        for j,comp in enumerate(cs):
            if j>=2*k*ng: W.update(comp);continue
            i,e=(j%(2*k))//2,(j%(2*k))%2
            t,b=lemmaA(k,i,e)
            if control=="alike": b=t
            for a in comp:
                z[a]=t if top[mem[a][0]] else b;grouped.append(a)
    num=[0]*k;ln=[0]*k
    def effects(a,val):
        nu=[(val+o)%k for _,o in offs[a]];le=[]
        for x,o in offs[a]:
            for y in T[x]:
                if y in Is: continue
                bb=hid[y]
                if z[bb] is None: continue
                oy=[o2 for x2,o2 in offs[bb] if x2==y][0]
                d=(val+o)-(z[bb]+oy)
                le.append((d if top[x] else -d)%k)
        return nu,le
    # edges among W only are loaded: group-group edges are balanced
    zg=z[:];z=[None]*nh
    for a in grouped: z[a]=zg[a]
    def place(a,val):
        nu,le=effects(a,val);z[a]=val
        for x in nu: num[x]+=1
        for x in le: ln[x]+=1
    # section 2: E in {0..g-1}, Phi = 0 mod g
    for t in range(100000):
        ev=[r.randrange(g) for _ in E]
        if (const+sum(coef[a]*v for a,v in zip(E,ev)))%g==0: break
    else: raise Fail("E unsolvable")
    for a,v in zip(E,ev): place(a,v)
    rest=[a for a in W if a not in F and a not in E]
    r.shuffle(rest)
    lam=math.ceil(2*f*(Delta**2+4)*len(W)/k)+1
    for a in rest:
        if control=="textlambda":
            vals=list(range(k));r.shuffle(vals)
            for v in vals:
                nu,le=effects(a,v)
                if all(num[x]<lam for x in nu) and all(ln[x]<lam for x in le): break
            else: raise Fail("sec 4: no value")
        else:
            best=None
            for v in (range(k) if k<=40 else r.sample(range(k),40)):
                nu,le=effects(a,v)
                key=(max([num[x] for x in nu]+[ln[x] for x in le]),sum(num[x] for x in nu)+sum(ln[x] for x in le),r.random())
                if best is None or key<best[0]: best=(key,v)
            v=best[1]
        place(a,v)
    target=(-const-sum(coef[a]*z[a] for a in range(nh) if z[a] is not None and a not in F))%k
    assert target%g==0 or control=="alike"
    bestF=None
    for t in range(400 if control!="noF" else 1):
        fv=[r.randrange(k) for _ in F]
        ok=(sum(coef[a]*v for a,v in zip(F,fv))-target)%k==0
        if not ok:
            # solve on one twin pair
            continue
        save=(num[:],ln[:])
        for a,v in zip(F,fv): place(a,v)
        sc=max(num+ln)
        for a in F: z[a]=None
        num[:],ln[:]=save
        if bestF is None or sc<bestF[0]: bestF=(sc,fv)
        if t>60: break
    if control=="noF": bestF=(0,[r.randrange(k) for _ in F])
    if bestF is None: raise Fail("F unsolved")
    for a,v in zip(F,bestF[1]): place(a,v)
    mu=max(num+ln)
    if control=="textlambda": assert mu<=lam+f*(Delta+3),(mu,lam)
    # ---------- free nodes ----------
    x=[None]*n
    for a in range(nh):
        for t,o in offs[a]: x[t]=(z[a]+o)%k
    def cnt(lo,hi): return [(hi-j)//k-(lo-1-j)//k for j in range(k)]
    N=cnt(0,m);M=cnt(1,m)
    for v in range(n):
        if v in Is: continue
        N[x[v]]-=1
        for w in T[v]:
            if top[v] and w not in Is: M[(x[v]-x[w])%k]-=1
    assert sum(N)==q and sum(M)==delta*q
    if min(N+M)<0: raise Fail("negative wanted")
    pool=defaultdict(list)
    for u in I:
        a=hid[T[u][0]];pool[(z[a],hu.get(u,0))].append(u)
    Pmin=min(len(pool[(zz,h)]) for zz in range(k) for h in ((0,) if caseA else (0,1)))
    assign={}
    def take(zz,h):
        if not pool[(zz,h)]: raise Fail("pattern exhausted")
        return pool[(zz,h)].pop()
    if caseA:
        s0=min(N+M);a_=[v-s0 for v in N];b_=[v-s0 for v in M]
        tops=[l for l in range(k) for _ in range(b_[l])];ys=[y for y in range(k) for _ in range(a_[y])]
        d=len(tops);assert d==len(ys)==q-k*s0
        r.shuffle(ys);beta=max(a_+b_)
        K=max(Pmin-2,1)
        if d: lemmaB(k,tops,[0]*d,ys,set(),K,r)
        for l,y in zip(tops,ys): assign[take((y-l)%k,0)]=y
        left=[(zz,u) for (zz,h),l in pool.items() for u in l]
        classes=[(0,left)]
    else:
        s0=min(min(N),min(M)//2)-8
        if s0<0: raise Fail("too small: s0<0")
        a_=[v-s0 for v in N];b_=[v-2*s0 for v in M];d=q-k*s0
        assert sum(a_)==d and sum(b_)==2*d
        J=[];acc=0
        for j in range(k-1):
            acc+=b_[j]
            if acc%2: J.append(j)
        sumz=sum(z[hid[T[u][0]]] for u in I);n1=sum(hu.values())
        sols=[]
        for mm in range(k,2*k):
            t1=len(J)+2*mm
            if (t1-n1)%k: continue
            rem=b_[:];pairs=[]
            for j in J: pairs.append(((j+1)%k,1));rem[j]-=1;rem[(j+1)%k]-=1
            for j in range(mm):
                jj=j%k;rem[jj]-=2;rem[(jj+1)%k]-=2
                pairs+=[((jj+1)%k,1)]*2
            assert min(rem)>=0 and all(v%2==0 for v in rem)
            for l in range(k): pairs+=[(l,0)]*(rem[l]//2)
            assert len(pairs)==d
            Zs=(sum(y*a_[y] for y in range(k))-sum(t for t,h in pairs))%k
            if (Zs-sumz)%k==0: sols.append(pairs)
        assert len(sols)==1,("admissible move counts",len(sols),k)
        pairs=sols[0];tops=[p[0] for p in pairs];hs=[p[1] for p in pairs]
        avail=a_[:];ys=[None]*d;res={}
        free0=defaultdict(list)
        for p in range(d):
            if hs[p]==0: free0[tops[p]].append(p)
        for v in range(k):
            p=free0[2*v%k].pop();ys[p]=v;avail[v]-=1;res[v]=p
        others=[y for y in range(k) for _ in range(avail[y])];r.shuffle(others)
        for p in range(d):
            if ys[p] is None: ys[p]=others.pop()
        K=max(Pmin-2,1);lemmaB(k,tops,hs,ys,set(res.values()),K,r)
        S1=sum(z[hid[T[u][0]]] for u in I if hu[u]==1)
        P=next(p for p in range(d) if hs[p]==1)
        if control!="noswap":
            y=ys[P];v=(y+S1-sum(ys[p]-tops[p] for p in range(d) if hs[p]))%k
            ys[P],ys[res[v]]=ys[res[v]],ys[P]
        for p in range(d): assign[take((ys[p]-tops[p])%k,hs[p])]=ys[p]
        classes=[(h,[(zz,u) for (zz,hh),l in pool.items() if hh==h for u in l]) for h in (0,1)]
    for h,left in classes:
        if len(left)%k or sum(zz for zz,u in left)%k: raise Fail("leftover class sum/size")
        for blk in egz_blocks(k,left):
            ys_=hall(k,[zz for zz,u in blk],r)
            for (zz,u),y in zip(blk,ys_): assign[u]=y
    for u in I: x[u]=assign[u]
    # ---------- recount from the definition ----------
    nc=Counter(x);lc=Counter((x[a]-x[b])%k for a in range(n) if top[a] for b in T[a])
    ok=all(nc[j]==len([1 for i in range(j,m+1,k)]) for j in range(k)) and all(lc[j]==len(range(j if j else k,m+1,k)) for j in range(k))
    assert sum(lc.values())==m
    return ok,dict(case='A' if caseA else 'B',n=n,W=len(W),mu=mu,P=Pmin,q=q,g=g,Delta=Delta)

def attempt(T,k,s,seed=1,control=None):
    try: return run(T,k,s,seed,control)
    except Fail as e: return False,str(e)
    except AssertionError as e:
        if control: return False,"assert "+str(e)
        raise
