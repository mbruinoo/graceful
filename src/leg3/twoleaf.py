# swap for one leaf on q1 (slot x1) and one on q2 (slot x2 < x1), same parity.  python3 twoleaf.py seed count
import sys, random
from build import build, randtree, brackets, graceful
from swapcheck import sorted_gaps
rng=random.Random(int(sys.argv[1])); t=bad=gt=lost=extra=0
for _ in range(int(sys.argv[2])):
    ch=randtree(rng,rng.randint(2,14)); pos=build(ch); N=max(pos.values())+rng.randint(0,6); used=set(pos.values())
    E=brackets(ch,pos,N); G=sorted_gaps(E); X=sorted(x for x in used if x)
    for x2 in X:
        for x1 in X:
            if x1<=x2 or (x1-x2)%2: continue
            a,b=(x1-x2)//2,(x1+x2)//2
            if a in used or b in used: continue
            F=[e for e in E if e not in ((0,a),(0,b))]+[(a,x1),(x2,b),(0,N+1),(0,N+2)]; t+=1; bad+=not graceful(F,N+2); H=sorted_gaps(F)
            for g,h in G.items():
                k=H.get(g)==h; say=g>x1 or a<g<=x2; gt+=1; lost+=say and not k; extra+=k and not say
print('swaps %d not graceful %d | gap tests %d, rule says kept but lost %d, kept against the rule %d'%(t,bad,gt,lost,extra))
