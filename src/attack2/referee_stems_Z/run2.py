from ztree import *
import random
random.seed(7)
cls=lambda k: (k%8==6 and k>=38) or (k%8==2 and k>=58)
n=bad=0
for k in range(38,330):
    if not cls(k): continue
    for M in (2,3,4,7):
        m,e=build(k,M); er=check(m,e,2*k,M); n+=1
        if er: bad+=1; print(k,M,er)
for k in (502,506,1002,1006,1498,1502,2002,2006):
    assert cls(k)
    for M in (2,5):
        m,e=build(k,M); er=check(m,e,2*k,M); n+=1
        if er: bad+=1; print(k,M,er)
print('trees',n,'bad',bad)
# negative control: swap two leaves in P(k)
rej=0;tot=0
for _ in range(100):
    k=random.choice([k for k in range(38,200) if cls(k)])
    pr=P(k); i,j=random.sample(range(len(pr)),2)
    if pr[i][1]==pr[j][1]: continue
    pr[i],pr[j]=(pr[i][0],pr[j][1]),(pr[j][0],pr[i][1])
    tot+=1
    try:
        m,e=build(k,2,pr); er=check(m,e,2*k,2)
    except AssertionError: er=['assert']
    if er: rej+=1
print('neg control rejected',rej,'of',tot)
