# at prime n+1: are the ratio -1 failures exactly star leaves, double-star centres, middle of two stars joined through a node?
from trees import trees
for n in (6,10,12):
    got=set()
    for l in open(f'b{n}.txt'):
        t,rest=l[2:].split('] p='); p,r=map(int,rest.split(' r='))
        if r==n: got.add((t,p))
    want=set()
    for t in trees(n):
        adj=[[] for _ in t]
        for i in range(1,n): adj[i].append(t[i]); adj[t[i]].append(i)
        d=[len(a) for a in adj]; inner=[v for v in range(n) if d[v]>1]; key=' '.join(map(str,t[1:]))
        for p in range(n):
            if len(inner)==1: ok=d[p]==1 or p==inner[0]
            elif len(inner)==2: ok=p in inner
            elif len(inner)==3: ok=p in inner and d[p]==2 and all(q in inner for q in adj[p])
            else: ok=False
            if ok: want.add((key,p))
    print(n,'found',len(got),'predicted',len(want),'equal',got==want)
