# checks.py EVFILE D3FILE : the smaller claims of src/slots/WRITEUP.md, from the tables of all.cpp and from the definitions
import sys,itertools,random,subprocess
from collections import defaultdict
from fam import canon,adj,leg
T={};B3={}
for fn,D in ((sys.argv[1],T),(sys.argv[2],B3)):
    for l in open(fn): m,f,s,b=l.split();D[m]=(int(f),int(s),int(b))
T["()"]=(1,1,1)
c=lambda m:canon(adj(m),0)
def sl(m): f,s,b=T[c(m)];return [p for p in range(f) if s>>p&1],[p for p in range(f) if b>>p&1]
def free(m):
    ad=adj(m);return max(canon(ad,v) for v in range(len(ad)))
deg0=lambda m:len(adj(m)[0])
print('trees without a gap line, by size:',{n:len({free(m) for m,(f,s,b) in T.items() if not s and len(m)==2*n}) for n in range(7,15)})
mo=[(m,f,s,b) for m,(f,s,b) in T.items() if len(m)==24 and f%2 and s==((1<<f)-1)&~(1<<f//2)]
print('12 nodes, only the middle missing',len(mo),'explained by balance',sum(b==s for m,f,s,b in mo))
for m in ('((((())))())','((()()))','((())(()))','(((())(())))'): print(m,'slots, balance:',sl(m))
bad=0;k=0
for m,(f,s,b) in T.items():
    if deg0(m)==1:
        k+=1;f2,s2,_=T[m[1:-1]];bad+=(s&1)!=(s2&1)
        if not s2&1: bad+=bool(s>>(f-1)&1)
print('Lemma 2: branches with one branch at the root',k,'wrong',bad)
P=[]
for n in range(2,15):
    for i in range(n):
        m=c('('+(leg(i) if i else '')+(leg(n-1-i) if n-1-i else '')+')')
        if T[m][1]!=T[m][2]: P.append((n,min(i,n-1-i)))
print('bare paths, slots not = balance (nodes, steps to nearer end), to 14:',sorted(set(P)))
for L in range(1,9): print('Lemma 3 L',L,sl('(()('+'()'*L+'(())))'),end='; ')
print();print('((())(())(()) + L leaves at the root:',{L:len(sl('((())(())(())'+'()'*L+')')[0]) for L in range(1,8)})
st=[m for m,(f,s,b) in B3.items() if deg0(m)==2 and b&1 and not s&1]
print('stems (root with 2 branches, balance allows slot 0, search refuses), at most 3 edges:',{n:sum(len(m)==2*n for m in st) for n in range(5,20)},len(st))
sn=set(st);par=[];oth=[]
for n in (16,17,18,19):
    q=r=o=0
    for m,(f,s,b) in B3.items():
        if len(m)!=2*n or s==b: continue
        t=m
        while deg0(t)==1: t=t[1:-1]
        if t!=m and b&~s==(1|1<<f-1): q+=t in sn;r+=t not in sn
        else: o+=1
    print(n,'tails over stems',q,'tails over balance stems',r,'rest',o)
# parity remark: trees with only odd numbers of edges; does balance ever forbid a whole tree or depend only on the numbers of edges?
od=[(m,f,s,b) for m,(f,s,b) in T.items() if all(len(a)%2 for a in adj(m))]
print('branches with only odd numbers of edges:',len(od),'balance allows no slot:',sum(b==0 for m,f,s,b in od),'sizes of root side odd:',sum(f%2 for m,f,s,b in od))
# marked joining rule from the definition of deletion
def lines(n):
    R=[]
    for f in range(1,n+1):
        g=n-f
        if (g==0)!=(n==1): continue
        for ch in itertools.product(*[[(i,s-i) for i in range(f) if 0<=s-i<g] for s in range(n-1)]):
            p=list(range(n))
            def fi(x):
                while p[x]!=x:x=p[x]
                return x
            ok=True
            for i,j in ch:
                a,b=fi(i),fi(n-1-j)
                if a==b: ok=False;break
                p[a]=b
            if ok: R.append((n,f,[(i,n-1-j) for i,j in ch]))
    return R
def off(n,E,y): # delete y, close the gap, from the definition
    if n==1: return True
    k=lambda v:v-(v>y);E2=[(k(a),k(b)) for a,b in E if y not in (a,b)]
    return len(E2)==n-2 and sorted(abs(a-b) for a,b in E2)==list(range(1,n-1))
LN={n:lines(n) for n in range(1,8)};random.seed(5);nl=nt=nb=yes=0
for n1 in range(1,8):
  for n2 in range(1,8):
    pr=[(X,C) for X in LN[n1] for C in LN[n2]]
    if len(pr)>1500: pr=random.sample(pr,1500)
    for (n,f,E),(m,h,F) in pr:
      for b in range(f): # b on the left side of X; c on the right side of C
        d=f-1-b;c0=m-1-d
        if m==1: c0=0
        if d and m==1: continue
        if m>1 and not h<=c0<m: continue
        J=[(a if a<f else a+m,z if z<f else z+m) for a,z in E]+[(a+f,z+f) for a,z in F]+[(b,c0+f)];N=n+m
        assert sorted(abs(a-z) for a,z in J)==list(range(1,N)) ;nl+=1
        dg=[0]*N
        for a,z in J: dg[a]+=1;dg[z]+=1
        for y in range(N):
            if dg[y]!=1: continue
            if y<f or y>=f+m: y0=y if y<f else y-m;pred=off(n,E,y0) and not (y<f and y0>b)
            else: y0=y-f;pred=off(m,F,y0) and not ((m==1 or y0>=h) and y0>c0)
            nt+=1;t=off(N,J,y);yes+=t;nb+=t!=pred
print('marked joining: joined lines',nl,'leaves',nt,'that come off alone',yes,'wrong',nb)
