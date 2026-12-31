"""Reader B's own check of notes/proofs/climb_B_31dec.md.  python3 check.py SCRATCH"""
import itertools, random, subprocess, sys, os, math
D = sys.argv[1]; here = os.path.dirname(os.path.abspath(__file__))
subprocess.run(['g++','-O3','-o',D+'/srch',here+'/srch.cpp'],check=True)

# ---------- trees ----------
def canon_rooted(adj,v,p=-1):
    return '('+''.join(sorted(canon_rooted(adj,u,v) for u in adj[v] if u!=p))+')'
def canon(adj):
    n=len(adj); deg=[len(a) for a in adj]; leaves=[i for i in range(n) if deg[i]<=1]; left=n
    while left>2:
        left-=len(leaves); nxt=[]
        for v in leaves:
            for u in adj[v]:
                deg[u]-=1
                if deg[u]==1: nxt.append(u)
        leaves=nxt
    return min(canon_rooted(adj,c) for c in leaves)
def adj_of(par):
    adj=[[] for _ in range(len(par)+1)]
    for i,p in enumerate(par,1): adj[i].append(p); adj[p].append(i)
    return adj
TREES={1:[[]]}
for n in range(2,17):
    seen={}
    for par in TREES[n-1]:
        for v in range(n-1):
            q=par+[v]; k=canon(adj_of(q))
            if k not in seen: seen[k]=q
    TREES[n]=list(seen.values())
print('trees 4..16:',sum(len(TREES[n]) for n in range(4,17)))

def need(n): return (10*n+12)//13
def lengths(par,lab): return len({abs(lab[i]-lab[p]) for i,p in enumerate(par,1)})
def check_bip(par,lab,z0=False):
    n=len(par)+1; col=[0]*n
    for i,p in enumerate(par,1): col[i]=col[p]^1
    assert sorted(lab)==list(range(n))
    A=[lab[i] for i in range(n) if col[i]==0]; B=[lab[i] for i in range(n) if col[i]]
    assert not B or max(A)<min(B) or max(B)<min(A)
    if z0: assert lab[0]==0
    return lengths(par,lab)
def search(jobs):
    """jobs: (par,target,start or None)"""
    inp=[]
    for par,T,st in jobs:
        n=len(par)+1
        inp.append(' '.join(map(str,[n,T]+par+(st or [-1]*n))))
    W=4; out=[None]*len(jobs); procs=[]
    for k in range(W):
        fi=f'{D}/in{k}'; open(fi,'w').write('\n'.join(inp[k::W])+'\n')
        procs.append(subprocess.Popen([D+'/srch'],stdin=open(fi),stdout=open(f'{D}/out{k}','w')))
    for p in procs: assert p.wait()==0
    for k in range(W):
        lines=open(f'{D}/out{k}').read().split('\n')[:-1]
        for j,line in zip(range(k,len(jobs),W),lines):
            assert not line.startswith('FAIL'),line
            v=list(map(int,line.split())); lab=v[2:]; par,T,_=jobs[j]
            assert check_bip(par,lab)>=T
            out[j]=lab
    return out

def bip_best(par):
    n=len(par)+1; col=[0]*n
    for i,p in enumerate(par,1): col[i]=col[p]^1
    A=[i for i in range(n) if not col[i]]; B=[i for i in range(n) if col[i]]; best=0; lab=[0]*n
    for low,high in ((A,B),(B,A)):
        for x in itertools.permutations(range(len(low))):
            for i,v in zip(low,x): lab[i]=v
            for y in itertools.permutations(range(len(low),n)):
                for i,v in zip(high,y): lab[i]=v
                best=max(best,lengths(par,lab))
    return best
def graceful(par):
    n=len(par)+1
    return any(lengths(par,l)==n-1 for l in itertools.permutations(range(n)))

# ---------- 1. the five and all trees on 4..16 nodes ----------
def K(par): return canon(adj_of(par))
def shape(children):   # rooted tree from a list of child shapes
    par=[]
    for ch in children:
        o=len(par)+1; par.append(0); par+= [o+p for p in ch]
    return par
leaf=[]; path2=shape([leaf]); fork=shape([leaf,leaf]); path3=shape([path2])
Y=shape([path2,path2,path2]); A=shape([path2,path2,path2,leaf]); B=shape([path2,path2,fork])
FIVE=[[0,1,2],[0,0,0],Y,A,B]; FIVEK={K(p) for p in FIVE}; assert len(FIVEK)==5
for p in FIVE:
    b=bip_best(p); assert graceful(p)
    print('five: nodes',len(p)+1,'bipartite best',b,'need',need(len(p)+1),'graceful yes'); assert b==need(len(p)+1)-1
jobs=[(p,need(n),None) for n in range(4,17) for p in TREES[n] if K(p) not in FIVEK]
search(jobs); print('small trees with a bipartite numbering of size >= ceil(10n/13):',len(jobs))

# ---------- 2. irreducible branches, and every depth free ----------
def sub_ok(par,v):
    nodes=[v]; idx={v:0}; q=[]
    for i,p in enumerate(par,1):
        if p in idx: idx[i]=len(nodes); nodes.append(i); q.append(idx[p])
    return len(nodes)<4 or K(q) in FIVEK
def rootkey(par): return canon_rooted(adj_of(par),0)
irr={}
def rooted_of(n):
    for par in TREES[n]:
        adj=adj_of(par)
        for r in range(n):
            q=[]; idx={r:0}; order=[r]
            for v in order:
                for u in adj[v]:
                    if u not in idx: idx[u]=len(order); order.append(u); q.append(idx[v])
            yield q
for n in range(1,9):
    for q in rooted_of(n):
        if all(sub_ok(q,v) for v in range(len(q)+1)): irr.setdefault(rootkey(q),q)
print('irreducible branches:',len(irr)); assert len(irr)==12
# classes: name -> (w, b, lost)
CL={'c':(3,1,1),'p':(3,2,1),'s1':(4,1,1),'s2':(4,2,1),'s3':(4,3,1),'Y':(7,4,2),'A':(8,4,2),'B':(8,5,2)}
def depth_col(par):
    col=[0]*(len(par)+1)
    for i,p in enumerate(par,1): col[i]=col[p]^1
    return col
SHAPES={k:[] for k in CL}; NUM={}
for key,q in sorted(irr.items(),key=lambda kv:(len(kv[1]),kv[0])):
    w=len(q)+1
    if w<3: continue
    col=depth_col(q); b=col.count(0)
    hi=[i for i in range(w) if not col[i]]; lo=[i for i in range(w) if col[i]]
    bydepth={}; best=0
    for x in itertools.permutations(range(w-b)):
        for y in itertools.permutations(range(w-b,w)):
            lab=[0]*w
            for i,v in zip(lo,x): lab[i]=v
            for i,v in zip(hi,y): lab[i]=v
            s=lengths(q,lab); d=w-1-lab[0]
            if s>best: best=s; bydepth={}
            if s==best: bydepth.setdefault(d,lab)
    name=[k for k,v in CL.items() if v==(w,b,w-best)]; assert len(name)==1,(w,b,best)
    name=name[0]; assert sorted(bydepth)==list(range(b))
    SHAPES[name].append(q); NUM[tuple(q)]=bydepth
    print(f'  {name:2} parents {q}: size {best}; by depth of root:',[bydepth[d] for d in range(b)])
assert sum(map(len,SHAPES.values()))==10

# ---------- 3. the numbering at z ----------
NAMES=list(CL)          # nesting order, outermost first
T=lambda s:(5*s+1)//3
def h_of(mix):
    S=set(); Sj=0; C=0; blocks=[]
    for k,c in zip(NAMES,mix):
        w,b,_=CL[k]
        for _i in range(c): S.add(Sj); Sj+=w; blocks.append((C,b)); C+=b
    return sum(any(x in S for x in range(c0,c0+b)) for c0,b in blocks)
def nest(shapes):
    """shapes: rooted trees in nesting order. Returns (par,lab) with z = node 0 numbered 0."""
    W=sum(len(q)+1 for q in shapes); S=[0]
    for q in shapes: S.append(S[-1]+len(q)+1)
    Sset=set(S[:-1]); par=[]; lab=[0]; low=1; high=W; C=0
    for q in shapes:
        w=len(q)+1; col=depth_col(q); b=col.count(0)
        hit=[d for d in range(b) if C+d in Sset]
        base=NUM[tuple(q)][hit[0] if hit else 0]
        o=len(par)+1; par.append(0); par+=[o+p for p in q]
        for i in range(w):
            if col[i]==0: lab.append(high-(w-1-base[i]))
            else: lab.append(low+base[i])
        low+=w-b; high-=b; C+=b
    return par,lab

# ---------- 4. the hand bound and the box ----------
COEF=(4,56,27,66,105,18,54,54)   # 12 * (c/3+14p/3+9s1/4+11s2/2+35s3/4+3Y/2+9A/2+9B/2)
def mixes(i,left):
    if i==8: yield (); return
    for c in range((left-1)//COEF[i]+1):
        for rest in mixes(i+1,left-c*COEF[i]): yield (c,)+rest
def size_H(mix): return sum(c*(CL[k][0]-CL[k][2]) for k,c in zip(NAMES,mix))+h_of(mix)
def W_of(mix): return sum(c*CL[k][0] for k,c in zip(NAMES,mix))
def h_bound_ok(mix):
    c,p,s1,s2,s3,y,a,b=mix
    k3=c+p; beta=c+2*p+s1+2*s2+3*s3
    small=(beta+2)//3 if beta<=3*k3 else (beta+k3+3)//4
    return h_of(mix)>=small+(y+a+b)//2
count=0; short=[]
for m in mixes(0,210):
    count+=1; assert h_bound_ok(m)
    if 13*size_H(m) < 10*(W_of(m)+1)+1: short.append(m)
print('mixes below the line:',count,' short mixes:',len(short))
rng=random.Random(1); above=0
while above<20000:
    m=tuple(rng.randrange(0,rng.choice((3,10,40,150))) for _ in range(8))
    assert h_bound_ok(m)
    if sum(x*y for x,y in zip(m,COEF))>=210: above+=1; assert 13*size_H(m)>=10*(W_of(m)+1)+1
print('random mixes above the line, all long enough:',above)
trees=[]
for m in short:
    W=W_of(m); H=size_H(m)
    for s in range(0,60):
        for t in range(0,60):
            n=1+W+2*s+t
            if n>=17 and H+T(s)+t<need(n): trees.append((m,s,t))
assert all(s<50 and t<50 for _,s,t in trees)
print('short (mix,s,t):',len(trees))

def rs_paths(s):
    """the numbering of s two-node paths at z (sevenths_B section 2), z = 0"""
    h,de=divmod(s,3); n=2*s+1; f=[0]*n; f[0]=s
    for i in range(1,s+1):
        v=2*s+1-i
        w=i+h if i<=h else (i-h-1 if i<=2*h+1 else i-1)
        f[2*i-1]=v; f[2*i]=w
    par=[]
    for i in range(1,s+1): par+= [0,2*i-1]
    # reverse: low colour = z and the ends (a = s+1 nodes)
    a=s+1; col=depth_col(par)
    lab=[a-1-f[i] if col[i]==0 else 2*a+(n-a)-1-f[i] for i in range(n)]
    return par,lab
def share(X,Yt):
    (p1,f1),(p2,f2)=X,Yt
    n1=len(p1)+1; n2=len(p2)+1
    c1=depth_col(p1); a1=c1.count(0); assert f1[0]==0 and f2[0]==0
    g=[a1-1-f1[i] if not c1[i] else a1+n1-1-f1[i] for i in range(n1)]   # reverse
    lab=[g[i]+(n2-1 if c1[i] else 0) for i in range(n1)]
    lab+=[f2[i]+a1-1 for i in range(1,n2)]
    par=p1+[0 if p==0 else p+n1-1 for p in p2]
    return par,lab
def star(t): return ([0]*t,[0]+list(range(1,t+1)))
for s in range(0,200):
    X=rs_paths(s); assert check_bip(*X,z0=True)==T(s)
print('two-node paths: size floor((5s+1)/3), s < 200')
def centre(shapes,s,t):
    H=nest(shapes); P=share(star(t),rs_paths(s))
    assert check_bip(*H,z0=True)>=0 and check_bip(*P,z0=True)==T(s)+t
    res=share(P,H); assert check_bip(*res)==T(s)+t+lengths(*H)
    return res,H

jobs=[]
for m,s,t in trees:
    groups=[list(itertools.combinations_with_replacement(SHAPES[k],c)) for k,c in zip(NAMES,m)]
    for pick in itertools.product(*groups):
        sh=[q for g in pick for q in g]
        (par,lab),H=centre(sh,s,t)
        assert lengths(*H)>=size_H(m)
        n=len(par)+1
        if lengths(par,lab)<need(n): jobs.append((par,need(n),lab))
print('short trees the rule does not finish:',len(jobs),' largest:',max(len(p)+1 for p,_,_ in jobs))
search(jobs); print('each has a bipartite numbering of size >= ceil(10n/13)')

# ---------- 5. the whole argument run on trees ----------
def numbering(par):
    """par: parent list, n>=4 not one of five -> (bipartite) labels, size >= need(n)"""
    n=len(par)+1; adj=adj_of(par)
    if n<=16:
        return search_one(par,need(n))
    def side(u,v):   # nodes on v's side of edge uv
        seen=[v]; prev={v:u}
        for x in seen:
            for y in adj[x]:
                if y!=prev[x]: prev[y]=x; seen.append(y)
        return seen
    def sub(nodes,r):
        S=set(nodes); order=[r]; idx={r:0}; q=[]
        for x in order:
            for y in adj[x]:
                if y in S and y not in idx: idx[y]=len(order); order.append(y); q.append(idx[x])
        return q,order
    size=[1]*n
    for i in range(n-1,0,-1): size[par[i-1]]+=size[i]
    for v in range(1,n):
        if size[v]>=4 and n-size[v]>=4:
            u=par[v-1]; P,Po=sub(side(u,v),v); Q,Qo=sub(side(v,u),u)
            if K(P) in FIVEK or K(Q) in FIVEK: continue
            f1=numbering(P); f2=numbering(Q); n1=len(f1); n2=len(f2)
            c1=depth_col(P); c2=depth_col(Q)
            # join: both roots are on opposite colours of the big tree
            lowP=0 if f1[0]<c1.count(0) else 1   # which parity class of P holds the low numbers
            lowP=next(c1[i] for i in range(n1) if f1[i]==0)
            lowQ=next(c2[i] for i in range(n2) if f2[i]==0)
            if lowQ!=lowP^1: f2=[n2-1-x for x in f2]
            a1=c1.count(lowP); lab=[0]*n
            for i,x in enumerate(Po): lab[x]=f1[i] if c1[i]==lowP else f1[i]+n2
            for i,x in enumerate(Qo): lab[x]=f2[i]+a1
            check_bip(par,lab); assert lengths(par,lab)>=lengths(P,f1)+lengths(Q,f2)
            return lab
    z=next(z for z in range(n) if all(len(side(z,u))<=8 for u in adj[z]))
    br=[]; s=t=0
    for u in adj[z]:
        q,order=sub(side(z,u),u)
        if len(order)==1: t+=1; br.append(('t',q,order))
        elif len(order)==2: s+=1; br.append(('s',q,order))
        else:
            key=rootkey(q)
            name,shp=next((k,x) for k in NAMES for x in SHAPES[k] if rootkey(x)==key)
            br.append((NAMES.index(name),shp,(q,order)))
    big=sorted([b for b in br if b[0] not in ('s','t')],key=lambda b:b[0])
    mix=[sum(b[0]==i for b in big) for i in range(8)]
    (p2,lab2),H=centre([b[1] for b in big],s,t)
    assert lengths(*H)>=size_H(mix)
    if lengths(p2,lab2)<need(n): lab2=search_one(p2,need(n))
    assert check_bip(p2,lab2)>=need(n) and K(p2)==K(par)
    return ('iso',p2,lab2) if False else lab2 if p2==par else transport(p2,lab2,par)
def transport(p2,lab2,par):
    a1,a2=adj_of(p2),adj_of(par); n=len(par)+1
    def cen(adj):
        deg=[len(a) for a in adj]; L=[i for i in range(n) if deg[i]<=1]; left=n
        while left>2:
            left-=len(L); nx=[]
            for v in L:
                for u in adj[v]:
                    deg[u]-=1
                    if deg[u]==1: nx.append(u)
            L=nx
        return L
    r=cen(a2)[0]
    for r1 in cen(a1):
        if canon_rooted(a1,r1)==canon_rooted(a2,r): break
    lab=[None]*n
    def go(x,px,y,py):
        lab[y]=lab2[x]
        X=sorted((canon_rooted(a1,u,x),u) for u in a1[x] if u!=px)
        Yc=sorted((canon_rooted(a2,u,y),u) for u in a2[y] if u!=py)
        for (_,u),(_,v) in zip(X,Yc): go(u,x,v,y)
    go(r1,-1,r,-1); return lab
def search_one(par,target):
    out=subprocess.run([D+'/srch'],input=' '.join(map(str,[len(par)+1,target]+par+[-1]*(len(par)+1))),capture_output=True,text=True,check=True).stdout.split()
    assert out[0]!='FAIL'; return list(map(int,out[2:]))
def run(par):
    if K(par) in FIVEK: return
    assert check_bip(par,numbering(par))>=need(len(par)+1)
for i in range(400):
    n=rng.randrange(17,120); kind=i%4
    par=[rng.randrange(max(0,j-rng.choice((2,5,j+1))),j+1) for j in range(n-1)] if kind<2 else [0 if rng.random()<(0.8 if kind==2 else 0.5) else rng.randrange(j+1) for j in range(n-1)]
    run(par)
print('random trees 17..119 nodes: 400')
allsh=[q for k in NAMES for q in SHAPES[k]]
for i in range(2000):
    wt=[rng.random()**3 for _ in allsh]
    sh=rng.choices(allsh,wt,k=rng.randrange(1,40)); s=rng.choice((0,0,1,rng.randrange(20))); t=rng.choice((0,0,1,rng.randrange(20)))
    par=[]
    for q in sh+[path2]*s+[leaf]*t:
        o=len(par)+1; par.append(0); par+=[o+p for p in q]
    if len(par)+1>=17: run(par)
print('random centre trees: 2000 tries')

# ---------- 6. controls that must fail ----------
assert bip_best(Y)==5
def bad_share():
    X,H=rs_paths(4),rs_paths(5); c=depth_col(X[0]); a=c.count(0)
    g=[a-1-X[1][i] if not c[i] else a+len(X[1])-1-X[1][i] for i in range(len(X[1]))]
    check_bip(X[0]+[0 if p==0 else p+len(X[1])-1 for p in H[0]], g+[H[1][i]+a-1 for i in range(1,len(H[1]))])
for f in (bad_share,):
    try: f(); raise SystemExit('control passed, bad')
    except AssertionError: print('control fails as it must')
assert any(h_of((0,0,0,0,0,y,0,0))<y for y in range(2,20)); print('control: h is not the number of branches')
