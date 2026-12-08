import random
from refcheck import *
rng=random.Random(5); e=0; one=0; both=0; N=0; mx=0
for it in range(3000):
    nv=rng.choice([20,60,120,200]); ch=rand_chain(rng,nv,rng.choice(['min','max','half','big','pass1']))
    ks=[len(x) for x in ch['K']]
    e+= any(x==0 for x in ks); one+= (sum(1 for x in ks if x>0)==1 and len(ks)>0)
    both+= len({l['tau']%2 for l in leaves_info(ch)})==2; N+=1
    check_chain(ch,rng,1)
print(N,"with empty arm",e,"single nonempty arm",one,"both types",both)
