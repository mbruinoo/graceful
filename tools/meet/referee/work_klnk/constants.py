# Referee A: numerical conditions of KLNK section 2
from math import log,ceil,sqrt,isqrt
def chk(k,g):
    L=log(32)+4*log(k); W=ceil(max(4e5*L,400*g*(log(16*g)+4*log(k))))
    D=isqrt(int(3*(W+1)*L))+1; lam=2*ceil(log(4*(D+2)*k)/log(5))+4
    assert D+2<=W/360, ('D',k,g)
    assert lam<=D, ('lam',k,g)
    assert 100*(8*(D+2)*k+lam*k) <= 900*(D+2)*k and 1800*(D+2) <= 5*W, ('supply',k,g)
    assert 5*W/2 - 5*(D+2) > 0
    assert D <= 1.5*(W+1)                                   # Bernstein
    assert 2.5*W/80000 >= 12*L                              # spread exponent
    if k<10**30: assert 1/(8*k**3) + 4*k*2.718281828**(-12*L) < 1/k**2
n=0
ks=list(range(2,3000))+[10**e for e in range(4,80)]+[2**e for e in range(1,1100)]
for k in ks:
    gm=max(1,k.bit_length()-1)
    for g in {1,2,gm}:
        if 2**g<=k: chk(k,g); n+=1
print('all hold on',n,'pairs (k,g)')
for g in (500,1000,1100,4000):
    k=2**g; L=log(32)+4*g*log(2); print('A=Z2^%d: g-term / L-term = %.2f'%(g,400*g*(log(16*g)+4*g*log(2))/(4e5*L)))
