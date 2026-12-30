# second program for the k=11 rate
import random
def solve(k,P):
    uy=[0]*k; ul=[0]*k
    def go(i):
        if i==k: return True
        a,b=P[i]
        for y in range(k):
            if uy[y]: continue
            l=(y-a)%k; h=(y-b)%k; ul[l]+=1; ul[h]+=1
            if ul[l]<=2 and ul[h]<=2:
                uy[y]=1; r=go(i+1); uy[y]=0
                if r: ul[l]-=1; ul[h]-=1; return True
            ul[l]-=1; ul[h]-=1
        return False
    return go(0)
r=random.Random(3); bad=0; T=20000
for t in range(T):
    P=[[r.randrange(11),r.randrange(11)] for _ in range(11)]
    P[-1][1]=(P[-1][1]-sum(map(sum,P)))%11
    bad+=not solve(11,P)
print(bad,"of",T)
