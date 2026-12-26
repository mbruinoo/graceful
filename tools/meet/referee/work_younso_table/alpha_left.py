"""python3 alpha_left.py table.txt alphastarts.txt records|subsets [more rows from genlist ...]
All words with no parse when start rows must be alpha-labellings (blocks <= 6), until one open path is left and repeats (at most 64 letters), by one of two automata.
Prints one word per line; stderr says how many paths are followed at each length."""
import sys,os
from collections import defaultdict,deque
from check import tree,A,F,S,rowok,classes
if os.environ.get('LETTERS'): A=os.environ['LETTERS']   # restrict the alphabet, e.g. LETTERS=0P
K=6; R=defaultdict(dict)
for i,file in enumerate(sys.argv[1:3]+sys.argv[4:]):
    for line in open(file):
        p=line.split(); w,a,b=p[0],int(p[1]),int(p[2])
        if p[3]!="1" or (i==0 and a==S): continue
        K=max(K,len(w))
        f=list(map(int,p[4:]))
        if a>=0: assert rowok(w,a,b,f)
        else:
            a=S; n,E=tree(w,1,b==F); c=classes(n,E); t=len(w)-1
            for x in (0,1): assert sorted(f[v] for v in range(n) if c[v]==x)==list(range(c.count(x)))
            assert sorted(f[u]+f[v] for u,v in E)==list(range(n-1)) and (b==F or f[t]==c.count(c[t])-1-b)
        R[w].setdefault(a,set()).add(b)
def rec_step(st,x):
    suf,h=st; w=suf+x; U=set()
    for l in range(1,min(K,len(w),len(h))+1):
        r=R.get(w[-l:],{})
        for a in h[l-1]: U|=r.get(a,set())
    return (w[-(K-1):],(frozenset(U-{F}),)+h[:K-1]),U
done={}; inner=set()
for w,r in R.items():
    for a,bs in r.items():
        done[(a,w)]=bs
        for i in range(len(w)): inner.add((a,w[:i]))
def sub_step(s,x):
    U=set(); new=set()
    for a,p in s:
        nd=(a,p+x); U|=done.get(nd,set())
        if nd in inner: new.add(nd)
    new|={(b,"") for b in U if b!=F}
    return frozenset(new),U
step,s0=(rec_step,("",(frozenset([S]),))) if sys.argv[3]=="records" else (sub_step,frozenset([(S,"")]))
idx={s0:0}; succ=[]; rej=set(); q=deque([s0])
while q:
    s=q.popleft(); i=idx[s]; o=[]
    for x in A:
        t,U=step(s,x)
        if 0 not in U and F not in U: rej.add((i,x))
        if t not in idx: idx[t]=len(idx); q.append(t)
        o.append(idx[t])
    succ.append(o)
back=defaultdict(list)
for i,o in enumerate(succ):
    for j in o: back[j].append(i)
co={i for i,_ in rej}; q=deque(co)
while q:
    for i in back[q.popleft()]:
        if i not in co: co.add(i); q.append(i)
print("states",len(idx),"rejecting steps",len(rej),"states that can still reach one",len(co),file=sys.stderr)
# words with an L or a C: is the list of rejected ones finite?  (peel the graph of (state, L or C seen) that can still reach a rejecting step)
if len(A)==4:
    nodes={0:set(),1:set()}; q=deque([(0,0)]); seen2={(0,0)}; suc={}
    while q:
        i,g=q.popleft(); suc[(i,g)]=[]
        for k,x in enumerate(A):
            t=(succ[i][k],int(g or x in "LC"))
            if t[0] in co:
                suc[(i,g)].append(t)
                if t not in seen2: seen2.add(t); q.append(t)
    one={v for v in suc if v[1]}; deg=defaultdict(int)
    for v in one:
        for t in suc[v]: deg[t]+=1
    q=deque(v for v in one if deg[v]==0); left=len(one)
    while q:
        v=q.popleft(); left-=1
        for t in suc[v]:
            deg[t]-=1
            if deg[t]==0: q.append(t)
    print("rejected words with an L or a C:","finitely many" if left==0 else "infinitely many",file=sys.stderr)
lev=[(0,"")]; out=[]; c=[]; seen={}
for m in range(64):
    if len(lev)!=1: seen={}
    elif lev[0][0] in seen:
        w=lev[0][1]; m0=seen[lev[0][0]]; print('from length',m0,'one open path, same state again at',m,': it repeats',w[m0:],'for ever',file=sys.stderr); break
    else: seen[lev[0][0]]=m
    nl=[]
    for i,w in lev:
        for k,x in enumerate(A):
            if (i,x) in rej: out.append(w+x)
            if succ[i][k] in co: nl.append((succ[i][k],w+x))
    lev=nl; c.append(len(lev))
print("open paths by length",c,"last",lev[:3],file=sys.stderr)
print("\n".join(out))
