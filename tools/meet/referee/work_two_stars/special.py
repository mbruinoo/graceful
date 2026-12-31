# children of the node numbered 0: number y and length y lie in the same fold pair for EVERY y
import random
random.seed(3); M=10**6; w=M//10; z0=w//20; xi=.45
def run(lo,hi):
    s=0; b=lambda l:0 if M-l<=z0 else min(1,(M-l)/w)
    for _ in range(400000):
        y=random.randint(lo,hi); t=min(y,M-y); c=1-b(M-t); n=l=0
        if random.random()<xi:
            corner=random.random()<c; n=l=1
            if corner:
                if y>M/2: l=0
                if (random.random()<.5)==(y>M/2): n=0
        if n and l: s+=1/(xi*(1-c/2))/(xi*b(y))
    return s/400000
print('g=0: mean of 1[y]1[len y]/(A B); page says 1; 1/xi =',1/xi)
for lo,hi in ((1,w),(w,M-w),(M-w,M-z0-1)): print(lo,hi,round(run(lo,hi),3))
