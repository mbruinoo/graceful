# any slot: every slot of random half-comb words with 0, 1 or 2 leaves, each whole line tested from the definition.  t1.py seed seconds maxletters
from build import *
import itertools,time
load2()
random.seed(int(sys.argv[1])); miss=0;tot=0;t0=time.time()
from collections import Counter
C=Counter()
while time.time()-t0<float(sys.argv[2]):
    k=random.randint(6,int(sys.argv[3]));p=random.choice([0,.1,.3,.5,.9,1]);F=random.random()<.5
    q=random.choice(['1','2','12','112']);w=''.join(random.choice(q) if (i%2==(0 if F else 1)) and random.random()<p else '0' for i in range(k))
    if nodes(w)<14: continue
    a=Arm(w)
    for t in ([random.randrange(a.L[0]) for _ in range(4)] if k>40 else range(a.L[0])):
        mid=2*t==a.L[0]-1;l=a.line(0,t)
        if l is None: C['mid miss' if mid else 'MISS']+=1; (mid or print(w,t)); continue
        o=l[0]+l[1][::-1]; assert o.index(0)==t and check(o,edges(w,0,None)); C['ok']+=1
print(C)
