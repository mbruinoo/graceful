import sys,random
n,N,seed=map(int,sys.argv[1:4]);random.seed(seed)
def rnd(n):
  while 1:
    k=random.randint(1,4);P=[(random.random(),random.random()) for _ in range(k)]
    if random.random()<.4:P=[(a,a) for a,b in P]
    if random.random()<.2:P=[(random.choice([0,.03,1]),random.choice([0,.03,1])) for _ in range(k)]
    for _ in range(20):
        w="";m=0
        while m<n:
            a,b=P[min(k-1,m*k//n)]
            bare=n-m==1 or random.random()<(a if len(w)%2 else b)
            if bare and w.endswith("00"):
                if n-m==1:break
                bare=False
            w+="10"[bare];m+=2-bare
        if m==n:return w
for _ in range(N):print(rnd(n))
