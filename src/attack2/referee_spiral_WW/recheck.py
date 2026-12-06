# Re-verify deals printed by deal.cpp from the definition (separate Python checker) and list L with none.
import sys
def valid(m, legs):
    seen={0}; lens=set()
    for lg in legs:
        prev=0; pd=10**9
        for x in lg:
            if not (0<=x<=m) or x in seen: return False
            seen.add(x); d=abs(x-prev)
            if d in lens or not d<pd: return False
            lens.add(d); pd=d; prev=x
    return seen==set(range(m+1)) and lens==set(range(1,m+1))
K=int(sys.argv[1]); T=3 if K==1 else 4
Ls=set(); none=[]; bad=[]
for fn in sys.argv[2:]:
    for line in open(fn):
        t=line.split('|'); h=t[0].split(); L=int(h[0])
        if L in Ls: print("duplicate",L)
        Ls.add(L)
        if h[1]=='none': none.append(L); continue
        legs=[list(map(int,x.split())) for x in t[1:]]
        shape=sorted(len(l) for l in legs)
        want=sorted([L,2,1] if K==1 else [L,2,2])
        if shape!=want or not valid(L+T,legs): bad.append(L)
print("K=%d: L covered %d..%d (%d values); none: %s; failed re-check: %s"%(K,min(Ls),max(Ls),len(Ls),sorted(none),bad))
