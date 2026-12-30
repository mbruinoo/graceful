import random
from trees import *
rng=random.Random(4)
def out(n,E,k): 
    assert maxleaf(n,E)<k
    print(n,k); print('\n'.join('%d %d'%e for e in E))
for k in (2,3,4,5,6,7,8,9,12):
    for n in (60,300,1000):
        for bias in (None,3):
            out(n,capped(n,k-1,rng,bias),k)
        if k>=3:
            out(*caterpillar(n//k,k-1),k)
            a=max(2,n//k); m,E=star_of_stars(a,k-1)
            if a>=k:  # hub has no leaves of its own
                out(m,E,k)
            else: out(m,E,k)
        else:
            out(n,path(n),k); out(*spider(max(3,int(n**.5)),int(n**.5)),3)
        out(*subdivide(*star_of_stars(max(2,n//12),1),4),max(k,maxleaf(*subdivide(*star_of_stars(max(2,n//12),1),4))+1))
