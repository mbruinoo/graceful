"""complete.py : is lines.cpp complete?  Every labelled tree on n<=7 labels 0..n-1 (Pruefer), test graceful + a gap
that every edge crosses, straight from the definition; compare the sets with `lines N dump` read from stdin."""
import sys, itertools
got={}
for l in sys.stdin:
    x=list(map(int,l.split()));n,f=x[0],x[1]
    e=frozenset((i,n-1-(s-i)) for s,i in enumerate(x[2:]))
    assert e not in got.setdefault(n,set()); got[n].add(e)
for n in range(3,8):
    ref=set()
    for p in itertools.product(range(n),repeat=n-2):
        d=[1+p.count(i) for i in range(n)];E=[]
        for a in p:
            b=min(i for i in range(n) if d[i]==1);E.append((min(a,b),max(a,b)));d[a]-=1;d[b]=0
        u,w=[i for i in range(n) if d[i]==1];E.append((u,w))
        if len({b-a for a,b in E})==n-1 and max(a for a,b in E)<min(b for a,b in E): ref.add(frozenset(E))
    print(n,len(ref),ref==got[n])
