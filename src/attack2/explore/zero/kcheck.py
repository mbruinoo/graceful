# Brute check of the k-point insertion rule for k=3, leaves only: insert 3 new points, hang each on an old vertex.
# Graceful  <=>  stretched old lengths d + c_d are pairwise different and the three new lengths are the three missing ones.
import sys,itertools
sys.argv=[sys.argv[0],sys.argv[1] if len(sys.argv)>1 else '5']
exec(open('../gog/levels.py').read().split('level={')[0])
cases=valid=bad=0
for m in range(1,M+1):
    for pos in all_graceful(m):
        for g in itertools.combinations_with_replacement(range(m+2),3):
            sh=lambda z:z+sum(z>=x for x in g); N=[g[0],g[1]+1,g[2]+2]
            st=[i+1+sum(p<x<=p+i+1 for x in g) for i,p in enumerate(pos)]
            free=sorted(set(range(1,m+4))-set(st)); ok=len(set(st))==m
            # forbidden-pattern form: c_d = c_e + (e-d) for some d<e<=d+3
            c=[s-(i+1) for i,s in enumerate(st)]
            pat=any(c[d]==c[e]+(e-d) for d in range(m) for e in range(d+1,min(m,d+4)))
            assert ok==(not pat)
            for att in itertools.product(range(m+1),repeat=3):
                L=sorted(abs(sh(z)-n) for z,n in zip(att,N))
                good=sorted(st+L)==list(range(1,m+4)); pred=ok and L==free
                cases+=1; valid+=good; bad+=good!=pred
print('k=3, m<=%d: cases %d valid %d mismatches %d'%(M,cases,valid,bad))
