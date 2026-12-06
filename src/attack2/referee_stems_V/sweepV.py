import random
from pkV import *
from treeV import build, verify
ks=[k for k in range(3,400) if inclass(k)]
# smallest per subclass + all up to 399 at M in 2,3,6
bad=0;c=0
for k in ks:
    P=pairs(k)
    for M in (2,3,6):
        c+=1
        if verify(*build(k,P,M))!='ok': bad+=1;print('BAD',k,M)
for k in [k for k in range(1000,1100) if inclass(k)]:
    P=pairs(k)
    for M in (2,4):
        c+=1
        if verify(*build(k,P,M))!='ok': bad+=1;print('BAD',k,M)
for k in (2003,2011,2019,2021,2029,2035):
    if inclass(k):
        c+=1
        if verify(*build(k,pairs(k),2))!='ok': bad+=1;print('BAD',k)
print(c,'trees, bad',bad)
# negative control
random.seed(1); rej=0;tot=0
for k in random.sample(ks,40):
    P=pairs(k)
    for _ in range(3):
        Q=list(P); i,j=random.sample(range(len(Q)),2)
        (h1,f1),(h2,f2)=Q[i],Q[j]
        if f1==f2: continue
        Q[i]=(h1,f2);Q[j]=(h2,f1)
        tot+=1
        pr=check(k,Q)!='ok'
        try: tr=verify(*build(k,Q,2))!='ok'
        except AssertionError: tr=True
        if pr and tr: rej+=1
print('negctl',rej,'/',tot)
