"""Own lead.  python3 lead.py table.txt alphastarts.txt mode   (blocks <= 6)
mode alpha: start rows must be alpha-labellings; then every parse ends in an alpha-labelling.
mode zero:  accept only port 0 (last spine node gets number 0, its cap the largest number).
Lists the words with no parse, and says whether there are infinitely many (a rejecting step reachable from a cycle)."""
import sys
from collections import defaultdict,deque
from check import tree,classes,A,F
S=-1; K=6; mode=sys.argv[3]; R=defaultdict(dict); bad=n=0
for i,file in enumerate(sys.argv[1:3]):
    for line in open(file):
        p=line.split(); w,a,b,st=p[0],int(p[1]),int(p[2]),int(p[3])
        if st!=1: continue
        if i==0:
            if mode=="alpha" and a==S: continue
            R[w].setdefault(a,set()).add(b)
        elif mode=="alpha":
            f=list(map(int,p[4:])); N,E=tree(w,1,b==F); c=classes(N,E); n+=1; t=len(w)-1
            ok=all(sorted(f[v] for v in range(N) if c[v]==x)==list(range(c.count(x))) for x in (0,1)) and sorted(f[u]+f[v] for u,v in E)==list(range(N-1)) and (b==F or f[t]==c.count(c[t])-1-b)
            if ok: R[w].setdefault(S,set()).add(b)
            else: bad+=1
print("alpha start rows",n,"wrong",bad)
s0=("",(frozenset([S]),)); idx={s0:0}; first=[""]; succ=[]; rej=[]; q=deque([s0]); shown=[]
while q:
    st=q.popleft(); i=idx[st]; suf,h=st; out=[]
    for x in A:
        w=suf+x; U=set()
        for l in range(1,min(K,len(w))+1):
            if l<=len(h):
                r=R.get(w[-l:],{})
                for a in h[l-1]: U|=r.get(a,set())
        if not (0 in U or (F in U and mode!="zero")): rej.append((i,x))
        ns=(w[-(K-1):],(frozenset(U-{F}),)+h[:K-1])
        if ns not in idx: idx[ns]=len(first); first.append(first[i]+x); q.append(ns)
        out.append(idx[ns])
    succ.append(out)
print("records",len(first),"rejecting steps",len(rej))
# states on or after a cycle: peel states of in-degree 0
deg=[0]*len(first)
for o in succ:
    for j in o: deg[j]+=1
q=deque(i for i in range(len(first)) if deg[i]==0); acyc=set()
while q:
    i=q.popleft(); acyc.add(i)
    for j in succ[i]:
        deg[j]-=1
        if deg[j]==0: q.append(j)
inf=[(i,x) for i,x in rej if i not in acyc]
print("infinitely many words rejected" if inf else "finitely many words rejected", len(inf))
# all rejected words to length 9, by walking the records
lev=[(0,"")]; rs=set(rej); cnt={}
words=[]
for m in range(1,10):
    nl=[]
    for i,w in lev:
        for k,x in enumerate(A):
            if (i,x) in rs: words.append(w+x)
            nl.append((succ[i][k],w+x))
    lev=nl; cnt[m]=sum(len(w)==m for w in words)
W=set(words); both=sorted({min(w,w[::-1]) for w in words if w[::-1] in W},key=lambda w:(len(w),w))
print("rejected by length",cnt); print("rejected read either way:",len(both)," ".join(both[:80]))
print("shortest words to a rejecting step on a cycle:",sorted((first[i]+x for i,x in inf),key=len)[:12])
