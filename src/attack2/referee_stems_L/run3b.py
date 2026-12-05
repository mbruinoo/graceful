import sys; sys.dont_write_bytecode=True
from refL import *
import itertools, random
random.seed(5); done=0
for _ in range(120):
    J=random.choice([x for x in range(3,45) if x%4!=2 or x==6])
    if J%2==0:
        h=J//2; r=random.randint(1,min(4,h)); cuts=sorted(random.sample(range(1,h),r-1)) if h>1 else []
        n=[2*(b-a) for a,b in zip([0]+cuts,cuts+[h])]
    else:
        while True:
            r=random.randint(1,4); cuts=sorted(random.sample(range(1,J),min(r-1,J-1)))
            n=[b-a for a,b in zip([0]+cuts,cuts+[J])]
            if sum(x%2 for x in n)==1: break
    mn=2 if (J%4==3 and J>=7) else 1
    vals=sorted(random.sample(range(mn,mn+14),len(n)),reverse=True)
    sizes=[v for v,c in zip(vals,n) for _ in range(c)]
    st=theorem_A(J,sizes); assert st is not None and is_growth(st); done+=1
print("random J<=44 sizes<=14 verified",done)
