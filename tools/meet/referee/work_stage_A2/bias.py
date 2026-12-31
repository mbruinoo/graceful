# mean of the chi test at stage j when coins are thrown only on places not dedicated earlier
import math,random
def cover(z,s,kap):            # earlier stages i<j with s_{i+1} <= z <= 4 s_i
    n=0;si=s/(1+kap)
    while 4*si>=z:
        if si*(1+kap)<=z: n+=1
        si/=1+kap
    return n
for eps in (0.01,0.003):
    kap=10*eps
    for rho in (1e-3,1e-4):
        for u in (1.65,2.0,2.5):
            k=cover(u,1.0,kap); th=1-(1-6*rho)**k
            print(f"eps={eps} rho={rho} z={u}s stages={k} theta={th:.5f} theta/rho={th/rho:.1f}")
# Monte Carlo at one place
k=cover(1.65,1.0,0.1);rho=0.002;N=400000;hit=0
for _ in range(N):
    free=all(random.random()>=6*rho for i in range(k))
    hit+= free and random.random()<rho
print("MC mean of chi:",hit/N/rho,"predicted",(1-6*rho)**k)
