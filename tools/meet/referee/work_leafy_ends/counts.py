# changed counts of P+ at the extreme allowed values
import math,random
bad=0
for trial in range(200000):
    k=random.choice((5,7,9,11));w=3**k
    H=int(10**random.uniform(0,14))
    # worst: smallest N'/w allowed by w>=80N'/lambda minimal odd power, N'>=15625w^2
    Np=int(15625*w*w*10**random.uniform(0,6))
    lam_max=80*Np/w   # w>=80N'/lam
    lam_min=max(720*Np/w, 90000*math.sqrt(Np))
    lo=max(80*Np/w,90000*math.sqrt(Np)); hi=720*Np/w
    if lo>=hi: continue
    lam=random.uniform(lo,hi)
    H=min(H,int(lam/8.64e6))
    h=13*w+2*H
    U=1.02*w*h+w*w
    R=(Np-U)/w
    ok=R>=1000*h and lam>=80*R and 10.9*w+H<=h and 2*(w+1+H)<=h and 4*(40*k*k+2+3)<=2*h
    # second part edges and first part bound
    real=1.02*w*(10.9*w+H)+(w*w-1)//2+(H+1)*w
    ok=ok and real<=U
    bad+=not ok
print('bad',bad)
