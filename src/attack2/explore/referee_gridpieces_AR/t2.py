from t import *
res={}
for k in range(1,22,2):
    f=[L for L in range(1,501) if (L+k)%3==1 and fam2(k,L,rng=range(0,k))]
    adm=[L for L in range(1,501) if (L+k)%3==1]
    print(k,"adm",len(adm),"fail",f)
