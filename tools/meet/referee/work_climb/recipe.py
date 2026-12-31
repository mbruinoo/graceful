# referee A: branches, section 3 on real trees, short trees of section 5. python3 -I recipe.py <dir>
import sys, itertools, random, subprocess
from math import ceil
exec(open(__file__.replace('recipe.py','trees.py')).read().split('T=alltrees(16)')[0])
T=alltrees(8)
def children(par):
    ch=[[] for _ in range(len(par)+1)]
    for i,p in enumerate(par,1): ch[p].append(i)
    return ch
def spec(a,v,p): return [spec(a,u,v) for u in a[v] if u!=p]
def key(s): return '('+''.join(sorted(key(c) for c in s))+')'
def allsubs(s):
    yield s
    for c in s: yield from allsubs(c)
def ok(s):
    p=par_from(s); return len(p)+1<4 or canon(adj_of(p)) in FIVE
irr={}
for n in range(1,9):
    for par in T[n]:
        a=adj_of(par)
        for r in range(n):
            s=spec(a,r,-1)
            if all(ok(x) for x in allsubs(s)): irr[key(s)]=s
print('irreducible branches',len(irr))
info=[]
for k,s in irr.items():
    par=par_from(s); w=len(par)+1
    if w<3: continue
    col=cols(par); R=[i for i in range(w) if col[i]==0]; N=[i for i in range(w) if col[i]==1]; b=len(R); best=0; at={}; f=[0]*w
    for x in itertools.permutations(range(w-b)):
        for v,l in zip(N,x): f[v]=l
        for y in itertools.permutations(range(w-b,w)):
            for v,l in zip(R,y): f[v]=l
            sz=len({abs(f[i]-f[p]) for i,p in enumerate(par,1)})
            if sz>best: best=sz; at={}
            if sz==best: at.setdefault(w-1-f[0],f[:])
    info.append(dict(par=par,w=w,b=b,lost=w-best,at=at))
    print(' w',w,'b',b,'lost',w-best,'depths',sorted(at),'ALL FREE' if sorted(at)==list(range(b)) else 'NOT FREE',k)
CL=[(3,1),(3,2),(4,1),(4,2),(4,3),(7,4),(8,4),(8,5)]
shapes=[[x for x in info if (x['w'],x['b'])==c] for c in CL]
print('shapes per class',[len(x) for x in shapes], 'lost',[sorted({y['lost'] for y in x}) for x in shapes])
def Tf(s): return (5*s+1)//3
def star_part(s,t):
    # E(0,0,s,t) with z=0, from sevenths_B section 2 and the share gluing
    h=s//3
    par=[];
    V=[];W=[]
    for i in range(1,s+1):
        par.append(0); V.append(len(par)); par.append(len(par)); W.append(len(par))
    f=[0]*(2*s+1); f[0]=s
    for i in range(1,s+1):
        f[V[i-1]]=2*s+1-i
        f[W[i-1]]= i+h if i<=h else (i-h-1 if i<=2*h+1 else i-1)
    a=s+1; bb=s   # reverse: z colour has a nodes
    zc=[0]+W
    f=[a-1-f[v] if v in zc else 2*a+bb-1-f[v] for v in range(2*s+1)]
    assert f[0]==0
    if t:
        # share: star with t leaves first (z stays 0), then the paths
        fs=[0]+list(range(1,t+1))
        n2=len(f); a1=1
        g=[0]+[x+n2-1 for x in fs[1:]]   # star high nodes shifted
        new=[x+a1-1 for x in f]; par=par+[0]*t; f=new+g[1:]
    return par,f
def build(mix_branches,s,t,sh_choice_order=None):
    br=mix_branches; W=sum(x['w'] for x in br); n=W+1
    par=[]; f=[0]*n; lowptr=1; C=0; S=[0]; h=0
    for i,x in enumerate(br): S.append(S[-1]+x['w'])
    for i,x in enumerate(br):
        w,b=x['w'],x['b']; d=0
        for j in range(len(br)):
            if C<=S[j]<C+b: d=S[j]-C; h+=1; break
        g=x['at'][d]; base=len(par)+1; col=cols(x['par'])
        for v in range(w):
            par.append(0 if v==0 else base+x['par'][v-1])
            f[base+v]= lowptr+g[v] if col[v]==1 else (W-C-b+1)+(g[v]-(w-b))
        assert f[base]==W-C-d
        lowptr+=w-b; C+=b
    assert sorted(f)==list(range(n))
    size=W-sum(x['lost'] for x in br)+h
    verify_size=len({abs(f[i]-f[p]) for i,p in enumerate(par,1)}); assert verify_size>=size
    sp,sf=star_part(s,t)
    if s or t:
        assert len({abs(sf[i]-sf[p]) for i,p in enumerate(sp,1)})>=Tf(s)+t
        # share H with star part at z (both z=0): reverse H, nest the star part
        col=cols(par); a=col.count(0); bb=n-a
        rf=[a-1-f[v] if col[v]==0 else 2*a+bb-1-f[v] for v in range(n)]
        n2=len(sf)
        nf=[rf[v] if col[v]==0 else rf[v]+n2-1 for v in range(n)]
        off=n-1
        nf+= [x+a-1 for x in sf[1:]]
        par=par+[0 if p==0 else p+off for p in sp]; f=nf
    need=size+Tf(s)+t
    got=verify(par,f,need)
    return par,got,size
rng=random.Random(5); worst=1
for trial in range(4000):
    k=rng.randint(0,7)
    br=sorted([rng.choice(info) for _ in range(k)],key=lambda x:x['w'])
    s=rng.choice([0,0,1,2,3,5,rng.randint(0,12)]); t=rng.choice([0,0,1,2,7])
    if not br and not s and not t: continue
    build(br,s,t)
print('section 3 construction + share on 4000 random centre trees: size >= W-lost+h+T(s)+t always')
# short trees
S_=SC
short=subprocess.run([SC+'/mybox'],capture_output=True,text=True,check=True).stdout.split('\n')
lines=[];trees=[];nmix=0;triples=0;mx=0;res_count=[0,0]
for l in short:
    if not l: continue
    v=list(map(int,l.split())); cnt,W,size=v[:8],v[8],v[9]; nmix+=1
    st=[]
    for s in range(0,400):
        for t in range(0,400):
            n=1+W+2*s+t
            if n>=17 and size+Tf(s)+t<ceil(10*n/13): st.append((s,t)); assert s<300 and t<300
    if not st: continue
    choices=[list(itertools.combinations_with_replacement(range(len(shapes[c])),cnt[c])) for c in range(8)]
    for s,t in st:
        triples+=1
        for ch in itertools.product(*choices):
            par=[]
            for c in range(8):
                for i in ch[c]:
                    x=shapes[c][i]; base=len(par)+1
                    par+=[0]+[base+p for p in x['par']]
            for _ in range(s): par.append(0); par.append(len(par))
            par+=[0]*t
            n=len(par)+1; mx=max(mx,n)
            lines.append(f"{len(trees)} {n} {ceil(10*n/13)} "+' '.join(map(str,par))); trees.append(par)
print('short mixes',nmix,'(mix,s,t)',triples,'trees',len(trees),'largest n',mx)
open(SC+'/short_trees.txt','w').write('\n'.join(lines)+'\n')
