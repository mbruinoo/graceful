# near.py DUMPFILE a b c : for each dumped placement one vertex short of S(a,b,c), which legs' tips are Lemma IC
# receivers (can take a new leaf by one L move), and which leg would have to grow.
import sys
T=sorted(map(int,sys.argv[2:5]))
from collections import Counter
cnt=Counter()
for l in open(sys.argv[1]):
    r=l.split('|'); head=r[0].split(); m=int(head[1][2:]); c=int(head[2][7:])
    legs=[list(map(int,x.split())) for x in r[1:]]
    L=sorted(len(x) for x in legs)
    E=[]
    for lg in legs:
        prev=c
        for x in lg: E.append((min(prev,x),max(prev,x))); prev=x
    lo={b-a:a for a,b in E}; recv=set()
    for g in range(m+2):
        C=[d for d in range(1,m+1) if lo[d]<g<=lo[d]+d]; r_=m+1-len(C)
        if sorted(C)==list(range(r_,m+1)): recv|={p for p in (g-r_,g+r_-1) if 0<=p<=m}
    # which leg lengths can grow by one (tip receiver) and give a sub-spider of T
    grows=[]
    for lg in legs:
        if lg[-1] in recv: grows.append(len(lg))
    ok=[]
    for x in grows:
        t=sorted(L); t[t.index(x)]+=1
        ok.append(t==T)
    key=(tuple(L), tuple(sorted(grows)), any(ok)); cnt[key]+=1
for k,v in sorted(cnt.items()): print(v,'x shape',k[0],'tips that are receivers on legs of length',k[1],'reaches target:',k[2])
