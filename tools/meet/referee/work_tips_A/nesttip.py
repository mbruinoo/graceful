# nesttip.py : statement 3e on every leg of the bare nest, K = 1..120, by the bracket rule.
from rules import nest
bad=0
for t in (0,1):
    for K in range(1,121):
        L=nest(K,t); s=2*K+2*t+1; g=[]
        for x,z in L:
            d=abs(x-z)
            if all((X>d)==(X>z) for X,_ in L) and all((abs(X-Z)>d)==(min(X,Z)<z<max(X,Z)) for X,Z in L if (X,Z)!=(x,z)): g.append((x,z))
        bad+= g!=([(2*s//3,s//3)] if s%3==0 else [])
print('nest tips, wrong',bad)
