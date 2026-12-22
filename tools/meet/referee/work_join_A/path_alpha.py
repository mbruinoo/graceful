# path_alpha.py N : which slots an END of a bare path on m nodes can take: any graceful line / only lines with a throat (own side counted from its outer end)
import sys
for m in range(2,int(sys.argv[1])+1):
    G=set();A=set()
    def go(p,us,ul,lo,hi):               # lo..hi: the throat must lie in (lo, hi]
        if len(p)==m:
            G.add(p[0]); 
            if lo<hi: A.add(min(p[0],m-1-p[0]))
            return
        for s in range(m):
            d=abs(s-p[-1])
            if us>>s&1 or ul>>d&1: continue
            go(p+[s],us|1<<s,ul|1<<d,max(lo,min(s,p[-1])),min(hi,max(s,p[-1])))
    for t in range((m+1)//2): go([t],1<<t,1,-1,m)
    print(m,'nodes, slots 0 to',(m-1)//2,': graceful misses',[t for t in range((m+1)//2) if t not in G],' with a throat misses',[t for t in range((m+1)//2) if t not in A])
