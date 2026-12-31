import numpy as np, random
R=np.random.default_rng(1)
def mk(h):
    N=1000*h; H0=N//2
    good=lambda r:(r>=4*h)&(r%(4*h)<2*h)&(r<=H0)
    return N,H0,good
def tile(h,top=60):
    s=[]
    for r in range(4*h,top*h):
        if r%(4*h)<2*h: s+=[r-h,r+h]
    return len(s)==len(set(s)) and set(range(3*h,(top-6)*h))<=set(s) and min(s)==3*h
print('tiling h=1..60:',all(tile(h) for h in range(1,61)))
# degrees d
for h in (5,50):
    N,H0,good=mk(h); n=N+1
    y=np.arange(N+1); a=np.arange(h,N-h+1)
    da=min(good(np.abs(x-y)).sum() for x in a); dy=min(good(np.abs(a-x)).sum() for x in y)
    r=np.arange(H0+1); r=r[good(r)]
    dr=[((a+k<=N).sum()+(a-k>=0).sum()) for k in r]
    print('h',h,'min d(a),d(y),d(r)/n',da/n,dy/n,min(dr)/n,'max',max(dr)/n)
