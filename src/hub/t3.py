# hubs with five arms (at least 7 more leaves than nodes at even distance in each arm).  t3.py seed seconds maxlen
from build import *
import time
from collections import Counter
load2();random.seed(int(sys.argv[1]));C=Counter();big=0;t=time.time()
cnt=lambda w:sum(cols(w))
def arm(k):
    while 1:
        p=random.choice(['12','122','2','1222','02222']);w=''.join(random.choice(p) if i%2 else '0' for i in range(random.randint(14,k)))
        if sum(map(int,w))>=len(w)//2+7: return w
while time.time()-t<float(sys.argv[2]):
    A=[arm(int(sys.argv[3])) for _ in range(5)]
    if random.random()<.4: A=[A[0]]*5
    A=[A[0]]+sorted(A[1:],key=cnt);v=random.choice('012');ok=False
    for t0 in range(7):
        w=v+A[0];f=sum(1 for c in cols(w) if c==0);H=Tree(w,f-1-t0)
        if H.ok and all(H.hang(0,a) for a in A[1:-1]):
            z=H.last(0,A[-1])
            if z: assert check(*z);ok=True;big=max(big,len(z[0]));C['t0',t0]+=1;break
    C['all equal' if len(set(A))==1 else 'mixed',ok]+=1
print(dict(C),'largest',big)
