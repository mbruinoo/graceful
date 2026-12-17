# Brute check of the pendant-pair rule (c'): insert new points X<Y, join X-Y and join one of them to an old vertex.
# Graceful  <=>  stretch word is 0^a (1|20)* 2^b  and  {Y-X, other new length} = {a+1, m-b+2}.
import re,sys,itertools
exec(open('levels.py').read().split('level={')[0])
cases=bad=valid=0
for m in range(1,M+1):
    for pos in all_graceful(m):
        for g1 in range(m+2):
            for g2 in range(g1,m+2):
                sh=lambda z:z+(z>=g1)+(z>=g2); X=g1; Y=g2+1
                w=''.join(str((p<g1<=p+i+1)+(p<g2<=p+i+1)) for i,p in enumerate(pos))
                ok=re.fullmatch('0*(1|20)*2*',w) is not None
                a=len(w)-len(w.lstrip('0')); b=len(w)-len(w.rstrip('2'))
                old=[i+1+int(c) for i,c in enumerate(w)]
                for z in range(m+1):
                    for N in (X,Y):
                        l=abs(sh(z)-N)
                        good=sorted(old+[Y-X,l])==list(range(1,m+3))
                        pred=ok and {Y-X,l}=={a+1,m-b+2}
                        cases+=1; bad+=good!=pred; valid+=good
print('m<=%d cases %d valid %d mismatches %d'%(M,cases,valid,bad))
