"""entry.py: direct test of the entry lemma: random nodes put into random gaps of the bare zigzag; the lengths no zigzag bracket has must be E_i+i-1"""
import random
random.seed(1);bad=0;N=20000
for _ in range(N):
    R=random.randint(2,60);A=random.randint(1,8);g=[random.randint(1,R) for _ in range(A)]
    p=lambda s:s+sum(q<=s for q in g)
    path=[k//2 if k%2==0 else R-1-(k-1)//2 for k in range(R)]
    have={abs(p(x)-p(y)) for x,y in zip(path,path[1:])}
    E=sorted(R-2*q+1 if 2*q<=R else 2*q-R for q in g)
    bad+=(len(have)!=R-1) or sorted(set(range(1,R+A))-have)!=[e+i for i,e in enumerate(E)]
print(N,'random insertions, exceptions:',bad)
