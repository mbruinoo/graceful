# end stretches of exactly 100W, B - S = 6W and B = 1.5S - 6W; height 1
from ten import *
W=Q(4**8*20000); rng=random.Random(5); tot=bad=0
for n,h in [(N(100*W+B*W+W,N(100*W),N(B*W),W),1) for B in (106,144)]:
    mu=(W/4**(h-1))/20; J=[];junctions(n,mu,W,J)
    try: check_conditions(n,W,h,True)
    except AssertionError: print('tree skipped: conditions not met, height',h); continue
    for j,m in J:
        for z in points(j,m,W,rng):
            L=build(j,z,m); tot+=1
            if L is None: bad+=1
            else: six.verify(L,j.tup(),z,m)
    print('height',h,'tree done')
print('smallest end stretches: %d places, %d not built'%(tot,bad))
