import math, itertools
from own import G, run, shape
import random
# sums of j distinct elements, every abelian group of order 10..40
def groups(k,lo=2):
    if k==1: yield []; return
    for d in range(lo,k+1):
        if k%d==0:
            for r in groups(k//d,d):
                if all(e%d==0 for e in r): yield [d]+r
bad=[]; cnt=0
for k in range(10,41):
    for ds in groups(k):
        g=G(ds); S=[0]*(k+1); S[0]=1
        for a in range(k):
            for n in range(a+1,0,-1):
                m=S[n-1]; s=0
                while m:
                    b=m&-m; s|=1<<g.add(b.bit_length()-1,a); m-=b
                S[n]|=s
        cnt+=1
        for j in range(1,k):
            miss=k-bin(S[j]).count("1")
            if miss>(1 if j in(2,k-2) else 0): bad.append((ds,j,miss))
print("subset sums: groups",cnt,"violations",bad[:5])
C=math.comb
print("binomial (k-1)C(k//2,j//2)<C(k,j), 4<=j<=k-4, 10<=k<=600 fails:",[(k,j) for k in range(10,601) for j in range(4,k-3) if not (k-1)*C(k//2,j//2)<C(k,j)][:5])
print("C(k/o,j/o)<=C(k//2,j//2) fails:",[(k,j,o) for k in range(10,301) for j in range(3,k-2) for o in range(2,k+1) if k%o==0 and j%o==0 and C(k//o,j//o)>C(k//2,j//2)][:5])
print("Azuma exponent 1e6/720000 =",1e6/720000, "  1/499+sqrt2/300 =",1/499+math.sqrt(2)/300)
# lambda: 100*lambda<=500 ln k with M0 k<=k^2
print("lambda fails:",[k for k in (20,100,10**3,10**6,10**12,10**30) if 2*math.ceil(math.log(k*k)/math.log(5))+4>5*math.log(k)])
# thresholds
for name,f in (("sqrt k>=500 ln k",lambda k:math.sqrt(k)>=500*math.log(k)),("sqrt k/ln k>=1e6",lambda k:math.sqrt(k)/math.log(k)>=1e6),("500 ln k<=k/ln k",lambda k:500*math.log(k)<=k/math.log(k))):
    lo,hi=100.0,1e30
    for _ in range(200):
        m=math.sqrt(lo*hi); lo,hi=(lo,m) if f(m) else (m,hi)
    print(name,"from k = %.3g"%hi)
# control at the matching itself: patterns in an index-2 subgroup, demands needing the other coset
from own import match
g=G([32]); k=32
a=[9 if y%2 else 7 for y in range(k)]; b=[7 if l%2 else 9 for l in range(k)]; b=a[1:]+a[:1]
w=[500 if z%2==0 else 0 for z in range(k)]
print("index-2 patterns, odd shift wanted:", match(g,a,a[1:]+a[:1] if False else [a[0]]*16+[a[1]]*16,w,w,3) is None)
w=[500]*k
print("same demands, all patterns:", match(g,a,[a[0]]*16+[a[1]]*16,w,w,3) is not None)
