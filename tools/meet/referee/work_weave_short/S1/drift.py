# how often does the page's 3^(k-7) put a computed position out of range, degree 1001, flip=1 and 0
import random
from l11 import W,Q,K
def ell(flip,c,rng):
    width=3**(K-c); j=lambda: rng.randrange(-(width//2),width//2+1)
    beta=1000 if flip else 0
    if flip:  # X={branch v}, at 0.5+0.1*1000/999 ; 990 free leaves and 10 inside at 0.1
        v=int(0.6001*10**9)*W//10**9+j()
    else:     # all on one side, v at 0.8, leaves at 0.5+0.3*999/1000
        v=int(0.8*10**9)*W//10**9+j()
    return v,beta
for flip in (0,1):
  for c in (7,10,14):
    rng=random.Random(c); out=0; N=2000
    for t in range(N):
        width=3**(K-c); j=lambda: rng.randrange(-(width//2),width//2+1)
        if flip:
            v=int((0.5+0.1*1000/999)*10**12)*W//10**12+j()
            others=sum(-((W//10)+j()) for i in range(999))
            e=999*(v-Q)+others+1000*999//2; share=e/W; bad=not(0.0<=share<=0.3)
        else:
            v=int(0.8*10**12)*W//10**12+j()
            leaf=int((0.5+0.3*999/1000)*10**12)*W//10**12
            others=sum(-(leaf+j()-Q) for i in range(999))
            e=Q+999*(v-Q)+others; share=e/W; bad=not(0.6<=share<0.9)
        out+=bad
    print("flip",flip,"c",c,"computed leaf out of its range: %d of %d"%(out,N))
