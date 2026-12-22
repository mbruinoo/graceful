# hard.py RESULT..: what goes with a long search.  Rank correlation of the time (open = longest) with features of (T, v), at fixed size, and a table by leaf classes
import sys
from collections import defaultdict
from pdlib import *
def feats(s):
    p=parse(s);K=kids(p);d=degs(p);m=len(p);L=[i for i in range(1,m) if not K[i]]
    run=[0]*m;ht=[0]*m
    for i in range(m-1,0,-1): ht[p[i]]=max(ht[p[i]],ht[i]+1)
    best=0
    for i in range(1,m): run[i]=(run[p[i]]+1 if p[i]>0 and d[p[i]]==2 else 1);best=max(best,run[i])
    # pathwidth-like: rank of a rooted tree (Strahler number)
    st=[1]*m
    for i in range(m-1,-1,-1):
        q=sorted((st[j] for j in K[i]),reverse=True)
        if q: st[i]=q[0]+(len(q)>1 and q[1]==q[0])
    bear={p[i] for i in L}
    return {'leaf classes':len(classes(p)),'longest bare path':best,'degree of v':d[0],'leaves on v':sum(not K[i] for i in K[0]),'leaves':len(L),'nodes of degree 2':sum(x==2 for x in d),
      'branches of v with 3 or more nodes':sum(ht[i]>=2 or len(K[i])>1 for i in K[0]),'Strahler number':st[0],'leaf-bearing nodes':len(bear),'depth from v':ht[0]}
def rank(a):
    o=sorted(range(len(a)),key=lambda i:a[i]);r=[0]*len(a);i=0
    while i<len(o):
        j=i
        while j<len(o) and a[o[j]]==a[o[i]]: j+=1
        for k in range(i,j): r[o[k]]=(i+j-1)/2
        i=j
    return r
def cor(a,b):
    a,b=rank(a),rank(b);n=len(a);ma=sum(a)/n;mb=sum(b)/n;s=sum((x-ma)*(y-mb) for x,y in zip(a,b));q=(sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b))**.5
    return s/q if q else 0
D=defaultdict(dict)
for f in sys.argv[1:]:
    for l in open(f):
        w=l.split()
        if len(w)>2 and w[2] in('FOUND','OPEN'):
            t=float(w[1][:-1]) if w[2]=='FOUND' else 1e6
            D[len(w[0])//2][w[0]]=min(t,D[len(w[0])//2].get(w[0],1e9))
res={}
for n in sorted(D):
    R=[(t,feats(s)) for s,t in D[n].items()];res[n]={k:cor([f[k] for _,f in R],[t for t,_ in R]) for k in R[0][1]}
print('| rank correlation with the search time |',' | '.join(f'{n} ({len(D[n])})' for n in sorted(D)),'|\n|'+'---|'*(len(D)+1))
for k in next(iter(res.values())): print(f'| {k} |',' | '.join(f'{res[n][k]:+.2f}' for n in sorted(D)),'|')
